# sivx/nemotron-bolt-e2b-80k

## Resumen

nemotron-bolt-e2b-80k es una cuantización y reempaquetado del modelo NVIDIA-Nemotron-3.5-Bolt-E2B-2GB, publicado por el usuario sivx en Hugging Face. El modelo base es un post-entrenamiento de Google Gemma 4 E2B realizado por NVIDIA; este derivado reduce el vocabulario a 80.000 tokens y recuantiza las embeddings por capa para comprimir el modelo en un único fichero GGUF de 1,66 GB, frente a los 4,09 GB del Q4_K_M original de NVIDIA.

La relevancia del artefacto es su orientación a inferencia en el navegador mediante WebGPU: el autor publica una demo en un Space de Hugging Face y una librería JavaScript (`model.js`) que permite cargar el modelo en cualquier página web. También funciona en cualquier runtime compatible con llama.cpp. Con 2.735.666.723 parámetros reales, se trata de un modelo denso de tamaño pequeño diseñado para ejecución local en entornos con recursos limitados.

La licencia es OpenMDW-1.1 (NVIDIA) para el modelo base, mientras que Gemma 4 se distribuye bajo Apache 2.0; ambos textos se incluyen en el fichero LICENSE del repositorio. No se dispone de información sobre idiomas soportados ni sobre la composición del dataset de entrenamiento en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4 E2B, post-entrenado por NVIDIA); detalles no disponibles |
| Parámetros totales | 2.735.666.723 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (el sufijo "80k" del nombre hace referencia al tamaño del vocabulario, no al contexto) |
| Tipos de cuantización | GGUF cuantizado (el autor indica recuantización de las embeddings por capa); nivel exacto no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (NVIDIA) y Apache 2.0 (Gemma 4) |
| Formato de pesos | GGUF (fichero único de 1,66 GB) |

## Arquitectura y entrenamiento

El modelo base, NVIDIA-Nemotron-3.5-Bolt-E2B-2GB, es un post-entrenamiento de Google Gemma 4 E2B según la model card del autor. No se detalla en la información disponible la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención) ni el proceso de post-entrenamiento aplicado por NVIDIA (RLHF, DPO u otras técnicas).

La intervención de sivx consiste en dos modificaciones: poda del vocabulario hasta 80.000 tokens y recuantización de las embeddings por capa. El resultado es un GGUF de 1,66 GB, aproximadamente un 59 % más pequeño que el Q4_K_M de NVIDIA (4,09 GB). El repositorio incluye la etiqueta `imatrix`, lo que sugiere el uso de una matriz de importancia para guiar la cuantización. No se especifican el número de tokens de entrenamiento, la composición del dataset ni innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional: el repositorio incluye la etiqueta `conversational`.
- Ejecución en navegador mediante WebGPU, a través de la librería `model.js` y de la demo publicada en un Space de Hugging Face.
- Compatibilidad con llama.cpp y con cualquier runtime que acepte GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Demos interactivas en navegador: cargar `model.js` desde el Space estático del autor permite ofrecer un chatbot que se ejecuta íntegramente en el cliente con WebGPU, sin coste de servidor ni envío de datos a terceros.
- Aplicaciones web con privacidad por diseño: al ejecutarse en el dispositivo del usuario, el modelo es adecuado para interfaces donde el texto no debe salir del navegador.
- Prototipado rápido de producto: el GGUF de 1,66 GB se descarga y ejecuta en llama.cpp en portátiles convencionales, lo que facilita validar flujos conversacionales antes de invertir en infraestructura.
- Herramientas educativas offline: distribución de un asistente de texto embebido en material didáctico que funcione sin conexión una vez descargado el fichero.
- Extensiones y widgets web: la librería JavaScript permite integrar el modelo en páginas existentes como componente de ayuda contextual o generación de texto en formularios.
- Pruebas de concepto de inferencia local en el borde: útil para evaluar latencia y calidad de un modelo de 2,7 mil millones de parámetros en hardware de consumo antes de adoptar una solución mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 1,66 GB; la inferencia requiere espacio adicional para el contexto y los buffers de cómputo, por lo que conviene prever un margen por encima del tamaño del fichero (cifra exacta no disponible).
- GPU recomendadas: no disponibles en la información proporcionada. Para WebGPU, cualquier GPU con soporte de WebGPU en el navegador; para llama.cpp, GPU de consumo con memoria suficiente para el fichero.
- GPU de consumo: por tamaño, el modelo es candidato a ejecutarse en GPUs de consumo con al menos unos pocos GB de memoria libre, aunque no se confirma en la documentación.
- Opciones de despliegue: llama.cpp, WebGPU en navegador mediante `model.js`, y runtimes compatibles con GGUF y endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-bolt-e2b-80k | 2.735.666.723 | no disponible | GGUF, 1,66 GB | OpenMDW-1.1 + Apache 2.0 | Hugging Face |
| NVIDIA-Nemotron-3.5-Bolt-E2B-2GB (base) | no disponible | no disponible | Q4_K_M GGUF, 4,09 GB | OpenMDW-1.1 | Hugging Face |
| Google Gemma 4 E2B | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

La comparación se limita a los modelos citados en la información disponible; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- La poda del vocabulario a 80.000 tokens puede degradar la cobertura léxica en idiomas distintos del inglés o en dominios con vocabulario especializado; no se documenta el impacto.
- La recuantización de las embeddings por capa introduce una pérdida adicional de precisión respecto al modelo base; no se publican métricas de degradación.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se documentan evaluaciones de fidelidad.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingüe es incierto.
- La licencia combina OpenMDW-1.1 (NVIDIA) y Apache 2.0 (Gemma 4); es necesario revisar ambos textos en el fichero LICENSE antes de un uso comercial.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado el mismo día; se trata de un artefacto sin validación comunitaria.
- El sufijo "80k" del nombre alude al vocabulario y no a la ventana de contexto; no debe interpretarse como 80.000 tokens de contexto.
- No hay información sobre el pipeline de la tarea ni sobre el proceso de post-entrenamiento de NVIDIA, lo que limita la evaluación de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sivx/nemotron-bolt-e2b-80k
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-2GB
- Demo en el navegador: https://huggingface.co/spaces/sivx/nemotron-bolt-e2b-80k-web
- Librería JavaScript: https://sivx-nemotron-bolt-e2b-80k-web.static.hf.space/model.js
