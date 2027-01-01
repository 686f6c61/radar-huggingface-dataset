# nivhypyr/Contour-C2-Horizon-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C2 Horizon es una cuantización GGUF de precisión mixta del modelo NemoChonk Nano 95B-A7B Preview de Mistral AI, publicada por el usuario nivhypyr (Nived Rajendran). Se trata de un modelo de arquitectura MoE (mixture of experts) con 95.192.439.439 parámetros totales y aproximadamente 7.000 millones de parámetros activos por token (A7B), pensado para ejecutarse en equipos con 64 GB de memoria, especialmente Apple Silicon. El fichero pesa 45,80 GB y conserva más de la mitad de los pesos de expertos en su formato MXFP4 original.

Esta versión "Horizon" destaca por su fidelidad respecto a los pesos originales: reduce la divergencia KL un 85 % en prosa y entre un 76 % y un 93 % en código, comparada con la cuantización C2 Regular del mismo autor. No es un modelo entrenado desde cero, sino una compresión diseñada para minimizar el alejamiento de las predicciones del modelo base.

La relevancia actual radica en que permite ejecutar un modelo MoE de 95 billions en un Mac de 64 GB mediante llama.cpp, con un rendimiento de aproximadamente 68 tokens por segundo tras un prompt de 4.096 tokens y aproximadamente 58 tokens por segundo tras un contexto de 126.000 tokens. Es un caso claro de cuantización comunitaria orientada a hardware de consumo con validación rigurosa mediante benchmarks y medidas de divergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capas de atención completa y expertos dispersos; pesos mixtos con capas densas y compartidas |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7B (denominación A7B) |
| Longitud de contexto | 131.072 tokens (validado en inferencia hasta 126.000 tokens); 32K recomendado en la configuración de ejemplo |
| Tipos de cuantizacion | 3-bit IQ3_XXS (46,4 % de expertos), 4-bit MXFP4 (formato original) y Q4_K, 6-bit Q6_K, 8-bit Q8_0, 32-bit F32 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", fichero LICENSE.md) |
| Formato de pesos | GGUF (single file), compatible con llama.cpp b13448 o posterior |

## Arquitectura y entrenamiento

El modelo base es un MoE con 95B de parámetros totales y aproximadamente 7B activos. La cuantización Horizon usa precisión mixta por tipo de tensor: los expertos ocupan 42,15 GB (IQ3_XXS de 3 bits en un subconjunto de capas y MXFP4 de 4 bits en el resto), la mayoría de la atención, expertos compartidos, capas densas y salida están en Q6_K (3,26 GB), las proyecciones de entrada y salida de expertos y las claves/valores de las capas de atención completa en Q8_0 (0,18 GB), y las normas y el router en F32 (0,19 GB). El modelo base se distribuye en MXFP4 y esta cuantización lo refina con tablas de 3 bits reajustadas para acercar la salida de cada experto al original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La cuantización se calibró con texto en prosa y código de llama.cpp y de la biblioteca estándar de Python; los resultados se validaron con código de Redis (C) y Django (Python) que no formaban parte de la calibración. El autor indica que esta versión no incluye decodificación especulativa integrada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento de alto esfuerzo (high reasoning effort) según la configuración de evaluación del autor.
- Programación y generación de código: HumanEval+ 155/164 y HumanEval base 162/164.
- Razonamiento matemático: GSM8K 246/250.
- Razonamiento científico: GPQA Diamond 40/50.
- Seguimiento de instrucciones: IFEval estricto 189/200.
- Capacidad multimodal con proyector de visión BF16 (el autor indica que probó solo una imagen sencilla).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible) y con llama-server.
- No se menciona soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Ejecución local en Apple Silicon de 64 GB: el modelo cabe con 32K de contexto ocupando 46,75 GiB de pico y sin swap, lo que permite mantener un asistente conversacional privado en un Mac M5 Max a aproximadamente 68 tokens por segundo.
- Asistencia de programación con contexto largo: con hasta 131K tokens de ventana y HumanEval+ de 94,5 %, puede revisar repositorios completos y generar parches manteniendo contexto de múltiples ficheros.
- Análisis de documentos extensos: el rendimiento de 58 tokens por segundo a 126.000 tokens de contexto permite resumir y responder preguntas sobre libros, informes o bases de código grandes en local.
- Razonamiento matemático y científico en entornos sin conexión: GSM8K de 98,4 % y GPQA Diamond de 80,0 % lo hacen adecuado para resolución de problemas con datos sensibles que no pueden salir del equipo.
- Evaluación de cuantizaciones en pipelines de investigación: el autor publica métricas de divergencia KL y top-1 que sirven de referencia reproducible para comparar estrategias de compresión.
- Prototipado de aplicaciones multimodales ligeras: con el proyector de visión BF16 puede describir o analizar una imagen junto a un prompt de texto, con 50,46 GiB de pico en 32K de contexto.
- Servidor local compatible con la API de llama.cpp: mediante llama-server con `--host 127.0.0.1 --port 8080` se puede integrar en aplicaciones locales como backend de generación de texto.

## Benchmarks y rendimiento

| Tarea | Ámbito | C2 Horizon | Intervalo 95 % | C2 Regular |
|---|---|---:|---:|---:|
| HumanEval+ | Completo | 155/164 (94,5 %) | 89,9–97,1 % | 153/164 |
| HumanEval base | Misma ejecución | 162/164 | — | 161/164 |
| GPQA Diamond | Subconjunto | 40/50 (80,0 %) | 67,0–88,8 % | 41/50 |
| GSM8K | Subconjunto | 246/250 (98,4 %) | 96,0–99,4 % | 246/250 |
| IFEval estricto | Subconjunto | 189/200 (94,5 %) | 90,4–96,9 % | 187/200 |

Ambos ficheros se evaluaron con las mismas preguntas, semilla y ajustes: temperatura 1,0, top_p 1,0, min_p 0,005 y esfuerzo de razonamiento alto. El autor señala que ninguna diferencia es suficientemente grande para afirmar superioridad entre ambos.

Divergencia KL respecto al original (menor es mejor):

| Texto | Horizon KL | Regular KL | Reducción Horizon | Horizon top-1 | Regular top-1 |
|---|---:|---:|---:|---:|---:|
| Prosa Wiki | 0,008651 | 0,059452 | 85 % | 95,82 % | 91,51 % |
| Código llama.cpp | 0,005628 | 0,023232 | 76 % | 98,60 % | 97,26 % |
| Código Redis (C) | 0,018160 | 0,222042 | 92 % | 97,45 % | 89,77 % |
| Código Django (Python) | 0,015481 | 0,221435 | 93 % | 97,59 % | 89,92 % |

## Requisitos de hardware

- VRAM/memoria: 45,80 GB para los pesos; medido en un Mac M5 Max de 64 GB con 46,75 GiB de pico en 32K de contexto, 47,89 GiB en 131K (relleno a 126.000 tokens) y 50,46 GiB con el proyector de visión BF16.
- GPU recomendadas: el autor solo probó Apple Silicon M5 Max de 64 GB; para tarjetas gráficas indica cálculos no probados con `-ncmoe` (el dato queda cortado en la información disponible).
- GPU de consumo: cabe en equipos con al menos 48 GB de memoria unificada o VRAM; no cabe en GPUs de 24 GB o menos sin offloading adicional.
- Despliegue: llama.cpp b13448 (commit 3ea58b1) o posterior, con llama-server; configuración recomendada: `-c 32768 -ngl 999 -np 1 -fa on -ctk f16 -ctv f16 --no-context-shift --cache-ram 0`.
- Rendimiento medido: aproximadamente 68 tokens por segundo tras un prompt de 4.096 tokens y 58 tokens por segundo tras 126.000 tokens en un M5 Max de 64 GB.
- En Mac de 64 GB se recomienda mantener `--cache-ram 0` para evitar que las cachés de prompts agoten la memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tamaño en disco | Notas |
|---|---|---|---|---:|---|
| Contour C2 Horizon 95B-A7B | 95B totales / ~7B activos | 131K | mistral-5-ecosystem-open-weight-license | 45,80 GB | Mayor fidelidad al original; sin decodificación especulativa integrada |
| Contour C2 Regular 95B-A7B | 95B totales / ~7B activos | 131K | mistral-5-ecosystem-open-weight-license | 38,80 GB | Menor tamaño, mayor divergencia KL; HumanEval+ 153/164 |
| Contour C2 Lite 95B-A7B | 95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | 29,40 GB | Versión más agresiva en compresión; sin benchmarks publicados en la información disponible |
| NemoChonk Nano 95B-A7B Preview | 95B totales / ~7B activos | no disponible | no disponible | no disponible | Modelo base original en MXFP4 de Mistral AI |

No se dispone de datos de benchmarks de otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto al modelo original; menores valores de KL no garantizan mejores respuestas, como señala el propio autor.
- Los benchmarks se ejecutaron sobre subconjuntos para GPQA Diamond, GSM8K e IFEval, con intervalos de confianza amplios en GPQA (67,0–88,8 %), por lo que las diferencias entre versiones no son concluyentes.
- La capacidad multimodal solo se probó con una imagen sencilla, por lo que el soporte de visión no está validado exhaustivamente.
- La licencia es "other" (mistral-5-ecosystem-open-weight-license) y debe revisarse el fichero LICENSE.md antes de uso comercial; las condiciones concretas no están detalladas en la información disponible.
- No se ha probado en tarjetas gráficas; los requisitos de VRAM para GPUs son cálculos del autor sin validar.
- Solo se validó con la build b13448 de llama.cpp; otras versiones pueden no ser compatibles.
- En equipos de 64 GB es necesario desactivar la caché en RAM (`--cache-ram 0`) para evitar agotar la memoria en ejecuciones largas.
- No se dispone de información sobre sesgos, idiomas soportados ni número de tokens de entrenamiento del modelo base.
- La calibración de código se basó en llama.cpp y la biblioteca estándar de Python, por lo que el rendimiento en otros lenguajes puede degradarse más de lo que sugieren los benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nivhypyr/Contour-C2-Horizon-NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión C2 Regular: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF
- Versión C2 Lite: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF
- Perfil del autor: https://huggingface.co/nivhypyr
