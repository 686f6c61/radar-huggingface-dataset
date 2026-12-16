# robrrrrt/Qwen4-35B-A3B-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-mtp es una cuantización mixta de precisión del modelo Qwen4-35B-A3B, un transformer MoE (mixture of experts) con capacidad de procesamiento de imagen y texto. La cuantización ha sido generada por el usuario robrrrrt mediante la herramienta oQ de oMLX (v0.8.6rc1), un cuantizador afín que asigna distintos niveles de bits por componente según su sensibilidad. El checkpoint resultante promedia 6,859 bits por peso (6,779 excluyendo la tabla de embeddings N-gram), lo que reduce el tamaño del modelo original en bfloat16 a 48,7 GB de almacenamiento.

La relevancia de esta ficha radica en que se trata de una cuantización experimental (etiquetada como beta por el autor) que permite ejecutar un modelo MoE de gran tamaño en hardware Apple Silicon con memoria unificada de 48 GB o superior. Incluye la torre de visión y la cabeza MTP (multi-token prediction) actualizada, lo que habilita decodificación especulativa con una tasa de aceptación reportada del 82%. El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 de Alibaba, con 35.000 millones de parámetros totales y 3.000 millones activos por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de visión y cabeza MTP |
| Parametros totales | 56,823B (pesos lógicos del checkpoint cuantizado; el modelo base declara 35B-A3B) |
| Parametros activos | 3B (según el nombre del modelo base A3B) |
| Longitud de contexto | 1024K tokens (límite del modelo según la model card) |
| Tipos de cuantizacion | Afín 6-bit grupo 64, afín 8-bit grupo 128, afín 8-bit grupo 64, BF16, N-gram afín 6-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste computacional por inferencia equivalente a un modelo denso de 3B. La cuantización oQ6e aplica precisión mixta: el 58,1% de los pesos lógicos (33,018B) se almacena en afín 6-bit con grupo 64 (6,50 bits/peso efectivos), mientras que la tabla de embeddings N-gram (PLE) de 20,480B se cuantiza a 6-bit con grupo 32 (7,00 bits/peso efectivos). Un 4,8% de los pesos (2,726B) se mantiene en afín 8-bit grupo 64 y un 0,83% (0,470B) en BF16.

El proceso de cuantización se ejecutó en Linux con CUDA sobre una NVIDIA H200 (140 GiB), usando 128 muestras de calibración de 512 tokens y precisión float32 completa en las matmuls (MLX_ENABLE_TF32=0). La cabeza MTP incluida es la actualización publicada por Qwen el 7 de diciembre de 2026, que mejora la velocidad de generación mediante decodificación especulativa; en pruebas con oMLX en un Apple M5 Max se aceptaron aproximadamente el 82% de los tokens propuestos. La torre de visión también está incluida en el checkpoint.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1.024.000 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión integrada.
- Decodificación especulativa mediante cabeza MTP con tasa de aceptación del 82% en pruebas.
- Generación de código: en una prueba con un parser de duraciones ISO-8601, el código generado pasó sus propios tests en 2 de 4 ejecuciones con muestreo recomendado (temperatura 1,0).
- Capacidad de razonamiento multi-paso y agentes (inferida de la arquitectura MoE y el contexto largo; no hay benchmarks publicados que lo confirmen).
- Soporte multilingüe: no disponible (no se especifican idiomas en la model card).
- Tool calling / function calling: no disponible (no se menciona explícitamente).

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar hasta 1.024.000 tokens de contexto, lo que permite ingerir manuales técnicos, informes o contratos completos junto con diagramas y capturas, y responder preguntas sobre ellos en una sola pasada.
- Asistente de código en local para desarrolladores con Mac: con 29,03 GB de carga en un M5 Max de 48 GB y 160-180 tokens/s de decodificación, es viable como copiloto de código offline que no envía datos a la nube.
- Generación de código con validación automática: la capacidad de escribir código que pasa sus propios tests (verificado en el caso del parser ISO-8601) lo hace adecuado para pipelines donde el modelo propone implementaciones y un runner ejecuta las pruebas.
- Procesamiento de imagen y texto en flujos de accesibilidad: descripción de capturas de pantalla, extracción de información de formularios escaneados o generación de alt-text para imágenes en catálogos.
- Investigación sobre cuantización de modelos MoE: el checkpoint documenta exhaustivamente la distribución de bits por componente, lo que lo convierte en un caso de estudio reproducible para investigar el impacto de la precisión mixta en modelos de expertos.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en Apple Silicon con oMLX, permite inferencia multimodal sin conexión a servicios externos, útil en sectores regulados.
- Evaluación de decodificación especulativa: la cabeza MTP incluida y la métrica de aceptación del 82% permiten medir el impacto real de MTP en latencia dentro de aplicaciones de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor indica explícitamente "No quality benchmarks yet". Los únicos datos de rendimiento son:

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad de decodificacion | 160-180 tokens/s | Apple M5 Max 48 GB, oMLX, batch 1 |
| Tamano cargado en memoria | 29,03 GB | Apple M5 Max 48 GB |
| Aceptacion de tokens MTP | ~82% | Apple M5 Max 48 GB |
| Exito en tarea de codigo | 2 de 4 ejecuciones | Parser ISO-8601, temperatura 1,0 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 29,03 GB cargados en Apple Silicon (con la tabla N-gram en SSD); el archivo completo ocupa 48,7 GB, de los cuales 17,9 GB corresponden a la tabla de lookup N-gram.
- GPU recomendadas: NVIDIA H200 (140 GiB) fue la usada para la cuantización, no para inferencia. Para inferencia en Apple Silicon, el autor reporta funcionamiento en M5 Max de 48 GB; según la tabla de memoria de la model card, 24 GB y 36 GB no son suficientes, 48 GB solo admite 128K de contexto con la tabla N-gram en SSD, 64 GB admite 693K, y 96-128 GB permiten el contexto completo de 1024K.
- Cabe en GPU consumer: no hay datos de inferencia en GPU NVIDIA consumer; el formato es MLX (Apple Silicon). El autor indica que el checkpoint se cargó y generó en Apple Silicon, no en CUDA.
- Opciones de despliegue: oMLX (requiere Trust Remote Code activado y el paquete xgrammar), con el backend MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 160-180 tokens/s de decodificación en M5 Max 48 GB; el autor estima que con la tabla N-gram en SSD la decodificación baja a aproximadamente 0,4× de velocidad.
- Caché KV: aproximadamente 2,5 GiB por cada 128K tokens en fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-mtp (este) | 56,8B lógicos (35B-A3B base) | 1024K | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1024K | Apache 2.0 | Hugging Face, bfloat16 |
| Otras cuantizaciones del mismo base | no disponible | 1024K | Apache 2.0 | no disponible |

El modelo base en bfloat16 ocupa mucho más espacio que esta cuantización de 6,859 bits/peso, pero no se dispone de datos de otras cuantizaciones comparables en la información proporcionada. No se dispone de benchmarks de calidad para comparar el impacto de la cuantización frente al modelo original.

## Limitaciones y advertencias

- Estado beta: el autor advierte que la conversión se hizo con un conversor CUDA independiente de oMLX que no es una release oficial, y que no hay benchmarks de calidad.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se audita.
- Dependencia de xgrammar: el modelo necesita el paquete xgrammar para funcionar en oMLX.
- Contexto limitado por memoria: aunque el modelo soporta 1024K tokens, en un Mac de 48 GB solo se pueden mantener 128K con la tabla N-gram en SSD; en 64 GB, 693K.
- Rendimiento degradado con offload: cuando la tabla N-gram se mueve a SSD, la decodificación cae a aproximadamente 0,4× de velocidad.
- Decodificación greedy problemática: el autor reporta que con temperatura 0 se generó un parser con bugs en una ejecución; recomienda usar el muestreo de generation_config.json.
- Calidad de código variable: en la prueba del parser ISO-8601, solo 2 de 4 ejecuciones pasaron los tests propios; las otras tenían bugs de parsing o valores esperados incorrectos.
- Idiomas soportados no especificados: no se puede garantizar el rendimiento multilingüe.
- Sin benchmarks de calidad: no hay datos de MMLU, HumanEval, GSM8K ni similares para evaluar la degradación por cuantización.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el código de tokenización deben cumplir también con sus respectivas licencias.

## Enlaces

- Hugging Face: https://huggingface.co/robrrrrt/Qwen4-35B-A3B-oQ6e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oQ (oMLX): https://github.com/jundot/omlx
- Commit de oMLX usado: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Archivo de build: https://huggingface.co/robrrrrt/Qwen4-35B-A3B-oQ6e-mtp/blob/main/oq_build.json
