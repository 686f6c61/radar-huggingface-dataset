# Thox-ai/thox-cluster-0.4b-bitnet

## Resumen
ThoxCluster-0.4B es un modelo de lenguaje de tipo decoder unicamente, con 387 millones de parametros, desarrollado por Thox-ai y publicado en Hugging Face. Se trata de un modelo ternario de 1,58 bits, entrenado con quantization-aware training (QAT), derivado del modelo base Thox-ai/ThoxEdge-0.5B, que actua como inicializacion y profesor de destilacion.

El modelo conforma la arquitectura THOX-ARCH v1.0 (thoxmicro-mesh), pensada para ejecutarse de forma distribuida sobre un cluster de nodos: un nodo maestro y seis nodos de computo, con cuatro capas transformer por nodo, intercambiando estados ocultos mediante un protocolo de activaciones independiente del transporte. Las proyecciones se ejecutan con kernels GEMV enteros, sin multiplicaciones en punto flotante en los nodos de computo.

Su relevancia radica en que demuestra que la cuantizacion ternaria con QAT es viable a esta escala: el checkpoint publicado obtiene una perplejidad de 21,82 en wikitext-103, superando ligeramente al profesor en FP (22,9), frente a una perplejidad de 202.045 con cuantizacion ternaria post-entrenamiento sin QAT. La ficha corresponde a la version v0.1 del modelo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo Llama, THOX-ARCH v1.0 (thoxmicro-mesh), pesos ternarios {-1, 0, +1} |
| Parametros totales | 386.542.464 (~387 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ternarios de 1,58 bits con QAT; activaciones INT8; embedding atado en INT4; cache KV en INT8 con escalas por posicion; escalas ternarias fp16 por grupo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors); blobs empaquetados en bins/ para el firmware del cluster |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura THOX-ARCH v1.0 (thoxmicro-mesh) e incorpora los convenios de Llama (el tag del Hub indica llama y los pesos se cargan con transformers mediante AutoModelForCausalLM). Los pesos son ternarios, restringidos a {-1, 0, +1}, y se almacenan y ejecutan mediante los formatos propietarios ttq y tq1. El checkpoint se organiza para un despliegue en cluster: un nodo maestro y seis nodos de computo con cuatro capas transformer cada uno, comunicados mediante el protocolo de activaciones tap junto con el formato shard.

El entrenamiento parte de Thox-ai/ThoxEdge-0.5B como inicializacion y profesor de destilacion, y utiliza quantization-aware training en lugar de cuantizacion posterior. El corpus de planificacion thox-mesh-cognition, generado por oraculo y propiedad de THOX, ensena razonamiento sobre la lista de nodos del cluster. La evaluacion se realizo en el corte de validacion de wikitext-103 (16 bloques de 512 tokens) con los numeros desplegados: pesos ternarios, activaciones INT8 y embedding atado en INT4.

## Capacidades
- Generacion de texto autoregresiva en ingles, con resultados de generacion acotados y no fiables en conocimiento factual.
- Inferencia con pesos ternarios y activaciones INT8 mediante kernels GEMV enteros, sin multiplicaciones en punto flotante en los nodos de computo.
- Ejecucion distribuida en cluster: un nodo maestro y seis nodos de computo de cuatro capas, con intercambio de estados ocultos mediante el protocolo tap y el formato shard.
- Razonamiento sobre el roster de nodos del cluster (planificacion thox-mesh-cognition), orientado a casos de uso de malla.
- Carga directa con transformers sin runtime propietario gracias a los pesos en formato estandar en model.safetensors.
- Soporte de text-generation-inference y endpoints compatible segun los tags del Hub.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso
- Investigacion sobre cuantizacion ternaria: el checkpoint sirve como referencia reproducible para estudiar el impacto de cada mecanismo de cuantizacion (cache KV INT8, escalas fp16 por grupo, embedding INT4), ya que la model card documenta el coste en nats de cada uno de forma aislada.
- Despliegue en nodos de borde o firmware dedicado: los blobs empaquetados en bins/ y el kernel GEMV entero permiten ejecutar inferencia en placas con capacidad de computo entera, sin unidades de punto flotante.
- Evaluacion de arquitecturas distribuidas en cluster: permite probar el protocolo de activaciones tap y el formato shard con un modelo real de 387 M de parametros repartido en seis nodos y un maestro.
- Prototipado de generacion de texto en CPU: el checkpoint se ejecuta en un Linux CPU cargando todos los pesos y generando texto, sin requerir GPU.
- Pruebas de planificacion sobre mallas de nodos: el entrenamiento con thox-mesh-cognition permite experimentar con tareas de razonamiento sobre un roster de nodos THOX.
- Estudio de degradacion de cuantizacion: los datos de la model card (por ejemplo, la perdida de 0,41 nats al minimizar el error de reconstruccion de pesos) sirven para validar metodologias de evaluacion de cuantizacion en modelos pequenos.
- Benchmark de contenedores y metadatos: los errores documentados por etiquetas de config incorrectas (hasta 10,3 nats) convierten este repositorio en un caso de estudio sobre validacion de artefactos empaquetados.

## Benchmarks y rendimiento
Evaluacion sobre el mismo corte de validacion de wikitext-103 (16 x 512 tokens), con numeros desplegados: pesos ternarios, activaciones INT8 y embedding atado en INT4.

| Modelo | CE (nats) | PPL |
|---|---:|---:|
| Cuantizacion ternaria post-entrenamiento (sin QAT) | 12,22 | 202.045 |
| ThoxCluster-0.4B (este checkpoint) | 3,0830 | 21,82 |
| Profesor en FP (cota superior) | 3,13 | 22,9 |
| Linea base uniforme, ln(32000) | 10,37 | 32.000 |

Medicion por la ruta del firmware, con seis instancias reales de etapa sobre el formato de trama real: CE 3,0836 (PPL 22).

Coste de cada cuantizador desplegado (medido sobre el checkpoint de mitad de entrenamiento; leer los deltas, no los niveles):

| Configuracion en host | CE | Delta |
|---|---:|---:|
| Pesos ternarios + activaciones INT8, KV/head/escalas en fp32 | 3,8379 | — |
| + cache KV INT8 (escalas por posicion) | 3,8712 | +0,0333 |
| + LM head fiel al dispositivo (entrada INT8, escala por fila fp16) | 3,8725 | +0,0013 |
| + escalas ternarias fp16 por grupo (como las almacena TQ1) | 3,8763 | +0,0038 |

Defectos de metadatos y su coste:

| Defecto | Coste |
|---|---:|
| Config con attention_bias: false junto a pesos con sesgos | 10,3 nats |
| Campo de convenio RoPE que describe otro artefacto | 1,56 nats |
| Trama de escalas ternarias permutada dos veces | 14,3 % de digitos q/k invertidos |
| Todos los cuantizadores desplegados combinados | 0,038 nats |

No se publican resultados de MMLU, HumanEval, GSM8K ni de otras tareas estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 386 M de parametros y pesos de 1,58 bits, la huella de pesos es de aproximadamente 76 MB, mas activaciones y cache KV en INT8; el repositorio ocupa 1,0 GB en el Hub, que incluye los blobs para firmware.
- GPU recomendadas: no disponibles en la documentacion; el diseno apunta a nodos de computo con kernels enteros y a despliegue en cluster de un maestro mas seis nodos.
- Cabe en GPU de consumo: no disponible de forma explicita, pero el tamano de pesos (inferior a 100 MB en ternario) hace viable la ejecucion en GPU de consumo y en CPU.
- Ejecucion en CPU: verificada el 29 de diciembre de 2026 en un Linux CPU, cargando todos los pesos y generando texto.
- Opciones de despliegue: transformers (carga estandar de model.safetensors); text-generation-inference y endpoints compatible segun los tags; firmware del cluster con bins/ y los formatos ttq, tq1, tap y shard.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxCluster-0.4B | ~387 M | No disponible | PPL 21,82 en wikitext-103 (numeros desplegados) | Apache 2.0 | Publico en Hugging Face |
| ThoxEdge-0.5B (modelo base y profesor) | No disponible | No disponible | PPL 22,9 en FP (cota superior en la misma evaluacion) | No disponible | Repositorio Thox-ai/ThoxEdge-0.5B en Hugging Face |
| Cuantizacion ternaria post-entrenamiento del mismo modelo | ~387 M | No disponible | PPL 202.045 en la misma evaluacion | Apache 2.0 | Derivado no publicado |
| Otras alternativas de modelos ternarios de ~0,4 B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Version v0.1: el autor la describe como un checkpoint real y ejecutable, pero no como un modelo con calidad conversacional o factual.
- Riesgo alto de alucinacion y conocimiento factual incorrecto. Muestras publicadas: ante "The capital of France is" el modelo responde que es la capital del Reino Unido y repite Londres; ante "Water boils at" responde 1000 K y repite la frase. La comprobacion de ejecucion solo verifica carga y generacion, no correccion.
- Idioma: la model card no declara idiomas soportados en la informacion disponible; las muestras estan en ingles y no hay evidencia de soporte multilingue.
- Longitud de contexto no disponible, lo que impide planificar tareas de contexto largo sin medirla antes.
- Dependencia de cuantizacion: las cifras de coste de los cuantizadores estan medidas a mitad de entrenamiento y a esta escala; el autor advierte explicitamente de no generalizar sus magnitudes.
- Peligro de metadatos inconsistentes: el autor documenta que una config que describa un artefacto distinto al payload puede costar hasta 10,3 nats, muy por encima de la cuantizacion combinada (0,038 nats). Conviene validar el contenedor antes de desplegar.
- Parte de la infraestructura (formatos ttq, tq1, prototipo tap/shard, binarios bins/) es propietaria de THOX, aunque los pesos en safetensors cargan con transformers sin ese runtime.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion y con los avisos habituales (NOTICE, cambios documentados); no se indican restricciones adicionales en la informacion disponible.
- Nota de visibilidad: la propia model card indica que la descripcion de repositorio privado o interno corresponde a un estado anterior; el repositorio es publico y los terminos de uso de la tarjeta siguen aplicando.
- Soporte comunitario minimo: 113 descargas y 0 likes en el Hub; no se documentan casos de produccion ni evaluaciones independientes.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/thox-cluster-0.4b-bitnet
- Modelo base: https://huggingface.co/Thox-ai/ThoxEdge-0.5B
- Repositorio de codigo, paper, blog o demo: no disponible en la informacion proporcionada.
