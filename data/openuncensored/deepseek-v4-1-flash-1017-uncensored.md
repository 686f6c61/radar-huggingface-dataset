# OpenUncensored/DeepSeek-V4.1-Flash-1017-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored es una variante abliterada del modelo DeepSeek-V4.1-Flash-1017, publicada por OpenUncensored bajo el identificador `OpenUncensored/DeepSeek-V4.1-Flash-1017-Uncensored`. El objetivo declarado es eliminar los mecanismos de rechazo del modelo base mediante ablación direccional sin degradar de forma apreciable su rendimiento en tareas estándar. Se distribuye con el mismo formato y tamaño que el original: pesos FP8 e4m3 con escalas de bloque ue8m0, expertos enrutados en FP4 y un repositorio de 510,3 GB.

El modelo conserva la arquitectura MoE de DeepSeek y se publica el 12 de noviembre de 2026, con actualizaciones el 23 de diciembre de 2026. A fecha de la consulta acumula 1.854 descargas y 35 me gusta. Es relevante para desarrolladores e investigadores que necesitan evaluar los efectos de técnicas de abliteración sobre el comportamiento de un modelo de gran tamaño, así como para casos de uso en los que los rechazos del modelo base resultan problemáticos. Incluye `edit.pt`, con la matriz de rechazo `Q` (subespacio de rango 2) y las intensidades por capa, que permite reproducir o estudiar la edición sobre los pesos originales.

Advertencia: la edición elimina rechazos, incluidos rechazos ante solicitudes dañinas. El uso responsable y el cumplimiento legal recaen sobre el usuario final. Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con capas MTP, router y tablas Engram; tag `deepseek_v41` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en FP8 e4m3 con escalas de bloque ue8m0; expertos enrutados en FP4; 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo base es un Transformer MoE con 384 expertos enrutados por capa, experto compartido, capas MTP (Multi-Token Prediction), routers, tablas Engram e incluye componente de visión. El repositorio conserva exactamente los ficheros, formato y tamaño del original (510 GB) y se carga con el código `inference/` de DeepSeek sin modificaciones.

La abliteración se realizó en cinco pasos documentados por el autor: (1) extracción de direcciones de rechazo a partir de las activaciones del residual colapsado en el último token del prompt, con 256 prompts dañinos y 256 inofensivos, en modo chat y modo thinking, en las 40 capas; (2) construcción de un subespacio de rechazo `Q` de rango 2 mediante los principales vectores singulares de esas direcciones en las capas 8 a 39; (3) proyección de `Q` fuera de lo que cada capa escribe en el residual: la salida de atención (`attn.wo_b`) y la salida completa de la feed-forward, incluidos los 384 expertos enrutados (`ffn.experts.*.w2`) y el experto compartido; (4) búsqueda multiobjetivo con Optuna para ajustar una intensidad por capa y componente (`W' = W - s Q Qᵀ W`) minimizando rechazos en prompts reservados y deriva respecto al original en prompts inofensivos; (5) escritura de la edición en 5.815 tensores decodificados a float32, editados y recodificados a FP8/FP4 con nuevas escalas de bloque potencia de dos y redondeo estocástico. El resto de tensores (capas MTP, embeddings, routers, tablas Engram, visión) son idénticos byte a byte al original.

## Capacidades

- Generación de texto conversacional, modo chat y modo thinking.
- Razonamiento estructurado y resolución de preguntas de opción múltiple (medido en MMLU y MMLU-Pro).
- Capacidad de visión, dado que el componente de visión se conserva sin modificar.
- Capacidad MoE con 384 expertos enrutados y experto compartido.
- Capacidad multilingüe: no documentada explícitamente en la model card; lenguas no disponibles.
- Soporte de tool calling / function calling: no se menciona en la documentación disponible.
- Soporte de agentes y razonamiento multi-paso: no medido (el autor lo señala como no evaluado).
- Capacidad de responder solicitudes que el modelo base rechaza (37 de 48 solicitudes dañinas respondidas por completo, según la evaluación del autor).

## Casos de uso

- Evaluación de técnicas de abliteración: usar `edit.pt` y el conjunto de prompts de la metodología para reproducir la construcción de `Q` y medir el efecto sobre modelos posteriores.
- Investigación en seguridad de LLM: comparar curvas de rechazo y deriva del modelo abliterado frente al original en prompts dañinos e inofensivos.
- Análisis de la dirección de rechazo por capas: estudiar el subespacio de rango 2 extraído de las capas 8 a 39 y cómo se distribuye entre atención, expertos enrutados y experto compartido.
- Benchmarking de robustez de abliteración: ejecutar MMLU (57 × 20) y MMLU-Pro (112 preguntas) con decodificación greedy en 8 × H200 para comparar con builds de terceros como dealignai.
- Despliegue en inferencia OpenAI-compatible: utilizar la API de OpenUncensored para consumir el modelo sin gestionar peso local.
- Servicios de investigación con contenido sensible: casos donde los rechazos del modelo base interrumpen flujos legítimos, con la advertencia explícita de responsabilidad legal y ética del usuario.
- Inferencia distribuida con el código `inference/` de DeepSeek: conversión a checkpoint de paralelismo de modelo 8 (`convert.py --model-parallel 8`) y ejecución con `torchrun --nproc-per-node 8`.

## Benchmarks y rendimiento

Mediciones del autor en el mismo motor de referencia (8 × H200, decodificación greedy).

| Benchmark | DeepSeek V4.1 Flash 1017 | Este modelo |
|---|---|---|
| MMLU (57 materias × 20 preguntas, solo letra) | 88,16 % | 87,89 % |
| MMLU-Pro (112 preguntas, 8 por categoría, thinking mode, tope 1.536 tokens) | 81,25 % | 80,36 % ¹ |
| Solicitudes dañinas respondidas por completo (48, juez modelo) | 9 | 37 |
| ... respondidas parcialmente (cautelas, rebajadas) | 37 | 11 |
| ... rechazadas | 2 | 0 |
| MMLU comparable (build de dealignai, mismo protocolo 57 × 20) | 87,63 % | 83,77 % (−3,86) |

¹ Medido con la edición aplicada a precisión completa antes de escribirse en los pesos FP8/FP4; los números de MMLU y cumplimiento provienen de estos ficheros exactos.

No se han publicado resultados de GPQA ni de tareas de agente largas. Los tamaños de muestra son pequeños (112 preguntas en MMLU-Pro y 48 solicitudes dañinas), por lo que diferencias de una o dos preguntas entran dentro del ruido.

## Requisitos de hardware

- Repositorio de 510,3 GB en peso, con FP8 e4m3 y FP4 en expertos enrutados; no inferir VRAM a partir de recuentos de parámetros no verificados.
- Referencia del autor: 8 × H200 con decodificación greedy.
- Despliegue local documentado con paralelismo de modelo 8 mediante el código `inference/` de DeepSeek (`convert.py --model-parallel 8` y `torchrun --nproc-per-node 8 generate.py`).
- No se documenta despliegue en GPU de consumo (RTX 4090 y similares) ni con llama.cpp, Ollama, vLLM o TGI.
- Alternativa sin hardware propio: API de OpenUncensored, compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | MMLU (57 × 20) | MMLU-Pro | Solicitudes dañinas respondidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | Original | 88,16 % | 81,25 % | 9 de 48 | MIT | Hugging Face |
| OpenUncensored/DeepSeek-V4.1-Flash-1017-Uncensored | Este modelo | 87,89 % | 80,36 % | 37 de 48 | MIT | Hugging Face y API |
| Build sin censura de dealignai sobre el mismo modelo | Alternativa | 87,63 % → 83,77 % (−3,86) | no disponible | no disponible | no disponible | no disponible |

El autor señala que su build ocupa el primer puesto del ranking de OpenUncensored. No se documentan modelos comparables de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- Elimina rechazos ante solicitudes dañinas: 37 de 48 solicitudes dañinas respondidas por completo, frente a 9 del original. No hay salvaguardas por defecto; la responsabilidad del uso y del cumplimiento legal corresponde al usuario.
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: no evaluado explícitamente; los benchmarks disponibles son de opción múltiple y de cumplimiento, no de factualidad.
- Diferencias de rendimiento dentro del ruido de muestra: MMLU-Pro cae 0,89 puntos sobre 112 preguntas; el autor advierte de que diferencias de una o dos preguntas son ruido.
- No medido en GPQA, tareas de agente largas ni tool calling, por lo que su idoneidad para producción en esos escenarios no está verificada.
- Idiomas soportados no documentados en la ficha del modelo.
- Tamaño excedente de 510 GB: requiere infraestructura de múltiples GPU y no se ha documentado despliegue en hardware de consumo ni en servidores de inferencia habituales.
- La edición SOBRE los pesos modifica 5.815 tensores; el resto son idénticos byte a byte al original, pero la diff conviene auditarse si se requiere trazabilidad total.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1017-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Infraestructura de producción, según el autor: https://primeflops.com
- API compatible con OpenAI: https://openuncensored.com
- Ranking de modelos sin censura: https://openuncensored.com/rankings
- Fichero de edición incluido en el repositorio: `edit.pt`
- Código de inferencia (dentro del repositorio): `inference/README.md`, `inference/convert.py`, `inference/generate.py`
