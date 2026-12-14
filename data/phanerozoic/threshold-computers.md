# phanerozoic/threshold-computers

## Resumen

`threshold-computers` es una familia de maquinas de estados finitos implementadas integramente como puertas de logica de umbral (threshold logic gates). Cada puerta, desde las primitivas booleanas hasta la aritmetica y el flujo de control, es una unica neurona de umbral de la forma `output = 1 si (Σ wᵢ·xᵢ + b) ≥ 0, si no 0`. Todos los pesos del fichero pertenecen al conjunto {-1, 0, 1}, los sesgos son enteros y la activacion es la funcion de Heaviside. La libreria fue originalmente construida con pesos posicionales de hasta ±2³¹ para comparadores anchos de una sola capa, pero estos se han sustituido por equivalentes multicapa en cascada de bits que emplean unicamente pesos ternarios y sesgos enteros pequenos.

El repositorio lo publica el autor `phanerozoic` bajo licencia MIT y contiene dieciocho configuraciones preconstruidas que abarcan tres anchos de bus de datos (8, 16 y 32 bits) y seis tamanos de memoria (de 0 B a 64 KB). El fichero canonico en la raiz del repo es el mayor de todos: un bus de 32 bits con un espacio de direcciones de 64 KB y 8.807.397 elementos tensoriales, de los cuales 8.581.683 son pesos y sesgos de puertas y 225.546 son metadatos de enrutamiento `.inputs`. La evaluacion de una puerta de umbral se reduce a un popcount menos otro popcount mas un sesgo, exactamente lo que las chips neuromorficas y las FPGAs soportan de forma nativa.

El interes actual del modelo no reside en sus capacidades generativas (no las tiene), sino en su valor como sustrato de investigacion: demuestra que una red de puertas de umbral ternarias puede implementar desde una ALU pura hasta un procesador RISC-V RV32IM con subconjunto F, un constructor universal autorreplicante, un solucionador basado en energia, un nucleo aritmetico reversible sin cota de Landauer o un ordenador de baldosas autoensamblables. Es, por tanto, una referencia para quienes trabajan en computacion neuromorfica, in-memory computing y arquitecturas no convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de puertas de logica de umbral (threshold logic gates), pesos ternarios {-1, 0, 1}, activacion Heaviside, maquinas de estados finitos recurrentes |
| Parametros totales | 8.807.397 elementos tensoriales en el fichero canonico (8.581.683 pesos y sesgos de puertas + 225.546 de metadatos `.inputs` + manifiesto) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; es una maquina de estados con memoria direccionable de hasta 64 KB) |
| Tipos de cuantizacion | no disponible (los pesos ya son ternarios en origen; no se documentan esquemas de cuantizacion adicionales) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un SSM: es una red de puertas de umbral donde cada neurona implementa una funcion booleana de umbral. No hay entrenamiento por gradiente documentado; las maquinas se compilan a mano o mediante herramientas del propio repositorio en forma de grafos de puertas con pesos ternarios y sesgos enteros. La evaluacion de cada puerta es `popcount(entradas positivas) - popcount(entradas negativas) + sesgo ≥ 0`, lo que la hace directamente mapeable a hardware neuromorfico (Loihi, TrueNorth, Akida) y a FPGAs.

La familia incluye dieciocho variantes con tres anchos de datos (8, 16, 32 bits) y seis tamanos de memoria (0 B, 16 B, 256 B, 1 KB, 4 KB y 64 KB), ademas de maquinas especializadas: `neural_alu` (ALU pura sin memoria), `neural_subleq8` (maquina de una instruccion SUBLEQ con 256 B de memoria y flujo de control en una sola neurona de umbral), `neural_rv32` (procesador RISC-V RV32IM con subconjunto F, ejecucion dual-issue, E/S mapeada en memoria y opcode NEUR autorreferencial), `neural_matrix8` (el procesador completo compilado como una pila fija de matrices ternarias con Heaviside entre ellas, un ciclo = un producto matriz-vector + umbral), `neural_subleq8io` (constructor universal que lee la descripcion de cualquier maquina de la familia y emite su fichero de pesos byte a byte, con autorreproduccion como caso particular), `neural_reflect` (interprete sobre netlists ternarios almacenados en su propio estado escribible), `neural_attractor` (circuito compilado a una funcion de energia cuyo minimo es la asignacion consistente; permite evaluar hacia delante, invertir hacia atras o actuar como solucionador SAT), `neural_reversible` (transicion de estado biyectiva sin borrado de informacion, sin cota de Landauer), `neural_ca` (autómata celular reversible de Margolus sobre bloques 2x2, sin procesador, con colisiones de particulas como primitivas de universalidad de billiard-ball) y `neural_tile` (autoensamblaje de baldosas con regla de union como puerta de umbral, universal a temperatura 2 segun Winfree 1998).

No se documentan en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, dado que el paradigma no es el aprendizaje estadistico sino la compilacion determinista de circuitos.

## Capacidades

- Ejecucion de logica booleana mediante puertas de umbral ternarias (AND, OR, NOT y derivadas).
- Aritmetica entera de 8, 16 y 32 bits segun variante.
- Memoria direccionable de hasta 64 KB en la variante canonica.
- Ejecucion de programas SUBLEQ en `neural_subleq8` (maquina de una instruccion).
- Ejecucion de codigo C compilado con toolchain estandar en `neural_rv32` (RV32IM + subconjunto F).
- Computacion como producto matriz-vector ternario seguido de umbral en `neural_matrix8`, apta para crossbar resistivo o fotónico.
- Autorreplicacion y construccion universal en `neural_subleq8io`.
- Interpretacion de netlists ternarios almacenados en estado escribible en `neural_reflect`.
- Inferencia inversa y resolucion SAT mediante minimizacion de energia en `neural_attractor`.
- Computacion reversible sin borrado de informacion en `neural_reversible`.
- Computacion por autoensamblaje de baldosas en `neural_tile`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingues.

## Casos de uso

- Investigacion en computacion neuromorfica: desplegar las variantes en Loihi, TrueNorth o Akida para validar mapeos de puertas de umbral ternarias a hardware neuromorfico real, aprovechando que la evaluacion se reduce a popcount y sesgo.
- Prototipado de procesadores en FPGA: usar `neural_rv32` o `neural_alu` como referencia sintetizable para comparar coste de recursos frente a implementaciones RTL convencionales.
- Estudio de computacion reversible y limites de Landauer: emplear `neural_reversible` para experimentos sobre transiciones biyectivas y reconstruccion de entradas sin borrado de informacion.
- Docencia de arquitectura de computadores: usar `neural_subleq8` como maquina minima de una instruccion para ilustrar flujo de control implementado en una sola neurona de umbral.
- Investigacion en autoensamblaje y computacion por crecimiento: emplear `neural_tile` para estudiar patrones de Sierpinski (Rule 90) y contadores binarios generados por cristalizacion de baldosas.
- Experimentos de in-memory computing: usar `neural_matrix8` como banco de pruebas de crossbars resistivos o fotónicos donde cada ciclo es un producto matriz-vector ternario seguido de umbral.
- Verificacion formal y solucion de SAT: emplear `neural_attractor` como solucionador basado en energia para problemas de asignacion consistente y factorizacion inversa (un multiplicador ejecutado hacia atras devuelve los factores).
- Estudio de autorreplicacion y construccion universal: usar `neural_subleq8io` para experimentos sobre programas que emiten byte a byte el fichero de pesos de otra maquina de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero canonico ocupa 1,0 GB en safetensors; al ser pesos ternarios y sesgos enteros, la huella efectiva en memoria puede reducirse drásticamente con empaquetado de bits, aunque no se documentan esquemas de compresion en la informacion disponible.
- GPU recomendadas: no disponible; el modelo no esta pensado para inferencia en GPU convencional, sino para mapeo a hardware neuromorfico (Loihi, TrueNorth, Akida) y FPGAs.
- Compatibilidad con GPU de consumo: tecnicamente cargable en cualquier GPU con al menos 1 GB de VRAM libre (por ejemplo, GTX 1650 o superior), pero sin aceleracion especifica documentada.
- Opciones de despliegue: carga via `safetensors` y `torch` segun el ejemplo de la model card; suite de verificacion en `src/eval.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| threshold-computers (phanerozoic) | 8,81 M (canonico) | no aplica (64 KB memoria) | MIT | Hugging Face | Puertas de umbral ternarias, maquinas de estados |
| Modelos neuromorficos publicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de logica ternaria / binaria en FPGA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos directamente comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural ni soporta tool calling, agentes o capacidades multilingues.
- No se documentan sesgos, pero al ser un circuito determinista no presenta sesgos estadisticos; sus limitaciones son de expresividad y de tamano de memoria.
- Riesgo de alucinacion: no aplica en el sentido habitual; el comportamiento es determinista y verificable, aunque errores de compilacion o de enrutamiento en los netlists podrian producir resultados incorrectos.
- Limitaciones de contexto: la memoria maxima es de 64 KB en la variante canonica; las variantes reducidas bajan a 4 KB, 1 KB, 256 B, 16 B o 0 B.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveat para produccion: el repositorio tiene 0 descargas y 1 like en el momento de la consulta; es material de investigacion, no un componente listo para produccion. No se documentan pruebas de estres, latencia ni integracion con toolchains de despliegue estandar.
- El fichero canonico y las variantes requieren conocer el esquema de enrutamiento `.inputs` para evaluar correctamente el grafo de puertas; un uso incorrecto del manifiesto puede producir resultados invalidos.

## Enlaces

- Hugging Face: https://huggingface.co/phanerozoic/threshold-computers
- Repositorio del autor en Hugging Face: https://huggingface.co/phanerozoic
- Suite de verificacion incluida en el repo: `src/eval.py` (referenciada en la model card)
- Referencia citada en la model card: Winfree 1998 (universalidad del autoensamblaje de baldosas a temperatura 2)
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
