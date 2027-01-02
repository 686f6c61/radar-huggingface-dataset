# Xylolabs/gemma-4-12B-it-EXL3-5.0bpw

## Resumen

`Xylolabs/gemma-4-12B-it-EXL3-5.0bpw` es una cuantización en formato EXL3 (librería ExLlamaV3) del modelo instructivo `google/gemma-4-12B-it`, publicada por Xylolabs con licencia Apache-2.0. El checkpoint reduce el modelo base a un tamaño de repo de 9,7 GB (pesos EXL3 de 9,644 GB en dos ficheros safetensors) con una media ponderada de 5,0 bits por peso en las capas de texto y 6 bpw en las capas de visión elegibles. Se distribuye específicamente para su uso en motores de inferencia compatibles con ExLlamaV3, como TabbyAPI.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de 12B de la familia Gemma en GPUs con menos VRAM que el checkpoint en BF16, manteniendo una divergencia reducida respecto al modelo original. Según la evaluación del autor, la media de divergencia KL frente a BF16 es 0,4469 y la media de acuerdo top-1 es 77,1875 %, medida sobre ventanas de WikiText-2, chat y datos held-out en una NVIDIA H200 con ExLlamaV3 1.7.5.

Los metadatos del Hub indican 4.822.081.328 parámetros de pesos completos, lo que no coincide con la denominación «12B» del modelo base; el dato se reproduce tal cual aparece publicado. No hay descargas ni likes registrados en el momento de crear esta ficha, y la model card no incluye lista de idiomas ni especificaciones de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (familia Gemma 4), cuantizada con EXL3; no se detalla el tipo exacto de transformer en la información disponible |
| Parametros totales | 4.822.081.328 (según metadatos del Hub para pesos completos; la model card denomina 12B al modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 de 5,0 bits por peso en capas de texto; 6 bpw en capas de visión elegibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), dos ficheros: `model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors`; tamaño de pesos 9.644372 GB; repo 9,7 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización derivada de `google/gemma-4-12B-it` (revisión `43c9d014b231474fa7212dbb48a762566c2b255d`), etiquetada con la arquitectura `gemma4_unified`. Xylolabs aplica cuantización EXL3, un esquema de pesos de precisión reducida consumido por la librería ExLlamaV3. La card especifica que las capas de visión elegibles se cuantizan a 6 bpw mientras que el resto del modelo usa una media de 5,0 bpw, y que la evaluación publicada cubre únicamente texto.

No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, fases de RLHF/DPO o innovaciones de atención) ni sobre el procedimiento exacto de cuantización empleado por Xylolabs más allá del nivel de bits y del motor de evaluación. La card no menciona decodificación especulativa, atención lineal ni técnicas de post-entrenamiento adicionales. El id de librería es `exllamav3` y el pipeline `text-generation`.

## Capacidades

- Generación de texto conversacional en modo instructivo, dado el sufijo `-it` del modelo base.
- Capacidades multimodales parciales: la card menciona capas de visión elegibles cuantizadas a 6 bpw, pero la evaluación publicada solo cubre texto y no se documentan tareas de visión evaluadas.
- No se documenta en la información disponible soporte de tool calling, function calling ni de agentes.
- No se documenta multi-step reasoning ni modo de razonamiento con etiquetas think.
- Idiomas soportados no disponibles; la card no publica lista de idiomas.
- Compatible con el ecosistema ExLlamaV3/TabbyAPI para servir el checkpoint.

## Casos de uso

- Inferencia local de un modelo instructivo de la familia Gemma 4 en GPU con VRAM limitada: al ocupar 9,64 GB en pesos EXL3 frente a un checkpoint BF16 sustancialmente mayor, permite desplegar el modelo en tarjetas de gama alta de consumo o en GPUs de 16-24 GB con margen para caché de contexto, siempre que el motor soporte EXL3.
- Servidor de chat con TabbyAPI: la card documenta el flujo de descarga y arranque con `start.sh --model-name`, por lo que el checkpoint encaja directamente en despliegues self-hosted que exponen una API compatible con OpenAI sobre ExLlamaV3.
- Evaluación comparativa de cuantizaciones: el repo publica `BENCHMARKS.md` y `accuracy-by-size.csv` con KL y acuerdo top-1 frente a BF16, útil para investigar el compromiso entre tamaño de pesos y fidelidad al modelo original en un modelo concreto de Gemma 4.
- Prototipado de pipelines de texto con función de chat: el pipeline declarado es `text-generation` y el modelo es instructivo, por lo que sirve para pruebas internas de asistencia conversacional sin depender de servicios en la nube.
- Investigación de cuantización post-entrenamiento: el checkpoint, junto con las métricas publicadas (KL media 0,4469, top-1 77,1875 %), permite reproducir y contrastar metodologías EXL3 sobre modelos Gemma 4.
- Despliegue en entornos con un revisor de licencias estricto: la licencia declarada Apache-2.0 (con avisos de copyright de Jiyong Youn y Xylolabs Inc.) simplifica la revisión legal frente a licencias custom, aunque conviene verificar la licencia del modelo base.

## Benchmarks y rendimiento

El autor publica métricas de cuantización, no de benchmarks de capacidades (MMLU, HumanEval, GSM8K). La evaluación se ejecutó con ExLlamaV3 1.7.5 sobre una NVIDIA H200 con 80 ventanas de WikiText-2, 40 de chat y 40 held-out, midiendo divergencia KL y acuerdo top-1 frente a BF16.

| Metrica | Valor |
|---|---|
| Tamano de pesos | 9.644372 GB |
| WikiText-2 KL | 0,414256313 |
| Chat KL | 0,484348055 |
| Held-out KL | 0,442165950 |
| KL media | 0,446923439 |
| Acuerdo top-1 medio | 77,1875 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible, ni comparativas numéricas con otras cuantizaciones en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,6 GB solo en pesos EXL3, más la caché KV, buffers de activación y overhead del motor; con contexto largo el total puede superar holgadamente los 12-16 GB en función de la longitud de contexto.
- GPU recomendadas: la evaluación del autor se realizó en NVIDIA H200; el tamaño de pesos encaja en GPUs de 16-24 GB o superiores con ExLlamaV3 (por ejemplo H100/A100 para producción, RTX 4090 para un único usuario con contexto moderado).
- Cabe en GPU de consumo: previsiblemente en tarjetas de 16 GB o más (RTX 4080, RTX 4090, RTX 5080/5090 si ExLlamaV3 las soporta); en tarjetas de 8-12 GB los pesos apenas caben y quedan sin margen para contexto.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI son las vías documentadas. La card no indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato EXL3 es específico de ExLlamaV3 y no es estándar GGUF.
- Latencia y throughput: no disponible (no se publican medias).

## Comparativa con modelos similares

No se ha publicado en la información proporcionada una comparativa directa con otras cuantizaciones del mismo modelo ni con modelos equivalentes. Referencias que pueden usarse como punto de partida, con datos no disponibles:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-EXL3-5.0bpw | 4.822.081.328 (pesos EXL3, 9,64 GB) | no disponible | Apache-2.0 | Hugging Face + ExLlamaV3/TabbyAPI |
| google/gemma-4-12B-it (base, BF16) | no disponible en la información proporcionada | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones de gemma-4-12B-it | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de rendimiento de los modelos comparables en esta ficha.

## Limitaciones y advertencias

- La evaluación publicada cubre solo texto; el comportamiento de las capas de visión cuantizadas a 6 bpw no está validado en la card.
- La divergencia KL media de 0,447 frente a BF16 implica degradación apreciable de la distribución de salida y un acuerdo top-1 medio de 77,19 %, lo que puede traducirse en alucinaciones o respuestas distintas según la tarea; conviene validar sobre los datos propios antes de usar en producción.
- No se documentan sesgos, idiomas soportados ni requisitos de contexto; no hay información para evaluar estos riesgos.
- El formato EXL3 requiere ExLlamaV3/TabbyAPI; no hay evidencia en la card de que funcione en otros motores, lo que limita la portabilidad.
- La licencia Apache-2.0 se declara en el repo cuantizado con avisos de copyright de Jiyong Youn y Xylolabs Inc.; conviene comprobar la licencia del modelo base `google/gemma-4-12B-it` antes de uso comercial, ya que la información disponible no la incluye.
- Inconsistencia de metadatos: el nombre y la base indican 12B mientras el Hub reporta 4.822.081.328 parámetros de pesos completos; verificarlo antes de dimensionar infraestructura.
- El repo tiene cero descargas y cero likes en el momento de crear la ficha: no hay validación independiente de terceros más allá del informe del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-EXL3-5.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de Xylolabs (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark en el repo: `BENCHMARKS.md` y `accuracy-by-size.csv` (mencionados en la model card, sin URL directa en la información disponible)
