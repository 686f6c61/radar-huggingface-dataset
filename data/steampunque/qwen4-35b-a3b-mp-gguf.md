# steampunque/Qwen4-35B-A3B-MP-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura híbrida con mezcla de expertos (MoE) desarrollado por Qwen (Alibaba). Este repositorio concreto, publicado por el usuario steampunque, contiene una cuantización GGUF de precisión mixta por capas (denominada Q4_E_H) del modelo original, diseñada específicamente para ejecutarse completamente descargada en GPU con 24 GB de VRAM, dejando margen para la torre de visión y el contexto. El modelo base combina atención con mecanismos de espacio de estados (SSM), lo que permite una ventana de contexto máxima de 1.048.576 tokens sin recurrir a técnicas de escalado tipo YARN.

La cuantización emplea distintos niveles (Q4_K, Q5_K, Q6_K) según la capa, con un mínimo de Q4_K, e incluye una capa MTP (multi-token prediction) de aproximadamente 0,5B parámetros y un tensor de embeddings por capa de unos 20B parámetros (unos 10 GB) cuantizado en Q4_0. Aunque el nombre comercial indica "35B-A3B" (35B totales, 3B activos), los pesos en safetensors del modelo base suman 56.376.690.560 parámetros reales, diferencia atribuible a los tensores de embeddings y MTP.

El modelo es relevante por tres motivos: su contexto de más de un millón de tokens, su capacidad de visión integrada mediante un proyector multimodal (mmproj incluido en el repo) y su rendimiento reportado en generación de código, donde el autor lo sitúa entre los mejores modelos abiertos que ha evaluado. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE) y capas SSM |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base); nombre comercial 35B |
| Parametros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens (sin YARN) |
| Tipos de cuantizacion | Q4_E_H (precisión mixta por capas: Q4_K, Q5_K, Q6_K, embeddings Q4_0, salida Q6_K) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención con capas SSM (state space model), según se deduce de la definición de tipos de capa del script de cuantización (`attn_q`, `attn_k`, `attn_v`, `attn_o`, `ssm`, `ffn`, `ffn_g`, `ffn_u`, `ffn_d`). Es un modelo MoE con aproximadamente 3B parámetros activos por token, lo que permite una generación rápida incluso con descarga parcial de expertos a CPU. El modelo ha sido entrenado con RL (según la model card, "moe RL model") e incluye una capa MTP (multi-token prediction) de unos 0,5B parámetros.

La cuantización de steampunque aplica una definición extendida de capas (Q4_E_H) que asigna niveles de cuantización distintos a cada una de las 41 capas del modelo, optimizada para lograr una tasa de éxito prácticamente del 100% en un conjunto curado de prompts de razonamiento con muestreo greedy determinista. El tamaño resultante es de 33,6e9 bytes (frente a los 32,9e9 del Q4_K_M estándar de ggml.org), con una perplejidad de 7,5. El tensor de embeddings por capa de ~20B parámetros se cuantiza en Q4_0 y debe cargarse en RAM para un buen rendimiento de generación (se recomienda `--lazy-mode off` y 48 GB de RAM de sistema).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) que el modelo activa o desactiva según el prompt.
- Generación de código: el autor reporta programas de alta calidad en todas las pruebas realizadas, situándolo posiblemente como el mejor modelo abierto en esta tarea según su evaluación.
- Visión: procesa imágenes y texto mediante el proyector multimodal (mmproj incluido), con resultados correctos en identificación de aves y resumen de texto escaneado.
- Contexto ultralargo de hasta 1.048.576 tokens sin YARN.
- Capacidad de decidir autónomamente si rellenar el bloque de pensamiento o no.
- Soporte de MTP (multi-token prediction) en versiones de llama.cpp compatibles, aunque la capa MTP no ha sido evaluada por el autor.
- Multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con más de un millón de tokens de contexto, el modelo puede procesar libros completos, expedientes legales o bases de código enteras en una sola pasada sin fragmentación, lo que elimina la pérdida de información entre trozos.
- Generación de código en producción: el autor reporta alta calidad en programas generados; puede integrarse en pipelines de CI/CD para generación de tests, refactorización o documentación de código, aprovechando su fortaleza en esta tarea.
- Procesamiento de imágenes y documentos escaneados: gracias al proyector multimodal, puede resumir el contenido de imágenes de texto, identificar objetos (evaluado con identificación de aves) y extraer información de capturas o escaneos.
- Razonamiento con control de coste: al ser un MoE de 3B activos, permite ejecutar tareas de razonamiento complejo con descarga de expertos a CPU, obteniendo unos 30 tokens por segundo en un 4070 + 9900K, adecuado para asistentes interactivos en hardware de gama media.
- Despliegue en estación de trabajo con 24 GB de VRAM: la cuantización está dimensionada para caber completamente en una GPU de 24 GB (por ejemplo, RTX 4090) junto con la torre de visión y contexto, lo que permite un asistente local multimodal sin dependencia de la nube.
- Atención al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales de conversación muy extensos o inyectar bases de conocimiento completas en el prompt sin recuperación externa.
- Evaluación de razonamiento con modo think controlado: la posibilidad de inyectar tokens de inicio y fin de pensamiento permite forzar o suprimir el bloque de razonamiento, útil para pipelines que requieren respuestas deterministas o de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor remite a un space de Hugging Face para futuros benchmarks de matemáticas y visión (https://huggingface.co/spaces/steampunque/benchlm).

Datos de rendimiento de generación reportados por el autor con la cuantización Q4_E_H:

| Configuración | Cuantización QKV | Contexto (NKV) | Generación (tps) |
|---|---|---|---|
| 4070 + 9900K con descarga de expertos a CPU | F16 | 360k+ | 30 |
| 4070 + 9900K con descarga de expertos a CPU | Q8_0 | 600k+ | 29 |
| 2x4070 (RPC) | F16 | no disponible | no disponible |
| 2x4070 (RPC) + torre de visión | F16 | no disponible | no disponible |
| 2x4070 (RPC) | Q8_0 | no disponible | no disponible |

Comparativa de cuantizaciones:

| Cuantización | Tamaño (bytes) | Perplejidad | Comentario |
|---|---|---|---|
| Q4_K_M | 32,9e9 | no disponible | Cuantización estándar de ggml.org |
| Q4_E_H | 33,6e9 | 7,5 | Precisión mixta por capas, embeddings Q4_0, salida Q6_K, incluye MTP de ~0,5B |

## Requisitos de hardware

- VRAM para inferencia: la cuantización Q4_E_H está dimensionada para caber completamente descargada en 24 GB de VRAM, con margen para la torre de visión y el contexto.
- RAM de sistema: se recomienda 48 GB para mapear el modelo sin estrés, debido al tensor de embeddings por capa de ~20B parámetros (~10 GB). El autor sugiere que podría funcionar con 32 GB de RAM y una GPU pequeña de 8-12 GB, aunque no lo ha probado.
- GPU recomendadas: RTX 4090 (24 GB) para descarga completa; RTX 4070 (12 GB) o 2x4070 con RPC para descarga parcial de expertos a CPU.
- Cabe en GPU de consumo: sí, con la configuración adecuada (24 GB para descarga total; 12 GB con descarga de expertos a CPU).
- Opciones de despliegue: llama.cpp (versión que soporte el modelo, con `--lazy-mode off` para cargar embeddings en RAM), servidor compatible con endpoints. Configuración de descarga parcial: `-ot exps=CPU -ngl 99`.
- Throughput estimado: 30 tps con F16 y 360k+ de contexto en 4070 + 9900K; 29 tps con Q8_0 y 600k+ de contexto. La decodificación especulativa directa no es viable debido al esquema de atención del modelo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada. La model card menciona Qwen3.5 y Qwen3.6 como modelos que dependen de YARN para contexto largo, mientras que Qwen4-35B-A3B alcanza 1.048.576 tokens sin YARN, pero no se ofrecen cifras comparativas de rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, Q4_E_H) | 56,4B totales / 3B activos | 1.048.576 | Apache 2.0 | GGUF |
| Qwen3.5 | no disponible | no disponible (requiere YARN) | no disponible | no disponible |
| Qwen3.6 | no disponible | no disponible (requiere YARN) | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de sobrepensamiento: el modelo puede entrar en bucles de razonamiento excesivo o quedarse "hablando consigo mismo" indefinidamente en prompts donde no está seguro de la respuesta. El autor recomienda inyectar tokens de inicio y fin de pensamiento para controlarlo.
- La capa MTP no ha sido evaluada; si no se usa, el modelo carga con advertencias de tensores no utilizados.
- La decodificación especulativa directa no es posible debido al esquema de atención del modelo.
- El tensor de embeddings de ~20B parámetros requiere RAM abundante; sin `--lazy-mode off` el rendimiento de generación se degrada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se ha verificado el comportamiento multilingüe.
- Tool calling y function calling: no confirmado en la información disponible.
- La evaluación de calidad (código, visión, razonamiento) proviene de pruebas informales del autor de la cuantización, no de benchmarks estandarizados reproducibles.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base original en su repositorio.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/steampunque/Qwen4-35B-A3B-MP-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Space de benchmarks del autor: https://huggingface.co/spaces/steampunque/benchlm
