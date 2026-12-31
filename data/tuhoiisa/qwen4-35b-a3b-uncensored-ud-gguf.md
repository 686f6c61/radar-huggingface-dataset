# tuhoiisa/Qwen4-35B-A3B-Uncensored-UD-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-UD-GGUF es una suite de cuantizaciones GGUF en precisión mixta (perfiles Unsloth Dynamic v3.5 y v3.1) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de 35B de parámetros totales y 3B activos con arquitectura de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B. Lo publica el usuario tuhoiisa en Hugging Face y está calibrado con una importance matrix propia (`tuhoiisa/Qwen4-35B-A3B-imatrix`, `calibration_datav3.txt`).

El modelo base es multimodal (pipeline image-text-to-text) y se orienta a razonamiento, generación de código y flujos agénticos. La versión "Uncensored" elimina las capas de rechazo habituales del modelo original, lo que la hace relevante para desarrolladores que necesitan un modelo local sin filtros de contenido para investigación, evaluación de seguridad o aplicaciones que requieren respuestas sin restricciones editoriales.

La distribución cubre desde 22,27 GiB (UD-IQ2_XXS) hasta 48,63 GiB (UD-Q6_K_XL, dividida en tres shards), con opciones que caben en GPUs de consumo con cuantización agresiva o en configuraciones multi-GPU de mayor VRAM. El repositorio acumula 18.560 descargas y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4-35B-A3B; multimodal (image-text-to-text) con proyector vision BF16 opcional |
| Parametros totales | 35B (metadatos del Hub: 56.376.690.560 parámetros en el modelo de pesos completos) |
| Parametros activos | 3B (MoE, nomenclatura A3B) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo oficial con `--ctx-size 32768`; no se indica un máximo oficial en la model card |
| Tipos de cuantizacion | GGUF: UD-IQ2_XXS, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL (tres shards) y proyector vision BF16 |
| Idiomas soportados | Inglés (en) y multilingüe según etiquetas; lista de idiomas concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); compatible con LM Studio, Ollama y Strata v0.2.35+ |

## Arquitectura y entrenamiento

El modelo subyacente es una arquitectura de mezcla de expertos basada en Qwen4-35B-A3B, con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. El pipeline declarado es image-text-to-text, y la modalidad de visión se habilita mediante un proyector independiente en BF16 (`mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf`, 0,84 GiB) que se carga con `--mmproj`.

Esta versión concreta no es un entrenamiento propio: es una cuantización del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, realizado con perfiles de precisión mixta Unsloth Dynamic v3.5 y v3.1 por tensor acorde a la importancia de cada tensor, y calibrado con una importance matrix específica (`calibration_datav3.txt`). Los datos de entrenamiento originales (número de tokens, composición del dataset, si hubo RLHF o DPO) no están documentados en la información disponible. La variante "Uncensored" implica una modificación del comportamiento de rechazo del modelo base, pero no se detalla el procedimiento en la model card.

## Capacidades

- Generación de texto conversacional multilingüe (etiqueta `conversational`, idiomas en y multilingüe).
- Razonamiento y modo de razonamiento (etiquetas `reasoning`).
- Generación y asistencia de código (etiqueta `coding`).
- Soporte multimodal de imagen y texto (pipeline image-text-to-text con proyector vision BF16).
- Flujos agénticos y multi-paso (etiqueta `agentic`); no se detalla en la card si hay soporte explícito de tool calling.
- Respuestas sin filtros de contenido por ser una variante "Uncensored".
- Ejecución local mediante llama.cpp con plantilla Jinja (`--jinja`).

## Casos de uso

- Investigación sobre seguridad y alineación: evaluar el comportamiento de un modelo sin capas de rechazo para comparar tasas de respuesta a prompts sensibles frente al modelo base.
- Análisis de imagen en local: con el proyector BF16 se pueden procesar capturas, diagramas o documentos escaneados junto con texto en un servidor llama-server sin salida a la nube.
- Asistentes de código offline: una cuantización UD-Q4_K_XL (34,10 GiB) ofrece precisión de 4 bits para autocompletado y revisión de código en entornos con requisitos de privacidad.
- Desarrollo agéntico y automatización multi-paso: con 32K de contexto y 3B activos por token, es adecuado para cadenas de razonamiento largas con coste computacional contenido en hardware de gama alta de consumo.
- Ficción y escritura creativa sin restricciones: útil para autores que trabajan con temáticas que los modelos alineados rechazan por defecto y necesitan un modelo local.
- Despliegue en estaciones de trabajo con GPU única de 24-48 GB: las variantes UD-IQ3_XXS o UD-IQ4_XS permiten ejecutar el modelo en RTX 4090 (24 GB) con reducción de calidad, o en A6000/H100 para versiones de mayor precisión.
- Chat de atención al cliente con contexto largo: el contexto de 32.768 tokens (ampliable si el host lo permite) permite conversaciones multi-turno con historial extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos o cuantizaciones.

## Requisitos de hardware

- Memoria para cada cuantización (tamaño del archivo GGUF): UD-IQ2_XXS 22,27 GiB (23,9 GB); UD-IQ3_XXS 26,84 GiB (28,8 GB); UD-Q3_K_XL 28,76 GiB (30,9 GB); UD-IQ4_XS 29,84 GiB (32,0 GB); UD-IQ4_NL 30,83 GiB (33,1 GB); UD-Q4_K_XL 34,10 GiB (36,6 GB); UD-Q5_K_XL 40,23 GiB (43,2 GB); UD-Q6_K_XL 48,63 GiB (52,2 GB).
- Proyector vision opcional: BF16, 0,84 GiB (0,9 GB) adicionales si se usa multimodalidad.
- VRAM: hay que añadir overhead de contexto KV, por lo que conviene disponer de memoria total (VRAM + RAM) superior al tamaño del archivo; en la práctica, muchas variantes de 3-4 bits se ejecutan combinando VRAM y RAM.
- GPU dedicada recomendada: A100 40/80 GB, H100, A6000 48 GB o RTX 6000 Ada para las variantes de 4 bits o superiores.
- GPUs de consumo: UD-IQ2_XXS (22,27 GiB) y UD-IQ3_XXS (26,84 GiB) se acercan al límite de una RTX 4090 de 24 GB; las variantes de 3-4 bits caben en RTX 5090 (32 GB) o tarjetas duales. Para texto y contexto moderado, las variantes Q3/Q4 pueden ejecutarse con offload a RAM.
- Opciones de despliegue: llama.cpp (llama-server, con `--jinja` y `--mmproj`), LM Studio, Ollama y Strata v0.2.35+ (importación directa); no se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles en la model card; dependen del hardware, de la cuantización y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-UD-GGUF | 35B totales / 3B activos | hasta 32.768 tokens (ejemplo oficial) | Sí (proyector BF16) | Apache 2.0 | GGUF en HF, 18.560 descargas | Cuantizaciones Unsloth Dynamic + imatrix propia |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B | no disponible | no disponible | Apache 2.0 | Modelo fuente en HF | Base cuantizada por esta ficha |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | sí (base original) | Apache 2.0 | Modelo oficial en HF | Modelo base sin las modificaciones "uncensored" |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | no disponible | no disponible | Apache 2.0 | GGUF en HF | Perfiles Dynamic v3.5/v3.1 sin retoque "uncensored" |

## Limitaciones y advertencias

- Modelo "Uncensored": se eliminan o reducen los mecanismos de rechazo del modelo base, lo que aumenta el riesgo de generar contenido sensible, dañino o inapropiado si no se aplican controles externos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se dispone de evaluaciones específicas de fiabilidad en esta model card.
- Ámbito lingüístico: se declara en y multilingüe, pero no se especifican ni puntúan los idiomas cubiertos.
- Limitación de contexto: el ejemplo oficial usa 32.768 tokens; no se confirma una ventana nativa mayor, y hay que ajustar `--ctx-size` en función de la memoria disponible.
- Calidad inferior en cuantizaciones bajas: UD-IQ2_XXS y UD-IQ3_XXS introducen pérdida mayor de precisión que Q4-Q6, sobre todo en tareas de razonamiento y visión.
- Compatibilidad con servidores y APIs: no se declara soporte de vLLM, TGI ni endpoints compatibles con OpenAI más allá de llama-server.
- La modalidad vision requiere cargar el `mmproj` y añade ~0,84 GiB de memoria; omitirlo en despliegues solo de texto.
- Licencia Apache 2.0 con atribución a Qwen y OpenUncensored; revisar casos de uso dudosos legalmente en jurisdicciones de la UE.
- No se documentan sesgos ni evaluaciones de seguridad específicas de la variante "Uncensored".

## Enlaces

- Repositorio GGUF: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-UD-GGUF
- Modelo fuente: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfiles Dynamic v3.5/v3.1: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Importance matrix: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-imatrix
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
