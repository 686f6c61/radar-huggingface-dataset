# wallawalla47/Ornith-1.5-122B-UNCENSORED-NVFP4-Infernix

## Resumen

Ornith-1.5-122B-UNCENSORED-NVFP4-Infernix es un artefacto de inferencia empaquetado por wallawalla47 para el motor Infernix, un runtime en C++/CUDA orientado a ejecutar modelos de gran tamano en una unica GPU de consumo. El modelo subyacente es ornith-ai/Ornith-1.5-122B, un transformer MoE con la geometria de Qwen3.5-122B-A10B (48 capas, hidden size 3072, 256 expertos enrutados por capa con top-8), exportado en NVFP4 por dealignai y posteriormente reempaquetado en el formato propietario `.infernix`.

La particularidad de este artefacto no es el modelo en si, sino el sistema de despliegue: los 12.288 expertos enrutados (60,75 GiB) residen en RAM del host anclada, mientras una cache en VRAM mantiene los expertos calientes y la CPU calcula parte de los fallos de cache mientras la GPU lee el resto por PCIe. Esto permite servir un modelo de 122B en una RTX 5090 de 32 GB, algo imposible con vLLM o llama.cpp convencionales.

El modelo es una build con el rechazo eliminado (abliteration) y capacidades multimodales (image-text-to-text). El artefacto incluye ademas el drafter MTP, el drafter DFlash2 de Inco AI, la torre de vision y una cabeza de propuesta Q4 para decodificacion especulativa. La licencia declarada es MIT, aunque el drafter DFlash2 se distribuye bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3_5MoeForCausalLM), 48 capas, hidden size 3072 |
| Parametros totales | 122B (aproximado por nomenclatura; no confirmado en la model card) |
| Parametros activos | 10B (geometria A10B, top-8 de 256 expertos) |
| Longitud de contexto | 262.144 tokens (configuracion de servidor recomendada); 32.768 tokens de KV en VRAM al arranque |
| Tipos de cuantizacion | NVFP4 (expertos), FP8 E4M3 (proyecciones de atencion, GDN, output, shared experts, head), Q4 y Q8 (drafters), Q4 (cabeza de propuesta) |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo); Apache-2.0 (drafter DFlash2) |
| Formato de pesos | `.infernix` (tres partes: 32 GB + 32 GB + 11,86 GB); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas, hidden size 3072 y 256 expertos enrutados por capa con activacion top-8, lo que da 12.288 expertos totales. Incorpora atencion con proyecciones cuantizadas en FP8 E4M3 con una escala FP32 por fila, capas GDN (presumiblemente Gated DeltaNet u otro mecanismo de atencion lineal), expertos compartidos y una torre de vision para entrada image-text-to-text. El checkpoint original cuantiza activaciones por token en tiempo de ejecucion (`FP8_PER_CHANNEL_PER_TOKEN`); Infernix ejecuta atencion y GDN con activaciones de 8 bits en prefill y 16 bits en decode.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO. La model card no documenta el proceso de entrenamiento del modelo original, solo el proceso de conversion y cuantizacion. La innovacion tecnica destacable es el sistema de ejecucion: cache de expertos en VRAM con fallback a RAM del host y a SSD, decodificacion especulativa con MTP (dos drafts por ronda, verificados solo cuando el drafter tiene confianza suficiente) y un drafter alternativo DFlash2. La conversion se verifico bit-exacta contra el checkpoint para los 12.288 expertos y 1.322 tensores.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y modos de pensamiento (thinking modes), con sampling recomendado de temperatura 0,6, top-p 0,95, top-k 20, min-p 0 y presence penalty 0 en ambos modos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision integrada.
- Generacion de codigo y matematicas (capacidad inferida de la familia Qwen3.5; no confirmada explicitamente en la model card).
- Decodificacion especulativa con MTP y con DFlash2 para acelerar la generacion.
- Sin rechazo (refusal-removed): responde a peticiones que el modelo base rechaza, incluidas potencialmente daninas.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un modelo de 122B en una sola GPU de consumo: el caso de uso principal del artefacto es ejecutar un MoE grande en una RTX 5090 aprovechando los 70 GiB de RAM del host como almacen de expertos, sin necesidad de un cluster multi-GPU.
- Servicio de chat con contexto largo: el servidor Infernix con `--max-context 262144` y KV en INT8 permite conversaciones de hasta 262.000 tokens, adecuado para analisis de documentos extensos o bases de codigo completas.
- Analisis de imagenes con descripcion textual: la torre de vision integrada permite tareas image-text-to-text como captioning, VQA o extraccion de informacion de capturas y diagramas.
- Investigacion sobre abliteration y seguridad: al ser una build sin rechazo, sirve para estudiar el comportamiento de modelos con las capas de rechazo eliminadas y para evaluar la eficacia de los filtros de seguridad externos.
- Prototipado de agentes conversacionales sin restricciones de contenido: util para entornos de investigacion donde se necesita estudiar respuestas del modelo a prompts que el base rechaza, siempre con controles de seguridad propios.
- Benchmarking de motores de inferencia: el artefacto permite comparar el rendimiento de Infernix frente a otras soluciones (llama.cpp, vLLM) en el mismo hardware, gracias a las metricas de velocidad publicadas y al modo `--reproducible` bit-exacto.
- Generacion de codigo asistida en local: con contexto largo y modo thinking, puede integrarse en editores o pipelines de CI/CD para revision y generacion de codigo, aunque la ausencia de datos de benchmarks impide garantizar su calidad frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye datos de velocidad en hardware concreto:

| Carga de trabajo | Velocidad |
|---|---|
| Decode, prompts de 1.280 tokens, greedy, sin especulacion | no disponible (la tabla aparece truncada en la informacion) |
| Decode con `--spec mtp --draft-tokens auto` | +18 % en greedy, +7,5 % con el sampling de la model card (respecto a sin especulacion) |

Hardware de referencia: RTX 5090, i9-13900K, 96 GB DDR5, PCIe 5.0 x8, una peticion, KV INT8, cache de expertos vacia al inicio.

## Requisitos de hardware

- GPU: RTX 5090 (32 GB, `sm_120a`) o cualquier GPU Blackwell con 32 GB. No es compatible con GPUs anteriores a Blackwell por el uso de NVFP4.
- RAM del host: aproximadamente 70 GiB libres para el modo todo-en-RAM. Con menos, el ledger de RAM conserva los expertos que caben y lee el resto del artefacto (nivel SSD); `--expert-ram-mib` ajusta el reparto. Windows limita la memoria page-locked al 80 % de la RAM.
- Disco: aproximadamente 76 GB para el artefacto completo (tres partes `.infernix`).
- VRAM: no se especifica un minimo exacto; la cache de expertos y el KV (32.768 tokens al arranque) comparten los 32 GB. El KV puede usar INT8.
- Despliegue: exclusivamente mediante el motor Infernix (build de `main` en o despues del commit `20e3229a`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se publican los incrementos relativos de la decodificacion especulativa (+18 % greedy, +7,5 % con sampling); no hay cifras absolutas de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-122B-UNCENSORED-NVFP4-Infernix | 122B totales, 10B activos | 262.144 | MIT | Infernix (RTX 5090) | Build sin rechazo, multimodal, formato propietario |
| ornith-ai/Ornith-1.5-122B | 122B totales, 10B activos | no disponible | no disponible | requiere hardware multi-GPU o cuantizacion | Modelo base original, con rechazo |
| dealignai/Ornith-1.5-122B-UNCENSORED-NVFP4 | 122B totales, 10B activos | no disponible | no disponible | NVFP4, presumiblemente multi-GPU | Export NVFP4 sin rechazo del que deriva este artefacto |
| Qwen3.5-122B-A10B | 122B totales, 10B activos | no disponible | no disponible | vLLM, TGI, llama.cpp (segun soporte) | Arquitectura de referencia de la que deriva Ornith |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin rechazo: responde a peticiones que el modelo base rechaza, incluidas potencialmente daninas. No debe desplegarse a usuarios finales sin controles de seguridad propios.
- El propio autor advierte que el artefacto, la receta de conversion, el motor y buena parte de la model card fueron generados con IA (principalmente Claude Opus 5.5) y que es trabajo de hobby, probablemente incompleto o inexacto.
- Formato propietario `.infernix`: no es compatible con el ecosistema estandar (safetensors, GGUF). Solo funciona con el motor Infernix, lo que limita la portabilidad y la integracion con herramientas existentes.
- Requiere hardware Blackwell (RTX 5090 o superior) y aproximadamente 70 GiB de RAM del host; no cabe en GPUs de consumo anteriores ni en configuraciones con poca RAM.
- La licencia MIT se declara para el modelo, pero el drafter DFlash2 se distribuye bajo Apache-2.0 con atribucion; conviene revisar ambas antes de uso comercial.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de 122B sin benchmarks publicados, no hay evidencia de su fiabilidad en tareas factuales.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- La tabla de velocidades de la model card aparece truncada en la informacion proporcionada; no hay cifras absolutas de throughput.
- El checkpoint original cuantiza activaciones por token; Infernix usa 8 bits en prefill y 16 bits en decode, lo que puede introducir diferencias numericas respecto al modelo original en modo no reproducible.

## Enlaces

- Hugging Face: https://huggingface.co/wallawalla47/Ornith-1.5-122B-UNCENSORED-NVFP4-Infernix
- Modelo base (export NVFP4 sin rechazo): https://huggingface.co/dealignai/Ornith-1.5-122B-UNCENSORED-NVFP4
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Licencia del modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-122B/blob/main/LICENSE
- Drafter DFlash2: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Motor Infernix: https://github.com/Wallawalla47/Infernix
