# tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental

## Resumen

Qovaryx Elastic Intelligence 3B scratch base v3 es un esqueleto arquitectonico experimental publicado por el desarrollador independiente tjarvis91 (bajo la marca Qovaryx / JE Horizon). No es un modelo entrenado: son pesos inicializados aleatoriamente a partir de una semilla fija (20261211) que sirven como plantilla reproducible para investigar una arquitectura modular concreta. El modelo no genera texto util y su model card lo declara explicitamente como no entrenado.

La propuesta tecnica es una arquitectura decoder-only compuesta por tres submodelos de tamanos desiguales (un "core" de 1,83 mil millones de parametros, un especialista `spec_a` de 785 millones y un especialista `spec_b` de 377 millones) unidos por cinco aristas conectoras de bajo rango y un router candidato. El total declarado es de 2.994.323.022 parametros en float32 (12,0 GB). La idea central, denominada "elastic intelligence", es que distintas "modos de ejecucion" activen solo un subconjunto de componentes y conexiones, desde un 12,6 % de los pesos hasta el ensamblaje completo.

Su relevancia es puramente de investigacion: ofrece una base reproducible (verificable por SHA-256 desde la semilla) para que terceros entrenen y evaluen esta geometria modular. No hay resultados de entrenamiento, benchmarks ni garantias de calidad, velocidad o eficiencia. La licencia es Apache-2.0 con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal modular: tres submodelos (`core`, `spec_a`, `spec_b`) con embeddings y cabezas propias, mas aristas conectoras de bajo rango (rank 96) y router candidato |
| Parametros totales | 2.994.323.022 |
| Parametros activos | No es MoE clasico; la participacion es por componentes. `core`: 1.829.189.376; `spec_a`: 784.753.152; `spec_b`: 376.659.072; conectores: 1.672.709; router: 2.048.713 |
| Longitud de contexto | 4.096 posiciones (convencion rotary comun a los tres componentes) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 con atribucion |
| Formato de pesos | safetensors (float32, un unico `model.safetensors` de 12,0 GB); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only causal modular. Cada uno de los tres componentes tiene su propio token embedding (reutilizado como cabeza de salida), de modo que puede ejecutarse de forma autonoma. Todos comparten un tokenizer de 32.000 entradas y la misma convencion de posicion rotary de 4.096 posiciones. El `core` tiene 31 capas por 2.304 de anchura con 36 cabezas de atencion y 12 cabezas KV; `spec_a` tiene 29 capas por 1.536 con 24/6 cabezas; `spec_b` tiene 24 capas por 1.152 con 18/6 cabezas.

Las aristas conectoras mapean el ultimo estado oculto de un componente a otro de anchura distinta mediante una transformacion de bajo rango con compuerta: `m = U * silu(D * LayerNorm(h_source))`, y `h_target <- h_target + sigmoid(a) * m`. La matriz `U` se inicializa a cero, por lo que una arista no entrenada no aporta nada. Existen aristas de cada especialista hacia el `core` en dos puntos (estado final y entrada del bloque 15) y de `spec_a` hacia `spec_b` (bloque 12).

No hay entrenamiento: los pesos son inicializacion aleatoria reproducible desde la semilla 20261211, verificable por SHA-256 con el script `init_weights.py --check`. La model card no reporta numero de tokens, composicion de dataset ni fases de RLHF/DPO, porque no se ha realizado ninguna. Los tamanos de los componentes se derivan del hermano de 1B escalado aproximadamente por tres, manteniendo proporciones (61 %, 26 %, 13 %), y no de una busqueda de capacidad.

## Capacidades

- No genera texto util: son pesos aleatorios sin preentrenamiento.
- Sirve como plantilla reproducible para entrenar la arquitectura modular desde cero.
- Nueve modos de ejecucion que seleccionan componentes y aristas: `spec_b_direct` (12,6 % de pesos), `spec_a_direct` (26,2 %), `spec_chain` (38,8 %), `core_only` (61,1 %), `core_b_final` (73,7 %), `core_a_final` (87,3 %), `assembly_final` (por defecto, 99,9 %), `assembly_mid` (99,9 %) y `assembly_deep` (99,9 %).
- Permite pasar subconjuntos personalizados de componentes y aristas (`active_components`, `active_edges`); un plan que nombre partes desconocidas o aristas cuyo origen no se ejecuta se rechaza con error.
- Traza de ejecucion (`out.trace`) con componentes ejecutados y `P_request`.
- Verificacion de mecanica: `verify_base.py` ejecuta 25 comprobaciones en CPU (unos 24 GB de memoria).
- Sin soporte declarado de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Investigacion de arquitecturas modulares: usar la base reproducible como punto de partida para estudiar como aprende una geometria de componentes desiguales frente a un transformer monolito de igual presupuesto.
- Experimentos de participacion elastica: entrenar los tres componentes y comparar los nueve modos para medir el equilibrio calidad/coste cuando solo se ejecuta un subconjunto de pesos.
- Estudio de conectores de bajo rango: analizar el efecto de las aristas con compuerta (rank 96) frente a componentes sin conexion, aislando la contribucion de cada punto de inyeccion (estado final vs bloque 15 vs bloque 12).
- Reproducibilidad de inicializacion: validar pipelines de entrenamiento regenerando pesos bit-exactos desde semilla y comparando SHA-256 antes de lanzar un preentrenamiento.
- Prototipado de enrutado: usar el router candidato (prompt-only) para experimentar con politicas de seleccion de componentes por peticion.
- Docencia y auditoria de arquitecturas: estudiar el codigo custom (`modeling_elastic_intelligence.py`) y las comprobaciones de mecanica como material para entender disenos decoder-only compuestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no se hace ninguna afirmacion de calidad, velocidad o eficiencia, y que los pesos son aleatorios sin entrenamiento.

## Requisitos de hardware

- VRAM para inferencia: los pesos se publican en float32 y suman 12,0 GB; cargar el modelo requiere aproximadamente esa cantidad, independientemente del modo invocado (todos los pesos se cargan siempre).
- Memoria para verificacion: `verify_base.py` necesita unos 24 GB de RAM en CPU; `init_weights.py --check` unos 2 GB.
- GPU recomendadas: no disponible (no hay datos de rendimiento). Por tamano, una GPU con 16 GB o mas en float32 seria el minimo practico; no se confirma compatibilidad con consumer GPU de menor VRAM.
- Cabe en consumer GPU: no confirmado; en float32 un modelo de 12 GB excede tarjetas de 8-12 GB. La cuantizacion no esta documentada.
- Opciones de despliegue: transformers (probado con 4.45.0 en Python 3.10 y 5.27.1 en Python 3.11+), con `trust_remote_code=True`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qovaryx Elastic Intelligence 3B scratch base v3 | 2,99 B (modular) | 4.096 | No (pesos aleatorios) | Apache-2.0 | Hugging Face |
| Qovaryx Elastic Intelligence 1B scratch base v3 | No disponible (hermano de 1B) | 4.096 | No | Apache-2.0 | Hugging Face |
| Transformers decoder-only de ~3B preentrenados | ~3 B | Variable | Si | Variable | Comun en Hugging Face |

No se dispone de datos de rendimiento para comparar con alternativas entrenadas de tamano similar; la comparativa relevante es arquitectonica, no de calidad.

## Limitaciones y advertencias

- Pesos aleatorios sin entrenamiento: no producen texto coherente ni codigo; cualquier uso generativo es invalido.
- No hay evidencia de aprendizaje: la model card afirma que no se sabe como aprende esta arquitectura ni con que calidad, velocidad o eficiencia.
- Requiere codigo custom: hay que usar `trust_remote_code=True` y revisar `modeling_elastic_intelligence.py` antes de ejecutar, por seguridad.
- Carga completa obligatoria: aunque un modo ejecute solo el 12,6 % de los pesos, se cargan los 12,0 GB completos; el "ahorro" es de pesos tocados, no de memoria ni de tiempo.
- Idiomas: solo se declara ingles; sin capacidades multilingues verificadas.
- Contexto limitado: 4.096 posiciones.
- Licencia Apache-2.0 con clausula de atribucion: revisar los terminos de atribucion antes de uso comercial o redistribucion.
- Sin sesgos ni alucinaciones evaluables, al no estar entrenado; no obstante, cualquier modelo derivado heredara los sesgos de los datos que se usen para entrenarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental
- Hermano de 1B: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental
- Referencia citada (Chinchilla, arXiv:2203.15556): https://arxiv.org/abs/2203.15556
- Referencia citada (arXiv:2502.02737): https://arxiv.org/abs/2502.02737
