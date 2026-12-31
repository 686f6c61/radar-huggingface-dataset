# shardiolabs/shardio-decide-1-FP8

## Resumen

Shardio Decide 1 FP8 es la versión cuantizada en FP8 del modelo Shardio Decide 1 de Shardio Labs, un modelo de 27 000 millones de parámetros diseñado específicamente para tareas de decisión y clasificación de texto, no para generación autoregresiva abierta. Su rasgo más distintivo es el enfoque "system one": expone una API de decisiones tipadas (`noul`, `choice` y `score`) que devuelven probabilidades calibradas con cero tokens de salida generados, empleando cabezas de decisión dedicadas en FP32 sobre un backbone Qwen3.8-27B.

La relevancia de esta variante FP8 radica en la reducción de memoria: los pesos del backbone ocupan 25,9 GiB frente a 48,6 GiB en BF16 (un 46,6 % menos), lo que permite desplegar un modelo de 27B en GPUs de 48 GiB o en tarjetas profesionales como la RTX PRO 6000 Blackwell, manteniendo una calidad prácticamente idéntica a la versión BF16 (diferencia emparejada de -0,16 puntos en la evaluación de seis suites) a cambio de una latencia algo mayor (54,0 ms de mediana frente a 37,5 ms en H200).

El modelo está publicado bajo licencia Apache-2.0, soporta siete idiomas (inglés, español, francés, alemán, japonés, chino y portugués) y se distribuye con un servidor de inferencia autónomo que expone el endpoint `POST /v1/systemone`, lo que facilita su integración en pipelines de clasificación y enrutamiento sin la complejidad de gestionar parsing de texto libre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.8-27B) con cabezas de decisión en FP32 |
| Parámetros totales | 27B (27 000 millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens por defecto en `decision.json`; 16 384 tokens en la receta Keystone `deployment-fp8.yaml` |
| Tipos de cuantización | FineGrainedFP8 con bloques 128×128 en formato E4M3; 400 capas lineales cuantizadas, 521 módulos preservados y cabezas en FP32 |
| Idiomas soportados | Inglés, español, francés, alemán, japonés, chino y portugués |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 27,9 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone `Qwen/Qwen3.8-27B`, también licenciado bajo Apache-2.0, al que se le añaden cabezas de decisión calibradas en FP32. El mecanismo de cuantización es FineGrainedFP8 con bloques de 128×128 en formato E4M3, que cuantiza 400 capas lineales y preserva 521 módulos críticos, manteniendo las cabezas de decisión sin cuantizar para no degradar la calibración de las probabilidades. Gracias a ello, el tamaño de los pesos del backbone pasa de 48,6 GiB en BF16 a 25,9 GiB, una reducción del 46,6 %, y el error de calibración medido (ECE en validación cruzada de 5 particiones) apenas varía: 0,0120 en FP8 frente a 0,0113 en BF16.

La innovación técnica clave es el diseño "system one" con cero tokens de salida: en lugar de generar texto y parsearlo, el modelo ejecuta pases de inferencia por cada pregunta tipada (tres preguntas producen `passes: 3`) y devuelve distribuciones de probabilidad calibradas. El servidor incluye CUDA graphs estáticas de tamaño de lote uno (64–2 048 tokens) bajo el flag `--cuda-graphs`, y reutiliza bifurcación de caché KV de prefijo cuando los prefijos compartidos superan los 1 024 tokens. Los detalles concretos del conjunto de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Respuesta a preguntas binarias o booleanas mediante el tipo `noul`, devolviendo una probabilidad continua.
- Clasificación en opciones discretas mediante el tipo `choice`, con 1 a 255 opciones y probabilidades por clase.
- Puntuación ordinal mediante el tipo `score`, con 1 a 32 niveles de rúbrica y leyenda asociada.
- Probabilidades calibradas con ECE de 0,0120 (5-fold CV), adecuadas para umbrales de decisión automática.
- Cero tokens de salida generados: las respuestas son estructuras de probabilidad, no texto libre.
- Múltiples preguntas tipadas en una sola llamada HTTP (`POST /v1/systemone`).
- Multilingüismo: inglés, español, francés, alemán, japonés, chino y portugués.
- Soporte de contexto largo hasta 32 768 tokens (16 384 en la configuración Keystone).
- Reutilización de prefijos compartidos mediante caché KV de prefijo para lotes de preguntas.
- Modalidad exclusivamente textual (`inputs: ["text"]`); sin visión ni audio.
- No dispone de tool calling ni de generación de código como capacidades nativas.

## Casos de uso

- Enrutamiento de facturas en cuentas a proveedores: con el ejemplo de la propia model card, el modelo evalúa si una factura incluye número de pedido y selecciona la cola correspondiente (`auto_pay`, `finance_review` o `return_to_vendor`) con una confianza del 96,4 %, permitiendo automatizar la triage sin generar texto intermedio que haya que parsear.
- Clasificación de solicitudes de soporte: el tipo `choice` con hasta 255 opciones permite asignar etiquetas de departamento, prioridad o categoría a tickets entrantes en producción, usando la probabilidad máxima como criterio de autoasignación y derivando a revisión humana los casos por debajo del umbral.
- Evaluación de riesgo o severidad: el tipo `score` con rúbricas de 1 a 32 niveles sirve para puntuar gravedad de incidentes, riesgo crediticio o severidad de incumplimientos con una distribución de probabilidad completa en lugar de una nota opaca.
- Filtrado y moderación de contenido: el modelo clasifica si un texto cumple o no una política (`noul`) con probabilidad calibrada, lo que permite ajustar el umbral de rechazo para equilibrar falsos positivos y negativos en función del riesgo del caso.
- Sistemas de decisión de agentes: en arquitecturas de agentes, puede actuar como evaluador de "siguiente paso" entre opciones discretas (continuar, escalar, abortar) sin consumir tokens de salida, reduciendo la latencia del bucle de decisión frente a un LLM generativo.
- Análisis documental por lotes: con el contexto por defecto de 32 768 tokens y la reutilización de prefijos compartidos, se puede procesar documentación larga (contratos, informes, expedientes) para extraer decisiones sobre varias preguntas en una única llamada, con latencias medidas de 126,9 ms mediana y 245,6 ms p95 en 100 filas de When2Call.
- Clasificación multilingüe en mercados europeos y asiáticos: al soportar español, francés, alemán, japonés, chino y portugués, el mismo modelo sirve para categorizar contenido o solicitudes en varios idiomas sin desplegar modelos separados.

## Benchmarks y rendimiento

Los datos disponibles corresponden a una evaluación no oficial de seis suites con pesos del Artificial Analysis Decision Index v2.1 (`aa_v21_proxy`) y a métricas de latencia HTTP:

| Modelo | Backbone (GiB) | Seis suites¹ | Delta emparejado vs BF16 | p50 / p95 en caliente¹ | GPU medida | ECE CV-5 |
|---|---:|---:|---|---:|---|---:|
| Shardio Decide 1 (BF16) | 48,6 | 81,78 | línea base | 37,5 / 40,5 ms | 1× H200 | 0,0113 |
| Shardio Decide 1 FP8 | 25,9 (-46,6 %) | 81,62 | -0,16 [-0,29, -0,02] | 54,0 / 56,3 ms | 1× H200 | 0,0120 |
| Shardio Decide 1 Flash (BF16, 9B) | 15,6 | 76,55 | línea base (9B) | 21,5 / 22,9 ms | 1× H100 SXM | 0,0161 |
| Shardio Decide 1 Flash FP8 | 9,2 (-41,2 %) | 75,88 | -0,67 [-1,54, -0,02] | 26,5 / 27,4 ms | 1× H100 SXM | 0,0122 |

¹ Evaluación no oficial de seis suites; latencia medida sobre 30 repeticiones de una petición corta con tres opciones, con `--cuda-graphs` y kernels opcionales `causal-conv1d` / `flash-linear-attention`. Las peticiones largas tardan más (126,9 / 245,6 ms en 100 filas de When2Call; 162,0 / 300,8 ms en 120 peticiones de Typed Decisions). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible, dado que el modelo está orientado a clasificación y decisión y no a generación.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del backbone ocupan 25,9 GiB en FP8; hay que añadir aproximadamente 1,7 GiB en el modelo de 27B para el contexto de CUDA y el pool de CUDA graphs compartido con lote uno. Con la configuración Keystone de 16 384 tokens se proyecta una reserva de 36 GiB.
- GPU recomendadas: 1× NVIDIA H200 (configuración medida, 54,0 ms de mediana HTTP), RTX PRO 6000 Blackwell para la suite completa When2Call, y en general GPUs SM90+ de 48 GiB o más.
- Compatibilidad con GPU consumer: no hay datos medidos en tarjetas de consumo; la proyección de 36 GiB de reserva excluye tarjetas de 24 GB o menos, y no se han medido ejecuciones en tarjetas de 48 GiB.
- Opciones de despliegue: servidor de inferencia autónomo incluido en el repositorio, con API `POST /v1/systemone`, flags `--cuda-graphs` y kernels opcionales `causal-conv1d` y `flash-linear-attention`; la receta Keystone (`deployment-fp8.yaml`) está disponible en el repositorio de recetas del autor. No hay datos sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 54,0 ms de mediana y 56,3 ms de p95 en una petición corta de tres opciones en 1× H200; peticiones más largas alcanzan 162,0 / 300,8 ms en el conjunto de 120 peticiones Typed Decisions. El campo `passes` indica el número de pases internos y las CUDA graphs se limitan a lotes de 64–2 048 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (seis suites) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shardio Decide 1 FP8 | 27B | 32 768 (16 384 en Keystone) | 81,62 | Apache-2.0 | Hugging Face (este repositorio) |
| Shardio Decide 1 (BF16) | 27B | no disponible en la información | 81,78 | Apache-2.0 | Hugging Face (`shardiolabs/shardio-decide-1`) |
| Shardio Decide 1 Flash FP8 | 9B | no disponible en la información | 75,88 | Apache-2.0 | Hugging Face (`shardiolabs/shardio-decide-1-flash-FP8`) |
| Shardio Decide 1 Flash (BF16) | 9B | no disponible en la información | 76,55 | Apache-2.0 | Hugging Face (`shardiolabs/shardio-decide-1-flash`) |

No se dispone de datos de modelos comparables de otros fabricantes orientados a decisiones con probabilidades calibradas en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: no debe usarse para tareas de redacción, resumen o diálogo abierto, ya que su interfaz devuelve únicamente distribuciones de probabilidad sobre preguntas tipadas.
- La sesgo y el riesgo de alucinación no están documentados en la información proporcionada: al no generar texto libre, el modo de fallo relevante es una clasificación incorrecta con alta confianza, por lo que se recomienda validar la calibración sobre datos propios.
- La calibración puede degradarse fuera de los idiomas y dominios representados en el entrenamiento; no hay desglose de rendimiento por idioma.
- La ventana de contexto efectiva depende de la configuración: 32 768 tokens en `decision.json` pero solo 16 384 en la receta Keystone `deployment-fp8.yaml`.
- La cuantización FP8 reduce la memoria pero aumenta la latencia: 54,0 ms frente a 37,5 ms en BF16 en 1× H200; el autor indica que BF16 fue más rápido en sus pruebas, por lo que FP8 solo tiene sentido cuando la memoria es un cuello de botella.
- La proyección de encaje en GPUs de 48 GiB no está medida en tarjetas de 48 GiB, lo que convierte el dimensionamiento en una estimación.
- El soporte de vLLM, llama.cpp, Ollama o TGI no está descrito; el despliegue documentado se basa en el servidor propio con el endpoint `/v1/systemone` y en la receta Keystone.
- También se recomienda revisar la licencia Apache-2.0 y las restricciones de uso del backbone Qwen3.8-27B antes de producción, aunque ambas se publican bajo Apache-2.0 en la información disponible.
- El modelo es exclusivamente textual: no tiene visión ni audio, y las etiquetas `think` no están mencionadas en la model card.

## Enlaces

- [Shardio Decide 1 FP8 en Hugging Face](https://huggingface.co/shardiolabs/shardio-decide-1-FP8)
- [Modelo base: Shardio Decide 1 (BF16)](https://huggingface.co/shardiolabs/shardio-decide-1)
- [Shardio Decide 1 Flash (BF16)](https://huggingface.co/shardiolabs/shardio-decide-1-flash)
- [Shardio Decide 1 Flash FP8](https://huggingface.co/shardiolabs/shardio-decide-1-flash-FP8)
- [Página del modelo](https://labs.shardio.ai/models/shardio-decide-1)
- [Artículo de lanzamiento](https://labs.shardio.ai/blog/introducing-shardio-decide-1)
- [Evaluación SWE-Decision](https://labs.shardio.ai/blog/evaluating-shardio-decide-1-on-swe-decision)
- [Receta Keystone](https://github.com/shardiolabs/recipes/tree/main/custom/shardio-decide-1)
- [Licencia Apache-2.0](https://huggingface.co/shardiolabs/shardio-decide-1-FP8/blob/main/LICENSE)
