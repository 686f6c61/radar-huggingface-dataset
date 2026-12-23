# nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C2 Regular es una cuantización GGUF de precisión mixta de 38,80 GB del modelo NemoChonk Nano 95B-A7B Preview de Mistral AI, publicada por el usuario nivhypyr (Nived Rajendran). Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 95.000 millones de parámetros totales y 7.000 millones activos, pensado para ejecutarse en hardware de consumo con memoria unificada, como un Apple M5 Max de 64 GB. La cuantización se realizó a partir de los pesos originales en MXFP4 con calibración independiente y sigue el esquema de asignación de precisión DMix de Me-Daniel.

La ficha destaca por incluir la cabeza MTP (Multi-Token Prediction) nativa de 27 tensores en el mismo archivo, lo que permite decodificación especulativa con un token de borrador. En pruebas del autor sobre un M5 Max de 64 GB alcanzó 71,59 tokens/s en prompts cortos sin drafting y 77,61 tokens/s con un token de borrador. El modelo está orientado a generación de texto, razonamiento y uso como agente de programación, con demostraciones de construcción autónoma de aplicaciones y lenguajes de programación.

Su relevancia actual radica en que demuestra que un MoE de 95B con solo 7B activos puede cuantizarse a menos de 40 GB manteniendo un rendimiento sólido en tareas de código y agentes, lo que lo hace viable en equipos de sobremesa con memoria unificada en lugar de requerir clústeres de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (7.000 millones) |
| Longitud de contexto | No disponible (en demos el autor configuró 749.824 tokens con compactación, pero no se especifica el máximo nativo) |
| Tipos de cuantizacion | GGUF de precisión mixta (DMix), derivado de pesos MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con nombre propio) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 38,80 GB (incluye cabeza MTP de 27 tensores) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Pipeline | text-generation |
| Repo | nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es NemoChonk Nano 95B-A7B Preview de Mistral AI, un transformer con arquitectura MoE que activa 7B de parámetros por token de un total de 95B. La cuantización Contour C2 Regular se realizó a partir de los pesos originales en MXFP4 mediante calibración independiente, aplicando una asignación de precisión mixta (DMix) que sigue el trabajo de Me-Daniel. El archivo GGUF resultante pesa 38,80 GB e integra la cabeza MTP nativa de 27 tensores, lo que habilita decodificación especulativa con un token de borrador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. El autor indica que C2 Regular sigue más fielmente la fuente MXFP4 que la variante C2 Lite (29,40 GB) en prosa y código de validación cruzada, con un coste de 9,40 GB adicionales de almacenamiento; en un segundo conjunto sellado, Regular mostró menor divergencia en los 16 fragmentos emparejados evaluados.

## Capacidades

- Generación de texto y razonamiento en inglés (idiomas no especificados).
- Generación de código: alcanzó 153 de 164 en HumanEval+ completo.
- Uso como agente de programación: construyó una hoja de cálculo funcional en OpenCode a partir de una especificación escrita, con 9 de 9 tests ocultos superados por su motor.
- Construcción de lenguajes de programación: generó un lenguaje pequeño que pasó 16 de 16 tests ocultos.
- Depuración de código: corrigió los cinco bugs plantados en una librería pequeña, aunque falló en dos casos adicionales (3 de 5 tests ocultos).
- Decodificación especulativa mediante cabeza MTP integrada (hasta 77,61 tokens/s con un token de borrador en M5 Max).
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible explícitamente.

## Casos de uso

- Agente de programación autónomo: el modelo puede operar en entornos como OpenCode para construir aplicaciones completas a partir de especificaciones escritas. En la demo del agujero negro generó 31.094 tokens en 13 minutos y 5 segundos, produciendo una página HTML con 1.000.000 de cubos que corría a 60 fps en Chromium.
- Generación de código en producción: con 153/164 en HumanEval+ y capacidad de corregir bugs en librerías, es adecuado para pipelines de revisión y parcheo de código, aunque con supervisión humana por los fallos observados en tests ocultos.
- Prototipado rápido de herramientas interactivas: la demo Watershed (isla rotable con slider de inundación) y las seis pequeñas herramientas del autor muestran que puede generar utilidades web autocontenidas en una sola pasada.
- Despliegue local en Apple Silicon: con 38,80 GB cabe en un M5 Max de 64 GB y ofrece 71,59 tokens/s en prompts cortos, lo que lo hace viable para asistentes locales de código sin conexión.
- Evaluación de cuantizaciones: al ser una cuantización de referencia con calibración independiente y comparativa frente a C2 Lite y C1, sirve para estudiar el impacto de la precisión mixta en modelos MoE grandes.
- Investigación en decodificación especulativa: la cabeza MTP integrada permite experimentar con drafting de un token y medir ganancias de throughput (71,59 → 77,61 tokens/s en las pruebas del autor).
- Generación de código para gráficos y simulaciones: la demo del agujero negro con 1.000.000 de cubos y 60 fps demuestra capacidad para código de renderizado y geometría procedural.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval+ (completo) | 153 / 164 | Benchmark de código |
| Hoja de cálculo como agente | 9 / 9 tests ocultos | Motor generado por el modelo |
| Lenguaje de programación propio | 16 / 16 tests ocultos | Generado por el modelo |
| Corrección de bugs en librería | 3 / 5 tests ocultos | Corrigió los 5 bugs plantados pero falló 2 casos |
| Throughput (M5 Max 64 GB, prompts cortos) | 71,59 tokens/s | Sin drafting |
| Throughput (M5 Max 64 GB, prompts cortos) | 77,61 tokens/s | Con un token de borrador (MTP) |
| Divergencia vs. MXFP4 | Menor en los 16 fragmentos emparejados | Conjunto sellado, comparado con C2 Lite |

No se han publicado resultados de MMLU, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 38,80 GB de archivo GGUF; se necesita memoria suficiente para el archivo más el contexto y buffers de llama.cpp, por lo que un equipo con 48 GB o más de memoria unificada o VRAM es el mínimo práctico.
- GPU recomendadas: Apple M5 Max de 64 GB (probado por el autor); GPUs con 48 GB o más de VRAM (A6000, A100 80 GB, H100) para despliegue en servidor.
- Consumer GPU: no cabe en GPUs de 24 GB (RTX 4090) ni en 32 GB; requiere al menos 48 GB, lo que en consumer se limita a configuraciones con memoria unificada (Apple Silicon de 64 GB o superior) o multi-GPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con soporte MTP para drafting); Ollama y otros frontends basados en llama.cpp son compatibles por el formato. vLLM y TGI no están mencionados en la información.
- Latencia y throughput: 71,59 tokens/s sin drafting y 77,61 tokens/s con un token de borrador en M5 Max de 64 GB con prompts cortos; la velocidad varía con la longitud del prompt según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Contour C2 Regular (este) | 95B totales / 7B activos | No disponible | 153/164 HumanEval+, 71,6 tok/s en M5 Max | mistral-5-ecosystem-open-weight-license | GGUF, 38,80 GB |
| Contour C2 Lite | 95B totales / 7B activos | No disponible | Menor fidelidad a MXFP4 que Regular en prosa y código | mistral-5-ecosystem-open-weight-license | GGUF, 29,40 GB |
| Contour C1 | 95B totales / 7B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | GGUF |
| NemoChonk Nano 95B-A7B Preview (base) | 95B totales / 7B activos | No disponible | No disponible en la información | mistral-5-ecosystem-open-weight-license | Pesos originales MXFP4 |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la comparación cualitativa de divergencia frente a MXFP4 entre Regular y Lite.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: no cuantificado; en la demo del agujero negro el autor señala que el modelo no simula la curvatura de la luz y que algunas estrellas aparecen como bloques grandes al girar la vista, lo que indica limitaciones en la fidelidad de las soluciones generadas.
- Limitaciones de contexto o idioma: los idiomas soportados no están especificados; el contexto máximo nativo no se indica (en demos se configuraron 749.824 tokens con compactación, pero el uso real fue de 43.095 tokens).
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other" con términos propios; es necesario revisar el archivo LICENSE.md antes de uso comercial.
- Caveats para producción: el modelo es una cuantización de terceros (nivhypyr) sobre un modelo base en preview de Mistral, no una versión oficial; el rendimiento en tareas de agente muestra fallos (3/5 tests ocultos en corrección de bugs), por lo que requiere supervisión humana.
- El recuento de parámetros no está verificado según la propia ficha de Hugging Face, y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La velocidad reportada (71,59 tokens/s) se midió en un M5 Max de 64 GB con prompts cortos y varía con la longitud del prompt; no hay datos de latencia en GPUs de servidor.

## Enlaces

- Hugging Face: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Contour C2 Lite: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF
- Contour C1: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF
- Descarga directa GGUF: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/resolve/main/Contour-C2-95B-A7B-DMix-MTP.gguf?download=true
- Resultados: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/tree/main/results
- Videos de demos: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/blob/main/demos/VIDEOS.md
- Demo agujero negro (HTML): https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/resolve/main/demos/agent/black-hole/black-hole.html?download=true
- Prompt del agujero negro: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/blob/main/demos/agent/black-hole/prompt.txt
- Archivos del proyecto agujero negro: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/tree/main/demos/agent/black-hole/project
- Ajustes y resultados del agujero negro: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/blob/main/demos/agent/black-hole/results.json
