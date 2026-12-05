# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 es una cuantizacion del modelo base ornith-ai/Ornith-1.5-9B, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo base, desarrollado por Ornith Team, es un transformer de 9.653 millones de parametros construido sobre la arquitectura Qwen3.5, con soporte para generacion de texto y procesamiento multimodal (la carga se realiza mediante `AutoModelForImageTextToText`). Esta version concreta aplica cuantizacion de bloque bfloat4 y bfloat8 sobre las capas sensibles, manteniendo el resto en bf16.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue para hardware alternativo a GPU. La cuantizacion BFP4 (bfloat4 empaquetado) reduce el peso de 17,91 GB en bf16 a 8,231 GB, con una divergencia media de KL de 0,0545 respecto al original, lo que la hace competitiva frente a la cuantizacion Q4_K_M de llama.cpp (5,780 GB, KL 0,0375). El objetivo es permitir inferencia en aceleradores Tensix sin depender de CUDA.

El modelo soporta ingles y coreano, licencia MIT y formato safetensors. Su ecosistema esta ligado a la herramienta tensix-bfp-gptq v0.1.0, que incluye scripts de empaquetado y verificacion para el hardware Tensix. Es una opcion de interes para quienes despliegan en infraestructura Tenstorrent o investigan cuantizacion de bloques flotantes de bajo ancho de bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (con componentes DeltaNet y atencion, segun los modulos cuantizados) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) para entradas DeltaNet, Q/K/V de atencion y MLP; bfloat8_b para salidas DeltaNet/atencion; resto bf16 |
| Idiomas soportados | en, ko |
| Licencia | MIT (modelo base); Apache 2.0 en componentes upstream de Qwen |
| Formato de pesos | safetensors (carpeta `bfp4/`), empaquetado para Tensix |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B se construye sobre la arquitectura Qwen3.5, que combina capas de atencion con modulos DeltaNet (una variante de atencion lineal/estado recurrente). La model card de esta cuantizacion identifica explicitamente que las entradas a DeltaNet, las proyecciones Q/K/V de atencion y las capas MLP se cuantizan a bfloat4_b, mientras que las salidas de DeltaNet y atencion usan bfloat8_b; el resto de pesos permanece en bf16. Esta asignacion selectiva de precision busca preservar las activaciones mas sensibles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineamiento (RLHF/DPO) del modelo base en la informacion proporcionada. La cuantizacion se realizo con la herramienta tensix-bfp-gptq v0.1.0, que incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los valores en hardware Tensix. La model card reporta una divergencia media de KL de 0,0545 frente al modelo en bf16, metrica que cuantifica la perdida de fidelidad de la distribucion de salida.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat (`apply_chat_template`) y soporte de modo thinking (etiquetas think) activable o desactivable mediante `enable_thinking`.
- Procesamiento multimodal: la carga se realiza con `AutoModelForImageTextToText`, lo que sugiere soporte de entrada imagen-texto, aunque la model card no detalla las capacidades de vision.
- Razonamiento multi-paso y modo de pensamiento configurable.
- Soporte multilingue limitado a ingles y coreano.
- Inferencia en hardware Tenstorrent Tensix mediante empaquetado especifico.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta empaquetado para NPU Tensix, por lo que se usaria en servidores con aceleradores Tenstorrent en lugar de GPU NVIDIA, ejecutando `pack_tensix.py` y `verify_grid.py` para validar los pesos antes de servir.
- Investigacion en cuantizacion de bajo ancho de bits: util para estudiar el impacto de BFP4/BFP8 selectivo en la calidad de salida, comparando la KL de 0,0545 con alternativas como Q4_K_M (0,0375).
- Generacion de texto en ingles y coreano: apropiado para aplicaciones de contenido o asistencia en esos dos idiomas, con contexto de chat multi-turno.
- Prototipado de asistentes conversacionales: la plantilla de chat y el modo thinking permiten construir dialogos con razonamiento explicito desactivable para respuestas rapidas.
- Evaluacion comparativa de hardware: sirve como banco de pruebas para medir latencia y throughput de un modelo de ~9,6B en Tensix frente a GPU.
- Educacion y experimentacion: al tener licencia MIT y scripts de verificacion, es adecuado para entornos academicos que quieran reproducir el pipeline de cuantizacion BFP.

## Benchmarks y rendimiento

La model card solo reporta metricas de fidelidad de cuantizacion, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (Tensix) | 8,231 | 0,0545 |
| bf16 (original) | 17,91 | 0 |
| Q4_K_M-imat (llama.cpp) | 5,780 | 0,0375 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos empaquetados ocupan 8,231 GB; en bf16 original 17,91 GB. Para inferencia en GPU convencional se requeriria al menos ~10-12 GB en la version cuantizada y ~20 GB en bf16, mas overhead de activaciones.
- Hardware objetivo: NPU Tenstorrent Tensix (requiere empaquetado con `pack_tensix.py`).
- GPU consumer: probablemente cabe en RTX 4090 (24 GB) en bf16 y en GPUs de 12-16 GB en la version cuantizada, aunque el formato BFP4 esta pensado para Tensix, no para CUDA.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText`; para Tensix, los scripts del repo. No se documenta soporte de vLLM, TGI, llama.cpp u Ollama para esta version concreta (existe una cuantizacion Q4_K_M separada para llama.cpp).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B (bf16) | 9,65B | no disponible | MIT | Hugging Face | Modelo base sin cuantizar |
| Ornith-1.5-9B Q4_K_M (llama.cpp) | 9,65B | no disponible | MIT | Hugging Face | 5,78 GB, KL 0,0375, para CPU/GPU via llama.cpp |
| Ornith-1.5-9B Tensix BFP4 (este) | 9,65B | no disponible | MIT | Hugging Face | 8,23 GB, KL 0,0545, para NPU Tensix |

No se dispone de datos de benchmarks de tareas para comparar rendimiento cualitativo con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de KL de 0,0545 frente a bf16, superior a la de Q4_K_M (0,0375); puede degradar tareas sensibles a precision.
- El formato esta optimizado para Tensix; no es directamente usable en CUDA sin conversion.
- Idiomas limitados a ingles y coreano; no se garantiza calidad en castellano.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo base de 9B, el riesgo de alucinacion existe y debe mitigarse con verificacion.
- No se especifica longitud de contexto, lo que impide planificar cargas con ventanas largas.
- Aunque la licencia es MIT, el modelo base incorpora componentes de Qwen3.5 bajo Apache 2.0; revisar `UPSTREAM_QWEN_LICENSE` y `NOTICE` antes de uso comercial.
- El repo tiene pocas descargas (157) y cero likes, lo que sugiere validacion comunitaria limitada.
- La model card fue recortada el 2026-11-28, por lo que puede faltar documentacion detallada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Pagina de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Licencia del modelo: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix/blob/main/LICENSE
