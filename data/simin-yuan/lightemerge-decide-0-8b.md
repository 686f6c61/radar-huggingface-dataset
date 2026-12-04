# simin-yuan/LightEmerge-Decide-0.8B

## Resumen

LightEmerge-Decide-0.8B es un modelo de lenguaje pequeno (752 millones de parametros) desarrollado por el usuario simin-yuan, afinado a partir de Qwen/Qwen3.5-0.8B-Base. No es un modelo generativo al uso: esta especializado en responder preguntas de decision estructuradas, donde se presenta una descripcion de estado junto con una pregunta y un conjunto cerrado de candidatos, y el modelo devuelve una distribucion de probabilidad sobre dichos candidatos. Cubre tres tipos de pregunta: eleccion entre N etiquetas (choice), binaria (noul) y ordinal por niveles (score).

El modelo resuelve el problema de obtener decisiones calibradas y con distribucion completa en una sola pasada, sin generar tokens de texto libre y sin capas de calibracion externas: la distribucion es la propia distribucion next-token del modelo restringida a los tokens de las etiquetas candidatas. Esto lo hace relevante para tareas de clasificacion, enrutamiento y evaluacion de riesgo donde se necesita no solo la respuesta sino la confianza asociada.

Arquitectura transformer densa heredada de Qwen3.5-0.8B, con contexto maximo de 4096 tokens, licencia Apache-2.0 y pesos en safetensors y GGUF. El entrenamiento se realizo con LoRA fusionado en pesos completos, por lo que en inferencia no requiere PEFT. La receta de afinado (rango, alpha, modulos objetivo, hiperparametros) es propietaria y no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-0.8B-Base) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (heredada del modelo base) |
| Tipos de cuantizacion | bfloat16 (entrenamiento y evaluacion); pesos GGUF publicados (variantes no detalladas) |
| Idiomas soportados | Ingles (prompts y etiquetas en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B-Base, un transformer denso de 752 millones de parametros con tokenizador y ventana de contexto de 4096 tokens heredados. Sobre esa base se aplico un afinado LoRA cuyos pesos se fusionaron en los pesos completos, de modo que el checkpoint publicado es denso y no depende de PEFT en inferencia. El entrenamiento se realizo en bfloat16 sobre una unica GPU de consumo de 24 GB.

El entrenamiento consistio en una sola pasada supervisada sobre una mezcla propietaria de 10.000 ejemplos, una epoca y un unico checkpoint, sin busqueda de checkpoint ni early stopping. La funcion de perdida no es cross-entropy clasica: se combinan objetivos suaves procedentes de un modelo profesor mayor (Qwen/Qwen3.5-27B) con perdidas de distribucion calculadas directamente sobre el segmento de candidatos. El codigo de entrenamiento, los hiperparametros exactos, los pesos de las perdidas y la composicion por fuente del dataset no se han publicado; si se publican los nombres de fuentes, licencias y la comprobacion de solapamiento cero con los conjuntos de evaluacion.

## Capacidades

- Decision estructurada con conjunto cerrado de candidatos: devuelve una distribucion de probabilidad sobre las etiquetas en una sola pasada, sin generar tokens de texto.
- Tres modalidades de pregunta: choice (elegir 1 de N etiquetas), noul (binaria si/no) y score (nivel ordinal, por ejemplo 0-4).
- Salida calibrada de forma nativa: la distribucion es la propia distribucion next-token restringida a los tokens de las etiquetas, sin capa de calibracion, ajuste de temperatura ni ensemble.
- Evaluacion de confianza: al devolver la distribucion completa, permite umbralizar, rankear y detectar incertidumbre.
- Clasificacion de intenciones y enrutamiento sobre categorias predefinidas.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso; es un modelo de sistema uno (respuesta directa).
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: dado un mensaje del usuario y un conjunto de 5-10 categorias de servicio, el modelo devuelve la distribucion sobre categorias; la probabilidad maxima permite enrutar y la entropia permite derivar a un humano cuando la confianza es baja.
- Evaluacion de cobertura de polizas: con el tipo noul, el modelo responde si un caso descrito esta cubierto por una poliza, devolviendo probabilidad calibrada que puede compararse contra un umbral de negocio.
- Puntuacion de severidad o riesgo: con el tipo score, asigna un nivel ordinal (por ejemplo 0-4) a un incidente o reclamacion, aprovechando la calibracion para priorizar casos.
- Revision de solicitudes de credito o subvenciones: el modelo fue evaluado sobre reglas sinteticas de concesion y revision crediticia (conjunto pub434), por lo que encaja en flujos de preevaluacion donde se necesita una decision binaria o por niveles con confianza asociada.
- Moderacion y triaje de contenido: clasificacion binaria o multietiqueta de textos entrantes con distribucion de probabilidad para decidir entre accion automatica y revision manual.
- Comparacion de respuestas en evaluacion de modelos: el conjunto judge260 (pares de HelpSteer2) muestra su uso para decidir cual de dos respuestas es mas util, con probabilidad calibrada que permite agregar preferencias.
- Enrutamiento de bajo coste en pipelines: con latencia p50 de 0.05 s por decision en una GPU de 24 GB y cero tokens generados, es adecuado como primer filtro antes de invocar modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre cuatro conjuntos locales. Ninguno es el sorteo oficial de un leaderboard, por lo que no deben compararse con cifras publicadas de leaderboards. La linea base es un afinado interno anterior del mismo modelo base, no los pesos originales de Qwen3.5-0.8B-Base.

| Ruler | n | Acc base | Int base | Cal base | Cap base | Acc v1.0 | Int v1.0 | Cal v1.0 | Cap v1.0 |
|---|---|---|---|---|---|---|---|---|---|
| judge260 | 260 | 0.4923 | 0.00 | 33.14 | 16.57 | 0.5077 | 1.54 | 80.26 | 40.90 |
| valhard | 150 | 0.3333 | 0.50 | 17.28 | 8.89 | 0.3867 | 8.46 | 25.03 | 16.75 |
| pub231 | 231 | 0.5714 | 37.90 | 59.24 | 48.57 | 0.5801 | 39.03 | 64.28 | 51.65 |
| pub434 | 434 | 0.6820 | 46.09 | 40.65 | 43.37 | 0.6567 | 41.80 | 43.67 | 42.73 |
| Media Cap | | | | | 29.35 | | | | 38.01 |

Metricas: Intelligence I = 100 · (acc - chance) / (1 - chance), recortada a 0; Calibration C = 100 · (1 - ECE / 0.5); Capability Cap = (I + C) / 2.

Lectura honesta de la tabla: la mejora media de Cap va de 29.35 a 38.01, pero no en todos los conjuntos. En pub434 la precision baja de 0.6820 a 0.6567. En pub231 la ganancia de precision es de 0.9 puntos frente a 5.0 puntos de calibracion, por lo que la mayor parte de la mejora es calibracion. En judge260 la Cap de 40.90 se alcanza casi exclusivamente por calibracion (Int 1.54, apenas por encima del cero corregido por azar). Latencia p50 de 0.05 s por decision en una GPU de 24 GB, bfloat16, batch 1, loopback local.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1.5 GB solo para pesos (752 millones de parametros), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090) y GPUs de datacenter (A100, H100) para despliegues de alto throughput. El autor reporta entrenamiento y evaluacion en una unica GPU de consumo de 24 GB.
- Cabe en GPU de consumo: si, con margen amplio; las variantes GGUF permiten incluso ejecucion en CPU.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama mediante los pesos GGUF publicados, y servidores compatibles con endpoints (el repo incluye la etiqueta endpoints_compatible). vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: p50 de 0.05 s por decision en una GPU de 24 GB, bfloat16, batch 1, loopback local. El throughput agregado con batching no se ha publicado.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos de decision comparables en la informacion disponible. Como referencia de la misma familia y tamano se puede situar el modelo base:

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| LightEmerge-Decide-0.8B | 752 M | 4096 | Decision estructurada con distribucion calibrada | Apache-2.0 |
| Qwen/Qwen3.5-0.8B-Base | ~0.8 B | 4096 | Generacion de texto general | Apache-2.0 |
| Qwen/Qwen3.5-27B (profesor) | 27 B | no disponible | Generacion de texto general, usado como profesor | Apache-2.0 |

El autor senala que los pesos originales de Qwen3.5-0.8B-Base dejaron 35 de 266 items de pub231 sin puntuar por no emitir respuesta parseable, por lo que sus metricas no son comparables directamente con las de esta ficha.

## Limitaciones y advertencias

- Solo ingles: prompts y etiquetas deben estar en ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso; solo distribuciones sobre un conjunto cerrado de candidatos.
- Rendimiento irregular: en pub434 la precision empeora respecto a la linea base, y en judge260 la inteligencia apenas supera el azar; la mayor parte de la mejora es calibracion, no acierto.
- Las metricas publicadas no son comparables con leaderboards oficiales ni con los pesos originales del modelo base.
- Receta de entrenamiento propietaria: no se publican hiperparametros, pesos de perdidas ni mezcla de datos, lo que impide reproducir el entrenamiento (solo la evaluacion).
- Riesgo de alucinacion y sesgo: al heredar el modelo base y entrenarse sobre datos propietarios no auditables, pueden persistir sesgos del corpus original; la calibracion reportada es sobre conjuntos locales y puede no transferirse a dominios nuevos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-0.8B-Base.
- Contexto limitado a 4096 tokens: insuficiente para documentos largos sin troceado previo.
- El conjunto de evaluacion valhard (150 items) es pequeno, por lo que las diferencias de pocos puntos pueden no ser estadisticamente significativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simin-yuan/LightEmerge-Decide-0.8B
- Demo en ModelScope Studio: https://www.modelscope.cn/studios/ySimon/LightEmerge-Decide-08B-Demo
- Repositorio con evidencias y documentacion: https://github.com/simin-yuan/lightemerge-decide
- Fuentes de datos: https://github.com/simin-yuan/lightemerge-decide/blob/master/docs/DATA_SOURCES.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.5-27B
