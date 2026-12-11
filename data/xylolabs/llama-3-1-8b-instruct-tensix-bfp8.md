# Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tensix-BFP8 es una versión cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y optimizada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). El modelo conserva la arquitectura original de Llama 3.1 (transformer decoder-only denso de 8.030.261.248 parámetros) pero redistribuye los pesos en formatos de coma flotante por bloques (block floating point), concretamente bfloat8_b y bfloat4_b, que son los formatos nativos que las unidades Tensix procesan de forma eficiente.

La relevancia de esta ficha radica en que no se trata de una cuantización genérica para GPU, sino de un empaquetado orientado al ecosistema de software de Tenstorrent (tt-metal, ttnn, tt-forge, tt-transformers). El repositorio ofrece cuatro carpetas: BFP4 y BFP8, cada una en variante "grid" y "packed" (almacenada como tiles Tensix). El modelo base mantiene la licencia Llama 3.1 y el contexto original de 128.000 tokens, y está pensado para despliegues de inferencia de texto en hardware Tensix más que en GPUs convencionales.

El modelo resuelve el problema de llevar un LLM de 8B a NPUs con un coste de precisión medido y documentado: la variante BFP8 presenta una divergencia media de KL de 0,00085 frente a BF16, mientras que BFP4 sube a 0,02282, lo que permite elegir el compromiso entre tamaño (9,5 GB frente a 7,1 GB empaquetados) y fidelidad numérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1; no se indica modificación en la model card) |
| Tipos de cuantizacion | bfloat8_b (BFP8), bfloat4_b (BFP4), bf16 para capas residuales |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de Llama-3.1-8B-Instruct: un transformer decoder-only denso con atención por cabezas agrupadas (GQA), normalización RMSNorm y activación SwiGLU en las capas MLP. Xylolabs no ha reentrenado el modelo; aplica una cuantización post-entrenamiento basada en block floating point, un esquema en el que bloques de valores comparten un exponente y cada elemento conserva una mantisa reducida. En la carpeta BFP8 se cuantizan atención y MLP a bfloat8_b dejando el resto en bf16; en BFP4, las proyecciones gate/up del MLP pasan a bfloat4_b, mientras atención, down_proj y la cabeza LM quedan en bfloat8_b.

La innovación técnica principal es el empaquetado en tiles Tensix (variantes "packed"), que almacena los pesos como bytes de tile nativos que cargan directamente con tensix-runner (commit 1cd8d64 o posterior) y con tt-transformers sobre tt-metal v0.81.1 usando `--use_hf_rope`. El autor documenta que los valores empaquetados son idénticos a los de la carpeta grid salvo por el signo del cero (-0.0 se carga como +0.0). La fidelidad se mide con divergencia KL sobre 16.056 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se documentan datos de entrenamiento adicionales, RLHF ni DPO propios, ya que se trata de una conversión de pesos.

## Capacidades

- Generación de texto conversacional y completado de instrucciones, heredadas del ajuste instructivo de Llama 3.1.
- Razonamiento multi-paso y respuesta a instrucciones complejas en los ocho idiomas declarados.
- Generación de código y matemáticas a nivel del modelo base de 8B.
- Soporte de tool calling y function calling según el formato de chat de Llama 3.1 (no se documenta un formato propio en esta conversión).
- Capacidades multilingües limitadas al conjunto declarado: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Ejecución nativa en NPUs Tenstorrent Tensix mediante ttnn y tt-transformers, con formatos bfloat8_b y bfloat4_b.
- Carga también en transformers estándar (dtype bfloat16, device_map auto) para validación en GPU/CPU.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: despliegue del modelo en NPUs Tensix usando tt-transformers y tt-metal v0.81.1, aprovechando las carpetas packed para carga directa en DRAM del dispositivo sin conversión previa.
- Servicio de chat con contexto largo: al conservar los 128.000 tokens de contexto de Llama 3.1, permite conversaciones multi-turno y análisis de documentos extensos en inglés y en los idiomas declarados.
- Evaluación de precisión de cuantización: la carpeta BFP8, con KL media de 0,00085 frente a BF16, sirve como referencia para medir el impacto de block floating point en pipelines de inferencia propios.
- Prototipado en entornos con restricciones de memoria: la variante BFP4 empaquetada ocupa 7,163 GB, lo que facilita desplegar el modelo en configuraciones Tensix con DRAM limitada a cambio de una KL media de 0,02282.
- Generación de código asistida: integrable en asistentes de desarrollo que necesiten un modelo de 8B con tool calling, ejecutado sobre infraestructura Tensix en lugar de GPU.
- Investigación en formatos numéricos: el repositorio incluye scripts pack_tensix.py y verify_grid.py que permiten reproducir el empaquetado y verificar tensor a tensor la equivalencia entre carpetas grid y packed.
- Validación cruzada en GPU: cargar la carpeta bfp8 con transformers en bfloat16 para comparar salidas frente a la ejecución en Tensix antes de migrar a producción.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 (bfp4/) | MLP gate/up bfloat4_b; atención, MLP down y LM head bfloat8_b; resto bf16 | 7,146 | 0,02282 |
| Xylolabs BFP4 packed (bfp4-packed/) | Igual que bfp4/, almacenado como tiles Tensix | 7,163 | 0,02282 |
| Xylolabs BFP8 (bfp8/) | Atención y MLP bfloat8_b; resto bf16 | 9,517 | 0,00085 |
| Xylolabs BFP8 packed (bfp8-packed/) | Igual que bfp8/, almacenado como tiles Tensix | 9,535 | 0,00085 |

La KL se calcula sobre 16.056 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; el autor remite a BENCHMARKS.md del repositorio para comparativas con modelos rivales.

## Requisitos de hardware

- VRAM/DRAM estimada: la variante BFP8 empaquetada ocupa 9,535 GB y la BFP4 empaquetada 7,163 GB, más el espacio de caché KV y activaciones para el contexto utilizado.
- Hardware objetivo: NPUs Tenstorrent Tensix, con tt-metal v0.81.1 y tt-transformers; el autor indica `--use_hf_rope` y una configuración de precisión concreta (ff1_3, ff2, wqkv, wo y kv_cache en bfp8, activación mixta).
- Compatibilidad con GPU de consumo: no es el destino previsto; la carga en transformers con dtype bfloat16 requiere memoria suficiente para los pesos en bf16 (aproximadamente 16 GB), por lo que encajaría en GPUs de 24 GB o más, aunque sin las ventajas de los formatos Tensix.
- Despliegue: tensix-runner (1cd8d64 o posterior) para las carpetas packed; tt-transformers sobre tt-metal para ejecución en Tensix; transformers estándar para validación.
- Latencia y throughput: no disponibles en la información proporcionada; el repositorio incluye una demo de rendimiento batch-1 (`simple_text_demo.py -k "performance and batch-1"`) para medirlos en el dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-Tensix-BFP8 | 8,03B | 128.000 | BFP4/BFP8 Tensix | llama3.1 | Hugging Face (288 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128.000 | bf16/fp16 | llama3.1 | Hugging Face (oficial) |
| Cuantizaciones GGUF Q4_K_M de Llama-3.1-8B-Instruct | 8,03B | 128.000 | Q4_K_M (referencia de KL del autor) | llama3.1 | Múltiples repositorios comunitarios |
| Otras conversiones para NPUs (por ejemplo, para otros aceleradores) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas Tensix no está disponible en la información proporcionada; el autor usa Q4_K_M como referencia de tolerancia de KL (límite de 1,5 veces su KL media).

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media de KL de 0,02282 frente a BF16, unas 27 veces mayor que la de BFP8 (0,00085); puede degradar tareas sensibles a la precisión numérica.
- El modelo está pensado para NPUs Tensix; en GPU o CPU pierde la ventaja de los formatos bfloat8_b y bfloat4_b y requiere cargar los pesos en bf16.
- Riesgo de alucinación inherente al modelo base Llama 3.1 de 8B; la cuantización puede amplificarlo en la variante BFP4.
- Idiomas soportados limitados a los ocho declarados; no se garantiza un rendimiento uniforme fuera de ellos.
- La licencia llama3.1 impone condiciones de uso comercial y de atribución ("Built with Llama"); es necesario revisar los términos de Meta antes de desplegar en producción.
- La ejecución en Tensix exige versiones concretas de software (tt-metal v0.81.1, tensix-runner 1cd8d64 o posterior) y una configuración de precisión específica; desviarse de ellas puede invalidar las métricas de KL publicadas.
- Las métricas de fidelidad se limitan a inglés y coreano; no se documenta la KL para el resto de idiomas declarados.
- El repositorio tiene un tamaño de 45,6 GB porque incluye las cuatro carpetas; conviene descargar solo la variante necesaria con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- tt-metal v0.81.1: https://github.com/tenstorrent/tt-metal
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia Llama 3.1: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
