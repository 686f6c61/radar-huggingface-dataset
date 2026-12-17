# pyflck/DSpruce-Qwen3-8B

## Resumen

DSpruce-Qwen3-8B es un modelo borrador (draft model) para decodificacion especulativa sobre el modelo objetivo Qwen3-8B en modo no-thinking. Lo desarrolla el usuario pyflck y se apoya en el backbone DFlash de 5 capas de z-lab/Qwen3-8B-DFlash-b16, al que anade una cabeza recurrente con compuerta (gated recurrent head) que corrige los logits de un shortlist de M = 128 tokens por posicion borradorada.

La innovacion principal es que la distribucion de borrador se mantiene exacta sobre todo el vocabulario: el maximo fuera del shortlist y el log-sum-exp se calculan una sola vez en paralelo, de modo que cada paso serial cuesta O(Mr) con independencia del tamano del vocabulario. Una unica pasada del backbone se comparte entre todas las ramas de un arbol de borradorado, y solo el estado de la cabeza (r = 256) se ramifica, por lo que el mismo checkpoint sirve tanto para cadenas como para arboles.

Es relevante porque la verificacion es sin perdidas: la salida sigue exactamente la distribucion del modelo objetivo y, a temperatura 0, coincide token a token con su salida greedy. En los benchmarks publicados por el autor, DSpruce alcanza hasta 11,41x de aceleracion sobre decodificacion autorregresiva en Transformers y 7,15x en vLLM 0.34, por encima de DFlash, DDTree, DARTree y MFD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador paralelo DFlash (backbone de 5 capas) mas cabeza recurrente con compuerta DSpruce; modelo auxiliar de decodificacion especulativa |
| Parametros totales | Backbone: 1049 M (bf16); cabeza: 41,3 M (fp32); metadatos del Hub: 1.048.626.432 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo objetivo Qwen3-8B; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (pesos en bf16 para el backbone y fp32 para la cabeza; la model card menciona uso de borrador en bf16 o FP8 en SGLang) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors para el backbone; dspruce/dspruce_head.safetensors para la cabeza), con codigo Python propio (custom_code) |

Datos adicionales de la model card: horizonte de borradorado K = 31 (tamano de bloque 32); estado de la cabeza r = 256 y shortlist M = 128; la LM head es la del propio modelo objetivo; las caracteristicas de entrada son los estados ocultos de las capas 1, 9, 17, 25 y 33 de Qwen3-8B.

## Arquitectura y entrenamiento

DSpruce es un borrador de decodificacion especulativa que combina un backbone DFlash de 5 capas (el de z-lab/Qwen3-8B-DFlash-b16) con una cabeza recurrente con compuerta. La cabeza corrige unicamente los logits del shortlist top-M de cada posicion borradorada y deja intactos el resto de logits, calculando en paralelo el maximo fuera del shortlist y el log-sum-exp para que la distribucion de borrador sea exacta sobre todo el vocabulario con coste serial O(Mr). El backbone se ejecuta una vez por arbol de borradorado y solo el estado de la cabeza (r = 256) se bifurca por rama, lo que permite usar el mismo checkpoint para cadenas (DSpruce chain) y para arboles (DSpruce). La verificacion es sin perdidas: la salida reproduce la distribucion del objetivo y a T = 0 coincide con su salida greedy token a token.

El entrenamiento parte de prompts de Open-PerfectBlend (mlabonne/open-perfectblend), usando el primer turno del usuario, con respuestas regeneradas por Qwen3-8B en modo no-thinking mediante vLLM y temperatura 0. La model card indica que el backbone es el resultado de un entrenamiento conjunto (joint training) con la cabeza. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto acelerada como borrador de decodificacion especulativa para Qwen3-8B en modo no-thinking.
- Borradorado en cadena (DSpruce chain) y en arbol (DSpruce, con presupuesto configurable de nodos; por defecto beam 8 y 256 nodos en el ejemplo).
- Verificacion sin perdidas: la salida final sigue exactamente la distribucion del modelo objetivo.
- Coincidencia exacta con la salida greedy del objetivo a temperatura 0.
- Compatibilidad con vLLM y SGLang como drafter DFlash, y con Hugging Face Transformers mediante el codigo del repositorio.
- Soporte de decodificacion a temperatura 0 y a temperatura 1 en los benchmarks publicados.
- No genera texto por si solo: requiere el modelo objetivo Qwen3-8B y el codigo de DSpruce.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo thinking propios; esas capacidades dependen del modelo objetivo.

## Casos de uso

- Servicio de inferencia de baja concurrencia con Qwen3-8B: en SGLang con concurrencia c = 1, DSpruce logra 6,36x de aceleracion sobre decodificacion autorregresiva incluyendo el prefill de nuevas peticiones, lo que lo hace adecuado para despliegues interactivos con pocas peticiones simultaneas.
- Generacion de codigo y matematicas en modo no-thinking: los benchmarks del autor incluyen HumanEval, MBPP, LiveCodeBench, GSM8K, MATH-500 y AIME25, donde el borrador mantiene una longitud media de aceptacion de 11,74 a T = 0 en Transformers, reduciendo la latencia en tareas de razonamiento y codigo.
- Despliegue en vLLM con CUDA graphs: con 64 nodos de arbol alcanza 7,15x a T = 0 y 5,46x a T = 1 sobre una AR de 120 tok/s en H100, adecuado para APIs de texto que ya sirven Qwen3-8B en vLLM 0.34.
- Evaluacion de tecnicas de decodificacion especulativa: el checkpoint permite reproducir las comparativas del paper frente a EAGLE-3, DSpark, DFlash, DDTree, DARTree y MFD con el mismo hardware y protocolo.
- Investigacion sobre borradorado en arbol: el parametro --budget del ejemplo permite variar el numero de nodos del arbol (por ejemplo, 64, 128 o 256) para estudiar el compromiso entre coste de borradorado y longitud de aceptacion.
- Aceleracion de pipelines de generacion por lotes pequenos (batch size 1): los resultados publicados se miden con batch 1 en una H100, escenario tipico de asistentes personales o herramientas CLI que invocan el modelo de forma secuencial.
- Integracion en SGLang con borrador en FP8: la model card reporta resultados de closed-loop serving con borrador en bf16 o FP8, util para reducir el coste de memoria del borrador en servidores con concurrencia moderada (c = 2 a 8).

## Benchmarks y rendimiento

Los datos publicados son medias de 8 benchmarks (GSM8K, MATH-500, AIME25, HumanEval, MBPP, LiveCodeBench, MT-Bench y Alpaca). Cada celda muestra la aceleracion sobre decodificacion autorregresiva (AR) y, entre parentesis, la longitud media de aceptacion tau. Configuracion: batch size 1, una NVIDIA H100, modo no-thinking, maximo 2048 tokens nuevos.

Hugging Face Transformers (velocidad de decodificacion, prefill excluido):

| Metodo | Presupuesto | T = 0 | T = 1 |
|---|---|---|---|
| DFlash | cadena | 4,34x (5,83) | 3,44x (4,61) |
| Domino | cadena | 4,88x (6,78) | 3,58x (4,98) |
| DDTree | 256 | 6,08x (8,31) | 5,14x (7,10) |
| DARTree | 64 | 6,35x (9,56) | 4,90x (7,32) |
| MFD | 256 | 7,20x (10,07) | 5,87x (8,27) |
| DSpruce (chain) | cadena | 7,27x (7,52) | 5,34x (5,50) |
| DSpruce | 128 | 11,41x (11,74) | 8,70x (8,91) |

vLLM 0.34 (CUDA graphs, prefill incluido, AR 120 tok/s):

| Metodo | T = 0 | T = 1 |
|---|---|---|
| EAGLE-3 | 2,52x (4,47) | 2,11x (3,74) |
| DSpark (K = 7) | 4,14x (5,46) | 3,36x (4,41) |
| DFlash (K = 15) | 4,46x (5,81) | 3,54x (4,58) |
| DSpruce (chain) | 5,53x (7,60) | 3,97x (5,41) |
| DSpruce (64 nodos) | 7,15x (10,78) | 5,46x (8,35) |

SGLang 0.5.22 (velocidad de decodificacion, prefill excluido, bf16):

| Metodo | T = 0 | T = 1 |
|---|---|---|
| DFlash (16) | 4,10x (5,75) | 3,29x (4,62) |
| DDTree (63) | 4,80x (7,59) | 4,04x (6,43) |
| MFD (63) | 5,91x (9,23) | 4,68x (7,38) |
| MFD-D (63) | 5,86x (9,17) | 4,72x (7,45) |
| DSpruce (chain) (32) | 5,07x (7,49) | 3,72x (5,51) |
| DSpruce (63) | 6,53x (10,53) | 5,13x (8,36) |

SGLang closed-loop serving (320 peticiones de los 8 benchmarks, T = 0, prefill incluido, cada metodo en su mejor presupuesto):

| Metodo | c = 1 | c = 2 | c = 4 | c = 8 | c = 16 | c = 32 |
|---|---|---|---|---|---|---|
| DFlash | 4,05x | 4,03x | 3,88x | 3,59x | 3,50x | 3,00x |
| DDTree | 4,79x | 4,52x | 4,29x | 3,74x | 3,50x | 2,73x |
| MFD | 5,74x | 5,42x | 4,79x | 3,88x | 3,29x | 2,23x |
| MFD-D | 5,77x | 5,39x | 4,74x | 4,28x | 4,02x | 2,44x |
| DSpruce (chain) | 4,86x | 4,67x | 4,38x | 4,00x | 3,80x | 3,06x |
| DSpruce | 6,36x | 6,05x | 5,27x | 4,70x | 3,89x | 2,77x |

## Requisitos de hardware

- El borrador no funciona de forma autonoma: requiere cargar Qwen3-8B (modelo objetivo) junto con el backbone DFlash y la cabeza DSpruce.
- Memoria del borrador: el repo ocupa 2,3 GB; los pesos del backbone son 1049 M en bf16 (aproximadamente 2,1 GB) y la cabeza 41,3 M en fp32 (aproximadamente 165 MB).
- VRAM total estimada para inferencia: no disponible de forma explicita en la model card; depende del modelo objetivo Qwen3-8B (8B parametros), su cuantizacion y el motor de inferencia. La model card menciona uso de borrador en bf16 o FP8 en SGLang, lo que reduce el coste de memoria del borrador.
- GPU recomendadas: los benchmarks publicados se ejecutaron en una NVIDIA H100. No se publican resultados en A100, RTX 4090 ni otras GPU.
- Encaje en GPU de consumo: no disponible; la model card no reporta pruebas en GPU de consumo.
- Opciones de despliegue: Hugging Face Transformers (ejemplo con batch 1 y decodificador residente en GPU), vLLM 0.34 y SGLang 0.5.22. En vLLM y SGLang el backbone se carga como drafter DFlash; la cabeza se situa en la subcarpeta dspruce/ para que esos motores solo carguen el backbone.
- Latencia y throughput: no se publican valores absolutos de latencia; si se indica una AR de referencia de 120 tok/s en vLLM 0.34 en H100, sobre la que se calculan las aceleraciones de la tabla anterior.

## Comparativa con modelos similares

Comparativa con otros borradores de decodificacion especulativa para Qwen3-8B, segun los resultados publicados en la model card (Transformers, T = 0, batch 1, H100):

| Modelo | Tipo | Presupuesto | Aceleracion (T = 0) | tau | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DSpruce (este modelo) | Borrador con cabeza recurrente | 128 nodos | 11,41x | 11,74 | Apache 2.0 | Hugging Face (pyflck/DSpruce-Qwen3-8B) |
| DFlash | Borrador paralelo | cadena | 4,34x | 5,83 | No disponible | z-lab/Qwen3-8B-DFlash-b16 |
| MFD | Borrador en arbol | 256 nodos | 7,20x | 10,07 | No disponible | Checkpoint publicado por sus autores |
| DARTree | Borrador en arbol | 64 nodos | 6,35x | 9,56 | No disponible | Checkpoint publicado por sus autores |
| DDTree | Borrador en arbol | 256 nodos | 6,08x | 8,31 | No disponible | Checkpoint publicado por sus autores |
| EAGLE-3 | Borrador | no disponible | 2,52x (vLLM 0.34) | 4,47 | No disponible | Checkpoint publicado por sus autores |

En vLLM 0.34, DSpruce (64 nodos) alcanza 7,15x frente a 4,46x de DFlash (K = 15), 4,14x de DSpark (K = 7) y 2,52x de EAGLE-3. En SGLang 0.5.22, DSpruce (63) obtiene 6,53x frente a 5,91x de MFD (63) y 4,10x de DFlash (16). Las licencias y condiciones de los modelos comparados no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo borrador: no genera texto por si solo y necesita el modelo objetivo Qwen3-8B y el codigo de DSpruce (repositorio de GitHub).
- Solo cubre el modo no-thinking de Qwen3-8B; no se reportan resultados en modo thinking.
- Idioma: la model card declara unicamente ingles (en); no hay datos sobre otros idiomas.
- Longitud de contexto: no se especifica; depende del modelo objetivo.
- Riesgo de alucinacion: al ser un borrador con verificacion sin perdidas, la salida final sigue la distribucion del objetivo; el riesgo de alucinacion es el de Qwen3-8B, no el del borrador.
- En closed-loop serving con SGLang, la ventaja de DSpruce se reduce al aumentar la concurrencia: 6,36x a c = 1, 4,70x a c = 8 y 2,77x a c = 32, donde MFD-D alcanza 4,02x a c = 16 y DSpruce (chain) 3,06x a c = 32.
- Los benchmarks publicados usan batch size 1 en una H100; no hay datos de rendimiento en otros tamaños de lote, GPU o cuantizaciones del objetivo.
- El repo incluye codigo Python propio (custom_code) y la carga en vLLM y SGLang depende de scripts externos del repositorio; la cabeza debe permanecer en la subcarpeta dspruce/ para que los motores carguen solo el backbone.
- La model card no detalla sesgos conocidos del borrador ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/pyflck/DSpruce-Qwen3-8B
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-8B
- Borrador base DFlash: https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Codigo: https://github.com/Piyo-fluck/DSpruce
- Paper: enlace arXiv no disponible en la informacion proporcionada
