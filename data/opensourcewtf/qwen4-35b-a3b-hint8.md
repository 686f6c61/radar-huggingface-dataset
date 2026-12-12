# OpensourceWTF/Qwen4-35B-A3B-HINT8

## Resumen

Qwen4-35B-A3B-HINT8 es un empaquetado cuantizado en 8 bits del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen. La cuantizacion la ha realizado el usuario OpensourceWTF mediante su libreria TurboNAX, que incluye kernels int8 para GPU y herramientas de cuantizacion. El formato empleado, denominado HINT8, aplica una rotacion de Hadamard de 256 puntos a cada bloque de pesos antes de almacenar los codigos int8, con una escala f32 por bloque.

El modelo base es un MoE de 35B parametros nominales (aunque el recuento real de parametros en safetensors asciende a 56.961.377.939, incluyendo la tabla n-gram del embedding), lo que lo situa en la categoria de modelos grandes con activacion dispersa. La relevancia de este pack radica en que permite ejecutar el modelo en Apple Silicon mediante mlx-serve y el plugin CommunityServe `qwen4_hint8`, aprovechando los aceleradores neuronales (NAX) de los chips M5.

El pack ocupa 78,88 GB en disco, de los cuales 40,96 GB corresponden a una tabla n-gram de 20.480 millones de valores BF16 integrada en el embedding por capas de la capa 1, que no ha sido cuantizada. Sin esa tabla, el pack pesa 37,92 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con cabeza MTP (multi-token prediction) |
| Parametros totales | 56.961.377.939 (recuento real en safetensors, incluye tabla n-gram); 35B nominales en el nombre |
| Parametros activos | No disponible (el nombre indica A3B, es decir, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HINT8 (int8 con rotacion de Hadamard, 8,125 bits por peso); GPTQ para la seleccion de codigos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 archivos), 8 bits |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa, segun se deduce de la estructura de los bancos de expertos descrita en la model card (82 bancos de 256 expertos, dos de ellos en la cabeza MTP). El trunk contiene 441 matrices lineales fuera de los expertos enrutados (425 en el modelo principal y 16 en la cabeza MTP). La cabeza MTP sugiere que el modelo incorpora prediccion multi-token, una tecnica de decodificacion especulativa integrada.

La cuantizacion HINT8 multiplica cada bloque de 256 pesos por una matriz de Hadamard con signo de 256 puntos, almacena un codigo int8 por peso y una escala f32 por bloque (`s = max(a / 127, 1e-20)`). Los kernels aplican la misma rotacion a las activaciones de entrada, de modo que el producto equivale al de los pesos sin rotar. Los codigos int8 se eligieron mediante GPTQ a partir de las matrices de Hessian del modelo BF16 sobre texto de RedPajama. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de proposito general, aunque la model card no detalla capacidades especificas.
- Codigo y matematicas: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: la cabeza MTP sugiere decodificacion especulativa, pero no se confirman capacidades agenticas.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Tabla n-gram en el embedding: el pack incluye una tabla de 20.480 millones de valores BF16 en el embedding de la capa 1, lo que sugiere un mecanismo de lookup n-gram para mejorar la prediccion, aunque la model card no explica su funcion.

## Casos de uso

- Inferencia local en Apple Silicon: el pack esta disenado para mlx-serve con el plugin `qwen4_hint8`, que ejecuta los productos int8 en los aceleradores neuronales de los chips M5. Es adecuado para desarrolladores que quieran ejecutar un MoE de 35B en un Mac con M5 Ultra y 512 GB de memoria unificada.
- Investigacion sobre cuantizacion int8: el pack incluye metricas detalladas de KLD (0,0240 de media) y tasa de mismo top-1 (93,79 %), lo que lo convierte en un caso de estudio para evaluar el impacto de la cuantizacion HINT8 con rotacion de Hadamard.
- Despliegue con requisitos de fidelidad alta: con una KLD media de 0,0240 y un ratio de perplejidad de 0,999203, el pack es adecuado para tareas donde se necesita un comportamiento cercano al BF16 pero con menor huella de memoria (37,92 GB sin la tabla n-gram).
- Prototipado de aplicaciones de texto en macOS: al integrarse en mlx-serve, puede servir como backend para aplicaciones de generacion de texto en entornos de desarrollo con hardware Apple.
- Evaluacion comparativa de formatos de cuantizacion: la model card ofrece datos de bits por peso (8,125), tamano en disco y metricas de calidad que permiten comparar HINT8 con otros formatos como GPTQ o GGUF.
- Experimentacion con modelos MoE de gran tamano: el pack conserva los 256 expertos por capa y la cabeza MTP, lo que permite estudiar el comportamiento de un MoE cuantizado en tareas de generacion.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad frente al modelo BF16, no benchmarks de tareas estandar:

| Metrica | HINT8 |
|---|---|
| KLD media (KL(P_BF16 ‖ P_pack)) | 0,024008 ± 0,000586 |
| Mismo token top-1 | 93,79 ± 0,12 % |
| Ratio de perplejidad | 0,999203 ± 0,000519 |
| KLD p99 | 0,2521 |
| KLD maxima | 6,808 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card indica que la velocidad de este pack exacto no se ha medido; las mediciones de velocidad corresponden a una build anterior del repositorio (2026-12-09 a 2026-12-11) con la misma forma de tensores y tamanos de archivo, pero con codigos int8 elegidos por round-to-nearest en lugar de GPTQ.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 78,88 GB en disco; sin la tabla n-gram, 37,92 GB. En memoria unificada de Apple Silicon se necesita espacio para los pesos mas la cache de inferencia.
- GPU recomendadas: la model card solo menciona Apple M5 Ultra con 512 GB, ejecutando mlx-serve con el plugin `qwen4_hint8`. No se mencionan GPU NVIDIA.
- Cabe en consumer GPU: no confirmado. El tamano de 37,92 GB sin la tabla n-gram podria caber en GPUs con 48 GB o mas, pero no hay datos que lo confirmen.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8` (requiere TurboNAX en el commit `13e349fc` y el plugin en `0ffd0893`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en este pack. La model card remite a la seccion Speed de la build anterior, pero el texto proporcionado se corta antes de mostrar la tabla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HINT8 (este) | 56,96B reales (35B nominales) | No disponible | HINT8 int8, 8,125 bits/peso | Apache 2.0 | Hugging Face, mlx-serve |
| Qwen4-35B-A3B (BF16) | 56,96B reales | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Otros packs del mismo modelo | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte que las cifras de KLD de versiones anteriores se retiraron; solo son validas las de la version actual (medidas el 2026-12-11 en un M5 Ultra con 512 GB).
- La KLD se midio con el pack servido por el plugin `qwen4_hint8`, que incluye rutas int8 en tiempo de ejecucion (por ejemplo, en el indexador de atencion y el router). Por tanto, la metrica refleja el pack tal como lo sirve el plugin, no solo los pesos.
- La tabla n-gram de 40,96 GB no esta cuantizada y representa aproximadamente dos tercios del pack; esto limita la reduccion de memoria efectiva.
- El pack esta disenado especificamente para mlx-serve y el plugin `qwen4_hint8`; no se confirma compatibilidad con otros servidores o frameworks.
- No se han medido velocidad ni latencia de este pack exacto.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce si el modelo base impone restricciones adicionales.
- El recuento real de parametros (56,96B) difiere del nominal en el nombre (35B), lo que puede llevar a confusion sobre el tamano real y los requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- mlx-serve: https://github.com/ddalcu/mlx-serve
