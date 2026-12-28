# Brechas aditivas en particiones y cubiertas por cliques

**Juan Pablo Traverso Gianini**  
Investigador independiente, Santiago, Chile  
<jtraverso@gmail.com> · <https://orcid.org/0009-0003-6068-4096>  
Preprint 1.0 · 28 de diciembre de 2026  
DOI <https://doi.org/10.5281/zenodo.25716370>  
Repositorio <https://github.com/jtraverso/additive-clique-gaps>

## Resumen

En una partición fraccionaria por cliques se asignan pesos no negativos a las cliques de modo que cada arista reciba peso total uno. Balogh, He, Krueger, Nguyen y Wigal demostraron que el ahorro respecto de una partición entera es $o(n^2)$ uniformemente en el grafo. Damos una tasa explícita. Sean $T_0=1$, $T_{i+1}=2^{T_i}$, $L=\log_2^*n$ y $z=\ln(L+2)$. Para $n\ge2$ el ahorro es a lo sumo $(3z/4+(\ln z)/4+45/8)n^2/L$. Cuando se viola una restricción dual mínima, un corte aleatorio que mantiene juntos los extremos de cada arista de un emparejamiento permite acotar la suma de las desviaciones absolutas de los precios respecto de uno. Damos también una tasa para costos que dependen del orden de la clique. Para las cubiertas, que admiten repeticiones, refutamos una conjetura de los mismos autores. Para cada $t\ge2$ fijo y cada múltiplo positivo $n$ de $5t$, construimos un grafo cuya brecha para cubrir las cliques de orden $t$ es $n^t/(10t^t)$ y cuya brecha para la descomposición exacta es cero.

**Palabras clave.** Cubiertas por cliques, particiones de aristas en cliques, empaquetamientos fraccionarios, eliminación de subgrafos.

**Clasificación matemática 2020.** Principal 05C70. Secundarias 05C35, 90C05.

## 1. El costo de redondear una partición en cliques

Una partición de las aristas de un grafo simple finito $G$ en cliques asigna cada arista a una única clique. Denotamos por $\operatorname{cp}(G)$ el número mínimo de cliques de tal partición. Su versión fraccionaria $\operatorname{cp}^*(G)$ minimiza $\sum_Q x_Q$ sobre pesos no negativos para las cliques de orden al menos dos, sujetos a

$$
\sum_{Q:\,e\in E(Q)}x_Q=1\qquad(e\in E(G)).
$$

El problema 81 de Erdős trata del máximo número de partición en cliques de un grafo cordal. Al estudiar ese problema nos preguntamos cuánto permiten ahorrar los pesos fraccionarios en un mismo grafo. En [11] construimos grafos split conexos con brecha aditiva $n^{2-o(1)}$. Para grafos generales, Balogh, He, Krueger, Nguyen y Wigal [1, Teorema 1.10] demostraron que la brecha es $o(n^2)$ uniformemente sobre los grafos de orden $n$. Damos una cota explícita para todo orden a partir de dos. La tasa depende de cuántas veces hay que tomar el logaritmo en base dos hasta obtener un valor menor o igual que uno.

Sean $T_0=1$, $T_{i+1}=2^{T_i}$ y $L=\log_2^*n=\min\{i:n\le T_i\}$. Escribimos $z=\ln(L+2)$. Los logaritmos sin base indicada son naturales.

**Teorema 1.1.** Todo grafo $G$ de $n\ge2$ vértices satisface

$$
0\le\operatorname{cp}(G)-\operatorname{cp}^*(G)
\le\left(\frac34 z+\frac14\ln z+\frac{45}{8}\right)\frac{n^2}{L}. \tag{1}
$$

Para $n$ pequeño la cota elemental del número de partición puede ser mejor que (1). El interés de esta estimación es que el coeficiente de $n^2$ tiende a cero a una tasa explícita y uniforme en el grafo. El lado derecho de (1) es menor que $n^2/4$ por primera vez cuando $L=35$ (Apéndice B.1).

Los grafos split de [11] descartan cualquier cota de orden $n^{2-\epsilon}$ para $\epsilon>0$ fijo. También hay un obstáculo para redondear una solución fraccionaria óptima conservando solo cliques de su soporte. Esa restricción puede costar un número cuadrático de piezas adicionales [12]. Permitimos usar cualquier clique de $G$ en la partición entera.

El coeficiente de $z$ en (1) procede de la distribución de los precios de las aristas en un programa lineal dual. Redondeamos los precios a una malla e interpretamos cada valor como un color. Si la suma de los precios redondeados de una clique no alcanza el ahorro exigido, debemos corregir los precios. Basta tocar las cliques de este tipo minimales por inclusión. En una de ellas, de orden $h$ grande, la suma de las desviaciones absolutas de los precios respecto de uno es a lo sumo $7h$, aunque haya $\binom h2$ aristas. Numerar los colores a partir de uno en ambas direcciones permite aprovechar la estimación en el argumento de entropía.

Las secciones 3–6 dan la demostración para $L>2^{18}$. Para $2^{12}<L\le2^{18}$ basta estimar directamente el precio medio si tratamos con mayor cuidado el corte entero (Apéndice A). Para $L\le4096$ separamos el corte de la precisión del redondeo (Apéndice B).

### 1.1. Costes que dependen del orden de la clique

Supongamos que una clique de orden $j$ cuesta $c_j$. Denotamos por $\operatorname{cp}_c$ y $\operatorname{cp}_c^*$ los correspondientes mínimos entero y fraccionario. Sea $r_j=\binom j2$.

**Teorema 1.2.** Sea $G$ un grafo con $n\ge2$ vértices y $m$ aristas. Supongamos que $c_2=1$ y que $0\le c_j\le j-1$ para $3\le j\le n$. Con $k=\max\{2,\lfloor\sqrt{L/(5z/4+23/20)}\rfloor\}$ se tiene

$$
0\le\operatorname{cp}_c(G)-\operatorname{cp}_c^*(G)
\le m\min_{2\le j\le k}\frac{c_j}{r_j}+\frac{7n^2}{10L}. \tag{2}
$$

Para particiones de aristas, [1, Teorema 1.10] supone $c_j\ge1$ y $c_{j+1}-c_j\le c_2$ para $j\ge2$. Al dividir por $c_2$ y sumar los incrementos se obtiene $\widehat c_2=1$ y $\widehat c_j\le1+(j-2)=j-1$. Aunque algunos costos normalizados pueden ser menores que uno, siguen siendo no negativos. Por tanto, (2) se aplica a toda esa clase tras normalizar. Multiplicar por $c_2$ devuelve la cota en las unidades originales, pues los dos mínimos se multiplican por el mismo factor. El Teorema 1.2 admite además costos nulos e incrementos mayores que uno en la sucesión normalizada.

Tomar el máximo con dos garantiza que el conjunto sobre el que se minimiza en (2) sea no vacío. Cuando $k=2$, basta la partición en aristas individuales. Tomando $j=k$ y haciendo crecer $n$ obtenemos, uniformemente en la clase de costos indicada,

$$
\operatorname{cp}_c(G)-\operatorname{cp}_c^*(G)
\le \frac{2m}{k}+\frac{7n^2}{10L}
=O\!\left(n^2\sqrt{\frac{\ln L}{L}}\right),
$$

pues $c_k/r_k\le 2/k$ y $k$ es de orden $\sqrt{L/\ln L}$. Para costos unitarios los precios tienen un centro común, lo que permite usar el corte mayor de (1).

### 1.2. Qué cambia para las cubiertas

Cubrimos ahora todas las cliques de orden $t$ de $G$ con cliques de orden al menos $t$. Admitir cliques menores, como en [1], da el mismo mínimo porque no contienen ningún objetivo. Si cada clique de orden $t$ debe aparecer exactamente una vez, llamamos descomposición a la familia. Siguiendo a Balogh, He, Krueger, Nguyen y Wigal [1], denotamos por $\mathrm{CC}_t(G)$ y $\mathrm{CD}_t(G)$ los respectivos tamaños mínimos. En las versiones fraccionarias, cada clique $Q$ recibe un peso $x_Q\ge0$ y el costo es $\sum_Q x_Q$. Para cada clique de orden $t$ denotada por $A$ las dos restricciones son

$$
\sum_{Q\supseteq A} x_Q\ge1
\quad\text{para una cubierta},\qquad
\sum_{Q\supseteq A} x_Q=1
\quad\text{para una descomposición}.
$$

El superíndice $*$ indica el mínimo fraccionario. En particular, $\mathrm{CD}_2=\operatorname{cp}$. Para cada $t\ge2$ fijo, [1, Teorema 1.10] da $\mathrm{CD}_t(G)-\mathrm{CD}_t^*(G)=o(n^t)$ uniformemente en $G$. Para cubiertas, los mismos autores construyeron grafos con brecha al menos $n^{2-o(1)}$ [1, Teorema 5.5] y conjeturaron que la brecha siempre es $o(n^t)$ [1, Conjetura 5.2]. Obtenemos una brecha de orden $n^t$ incluso cuando la mayor clique tiene orden $t+1$. Este orden es óptimo, pues tomar los objetivos por separado da $\mathrm{CC}_t(G)\le\binom nt$.

**Teorema 1.3.** Dados enteros $t\ge2$ y $b\ge1$, sean $q=5b$ y $n=tq$. Existe un grafo conexo $G$ de orden $n$ y número de clique $t+1$ tal que

$$
\begin{aligned}
\mathrm{CC}_t(G)&=3bq^{t-1},&
\mathrm{CC}_t^*(G)&=\tfrac52 bq^{t-1},\\
\mathrm{CD}_t(G)&=\mathrm{CD}_t^*(G)=5b(q-1)q^{t-2}.
\end{aligned}
$$

En particular, la brecha de cobertura es $n^t/(10t^t)$. Para $t=2$ vale $n^2/40$. Añadir menos de $5t$ vértices aislados da el mismo término principal para todo orden suficientemente grande, ya que ningún vértice aislado pertenece a una clique de orden $t$. Esto refuta la Conjetura 5.2 de [1] para cada $t\ge2$ fijo.

Zhang [13, Teorema 1.6] demostró que para $t$ fijo y $n$ suficientemente grande, el grafo completo $t$-partito equilibrado maximiza $\mathrm{CC}_t$ entre los grafos de orden $n$. Cuando $n=tq$, sus $q^t$ objetivos deben cubrirse por separado. En el Teorema 1.3 la cubierta entera cuesta solo $3q^t/5$. La brecha se debe a que la cubierta fraccionaria del mismo grafo cuesta $q^t/2$.

## 2. Cinco objetivos a la vez

**Demostración del Teorema 1.3.** Partimos de $b$ ciclos disjuntos de longitud cinco y $t-1$ conjuntos independientes $V_1,\ldots,V_{t-1}$ de tamaño $q$. Unimos por completo cada par de conjuntos distintos $V_i,V_j$ y unimos cada vértice de los ciclos a todos los vértices de cada $V_i$. No hay aristas entre ciclos distintos. El grafo es conexo porque cada vértice de los ciclos es adyacente a todos los vértices exteriores y ambas partes son no vacías. Una clique máxima consta de una arista de un ciclo y un vértice de cada $V_i$.

Llamamos transversal a una elección de un vértice de cada $V_i$. Toda clique de orden $t$ consta de un transversal y un vértice de un ciclo, o de una arista de un ciclo y un vértice de cada conjunto exterior salvo uno.

Fijemos un transversal $U$ y un ciclo $C$. Hay que cubrir los cinco conjuntos $U\cup\{v\}$ con $v\in C$. Toda clique que cubra uno de esos cinco conjuntos contiene $U$ e interseca a $C$. Cubre a lo sumo dos de ellos y no contribuye a cubrir los cinco de otro par $(U,C)$. Por tanto, cada par requiere al menos tres cliques o al menos $5/2$ unidades de peso fraccionario. Hay $bq^{t-1}$ pares.

Asignar peso $1/2$ a cada clique de orden $(t+1)$ alcanza la cota fraccionaria. Cada objetivo del primer tipo tiene dos extensiones, una por cada arista incidente del ciclo. Cada objetivo del segundo tipo tiene $q$ extensiones y recibe peso $q/2$.

Para la cubierta entera numeramos los vértices de cada ciclo módulo cinco y escribimos $e_i=\{i,i+1\}$. Etiquetamos cada $V_j$ con $0,\ldots,q-1$. Según la paridad de la suma de las etiquetas de $U$, extendemos $U$ con las tres aristas de una de las dos familias siguientes.

$$
\mathcal E_0=\{e_0,e_2,e_4\},\qquad
\mathcal E_1=\{e_0,e_1,e_3\}. \tag{3}
$$

Cada familia toca los cinco vértices y su unión contiene todas las aristas del ciclo. Para un objetivo del segundo tipo podemos variar la etiqueta del conjunto que falta, por lo que se dan ambas paridades. Quedan probadas las dos fórmulas de cobertura.

![Las aristas continuas de cada opción de (3) cubren los cinco vértices del ciclo. Al variar la coordenada que falta se dispone de ambas opciones.](cycle.png)

Para las descomposiciones exactas, sea $M$ el peso total de las cliques de orden $(t+1)$. Cada una usa $t-1$ objetivos del segundo tipo. Hay $5b(t-1)q^{t-2}$ objetivos de este tipo, de modo que $M\le5bq^{t-2}$. Cada unidad de peso en una clique de orden $(t+1)$ ahorra $t$ unidades respecto de tomar sus $t+1$ objetivos por separado. Al contar los dos tipos de objetivos obtenemos la siguiente cota inferior para el costo de cualquier descomposición fraccionaria.

$$
5bq^{t-1}+5b(t-1)q^{t-2}-t\cdot5bq^{t-2}
=5b(q-1)q^{t-2}.
$$

Para alcanzar la cota de $M$ usamos ahora la suma de las etiquetas exteriores módulo $q$. En cada ciclo incluimos $U\cup e_i$ exactamente cuando la suma es $i$ módulo $q$, para $0\le i<5$. Los cinco residuos son distintos porque $q=5b\ge5$. Fijadas una arista del ciclo y todas las etiquetas exteriores salvo una, queda determinada la restante. Por tanto, cada objetivo del segundo tipo aparece una vez. Para un transversal y un ciclo fijos, a lo sumo una arista cumple la condición, de modo que cada objetivo del primer tipo aparece a lo sumo una vez. Cada elección de una arista de un ciclo y de las primeras $t-2$ etiquetas determina un transversal admisible, lo que da $5bq^{t-2}$ cliques de orden $t+1$. Al tomar por separado los objetivos restantes se alcanza la cota inferior fraccionaria. $\square$

Para $t=2$, una misma arista del ciclo puede usarse con muchos vértices exteriores en una cubierta. En una partición el primer uso agota su capacidad. El ejemplo que sigue a la Conjetura 5.2 en [1] ya muestra que borrar una sola arista puede cambiar considerablemente el número de cobertura fraccionario. Aquí la reutilización permite acumular la diferencia entre tres y cinco medios sobre todos los pares $(U,C)$.

## 3. El costo de limitar las cargas de las ternas

### 3.1. Elección del corte

Volvemos a las particiones de aristas. Acotamos primero el costo de limitar el orden de las cliques y luego restringimos el peso sobre cada terna para poder redondear el empaquetamiento resultante en la Sección 5.

Una clique de orden $h$ ahorra $s_h=r_h-c_h$ respecto de sus aristas individuales, con $s_2=0$ y $0\le s_h\le r_h$. Para una clique $Q$ denotamos por $E(Q)$ su conjunto de aristas. Sea $P$ el máximo de

$$
\sum_Q s_{|Q|} x_Q,\qquad
x_Q\ge0,\qquad \sum_{Q:\,e\in E(Q)}x_Q\le1\quad(e\in E(G)), \tag{4}
$$

donde $3\le |Q|\le k$. Sea $P_{\mathrm{int}}$ el máximo entero. Podemos completar la capacidad libre de cada arista con la propia arista. En particular, $\operatorname{cp}_c(G)\le m-P_{\mathrm{int}}$.

Si $Q$ tiene orden $h>k$, podemos sustituir una unidad de su peso por un peso $1/\binom{h-2}{j-2}$ en cada uno de sus subconjuntos de tamaño $j$, para cualquier $2\le j\le k$. Cada arista de $Q$ conserva carga uno. El costo de la sustitución es

$$
c_j\frac{\binom hj}{\binom{h-2}{j-2}}=r_h\frac{c_j}{r_j}.
$$

Como los costos son no negativos y $\sum_Q r_{|Q|}x_Q=m$, sustituir todas las cliques de orden mayor que $k$ en un óptimo aumenta su costo a lo sumo en $mc_j/r_j$. La partición fraccionaria resultante cuesta al menos $m-P$, pues sus cliques de orden al menos tres dan un empaquetamiento factible en (4). Así, $m-P\le\operatorname{cp}_c^*(G)+mc_j/r_j$. Junto con la cota entera, al minimizar sobre $j$ obtenemos

$$
\operatorname{cp}_c(G)-\operatorname{cp}_c^*(G)
\le m\min_{2\le j\le k}\frac{c_j}{r_j}+P-P_{\mathrm{int}}. \tag{5}
$$

### 3.2. Un precio para cada terna

Escribimos $R=r_k$. Para $\lambda>0$ sea $P_\lambda$ el máximo de (4) con las restricciones adicionales

$$
\sum_{Q\supseteq A}x_Q\le\lambda
\qquad (A\subseteq V(G),\ |A|=3). \tag{6}
$$

Dos aristas distintas tienen en conjunto al menos tres extremos. Al elegir tres de ellos vemos que el peso total de las cliques que contienen ambas aristas es a lo sumo $\lambda$. Esta es la única condición adicional que requerirá el redondeo.

El dual del problema restringido asigna precios no negativos $y_e$ a las aristas y $u_A$ a las ternas. Por dualidad de la programación lineal finita podemos elegirlos de modo que

$$
\sum_e y_e+\lambda\sum_A u_A=P_\lambda\le m,\qquad
\sum_{e\in E(Q)}y_e+\sum_{A\in\binom Q3}u_A\ge s_{|Q|}. \tag{7}
$$

La cota superior se obtiene dando precio uno a cada arista y cero a cada terna. Queremos prescindir de los precios de las ternas a bajo costo. Usamos dos cortes. En el primero separamos los extremos de una arista dada. En el segundo mantenemos juntos los extremos de cada arista de un emparejamiento.

### 3.3. Corrección de los precios de las aristas

Usamos un tope $C=4$ para costos unitarios y $C=2k$ para costos generales. Dado un paso de malla $\eta>0$, sea $i_e=\lceil\min(C,y_e)/\eta\rceil$. Para comprobar una clique usamos los precios

$$
p_e=\begin{cases}
i_e\eta & \text{si }i_e\eta<C,\\
i_e\eta+R & \text{si }i_e\eta\ge C .
\end{cases} \tag{8}
$$

El sumando adicional $R$ exime de la comprobación a las cliques que contienen una arista del último color, pues $s_h\le R$. Decimos que una clique $Q$ de orden $3\le h\le k$ es deficiente si $\sum_{e\in E(Q)}p_e<s_h-\eta$.

**Lema 3.1.** Para cada $h$ hay a lo sumo $n^{h-3}m/(\lambda\eta)$ cliques deficientes de orden $h$. Si un conjunto $J$ de a lo sumo $\beta n^2$ aristas toca toda clique deficiente, entonces

$$
P-P_\lambda\le 2\eta m+C\beta n^2. \tag{9}
$$

**Demostración.** Si $i_e\eta\ge C$, entonces $p_e\ge R\ge s_h$. Por tanto, cada arista de una clique deficiente satisface $y_e<C$ y $p_e=i_e\eta\ge y_e$. Por (7), el precio total de las ternas supera $\eta$. Cada terna aparece en a lo sumo $n^{h-3}$ cliques de orden $h$. Al sumar sobre las ternas y usar $\lambda\sum_A u_A\le m$ obtenemos la cota.

Tomamos $w_e=C$ en $J$ y $w_e=\min(C,y_e+2\eta)$ en las demás aristas. Afirmamos que toda clique de orden $h\le k$, a partir de $h=2$, tiene nuevo precio al menos $s_h$. El caso base se sigue de $s_2=0$. Si todos los precios nuevos en $Q$ son menores que $C$, entonces $Q$ no contiene aristas de $J$ y se cumple $y_e+2\eta<C$ en cada arista. De aquí que $i_e\eta\le y_e+\eta<C$ y por tanto $w_e\ge p_e+\eta$. Como no contiene aristas de $J$, la clique supera la comprobación y el aumento cubre el posible déficit de $\eta$.

Supongamos que alguna arista $uv$ tiene nuevo precio $C$. Para costos generales, al eliminar $u$ queda por inducción una clique de precio al menos $s_{h-1}$. La arista $uv$ cubre la diferencia, pues

$$
s_h-s_{h-1}=h-1+c_{h-1}-c_h\le2h-3\le2k.
$$

Para costos unitarios escribimos $d_e=1-w_e$. Necesitamos $\sum_{e\in E(Q)}d_e\le1$. Situamos $u$ y $v$ en lados opuestos de un corte y asignamos los demás vértices a los dos lados de forma independiente y equiprobable. Cada lado es un subconjunto propio de $Q$, por lo que, por inducción, la suma de los $d_e$ dentro de cada lado es a lo sumo uno. Esto vale también para un solo vértice. Cada arista salvo $uv$ queda dentro de un lado con probabilidad $1/2$. Tomando esperanzas obtenemos

$$
\frac12\sum_{e\in E(Q)\setminus\{uv\}}d_e\le 2.
$$

Como $d_{uv}=1-4=-3$, la suma total es a lo sumo uno. Esto prueba la afirmación para ambos tipos de costo. Los nuevos precios son factibles para el dual de (4) y su suma es a lo sumo $\sum_e y_e+2\eta m+C|J|$. La ecuación (7) da ahora (9). $\square$

### 3.4. Un corte que preserva un emparejamiento

Para costos unitarios, la comprobación de una clique de orden $h$ compara su precio total con $r_h-1-\eta$. El siguiente lema acota las desviaciones individuales respecto de uno aun cuando las de signos opuestos se cancelen en la comparación.

**Lema 3.2.** Supongamos que $c_j=1$ para todo $j$ y que $0<\eta\le1/100$. Si $Q$ es minimal por inclusión entre las cliques deficientes y $h=|Q|\ge100$, entonces

$$
\sum_{e\in E(Q)}|1-p_e|\le7h.
$$

**Demostración.** Sea ahora $d_e=1-p_e$ y sea $d(W)$ la suma sobre los pares de $W\subseteq Q$. Tenemos $d(Q)>1+\eta$ y $d(W)\le1+\eta$ en todo subconjunto propio, esto último por la no negatividad de los precios cuando $|W|\le2$. Cada arista sobrevive a $h-2$ de las eliminaciones de un solo vértice. Por tanto,

$$
(h-2)d(Q)=\sum_{v\in Q}d(Q\setminus\{v\})\le h(1+\eta).
$$

Se sigue que $d(W)\le11/10$ para todo $W\subseteq Q$, incluido el propio $Q$.

Fijado un emparejamiento $M$ en $Q$, elegimos un lado del corte para cada par emparejado y para cada vértice libre, de forma independiente y equiprobable. Los dos extremos de una arista emparejada van al lado elegido. Cada arista de $M$ queda dentro de un lado y cualquier otra lo hace con probabilidad $1/2$. La esperanza de la suma dentro de los dos lados es, por tanto,

$$
\frac12\left(d(Q)+\sum_{e\in M}d_e\right)\le\frac{22}{10}.
$$

Mantener juntos los pares emparejados añade a la esperanza la mitad de la suma sobre el emparejamiento. Como $d(Q)>1$, la suma sobre cualquier emparejamiento es a lo sumo $22/5-1<7/2$. Basta entonces repartir las aristas con desviación positiva en $h$ emparejamientos.

Etiquetamos biyectivamente los vértices módulo $h$ y asignamos cada arista con $d_e>0$ a la suma de las etiquetas de sus extremos módulo $h$. Un extremo y la suma determinan el otro extremo, por lo que cada grupo es un emparejamiento. Al sumar sobre los $h$ residuos obtenemos

$$
\sum_{e\in E(Q)}|d_e|=2\sum_{d_e>0}d_e-d(Q)\le7h.
\qquad\square
$$

Al elegir uniformemente una arista de $Q$, la desviación absoluta media es a lo sumo $14/(h-1)$. En la Sección 6 usamos esta cota para numerar los colores de las cliques deficientes grandes. El siguiente lema explica por qué basta la media de esos números.

## 4. Eliminación de cliques coloreadas de varios órdenes

El perfil de colores de una clique indica el color de cada par de vértices. Fijamos una familia de perfiles prohibidos de órdenes entre $3$ y $k$, cerrada bajo reetiquetado. Una copia es un conjunto de vértices cuyo perfil pertenece a la familia. Un conjunto de aristas toca una copia si contiene alguna de sus aristas.

Usamos la aproximación en norma de corte de Frieze y Kannan [7] y el argumento de entropía de Fox [6] en la forma desarrollada por Conlon y Fox [2, Lemas 2.8 y 2.9]. Necesitamos controlar la dependencia en $k$. En la demostración de [2, Lema 2.8], la cota de la unión da una cota inferior para la suma de las masas excepcionales sobre las aristas de una copia. Conlon y Fox eligen una arista con masa excepcional grande. Nosotros conservamos la suma al estimar el incremento de entropía.

**Lema 4.1.** Sea $k\ge3$ el mayor orden permitido y sea $R=\binom k2$. Usamos una escala $Q$, un parámetro de pérdida $\rho$ y una altura inicial $H_0$ de la torre. Las tres opciones son

$$
\begin{array}{c|ccc}
 &Q&\rho&H_0\\ \hline
 k\ge18&k&4k&10+3k\\
 k\ge18&k&16k&10+3k\\
 3\le k\le32&32&320&6
\end{array}
$$

Supongamos $1\le F\le Q^5$ y $Q^{-5}\le\beta\le1$. Los colores se numeran $0,\ldots,F-1$. Sea $E$ un número real que satisface $E\ge\ln(F/(2\beta))$. Alternativamente, si el número medio de color en cada perfil prohibido es a lo sumo $M>0$, basta suponer que $E\ge1+\ln((1+M)/(2\beta))$.

Supongamos que $I$ es un entero positivo tal que

$$
R E<I(1-1/\rho)^3,\qquad H=H_0+I.
$$

Si $n\ge T_H$ y el grafo contiene a lo sumo $n^h/T_H$ copias prohibidas de cada orden $3\le h\le k$, bastan a lo sumo $\beta n^2$ aristas para tocar todas las copias prohibidas.

**Demostración.** Supongamos que no existe tal conjunto. Fijemos una familia maximal de $\nu$ copias prohibidas disjuntas en aristas. Su unión $G_0$ toca toda copia prohibida por maximalidad. Así, con $d=2|E(G_0)|/n^2$,

$$
\nu>(\beta/R) n^2,\qquad 2\beta<d\le 2R\nu/n^2. \tag{10}
$$

Conservamos todos los vértices y usamos solo las aristas de $G_0$ con sus colores originales. Una copia prohibida en $G_0$ lo sigue siendo en $G$ porque su perfil especifica una arista en cada par. Llamamos testigos a las $\nu$ copias elegidas.

### 4.1. El refinamiento y su tamaño

En los tres casos se cumplen $Q\ge18$, $k\le Q$ y $4\le\rho\le16Q$. Tomamos

$$
\sigma=\frac{\beta}{R\rho},\quad
\alpha=Q^{-20},\quad \xi=Q^{-21Q^2},\quad x_0=Q^{42Q^2}.
$$

Aquí $\sigma n^2<\nu/\rho$. Los tres factores $1-1/\rho$ de la demostración proceden del número de testigos que conservamos, de una estimación de un producto para esos testigos y de una estimación por convexidad para cada color.

Para una matriz $W$ en $A\times B$ normalizamos la norma de corte por $|A||B|$. Así, $\|W\|_\square$ es el máximo valor absoluto de la suma sobre un rectángulo dividido por el área de la matriz completa. Por integración sobre conjuntos de nivel, una cota de la norma de corte acota también el valor absoluto de la media de $W(x,y)u(x)v(y)$ para $0\le u,v\le1$.

Dada una partición $\mathcal P$ con $s$ partes, la refinamos a $\mathcal Q$ de modo que, en cada par de partes originales distintas, el indicador de cada color difiera de sus nuevas medias por bloques a lo sumo en $2\xi$ en norma de corte. Podemos hacerlo con a lo sumo

$$
s\,2^{F(s-1)\lceil\xi^{-2}\rceil} \tag{11}
$$

partes. Para verlo, consideremos primero un solo indicador $W$ y un solo par de partes. Denotemos por $P$ sus medias actuales por bloques. Si un rectángulo detecta un error de corte mayor que $\xi$, dividimos cada lado según el subconjunto correspondiente y denotamos por $P'$ las nuevas medias. Si $U$ es el rectángulo que detecta el error, se tiene $\mathbb E[(W-P)\mathbf1_U]=\mathbb E[(P'-P)\mathbf1_U]$, pues $U$ es unión de bloques nuevos. Cauchy–Schwarz y la identidad de proyección dan

$$
\mathbb E[(P')^2]-\mathbb E[P^2]=\mathbb E[(P'-P)^2]>\xi^2.
$$

La media de los cuadrados es a lo sumo uno. Bastan, pues, $\lceil\xi^{-2}\rceil$ divisiones binarias. Al intersecar las particiones de todos los vecinos y colores obtenemos (11). Para un residuo anterior $g=W-P$, el residuo del refinamiento común es $g-\mathbb E(g\mid\mathcal Q)$, donde se condiciona respecto de las dos etiquetas refinadas de los vértices. Evaluar la media condicional en un rectángulo equivale a evaluar $g$ contra las medias condicionales de los dos indicadores. Cada una pertenece a $[0,1]$, lo que explica el factor dos.

Inicialmente dividimos los vértices en grupos de $\lfloor\sigma n/8\rfloor$ vértices, con un último grupo posiblemente menor. Afirmamos que tras $i$ refinamientos hay a lo sumo $x_i$ partes, donde

$$
x_{i+1}=2^{x_i+x_i^3},\qquad x_i^4\le T_{H_0+i}.
$$

En las dos primeras filas tenemos $x_0^4=k^{168k^2}\le2^{168k^3}\le T_{10+3k}$, pues $168k^3\le 2^{8+3k}\le T_{9+3k}$. En la última fila $x_0^4=2^{860160}\le 2^{2^{20}}\le T_6$. En todas las filas $R\rho\le 8Q^3\le Q^4$, de modo que $\sigma\ge Q^{-9}$ y $65/\sigma\le x_0\le n$. Los grupos iniciales tienen por tanto tamaño a lo sumo $\sigma n/8$ y su número es a lo sumo $16/\sigma+1\le x_0$. En (11), tanto $F$ como $\lceil\xi^{-2}\rceil$ son a lo sumo $x_0$. Por consiguiente, la siguiente partición tiene a lo sumo $2^{x_i+x_i^3}$ partes y la desigualdad $4(x_i+x_i^3)\le x_i^4$ prueba por inducción la cota de la torre.

Para $i<I$ y $s\le x_i$, la estimación que necesitamos para contar copias es

$$
2\rho\alpha^{-R}(16s/\sigma)^k
\le x_i^{2k+1}\le 2^{x_i^4}\le T_H. \tag{12}
$$

La primera desigualdad usa $2\rho\alpha^{-R}\le32Q^{20Q^2+1}\le x_0$ y $16/\sigma\le x_0$. La segunda se sigue de $2k+1\le x_i$ y $\log_2 x_i\le x_i$.

### 4.2. La contribución de un testigo

Al comienzo de cada ronda apartamos los testigos que usan una arista interna de una parte, intersecan una parte de tamaño menor que $\sigma n/(16s)$ o usan una arista cuyo color tiene densidad inferior a $\sigma/(16F)$ en su par de partes. En la ronda siguiente volvemos a considerar todos los testigos. Las tres exclusiones afectan, respectivamente, a lo sumo a

$$
\frac{\sigma n^2}{16},\qquad
\frac{\sigma n^2}{16},\qquad
\frac{\sigma n^2}{32}
$$

aristas. Para la primera cota sumamos los pares internos usando la cota inicial del tamaño de cada parte. Para la segunda contamos todas las aristas incidentes en partes pequeñas. Para la tercera sumamos sobre los $F$ colores y los pares no ordenados de partes, cuya área total es a lo sumo $n^2/2$. Como los testigos no comparten aristas, sobreviven al menos $(1-1/\rho)\nu$.

Fijemos un testigo restante de orden $h$ en las partes $A_1,\ldots,A_h$. Todas son distintas. Elegimos un vértice de cada parte de manera uniforme e independiente. La probabilidad de reproducir su perfil es a lo sumo

$$
\frac{n^h}{T_H\prod_i|A_i|}
\le \frac{(16s/\sigma)^k}{T_H}\le\frac{\alpha^R}{2\rho}.
$$

No aparece ningún factorial en este recuento. La parte que contiene a cada vértice determina su posición en la tupla.

Esta probabilidad es la esperanza del producto de $r_h$ indicadores de color. Sustituir un indicador por su densidad refinada cambia la esperanza a lo sumo en $2\xi$. En efecto, al fijar los otros $h-2$ vértices, los factores restantes se separan en una función de cada extremo y una constante, todas con valores en $[0,1]$. Tras todas las sustituciones la esperanza del producto es a lo sumo $\alpha^R/(2\rho)+2R\xi\le\alpha^R/\rho$, pues $4R\rho\xi\le\alpha^R$ por $R\le Q^2$ y $\rho\le16Q$.

Para un par de partes $A,B$ y un color $f$, sea $b_{ABf}$ la fracción de su área que ocupan los rectángulos refinados en los que la densidad del color $f$ es inferior a $\alpha$. Si ninguno de los pares elegidos cae en uno de estos rectángulos para el color exigido, el producto es al menos $\alpha^{r_h}\ge\alpha^R$. La cota de la unión da

$$
\sum_{i<j} b_{A_i A_j f_{ij}}\ge1-1/\rho, \tag{13}
$$

donde $f_{ij}$ es el color de la arista del testigo. Necesitamos la suma de (13) porque conservar un solo par podría costar un factor $R$.

### 4.3. Suma sobre las aristas

Para las partes $A,B$, sea $p_{ABf}$ la densidad del color $f$ en $A\times B$, contando ambas orientaciones de cada arista. Las entradas de la diagonal correspondientes a vértices individuales son cero. Escribimos $\phi(x)=x\ln x$, con $\phi(0)=0$, y definimos

$$
\Phi(\mathcal P)=\frac1{n^2}\sum_{A,B\in\mathcal P}|A||B|
                     \sum_{f=0}^{F-1}\phi(p_{ABf}).
$$

Sea $d_f$ el número de aristas orientadas de color $f$ en $G_0$ dividido por $n^2$. Los números $q_f=d_f/d$ forman una distribución de probabilidad. Al aplicar la desigualdad de Jensen por separado a cada color obtenemos

$$
0\ge\Phi(\mathcal P)\ge\sum_f d_f\ln d_f
=d\left(\ln d-\mathcal H(q)\right),\qquad
\mathcal H(q)=-\sum_f q_f\ln q_f.
$$

La cota $\mathcal H(q)\le\ln F$ da $\Phi(\mathcal P)\ge-dE$ en el primer caso del lema. En el segundo, el número medio de color de cada testigo es a lo sumo $M$. Como sus aristas son disjuntas, $\sum_f f q_f\le M$ aun si los testigos son de órdenes distintos. Al comparar $q$ con la distribución geométrica $g_f=(1+M)^{-1}(M/(1+M))^f$ obtenemos

$$
\mathcal H(q)\le-\sum_f q_f\ln g_f
\le\ln(1+M)+M\ln(1+1/M)\le\ln(1+M)+1 .
$$

En efecto, $\sum_{q_f>0}q_f\ln(g_f/q_f)\le\sum_{q_f>0}(g_f-q_f)\le0$. Como $d>2\beta$, se sigue la misma cota inferior $-dE$.

En cada celda el incremento al refinar es no negativo. Consideremos una celda de densidad $p\ge\sigma/(16F)$. Para una densidad refinada $x$, la altura sobre la tangente en $p$ es

$$
\phi(x)-\phi(p)-(1+\ln p)(x-p)=p(1-u+u\ln u),\qquad u=x/p.
$$

Si $x<\alpha$, entonces $u\le16F\alpha/\sigma\le16Q^{-6}\le1/(4\rho^2)$ pues $Q^4\ge18^4>64\cdot16^2$. Así, $u(1-\ln u)\le1/\rho$ por monotonía en $[0,1]$ y por $1+\ln(4\rho^2)\le4\rho$. En cero usamos la extensión continua. Al promediar se anula el término lineal. El incremento en esta celda es al menos $(1-1/\rho)p b_{ABf}$ antes de multiplicar por su área.

Sea $\mathcal W$ la familia de testigos supervivientes. El número $p|A||B|$ cuenta las aristas de color $f$ entre estas dos partes distintas. Dos testigos supervivientes pueden usar el mismo par de partes y el mismo color, pero siempre usan aristas distintas. Al contar las dos orientaciones en $\Phi$ y aplicar (13) obtenemos

$$
\Phi(\mathcal Q)-\Phi(\mathcal P)
  \ge \frac{2(1-1/\rho)}{n^2}\sum_{W\in\mathcal W}\sum_{i<j}b_{A_iA_j f_{ij}}
  \ge\frac{2(1-1/\rho)^3\nu}{n^2}\ge\frac{(1-1/\rho)^3d}{R}. \tag{14}
$$

Tras $I$ refinamientos el incremento total superaría $dE$, mientras que $\Phi$ permanece en $[-dE,0]$. Esto prueba el Lema 4.1. $\square$

## 5. Redondeo sobre las aristas originales

Kahn [9] estudió objetivos ponderados para emparejamientos fraccionarios de rango acotado. Ehard, Glock y Joos [3] obtuvieron control simultáneo de numerosos pesos en hipergrafos uniformes. En nuestra aplicación el rango crece con $n$. Henriksson [8, Lema 3] da una estimación cuantitativa afín al estudiar las particiones en cliques por encima del umbral bipartito. Damos la cota que usaremos expresando el error en función del número de puntos originales.

**Lema 5.1.** Sea $\mathcal F$ una familia finita indexada de subconjuntos no vacíos de un conjunto de $m$ puntos, cada subconjunto de tamaño a lo sumo $R$, donde $R\ge1$. Para $\lambda\ge0$ supongamos que $w_f\ge0$, $0\le s_f\le R$ y

$$
d_v=\sum_{f\ni v}w_f\le1,\qquad
c_{vx}=\sum_{f\ni v,x}w_f\le\lambda\quad(v\ne x).
$$

Sea $S=\sum_f w_fs_f$. Para $0<\delta\le1/R$ y un entero positivo $N$, sean $p=e^{-\delta}$ y $u=\lambda e^{\delta(R-1)N}$. Existe una subfamilia de conjuntos dos a dos disjuntos con puntuación total al menos

$$
e^{-\delta R}(1-p^N)S-NmR\sqrt{2\delta R^2u}. \tag{15}
$$

**Demostración.** Un conjunto grande tiene mayor probabilidad de perder un punto en una ronda aleatoria que uno pequeño. Ajustamos su peso si sobrevive para compensar este sesgo, como en la reponderación para cubiertas de hipergrafos de [5, Sección 4]. El ajuste puede hacer que la carga de un punto supere uno. Estimamos cuánto peso debemos retirar para recuperar la factibilidad.

### 5.1. Una ronda

Asignamos a cada conjunto $f$ una marca de intensidad $w_f$ y a cada punto $v$ una marca propia de intensidad $1-d_v$. Una marca de intensidad $b$ se activa con probabilidad $1-e^{-\delta b}$, independientemente de las demás. La marca de un conjunto toca sus elementos y la de un punto solo toca ese punto. Sean $M_v$ las marcas que tocan $v$, $M_f=\bigcup_{v\in f}M_v$ y $\mu$ la suma de las intensidades. Entonces

$$
\mu(M_v)=1,\quad \mu(M_v\cap M_x)=c_{vx}\quad(v\ne x),
\qquad 1\le h_f:=\mu(M_f)\le R.
$$

Aceptamos $f$ cuando su marca es la única activa en $M_f$. Los conjuntos aceptados son disjuntos. La activación de su marca es independiente de las demás marcas de $M_f$, cuya intensidad total es $h_f-w_f$. Por tanto, la probabilidad de aceptar $f$ es $(1-e^{-\delta w_f})e^{-\delta(h_f-w_f)}\ge\delta e^{-\delta R}w_f$. Así, la puntuación $Y$ aceptada en esta ronda satisface $\mathbb E Y\ge\delta e^{-\delta R}S$.

Todos los puntos tocados por una marca activa salen del proceso, incluso si hay colisión. Damos a $f$ peso provisional

$$
W_f=w_fe^{\delta(h_f-1)}\mathbf1_{\{f\text{ sobrevive}\}}.
$$

Como $f$ sobrevive con probabilidad $e^{-\delta h_f}$, se tiene $\mathbb E W_f=pw_f$ para cualquier tamaño. Ningún peso crece en una ronda por un factor superior a $e^{\delta(R-1)}$. La corrección posterior solo reduce pesos. Por tanto, las cargas actuales de los pares satisfacen $c_{vx}\le u$ a lo largo de las $N$ rondas.

### 5.2. La carga en un punto que sobrevive

Fijemos $v$ y sea $\mathcal A$ la familia de conjuntos que lo contienen. Escribimos $D_v=\sum_{f\in\mathcal A}W_f$. El punto sobrevive con probabilidad $p$. Condicionalmente a su supervivencia, $D_v$ tiene media $d_v$. Para $f,g\in\mathcal A$, sea $I_{fg}=\mu(M_f\cap M_g)$. Los dos conjuntos sobreviven juntos con probabilidad no condicionada $e^{-\delta(h_f+h_g-I_{fg})}$. Al dividir por $p$ e incorporar los factores de ponderación obtenemos

$$
\operatorname{Var}(D_v\mid v\text{ sobrevive})
=\sum_{f,g\in\mathcal A}w_fw_g
       \bigl(e^{\delta(I_{fg}-1)}-1\bigr). \tag{16}
$$

La unidad de intensidad que se resta es $\mu(M_v)$. Para $x\in f\setminus\{v\}$, la intensidad de $M_x\cap M_g$ es uno si $x\in g$. En otro caso es a lo sumo $\sum_{y\in g}c_{xy}\le Ru$. La unión de estas intersecciones cubre la parte de $M_f\cap M_g$ exterior a $M_v$. Para cada $f$ fijo esto da

$$
\sum_{g\in\mathcal A} w_g(I_{fg}-1)
\le\sum_{x\in f\setminus\{v\}}(c_{vx}+Ru d_v)
\le(R-1)(1+R)u\le R^2u.
$$

En particular, la estimación incluye $g=f$. Como $0\le\delta(I_{fg}-1)\le1$, la desigualdad $e^x-1\le2x$ en este intervalo acota (16) por $2\delta R^2u$. Cauchy–Schwarz condicional, $d_v\le1$ y la carga nula en un punto eliminado implican

$$
\mathbb E(D_v-1)_+\le p\sqrt{2\delta R^2u}.
$$

### 5.3. Reparación e iteración

Sean $\theta_v=1-1/\max(1,D_v)$ y $w'_f=W_f(1-\sum_{v\in f}\theta_v)_+$. Para cada $v\in f$ se cumple $w'_f\le W_f/\max(1,D_v)$, de modo que ninguna carga reparada supera uno. La pérdida total de puntuación está acotada por

$$
\sum_f s_f(W_f-w'_f)
 \le R\sum_f W_f\sum_{v\in f}\theta_v
 = R\sum_v(D_v-1)_+ .
$$

Para la nueva puntuación fraccionaria $S'$ obtenemos $\mathbb E S'\ge pS-B_0$, donde $B_0=mR\sqrt{2\delta R^2u}$. Podemos conservar el valor inicial de $m$ en todas las rondas. Tras $i$ rondas, la reparación garantiza $d_v\le1$ para cada punto que sobrevive. Por la cota de crecimiento de los pesos de la Sección 5.1, se cumple $c_{vx}\le\lambda e^{\delta(R-1)i}$ para cada par que sobrevive. Por tanto, en la ronda siguiente podemos aplicar la misma estimación con la cota original $u$.

Sea $a_j=e^{-\delta R}(1-p^j)$. Como $1-p\le\delta$, se tiene $a_{j+1}\le\delta e^{-\delta R}+pa_j$. Por tanto,

$$
\mathbb E(Y+a_jS')\ge a_{j+1}S-B_0.
$$

Alguna realización alcanza al menos esta esperanza. Cuando quedan $j+1$ rondas, elegimos una realización de ese tipo y aplicamos la hipótesis de inducción a los conjuntos que sobreviven, que son disjuntos de los aceptados. Partiendo de $a_0=0$, la inducción da $a_NS-NB_0$. $\square$

### 5.4. Aplicación a las cliques

En (6) los puntos son las $m$ aristas y cada conjunto consta de las aristas de una clique. La puntuación $s_h$ es a lo sumo $r_h$, de donde $S=P_\lambda\le m$ para una solución óptima. Tomamos

$$
\lambda=k^{-32}e^{-k^6},\qquad
\delta=k^{-6},\qquad N=k^{10}.
$$

Como $R\le k^2$, se cumplen $u\le k^{-32}$ y $\sqrt{2\delta R^2u}\le k^{-16}$. El término aditivo de (15) es, por tanto, a lo sumo $m/k^4$. Además, $1-e^{-\delta R}\le k^{-4}$ y $p^N=e^{-k^4}\le k^{-4}$. Se sigue que

$$
P_\lambda-P_{\mathrm{int}}\le 3m/k^4. \tag{17}
$$

## 6. Elección de los parámetros

Primero probamos ambas estimaciones para $L>2^{18}$ mediante el Lema 4.1 con $\rho=4k$. Los apéndices A y B tratan los intervalos $2^{12}<L\le2^{18}$ y $1\le L\le 2^{12}$, respectivamente.

### 6.1. Un número de iteraciones común

Para las cotas con costos unitarios y con pesos usamos, respectivamente,

$$
D_1=\frac34z+\frac14\ln z+\frac{17}{4},\qquad
D_c=\frac54z+\frac{23}{20}.
$$

En cada demostración, sea $D$ el valor indicado y definamos

$$
k=\left\lfloor\sqrt{L/D}\right\rfloor,\quad
R=\binom k2,\quad E=2(D-1/8),\quad I=L-(13+3k).
$$

La elección de $D$ permite cubrir el término de entropía del Lema 4.1. Un valor menor permite aumentar el umbral de (5). Comprobamos primero las estimaciones comunes a ambas demostraciones.

Usamos $z>62/5$ y $L\ge128z^3$. Para la primera desigualdad, $z>18\ln2$ y $0.69<\ln2<0.70$. Para la segunda, $(e^x-2)/x^3$ es creciente para $x\ge3$. En $x=\ln(2^{18}+2)<12.6$ su valor supera $2^{18}/12.6^3>128$.

La estimación $\ln z\le\ln16+z/16-1$ da $12\le D_1\le23z/20$, y además $16\le D_c\le27z/20$. Para tener en cuenta la parte entera en $k$, fijamos $a=52/5$ para los costos unitarios y $a=19/2$ para los costos ponderados. En ambos casos

$$
D(a+1/10)^2\le128z,\qquad
\sqrt{L/D}\ge(a+1/10)z,\qquad k\ge az,
$$

donde en el último paso usamos $z/10>1$. En particular, $k\ge128$ y $D_1\le k/9$ para costos unitarios. En ambos casos $k\ge100$, $D\le k/6$ y

$$
Dk^2\le L\le D(k+1)^2\le k^3/2.
$$

En particular, $I\ge Dk^2-4k$. La desigualdad estricta que necesitamos para el número de refinamientos se deduce de

$$
I(1-1/(4k))^3-RE
\ge (Dk^2-4k)(1-1/k)-(D-1/8)k(k-1)
=\frac{k(k-33)}8+4>0. \tag{18}
$$

La altura del Lema 4.1 es ahora $H=L-3$. Escribamos $X=T_H$. Para las dos mallas que usaremos se cumple $\eta\ge k^{-4}$, pues $L\le k^3$. Como $X\ge k^{42k^2}$ por la Sección 4.1 y $n>T_{L-1}=2^{2^X}$, obtenemos

$$
X/(\lambda\eta)\le Xk^{36}e^{k^6}
\le X^2 4^X\le 2^{4X}\le 2^{2^X}<n .
$$

En consecuencia, $Xm\le n^3\lambda\eta$. Por el Lema 3.1 hay a lo sumo $n^h/X$ cliques deficientes de cada orden $h$. El mismo recuento sirve para toda subfamilia de menor altura.

### 6.2. Cota para costos unitarios

**Demostración del Teorema 1.1.** Tomamos $D=D_1$, $C=4$ y

$$
\eta=\frac1{2L},\qquad\beta=\frac1{8L},\qquad j=\max\{100,\lfloor k/2\rfloor\}.
$$

Aplicamos dos veces el Lema 4.1, en ambas ocasiones con presupuesto $\beta/2$ y el mismo $I$. Para las cliques pequeñas podemos admitir una cota de entropía mayor, pues tienen menos aristas. Para las grandes, el Lema 3.2 controlará la media de las etiquetas de color.

La paleta original tiene $f=1+\lceil4/\eta\rceil=8L+1$ colores. La segunda numeración que damos a continuación alcanza su valor máximo $12L+1$ en el índice $8L$. Como $2L\le k^3$ y $k\le3j$, ambas paletas caben en $12L+2\le14L\le7k^3\le189j^3\le j^5$. Además, $j\ge100$, de modo que $\beta/2=1/(16L)\ge j^{-5}$ como se requiere.

**Cliques pequeñas.** Prohibimos todos los perfiles deficientes de orden a lo sumo $j$ con la numeración original de los colores. Para esta familia basta $3E/2$, pues

$$
\ln(f/\beta)\le 7\ln2+2z\le 3E/2 .
$$

El umbral inferior de 100 permite aplicar el Lema 4.1 incluso cuando $k<200$. Como $k\ge128$, tenemos $j\le4k/5$ y por tanto $r_j/R\le(j/k)^2\le16/25$. Usando $RE<I$ de (18) y $j\ge100$, obtenemos

$$
\frac32Er_j\le\frac{24}{25}ER<\frac{24}{25}I
\le I\left(1-\frac1{4j}\right)^3.
$$

La altura $10+3j+I$ es a lo sumo $H$. Obtenemos así un conjunto $J_0$ de a lo sumo $\beta n^2/2$ aristas que toca toda clique deficiente pequeña.

**Cliques minimales grandes.** El precio uno corresponde al índice $2L$ de la malla. A partir de él numeramos los colores mediante

$$
a_i=\begin{cases}
2(2L-i)&\text{si }i\le 2L,\\
2(i-2L)+1&\text{si }i>2L .
\end{cases}
$$

La paridad distingue los dos lados del centro, de modo que la nueva etiqueta determina el precio original. En cada arista $a_{i_e}\le4L|1-p_e|+1$. Para el último color, el término adicional de (8) solo aumenta el lado derecho.

Supongamos que $Q$ es una clique deficiente minimal de orden $h>j$. Como $h\ge100$, el Lema 3.2 da

$$
\frac1{r_h}\sum_{e\in E(Q)}a_{i_e}
\le 1+\frac{28Lh}{r_h}
=1+\frac{56L}{h-1}\le\frac{127L}{k}=:M . \tag{19}
$$

En efecto, $h-1\ge k/2-1$ y $(127L-k)(k/2-1)\ge56Lk$ porque $L\ge k$ y $k\ge128$.

En la segunda aplicación prohibimos todo perfil deficiente de orden a lo sumo $k$ cuya media de etiquetas nuevas sea a lo sumo $M$. Ambas condiciones dependen solo del perfil. Esta familia más amplia incluye las cliques de (19) y sigue satisfaciendo el recuento de la Sección 6.1. Su cota de entropía se deduce de

$$
\begin{aligned}
1+\ln((1+M)/\beta)
&\le 1+10\ln 2+2z-\ln k\\
&\le 1+10\ln 2+\tfrac12\ln(3/2)+\tfrac32 z+\tfrac12\ln z
\le E .
\end{aligned}
$$

En la primera línea usamos $1+127L/k\le128L/k$. En la segunda, $L+2\le D(k+1)^2+2\le(3/2)zk^2$ da $2\ln k\ge z-\ln(3/2)-\ln z$. La última desigualdad usa $\ln2\le0.70$ y $\ln(3/2)\le1/2$, de modo que el término constante es a lo sumo $33/4$. Aquí es donde centrar los precios reduce el coeficiente de $z$.

Por (18), el Lema 4.1 proporciona un segundo conjunto $J_1$ de a lo sumo $\beta n^2/2$ aristas. Toda clique deficiente contiene una minimal. Si esta última tiene orden a lo sumo $j$, toca $J_0$. En caso contrario toca $J_1$ por (19). Ambas aplicaciones se hacen sobre el grafo original, por lo que basta la mayor de las dos alturas.

**Costo total.** Aplicando (9) a $J_0\cup J_1$ y sumando (17), obtenemos

$$
P-P_{\mathrm{int}}\le 2\eta m+4\beta n^2+3m/k^4
\le\frac{101}{100}\frac{n^2}{L},
$$

donde usamos $2m\le n^2$, $2L\le k^3$ y $3/(4k)\le1/100$.

Para costos unitarios, el primer término de (5) es $m/R$. El efecto de redondear hacia abajo el umbral está acotado por

$$
\frac{L}{k(k-1)}
\le D\frac{(k+1)^2}{k(k-1)}
=D+\frac{D(3k+1)}{k(k-1)}
\le D+\frac{36}{100}
$$

por $D\le k/9$ y $k\ge128$. Por tanto, $m/R\le(D+36/100)n^2/L$. Los dos recargos suman $137/100\le11/8$ y $D_1+11/8=3z/4+(\ln z)/4+45/8$. Esto prueba (1). $\square$

### 6.3. Cota ponderada

**Demostración del Teorema 1.2.** Usamos $D=D_c$, $C=2k$, $\eta=1/(3L)$ y $\beta=1/(6kL)$. Ahora $\beta k^5\ge1$ y la paleta original tiene a lo sumo $6kL+2\le k^5$ colores. En una clique deficiente de orden $h$, (8) da

$$
\eta\sum_{e\in E(Q)}i_e\le\sum_{e\in E(Q)}p_e<s_h\le r_h.
$$

Por tanto, la media de los colores originales es a lo sumo $3L$. Como $L\ge D_c k^2\ge16k^2$ por la Sección 6.1, la cota de entropía para esta única aplicación del Lema 4.1 es

$$
\begin{aligned}
1+\ln\frac{1+3L}{2\beta}
&\le1+\ln\left(\frac52(4k)(L+2)^2\right)\\
&\le 1+\ln(5/2)+\frac52 z\le E .
\end{aligned}
$$

Así, a lo sumo $\beta n^2$ aristas tocan todas las cliques deficientes. Por (9) y (17),

$$
P-P_{\mathrm{int}}\le\frac{2m}{3L}+\frac{n^2}{3L}+\frac{3m}{k^4}
\le\left(\frac23+\frac{3}{2k}\right)\frac{n^2}{L}
\le\frac{7n^2}{10L}.
$$

Al sustituir en (5) obtenemos (2). $\square$

El factor logarítmico de (1) procede del presupuesto de entropía para eliminar las cliques deficientes. Un lema de eliminación que usara $O(R)$ niveles de la torre con los mismos costos de precios y reparación permitiría un umbral de orden $\sqrt L$ y daría un error de orden $n^2/L$. Incluso para grafos split se desconoce si $\operatorname{cp}(G)-\operatorname{cp}^*(G)=O(n^2/L)$. La cota inferior de [11] es una constante positiva multiplicada por

$$
n^2(\ln n)^{-5/2}\exp\!\left[-2\sqrt{\ln(24/7)\ln n}\right].
$$

Esto descarta un ahorro de una potencia fija, aunque la expresión anterior es $o(n^2/L)$. Para la brecha máxima $\Gamma(n)$ sobre grafos split conexos, en [11, Sección 7] se pregunta si $\Gamma(n)\le n^2\exp(-b\sqrt{\ln n})$ para alguna constante absoluta $b>0$. Tal estimación implicaría la cota propuesta $O(n^2/L)$ en esa clase, pues $L\le\ln n$ para $n$ grande.

## Apéndice A. El intervalo $2^{12}<L\le2^{18}$

Probamos (1) y (2) para $2^{12}<L\le2^{18}$. En este intervalo, una clique deficiente minimal puede tener menos de 100 vértices incluso en el umbral. Podemos prescindir del argumento de los emparejamientos porque las etiquetas de precio originales ya dan una cota de entropía suficientemente pequeña. El mayor costo proviene de redondear el umbral a un entero.

### A.1. Presupuesto común

Escribimos $D=z+31/20$ para costos unitarios y $D=5z/4+23/20$ para costos generales. Tomamos

$$
k=\left\lfloor\sqrt{L/D}+t\right\rfloor,\qquad
t=\begin{cases}
1/5&\text{para costos unitarios},\\
0&\text{para costos generales}.
\end{cases}
$$

El desplazamiento en $1/5$ nos permite tomar un entero mayor en el caso unitario. Para compensarlo aumentamos $\rho$ de $4k$ a $16k$ en el Lema 4.1. Conservamos el umbral de (2).

Aquí $8.28\le z\le12.61$, por $0.69<\ln 2<0.70$ y $\ln(1+x)\le x$ para $x\ge0$. La cota por la recta tangente

$$
z\le 8.4+(L+2)/4096-1
$$

da $400(z+31/20)\le L$ y $324(5z/4+23/20)\le L$. En efecto, ambas desigualdades se cumplen en $L=4096$ tras esta sustitución y las pendientes de ambos lados izquierdos son menores que uno. Por tanto, $k\ge20$ para costos unitarios y $k\ge18$ para costos generales. En ambos casos

$$
D(k-1/5)^2\le L\le D(k+1-t)^2,\qquad 9.8\le D\le17.
$$

Usamos $E=2D$ y $I=L-13-3k$. Como $(2/5)Dk>3k+13$, la cota inferior de $L$ da $I>Dk(k-4/5)$. En consecuencia,

$$
I(1-1/(16k))^3
>Dk(k-4/5)(1-1/(5k))
>Dk(k-1)=RE.
$$

Para todas las mallas que siguen, $15L\le k^4$. En efecto, $(k+1)^2\le(6/5)k^2$ y $15\cdot17\cdot6/5<18^2$. En el caso unitario, $D\le15$ y $k\ge20$ dan $20L\le k^4$ por el mismo cálculo. En particular, $\eta\ge k^{-4}$, de modo que el argumento de la Sección 6.1 con $H=L-3$ da el recuento requerido de cliques deficientes. El tamaño de la paleta y $1/\beta$ son a lo sumo $k^5$ en ambos casos.

### A.2. Costos generales

Con $C=2k$, $\eta=1/(4L)$ y $\beta=1/(6kL)$, la media de las etiquetas en una clique deficiente es a lo sumo $4L$ por (8). Como $D\ge23/2$ y $t=0$, se tiene $(27k/8)^2\le L$. Por tanto,

$$
\frac{1+4L}{2\beta}
\le\frac{32}{9}\frac{27k}{8}(L+2)^2,\qquad
1+\ln\frac{1+4L}{2\beta}
\le 1+\ln(32/9)+\frac52z\le2D.
$$

Aquí $\ln(32/9)\le1.3$ se deduce de $(413/400)^{40}>32/9$. Por el Lema 4.1 podemos tocar todas las cliques deficientes de una vez. Por (9), (17) y $15L\le k^4$, el costo total del redondeo es a lo sumo

$$
\frac{2m}{4L}+\frac{n^2}{3L}+\frac{3m}{k^4}
\le\left(\frac14+\frac13+\frac1{10}\right)\frac{n^2}{L}
\le\frac{7n^2}{10L}.
$$

La ecuación (5) da (2).

### A.3. Costos unitarios

Usamos $C=4$, $\eta=1/(2L)$ y $\beta=1/(8L)$. La media de las etiquetas originales es a lo sumo $2L$. Esta vez

$$
1+\ln\frac{1+2L}{2\beta}
\le1+3\ln2+2z\le2D.
$$

De nuevo basta aplicar una vez el Lema 4.1. Como $20L\le k^4$, el costo en (9) y (17) es a lo sumo $(1+3/40)n^2/L$. Falta acotar $m/R$. El umbral desplazado da

$$
\frac{L}{k(k-1)}
\le D+\frac{D(2.6k+0.64)}{k(k-1)}
\le D+\frac{2.64D}{k-1}.
$$

Como $31/20+43/40+3=45/8$, basta probar que

$$
2.64(z+31/20)\le (k-1)\left(3+\frac{\ln z-z}{4}\right).
$$

Damos los detalles porque una estimación uniforme que solo usara $k\ge20$ perdería demasiado cerca del extremo superior. Sean $d=z+1.56$ y $v=k+0.8$. Entonces $L+2\le dv^2$, pues $0.01v^2\ge2$. Para $a,b$ positivo, la desigualdad de la tangente del logaritmo da

$$
z\le\ln(ab^2)+d/a-1+2(v/b-1).
$$

Usamos $\ln(2^m)\le0.7m$ y $\ln y\le y-1$ con $y=ab^2/2^m$. Para $(a,b)=(10,20.8)$ usamos $\ln(ab^2)\le8.4+ab^2/4096-1$. Para $(a,b)=(13,70)$ usamos $\ln(ab^2)\le11.2+ab^2/2^{16}-1$. Despejando $z$ y usando $k\ge20$ obtenemos

$$
z\le8.47+0.11(k-20),\qquad
z\le11.2+0.032(k-69).
$$

Ambos lados derechos dominan las correspondientes cotas afines en $k=20$ y tienen pendientes mayores.

Las siguientes cotas bastan en los tres intervalos. Las dos primeras cotas logarítmicas usan $\ln8\ge2.07$. La última usa $\ln(10.7)\ge\ln8+1-8/10.7>2.30$.

$$
\begin{array}{c|c|c}
z & \text{cota inferior de } k-1 & \text{cota inferior de }\ln z\\ \hline
{[8.28,8.47]} & 19 & 2.07\\
{[8.47,10.7]} & 19+(z-8.47)/0.11 & 2.07\\
{[10.7,12.61]} & 68+(z-11.2)/0.032 & 2.30
\end{array}
$$

Tras estas sustituciones, la diferencia entre el lado derecho y el izquierdo es cóncava en cada intervalo. Al evaluar en los extremos obtenemos una diferencia mayor que $0.14$ en todos los casos. Esto prueba (1) en todo el intervalo. $\square$

## Apéndice B. Órdenes con $1\le L\le4096$

El umbral $k$ determina cuánto perdemos en (5). Podemos elegir por separado la precisión del redondeo en (17). Aprovechamos esta libertad cuando disponemos de pocos refinamientos.

### B.1. Las primeras 29 alturas

Usamos el argumento de aristas y triángulos de Erdős, Goodman y Pósa [4, Teorema 4]. Aquí basta la estimación más débil $\operatorname{cp}(G)\le n(n+1)/4$. Elegimos un vértice $v$ de grado mínimo $d$ y retiramos triángulos disjuntos en aristas que pasan por $v$ hasta que no quede ninguno. Si quedan $r$ vecinos, forman un conjunto independiente. En el grafo original cada uno de estos $r$ vértices tiene grado al menos $d$ y ningún vecino entre los $r$ vértices. Por tanto $d+r\le n$ si $r>0$, y la desigualdad también vale si $r=0$. Los triángulos y las aristas restantes en $v$ cuestan $(d-r)/2+r\le n/2$. Al eliminar $v$ y las aristas opuestas de los triángulos queda un grafo de $n-1$ vértices. Por inducción a partir del grafo vacío obtenemos $\operatorname{cp}(G)\le(n-1)n/4+n/2=n(n+1)/4$.

Escribamos $B(L)=3z/4+(\ln z)/4+45/8$. Para $L\le16$ se cumplen $B(L)\ge6$ y $L(1+1/n)/4\le6$. Para $17\le L\le29$ se tienen $n\ge32$ y $z\ge2.76$ (en efecto, $n>T_{16}>32$ y $L+2>2^4$), de donde $L(1+1/n)/4\le29\cdot33/128<7.5<B(L)$. Esto da (1).

Para precisar la comparación con $n^2/4$, observemos que $B(34)>8.63$ y $B(35)<8.66$. Para $L\ge2$ real se cumple $B^\prime(L)=(3+1/z)/(4(L+2))<1/4$. Por tanto el primer entero que satisface $B(L)<L/4$ es $L=35$.

Para (2), basta la partición en aristas individuales siempre que $k=2$. Si $k\ge3$, entonces $L\ge9D_c$. Como $z\ge1$, esto implica primero $L\ge22$ y después $z\ge2$, de donde $L>29$.

### B.2. Una escala fija de redondeo

Supongamos $30\le L\le4096$. Usamos $q=32$ y $3\le k\le q$. En la Sección 5.4 podemos sustituir $k$ por $q$ en $\lambda,\delta,N$ y en la cota del error, pues la demostración solo usa $R\le q^2$. Separamos además la tolerancia de la deficiencia $\gamma=\eta/16$ del paso de la malla $\eta$. En el Lema 3.1, una clique deficiente tiene ahora precio total menor que $s_h-\gamma$. El recuento pasa a ser $n^{h-3}m/(\lambda\gamma)$. Fuera de $J$ usamos $\min(C,y_e+\eta+\gamma)$, de modo que una arista sin truncar tiene precio al menos $p_e+\gamma$. Los dos argumentos inductivos para las aristas truncadas se mantienen. Al combinar esta estimación con (17), el costo adicional al de (5) es a lo sumo

$$
\frac{17}{16}\eta m+C\beta n^2+\frac{3m}{q^4}. \tag{20}
$$

Usamos la última fila del Lema 4.1 con $Q=q$. La escala del refinamiento queda fija, pero $R=\binom k2$ sigue contando los pares del corte efectivo. Así,

$$
\rho=320,\qquad H_0=6,\qquad I=L-8,\qquad X=T_{H_0+I}=T_{L-2}.
$$

La elección $I=L-8$ reserva dos niveles de la torre para el recuento de cliques deficientes.

En todas las elecciones que siguen, $C/\eta+2\le q^5$, $q^{-5}\le\beta\le1$ y $1/\gamma\le q^6$. Tenemos $q^{38}\le X$ y $e^{q^6}\le4^{q^6}\le X$. Por tanto,

$$
\frac X{\lambda\gamma}\le Xq^{38}e^{q^6}\le X^3\le2^X<n.
$$

Aquí $X^3\le2^X$ se deduce por inducción para $X\ge32$. Así, el número de cliques deficientes es a lo sumo $n^h/X$. Por (8), la media de las etiquetas es a lo sumo $1/\eta$. Como $0.99<(1-1/320)^3$, queda comprobar

$$
R\left(1+\ln\frac{1+1/\eta}{2\beta}\right)\le0.99(L-8). \tag{21}
$$

### B.3. Costos unitarios

Para $C=4$ sean $\eta=2/x$ y $\beta=(x+2)/(4x^2)$. El argumento del logaritmo en (21) es $x^2$. Usando $m\le n^2/2$ en (5) y (20), solo necesitamos dos desigualdades,

$$
R(1+2\ln x)\le0.99(L-8),\qquad
L\left(\frac1{2R}+\frac3{2q^4}+\frac{33}{16x}+\frac2{x^2}\right)\le B(L).
$$

Damos comprobaciones racionales para todo el intervalo. Denotemos por $f$ el factor que multiplica a $L$ en el lado izquierdo de la segunda desigualdad. La desigualdad $\ln y\le y-1$ y $0.69\le\ln2\le0.695$ dan

$$
d_i(y)=0.69i+1-2^i/y\le\ln y\le0.695i+y/2^i-1=u_i(y).
$$

Como $\ln(139/138)\ge1-138/139=1/139$, $(139/138)^{96}<2$ da $\ln 2\ge96/139>0.69$. Para la superior, $(40139/40000)^{200}>2$ da $\ln 2\le200(139/40000)$. Para cada intervalo $[a,b]$ de la tabla siguiente, fijamos $w=d_u(a+2)$. Al sustituir obtenemos $w>0$ y

$$
R(1+2u_p(x))\le0.99(a-8),\qquad
bf\le 3w/4+d_v(w)/4+45/8.
$$

Ambos logaritmos son crecientes, lo que prueba las dos desigualdades en todo el intervalo. Por ejemplo, en $L=54$ la elección $k=4$, $x=26$ da $54f<8.944$ y la cota inferior para $B(54)$ supera $8.967$. Algunos márgenes racionales son menores que $0.001$, por lo que un cambio de las constantes exige volver a verificar los extremos.

$$
\begin{array}{r|rrrrr@{\qquad}r|rrrrr}
[a,b]&k&p&x&u&v&[a,b]&k&p&x&u&v\\ \hline
30\text{--}31&3&4&21&5&2&288\text{--}359&7&9&432&8&2\\
32\text{--}36&3&5&31&5&2&360\text{--}421&7&11&2359&8&3\\
37\text{--}44&3&6&71&5&2&422\text{--}512&8&10&889&9&3\\
45\text{--}50&3&8&267&6&2&513\text{--}620&9&9&608&9&3\\
51\text{--}52&3&8&520&6&2&621\text{--}740&9&11&2629&9&3\\
53&3&10&998&6&2&741\text{--}899&10&11&1880&10&3\\
54&4&5&26&6&2&900\text{--}1091&11&11&1808&10&3\\
55\text{--}56&4&5&28&6&2&1092\text{--}1317&12&11&2017&10&3\\
57\text{--}61&4&5&34&6&2&1318\text{--}1574&13&11&2393&10&3\\
62\text{--}72&4&6&50&6&2&1575\text{--}1860&14&11&2823&11&3\\
73\text{--}92&4&7&127&6&2&1861\text{--}2205&15&12&3668&11&3\\
93\text{--}108&4&9&643&7&2&2206\text{--}2594&16&12&5024&11&3\\
109\text{--}127&5&6&85&7&2&2595\text{--}3024&17&13&7216&11&3\\
128\text{--}162&5&8&225&7&2&3025\text{--}3463&19&12&3659&12&3\\
163\text{--}189&5&10&1251&7&2&3464\text{--}3985&20&12&4766&12&3\\
190\text{--}236&6&8&242&8&2&3986\text{--}4096&21&13&6895&12&3\\
237\text{--}287&6&10&1133&8&2& & & & & & \\
\end{array}
$$

### B.4. Costos generales

Supongamos $k\ge3$ en (2). Escribamos $D=D_c$. De $32\le L+2\le4098$ obtenemos $3.45\le z\le u_{12}(4098)<8.35$, de modo que $5\le D\le12$. Como $Dk^2\le L$, se sigue que $k\le30$. Tomamos $C=2k$, $\eta=1/(2L)$ y $\beta=1/(6kL)$. Puesto que $2k\le\sqrt L$,

$$
(1+2L)3kL\le3(L+2)^{5/2},\qquad
1+\ln\big((1+2L)3kL\big)\le2D.
$$

La diferencia entre $Dk^2$ y $2DR$ cubre los ocho niveles reservados en B.2. Cuando $L\le600$, se cumple $Dk\ge15$. Para $L>600$, la desigualdad $L+2>2^9$ da $D\ge8$, mientras que $D\le12$ implica $49D\le588<L$ y por tanto $k\ge7$. En ambos casos $Dk\ge L/100+8$. Así, $2DR\le L-Dk\le0.99(L-8)$, lo que prueba (21). En (20) la malla aporta a lo sumo $17n^2/(64L)$ porque $2m\le n^2$, mientras que $C\beta=1/(3L)$. En unidades de $n^2/L$, los tres términos cuestan por tanto a lo sumo

$$
\frac{17}{64}+\frac13+\frac{3\cdot4096}{2\cdot32^4}<\frac7{10}.
$$

Aplicando (5) para cada $2\le j\le k$ completamos la demostración de (2). $\square$

## Apéndice C. Formalización en Lean

### C.1. Particiones exactas

La formalización usa Lean 4.35.0. El archivo `S66/Partition.lean` define los números de partición entera y fraccionaria. Ambos exigen carga total uno en cada arista. El problema entero minimiza el número de cliques y el fraccionario toma el ínfimo de su peso total. Estas definiciones coinciden con las de [12].

El Teorema 1.1 corresponde a `S66.Discard.AllN.universalCentered`. La declaración cuantifica sobre todo grafo simple finito y solo supone $n\ge2$. La función `star` devuelve el menor índice $i$ tal que $n\le T_i$, con valor inicial $T_0=1$. El enunciado formal desarrolla $z$ como $\ln(L+2)$.

Para $L>2^{18}$, dentro de `S66.Discard.Reduced`, la prueba del Lema 3.2 separa la estimación del corte, `matching_bound`, de la descomposición en emparejamientos, `spread`. La declaración `minimal_mass` da entonces (19). En `bothHits` se toma la unión de los dos conjuntos de aristas y se pasa a una subclique deficiente minimal. El lema `roomsC` comprueba que ambas eliminaciones usan el mismo número de iteraciones. Lean verifica las tres elecciones de parámetros del Lema 4.1 en las pruebas de sus respectivos intervalos. La comparación con $n^2/4$ en el Apéndice B.1 es una observación numérica sobre (1).

El Teorema 1.2 corresponde a `S66.Discard.AllN.finiteWeighted`. Su conclusión vale por separado para cada $2\le j\le k$. Tomando el mínimo se obtiene (2). Extender los costos por cero por encima de $n$ conserva ambos óptimos.

### C.2. Cubiertas y descomposiciones

La construcción formal usa $s=t-2$ y $q=5b$. En el espacio de nombres `Fibers`, las declaraciones `cover` y `decomposition` calculan ambos óptimos en cada modelo. La declaración `physical_values` da la brecha para cubiertas y la igualdad de los dos números de descomposición en el mismo grafo. La declaración `refutation` usa $\epsilon=1/(20t^t)$ y órdenes arbitrariamente grandes. Los vértices aislados de la Sección 1 son innecesarios para esta conclusión, pues un contraejemplo para infinitos órdenes ya descarta una cota $o(n^t)$. En el archivo complementario `Structure.lean`, `Fibers.structure_of_example` prueba la conexidad y calcula el número de clique.

### C.3. Reproducción de las comprobaciones

El archivo `Additive-Gaps-Lean-Certo-1.0.zip` contiene los archivos fuente de Lean, el manifiesto de dependencias y los registros de verificación. Tras los módulos de base, la demostración usa `Close/Replay.lean` para los resultados comunes y la construcción de cubiertas. Los módulos de `Lower` prueban las estimaciones de la Sección 6. En `Push`, las declaraciones `unitWindow` y `finiteWindow` prueban las cotas del Apéndice A. Los dos teoremas de `Push/Combined.lean` separan los casos en $T_{2^{18}}$. Las declaraciones del espacio de nombres `S66.Discard.AllN` prueban el Apéndice B. Los archivos `Early.lean` y `Final.lean` combinan estas cotas con los resultados para alturas superiores a 4096.

Los únicos axiomas registrados son `propext`, `Classical.choice` y `Quot.sound`. Certo comprobó el presupuesto de iteraciones y las tres estimaciones polinómicas al final del Apéndice A. Lean las demuestra de manera independiente. Para el Apéndice B, `bands` comprueba las 33 filas mediante desigualdades racionales para los logaritmos.

El objetivo de compilación `S66` no importa las pruebas suplementarias. Tras compilar la biblioteca de base y `Audit`, el comando `python AllN/verify.py --fresh` compila por separado los módulos suplementarios y comprueba los informes de axiomas de `AllN/Audit.lean`. El archivo `04_integrity/SHA256SUMS` del repositorio indica el resumen SHA-256 del archivo de pruebas.

## Agradecimientos

El autor agradece profundamente a su esposa María Paz y a sus hijos Lucas, Juan Cristóbal, Francisca, Raimundo y Benjamín por su amor, paciencia y apoyo.

## Uso de inteligencia artificial y herramientas computacionales

ChatGPT/Codex (OpenAI) ayudó a desarrollar y comprobar los argumentos, formalizar los resultados en Lean y preparar el manuscrito. Se usó Certo Math [10] para comprobar un programa lineal para la elección de los parámetros y desigualdades polinómicas en las estimaciones de la media de los colores, el umbral y el punto de corte entero. Con Python se comprobaron instancias finitas de los problemas de cubierta y descomposición. Estos cálculos orientaron el desarrollo de los argumentos. Las comprobaciones finitas no se consideraron demostraciones de enunciados universales.

El autor asume la responsabilidad por los argumentos, las citas, el código y la presentación. Ningún sistema de inteligencia artificial figura como autor.

## Referencias

[1] J. Balogh, J. He, R. A. Krueger, T. Nguyen, and M. C. Wigal, Clique covers and decompositions of cliques of graphs, *Advances in Combinatorics* (2026), Paper No. 9. <https://doi.org/10.19086/aic.2026.9>

[2] D. Conlon and J. Fox, Graph removal lemmas, in *Surveys in Combinatorics 2013*, London Mathematical Society Lecture Note Series 409, Cambridge University Press (2013), 1–50. <https://doi.org/10.1017/CBO9781139506748.002>

[3] S. Ehard, S. Glock, and F. Joos, Pseudorandom hypergraph matchings, *Combinatorics, Probability and Computing* 29 (2020), 868–885. <https://doi.org/10.1017/S0963548320000280>

[4] P. Erdős, A. W. Goodman, and L. Pósa, The representation of a graph by set intersections, *Canadian Journal of Mathematics* 18 (1966), 106–112. <https://doi.org/10.4153/CJM-1966-014-3>

[5] K. Ford, B. Green, S. Konyagin, J. Maynard, and T. Tao, Long gaps between primes, *Journal of the American Mathematical Society* 31 (2018), 65–105. <https://arxiv.org/abs/1412.5029>

[6] J. Fox, A new proof of the graph removal lemma, *Annals of Mathematics* 174 (2011), 561–579. <https://doi.org/10.4007/annals.2011.174.1.17>

[7] A. Frieze and R. Kannan, Quick approximation to matrices and applications, *Combinatorica* 19 (1999), 175–220. <https://doi.org/10.1007/s004930050052>

[8] A. Henriksson, *Clique partitions above the bipartite threshold – Erdős problem 1017*, preprint (2026). <https://doi.org/10.5281/zenodo.24974618>

[9] J. Kahn, A linear programming perspective on the Frankl–Rödl–Pippenger theorem, *Random Structures & Algorithms* 8 (1996), 149–157. <https://doi.org/10.1002/(SICI)1098-2418(199603)8:2%3C149::AID-RSA5%3E3.0.CO;2-Y>

[10] J. P. Traverso Gianini, *Certo Math*, version 0.41.0, Python package. <https://pypi.org/project/certo-math/0.41.0/>

[11] J. P. Traverso Gianini, *Nearly quadratic additive gaps for edge-clique partitions of split graphs*, preprint 1.0 (2026). <https://doi.org/10.5281/zenodo.24408988>

[12] J. P. Traverso Gianini, *A one-vertex threshold for rounding clique partitions of split graphs*, preprint 1.0 (2026). <https://www.alphaxiv.org/abs/2612.split-graphs-clique-partition-rounding>

[13] W. Zhang, *Clique decompositions and covers for large graphs*, preprint (2026). <https://arxiv.org/abs/2608.25233>
