import Close.Replay
import Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected
import Mathlib.Combinatorics.SimpleGraph.Clique

/- Structural assertions in Theorem 1.3, with s = t - 2.
   The construction, the functions used below, and the optimization results
   come from the unchanged proof archive. -/
namespace Fibers

theorem structure_of_example (b s q : ℕ) [NeZero b] [NeZero q] :
    (graph b s q).Connected ∧ (graph b s q).cliqueNum = s + 3 := by
  have cross (x : Fin b × E) (y : Fin (s+1) × Fin q) :
      (graph b s q).Adj (.inl x) (.inr y) := by
    rcases x with ⟨c,e⟩
    rcases y with ⟨i,j⟩
    exact ⟨by simp, c, fun _ => j, e, by simp, by simp⟩
  constructor
  · rw [SimpleGraph.connected_iff_exists_forall_reachable]
    let a : Fin b × E := (0,0)
    let d : Fin (s+1) × Fin q := (0,0)
    refine ⟨.inl a, ?_⟩
    rintro (x | y)
    · exact (cross a d).reachable.trans (cross x d).reachable.symm
    · exact (cross a y).reachable
  · let u : U s q := fun _ => 0
    have hm : (graph b s q).IsMaximumClique (top (0 : Fin b) u 0) := by
      refine ⟨top_clique _ _ _, ?_⟩
      intro T ht
      obtain ⟨c,v,e,sub⟩ := complete T ht
      exact (Finset.card_le_card sub).trans (by rw [top_size, top_size])
    exact (SimpleGraph.maximumClique_card_eq_cliqueNum (G := graph b s q) _ hm).symm.trans
      (top_size _ _ _)

end Fibers
#print axioms Fibers.structure_of_example
