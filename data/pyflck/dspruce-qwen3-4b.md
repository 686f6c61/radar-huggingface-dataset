# pyflck/DSpruce-Qwen3-4B

## Resumen

DSpruce-Qwen3-4B es un modelo borrador (draft model) para decodificacion especulativa sobre el modelo objetivo Qwen/Qwen3-4B en modo no-thinking. Lo desarrolla el usuario pyflck y se publica bajo licencia Apache 2.0. No es un modelo generativo autonomo: necesita el modelo objetivo y el codigo de DSpruce para funcionar, y su proposito es acelerar la inferencia del objetivo manteniendo una distribucion de salida identica a la del modelo verificado.

Tecnicamente, DSpruce acopla una pequena cabeza recurrente con compuertas a un borrador de bloques en paralelo (DFlash) y corrige los logits solo del top-M de cada posicion redactada, dejando el resto sin cambios. El backbone tiene 537 millones de parametros en bf16 y la cabeza 40,5 millones en fp32, con un horizonte de redaccion K = 31 (tamano de bloque 32). La verificacion es sin perdida: a temperatura 0 la salida coincide token a token con la decodificacion voraz del objetivo.

Su relevancia radica en el rendimiento reportado: frente a la decodificacion autoregresiva, alcanza hasta 11,41x de aceleracion en Transformers (T = 0) y 6,56x en vLLM 0.34, superando a alternativas como EAGLE-3, DFlash, DDTree, DARTree y MFD en los mismos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DFlash de 5 capas (borrador de bloques en paralelo) con cabeza recurrente con compuertas DSpruce (r = 256, shortlist M = 128) |
| Parametros totales | 537,4 M en el backbone (bf16) + 40,5 M en la cabeza (fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo Qwen3-4B) |
| Tipos de cuantizacion | No disponible en la model card (el backbone se distribuye en bf16; la cabeza en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, bf16; dspruce/dspruce_head.safetensors, fp32) |

## Arquitectura y entrenamiento

DSpruce parte del borrador z-lab/Qwen3-4B-DFlash-b16, un backbone DFlash de 5 capas que redacta bloques de 32 tokens (horizonte K = 31). Sobre el se anade una cabeza recurrente con compuertas de estado r = 256 y shortlist M = 128. La innovacion clave es que la cabeza solo corrige los logits de las top-M candidatas de cada posicion redactada: el maximo fuera de la shortlist y el log-sum-exp se calculan una vez en paralelo, de modo que cada paso serial cuesta O(Mr) con independencia del tamano del vocabulario, mientras la distribucion del borrador sigue siendo exacta sobre todo el vocabulario. Una misma pasada del backbone se comparte entre todas las ramas de un arbol de redaccion y solo ramifica el estado de la cabeza, por lo que el mismo checkpoint sirve tanto para cadenas (DSpruce chain) como para arboles (DSpruce). La verificacion es sin perdida: la salida sigue exactamente la distribucion del objetivo, y a T = 0 coincide token a token con su salida voraz.

El entrenamiento se realiza de forma conjunta sobre prompts de Open-PerfectBlend (primer turno de usuario) con respuestas regeneradas por Qwen3-4B en modo no-thinking mediante vLLM a temperatura 0,7. El modelo consume los estados ocultos del objetivo en las capas 1, 9, 17, 25 y 33, y la cabeza de LM utilizada es la del propio modelo objetivo. La model card no detalla el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto acelerada como modelo borrador para Qwen/Qwen3-4B en modo no-thinking.
- Decodificacion especulativa sin perdida: la salida sigue exactamente la distribucion del objetivo.
- Soporte de redaccion en cadena (DSpruce chain) y en arbol (DSpruce, con presupuesto configurable de nodos; por defecto beam 8 y 256 nodos).
- Compatibilidad con vLLM y SGLang como drafter DFlash, y con Hugging Face Transformers mediante el codigo de DSpruce.
- No soporta tool calling, agentes, vision ni audio por si mismo: esas capacidades dependen del modelo objetivo Qwen3-4B.
- Capacidades multilingues limitadas al ingles en los datos de entrenamiento.

## Casos de uso

- Servicio de inferencia de baja latencia con Qwen3-4B: desplegar DSpruce junto al objetivo en vLLM o SGLang permite reducir la latencia por token hasta 6,56x (vLLM, T = 0) y 5,45x en servido cerrado con concurrencia 1, manteniendo la calidad intacta del objetivo.
- Generacion de codigo asistida en IDE: al usar Qwen3-4B como objetivo para autocompletado, el borrador acelera la generacion de bloques de hasta 32 tokens por paso, lo que reduce el tiempo hasta el primer token completo en sesiones interactivas.
- Razonamiento matematico y benchmark offline: en evaluaciones con GSM8K, MATH-500 o AIME25 a temperatura 0, la verificacion sin perdida garantiza resultados identicos al objetivo mientras se multiplica el throughput (hasta 11,41x en Transformers con arbol de 256 nodos).
- Servido con concurrencia moderada: en SGLang con 320 peticiones de los 8 benchmarks, DSpruce mantiene ventajas de 5,45x a concurrencia 1 y 2,57x a concurrencia 32, adecuado para endpoints con trafico variable.
- Investigacion en decodificacion especulativa: el checkpoint y el codigo permiten reproducir y comparar cadenas frente a arboles con distintos presupuestos de nodos (por ejemplo, 64 frente a 256) sobre el mismo modelo objetivo.
- Evaluacion de metodos de drafting en produccion: al cargarse como drafter DFlash estandar en vLLM y SGLang, se puede integrar en pipelines existentes sin cambiar el modelo objetivo ni el protocolo de verificacion.

## Benchmarks y rendimiento

Todos los numeros son medias de 8 benchmarks (GSM8K, MATH-500, AIME25, HumanEval, MBPP, LiveCodeBench, MT-Bench y Alpaca). Cada celda indica la aceleracion sobre decodificacion autoregresiva (AR) con la longitud media de aceptacion tau entre parentesis. Configuracion: batch 1, una NVIDIA H100, modo no-thinking, maximo 2048 tokens nuevos.

Hugging Face Transformers (velocidad de decodificacion, prefill excluido):

| Metodo | Presupuesto | T = 0 | T = 1 |
|---|---|---|---|
| DFlash | chain | 4,39x (5,88) | 3,56x (4,75) |
| Domino | chain | 4,83x (6,70) | 3,70x (5,12) |
| DDTree | 256 | 6,13x (8,37) | 5,24x (7,21) |
| DARTree | 64 | 6,21x (9,37) | 5,16x (7,72) |
| MFD | 256 | 7,13x (10,01) | 5,91x (8,34) |
| DSpruce (chain) | chain | 7,10x (7,38) | 5,35x (5,53) |
| DSpruce | 256 | 11,41x (12,03) | 9,08x (9,54) |

vLLM 0.34 (CUDA graphs, prefill incluido, AR 195 tok/s):

| Metodo | T = 0 | T = 1 |
|---|---|---|
| EAGLE-3 | 2,39x (4,30) | 2,05x (3,69) |
| DSpark (K = 7) | 3,99x (5,38) | 3,35x (4,53) |
| DFlash (K = 15) | 4,42x (5,83) | 3,61x (4,73) |
| DSpruce (chain) | 5,14x (7,37) | 3,85x (5,48) |
| DSpruce (64 nodos) | 6,56x (10,53) | 5,10x (8,42) |

SGLang 0.5.22 (velocidad de decodificacion, prefill excluido, bf16):

| Metodo | T = 0 | T = 1 |
|---|---|---|
| DFlash (16) | 3,78x (5,81) | 3,10x (4,79) |
| DDTree (63) | 4,21x (7,63) | 3,58x (6,56) |
| MFD (63) | 5,08x (9,24) | 4,16x (7,66) |
| MFD-D (63) | 5,03x (9,25) | 4,09x (7,58) |
| DSpruce (chain) (32) | 4,45x (7,41) | 3,38x (5,63) |
| DSpruce (63) | 5,71x (10,54) | 4,49x (8,37) |

SGLang en servido cerrado (320 peticiones, T = 0, prefill incluido, aceleracion sobre AR a la misma concurrencia c):

| Metodo | c = 1 | c = 2 | c = 4 | c = 8 | c = 16 | c = 32 |
|---|---|---|---|---|---|---|
| DFlash | 3,77x | 3,65x | 3,57x | 3,22x | 2,96x | 2,70x |
| DDTree | 4,10x | 4,04x | 3,69x | 3,36x | 2,89x | 2,24x |
| MFD | 4,84x | 4,58x | 4,10x | 3,27x | 2,68x | 2,01x |
| MFD-D | 4,80x | 4,49x | 3,94x | 3,67x | 3,22x | 2,22x |
| DSpruce (chain) | 4,18x | 4,13x | 3,86x | 3,55x | 3,20x | 2,92x |
| DSpruce | 5,45x | 5,19x | 4,61x | 3,87x | 3,23x | 2,57x |

Nota: la model card no incluye tablas de precision por benchmark (MMLU, HumanEval, GSM8K, etc.), solo estas metricas de velocidad y aceptacion. El AR de referencia en vLLM es de 195 tok/s.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 1,2 GB en el repositorio (backbone bf16 de 537 M mas cabeza fp32 de 40,5 M); se suma la memoria del modelo objetivo Qwen3-4B, que no se cuantifica en la model card.
- GPU recomendadas: los resultados se midieron en una NVIDIA H100 con batch 1. No se publican mediciones en otras GPU.
- GPU de consumo: no hay datos especificos; el tamano del borrador (menos de 1 GB en bf16) sugiere que cabe en GPU de consumo, pero la model card no lo confirma ni indica modelos concretos.
- Opciones de despliegue: Hugging Face Transformers mediante el repositorio DSpruce (batch 1, decoder residente en GPU), vLLM 0.34 y SGLang 0.5.22. Los ficheros .py del directorio raiz son el codigo del borrador base; la cabeza se guarda en la subcarpeta dspruce/ para que vLLM y SGLang carguen solo el backbone.
- Latencia y throughput: en vLLM con AR de 195 tok/s, DSpruce (64 nodos) logra 6,56x a T = 0 y 5,10x a T = 1; en servido cerrado con SGLang, 5,45x a concurrencia 1 y 2,57x a concurrencia 32.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Mejor aceleracion reportada (Transformers, T = 0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSpruce-Qwen3-4B | 537 M backbone + 40,5 M cabeza | Borrador DFlash + cabeza recurrente DSpruce, arbol o cadena | 11,41x (256 nodos) | Apache 2.0 | Hugging Face (pyflck/DSpruce-Qwen3-4B) |
| DFlash (z-lab/Qwen3-4B-DFlash-b16) | No disponible en la informacion | Borrador de bloques en paralelo | 4,39x (chain) | No disponible | Hugging Face (z-lab/Qwen3-4B-DFlash-b16) |
| EAGLE-3 | No disponible en la informacion | Drafting especulativo (medido en vLLM) | 2,39x (vLLM, T = 0) | No disponible | No disponible |
| MFD | No disponible en la informacion | Arbol de redaccion con presupuesto de nodos | 7,13x (256 nodos) | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo borrador: no genera texto por si solo y requiere Qwen/Qwen3-4B como objetivo y el codigo de DSpruce.
- Solo funciona con Qwen3-4B en modo no-thinking; no se documenta comportamiento en modo thinking ni con otros modelos objetivo.
- Los datos de entrenamiento son en ingles (Open-PerfectBlend con respuestas de Qwen3-4B), por lo que el rendimiento en otros idiomas no esta garantizado.
- Los benchmarks publicados son de velocidad y aceptacion, no de calidad; la verificacion sin perdida garantiza la distribucion del objetivo, pero no se han publicado evaluaciones de precision propias.
- Las mediciones se limitan a una H100 con batch 1 y a las versiones concretas de vLLM 0.34 y SGLang 0.5.22; el rendimiento en otro hardware o versiones no esta documentado.
- La cabeza DSpruce se distribuye en fp32 y debe mantenerse en la subcarpeta dspruce/ para no interferir con la carga del backbone en vLLM y SGLang.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar NOTICE_DFLASH.txt para los ficheros heredados del borrador base, cuyo origen y licencia no se detallan en la informacion disponible.
- Riesgo de alucinacion: heredado del modelo objetivo, ya que la verificacion reproduce su distribucion exacta.

## Enlaces

- Hugging Face: https://huggingface.co/pyflck/DSpruce-Qwen3-4B
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-4B
- Borrador base: https://huggingface.co/z-lab/Qwen3-4B-DFlash-b16
- Codigo: https://github.com/Piyo-fluck/DSpruce
- Dataset: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Paper: enlace arXiv no disponible en la informacion proporcionada
