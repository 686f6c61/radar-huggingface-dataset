# shardiolabs/shardio-decide-1-flash-FP8

## Resumen

Shardio Decide 1 Flash FP8 es la versión cuantizada en FP8 del modelo de decisión más pequeño de la familia Shardio Decide 1, desarrollada por Shardiolabs. Se trata de un modelo de clasificación de texto de 9B parámetros construido sobre el backbone Qwen/Qwen3.5-9B (licencia Apache-2.0) y especializado en la generación de decisiones estructuradas con probabilidades calibradas sin emitir tokens de salida. Su API (`POST /v1/systemone`) recibe un `state` textual y una o varias `questions` tipadas (`noul` binaria, `choice` de 1 a 255 opciones y `score` de 1 a 32 niveles) y devuelve distribuciones de probabilidad calibradas por pregunta, con `output_tokens: 0`.

La cuantización FineGrainedFP8 (bloques 128×128 E4M3, 200 capas lineales cuantizadas, 345 módulos preservados y cabezas en FP32) reduce los pesos del backbone de 15.6 GiB en BF16 a 9.2 GiB (-41.2 %), lo que permite proyectar su despliegue en GPUs SM90+ de 16 GiB con la configuración Keystone de 8.192 tokens. En evaluación no oficial de seis suites (Artificial Analysis Decision Index v2.1, `aa_v21_proxy`) obtiene 75.88 frente a los 76.55 del checkpoint BF16, con una latencia HTTP mediana de 26.5 ms y p95 de 27.4 ms sobre una H100 SXM.

Es relevante porque propone una interfaz distinta a la generación autoregresiva clásica: en lugar de producir texto, devuelve probabilidades calibradas (ECE de validación cruzada 5-fold de 0.0122), lo que resulta útil para enrutado, clasificación y sistemas de decisión donde se necesita confianza numérica y latencia baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen/Qwen3.5-9B), cabezas de decisión en FP32 |
| Parametros totales | 9B (según tag `9b` y nomenclatura del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por defecto en `decision.json`; 8.192 tokens en la receta Keystone `deployment-flash-fp8.yaml` |
| Tipos de cuantizacion | FineGrainedFP8 (bloques 128×128, formato E4M3); 200 capas lineales cuantizadas, 345 módulos preservados, cabezas en FP32 |
| Idiomas soportados | Inglés, español, francés, alemán, japonés, chino y portugués (según metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 9.9 GB; pesos del backbone en 9.2 GiB) |

## Arquitectura y entrenamiento

El modelo emplea como backbone Qwen/Qwen3.5-9B, sobre el que Shardiolabs añade una capa de decisión que expone preguntas tipadas y devuelve probabilidades calibradas en lugar de tokens generados. La cuantización FineGrainedFP8 aplica bloques de 128×128 en formato E4M3 a 200 capas lineales, preservando 345 módulos y manteniendo las cabezas en FP32, lo que reduce el peso del backbone de 15.6 GiB a 9.2 GiB.

El servidor de inferencia incluido en el repositorio admite `--cuda-graphs`, que reproduce grafos CUDA estáticos de tamaño de batch 1 (de 64 a 2.048 tokens), de modo que una petición con tres preguntas ejecuta tres pasadas (`passes: 3`). Para prefijos compartidos de 1.024 tokens o más utiliza bifurcación de KV cache de prefijo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco menciona innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto con probabilidades calibradas por pregunta, con ECE de validación cruzada 5-fold de 0.0122 en este checkpoint.
- Tres tipos de pregunta: `noul` (binaria), `choice` (entre 1 y 255 opciones con distribución completa de probabilidades) y `score` (escala de 1 a 32 niveles con leyenda y probabilidades por nivel).
- Respuesta estructurada en JSON con `answers` y bloque `usage` (input_tokens, output_tokens, questions, passes, truncated).
- Modo sin tokens de salida (`output_tokens: 0`), lo que evita coste de decodificación autoregresiva.
- Soporte multilingüe declarado en siete idiomas: inglés, español, francés, alemán, japonés, chino y portugués.
- Procesamiento de varias preguntas en una sola llamada HTTP sobre el mismo `state`.
- Servidor de inferencia autónomo incluido en el repositorio.
- No se declaran capacidades de generación de texto libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Enrutado de tickets de soporte: el modelo evalúa el texto del ticket y devuelve la probabilidad de pertenencia a equipos como facturación, envíos o técnico, junto con una puntuación de urgencia; la API tipada evita parsear texto generado.
- Moderación de contenido: preguntas `noul` o `score` sobre un texto devuelven probabilidad calibrada de incumplimiento, lo que permite fijar umbrales de forma objetiva.
- Sistemas de decisión con umbral de confianza: la ECE de 0.0122 permite usar directamente las probabilidades como estimación de riesgo en automatizaciones con umbral, derivando a revisión humana los casos de confianza baja.
- Clasificación de documentos multi-etiqueta: una sola llamada puede plantear varias preguntas `noul` o `choice` sobre el mismo `state` de hasta 8.192 o 32.768 tokens, cubriendo categoría, prioridad y acción sugerida.
- Evaluación de calidad en pipelines de análisis: el tipo `score` con hasta 32 niveles permite puntuar reseñas, respuestas o fragmentos con una escala cuantitativa y leyenda.
- Detección de intención en asistentes conversacionales: preguntas `choice` (hasta 255 opciones) sobre el último mensaje o el historial resumido para decidir la siguiente acción del diálogo.
- Enrutado en pipelines de código: el blog de Shardiolabs presenta una evaluación SWE-Decision, lo que indica su uso previsto para clasificar issues, tareas o decisiones en flujos de ingeniería; no se detalla la metodología en la información disponible.
- Despliegue en entornos con límites de memoria: con 9.2 GiB de pesos y 26.5 ms de latencia mediana en H100 SXM, encaja en escenarios de clasificación en línea de alto volumen.

## Benchmarks y rendimiento

| Checkpoint | Backbone (GiB) | Six-suite¹ | Delta emparejado vs BF16 | p50 / p95 en caliente¹ | GPU medida | ECE (CV 5-fold) |
|---|---:|---:|---|---:|---|---:|
| Shardio Decide 1 (27B) | 48.6 | 81.78 | baseline (27B) | 37.5 / 40.5 ms | 1× H200 | 0.0113 |
| Shardio Decide 1 FP8 (27B) | 25.9 (-46.6 %) | 81.62 | -0.16 [-0.29, -0.02] | 54.0 / 56.3 ms | 1× H200 | 0.0120 |
| Shardio Decide 1 Flash (9B BF16) | 15.6 | 76.55 | baseline (9B) | 21.5 / 22.9 ms | 1× H100 SXM | 0.0161 |
| Shardio Decide 1 Flash FP8 (este repo) | 9.2 (-41.2 %) | 75.88 | -0.67 [-1.54, -0.02] | 26.5 / 27.4 ms | 1× H100 SXM | 0.0122 |

¹ Evaluación no oficial de seis suites con pesos del Artificial Analysis Decision Index v2.1 (`aa_v21_proxy`). La latencia corresponde a 30 repeticiones HTTP de una petición corta con tres opciones, con `--cuda-graphs` y, opcionalmente, kernels `causal-conv1d` y `flash-linear-attention` instalados. En 100 filas de When2Call, la variante Flash FP8 registró 52.1 ms de mediana y 94.6 ms de p95.

## Requisitos de hardware

- Pesos del backbone: 9.2 GiB en FP8 (frente a 15.6 GiB en BF16).
- VRAM adicional: alrededor de 1.4 GiB para el contexto CUDA y el pool compartido de grafos CUDA con batch 1 en el modelo de 9B.
- Carga máxima: se ha detallado VRAM máxima asignada en PyTorch para una pregunta `noul` en distintas longitudes de entrada en la model card, aunque la información proporcionada está truncada.
- Hardware medido: 1× NVIDIA H100 SXM para 26.5 ms de mediana HTTP (30 repeticiones) y RTX PRO 6000 Blackwell para la evaluación completa de When2Call.
- Ajuste proyectado: GPU SM90+ de 16 GiB con la configuración Keystone de 8.192 tokens (reserva de 14 GiB); el ajuste en tarjetas de 16 GiB es una proyección no medida.
- Despliegue: el repositorio incluye un servidor de inferencia independiente con API `POST /v1/systemone`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 26.5 ms p50 y 27.4 ms p95 en H100 SXM con grafos CUDA; 52.1 ms / 94.6 ms en When2Call.
- No se indica si cabe en GPU de consumo con menos de 16 GiB ni si existe una build para tarjetas SM80 o inferiores.

## Comparativa con modelos similares

| Modelo | Backbone (GiB) | Six-suite¹ | p50 / p95 | GPU medida | Licencia |
|---|---:|---:|---:|---|---|
| Shardio Decide 1 Flash FP8 | 9.2 | 75.88 | 26.5 / 27.4 ms | 1× H100 SXM | Apache-2.0 |
| Shardio Decide 1 Flash (BF16) | 15.6 | 76.55 | 21.5 / 22.9 ms | 1× H100 SXM | Apache-2.0 |
| Shardio Decide 1 FP8 (27B) | 25.9 | 81.62 | 54.0 / 56.3 ms | 1× H200 | Apache-2.0 |
| Shardio Decide 1 (27B BF16) | 48.6 | 81.78 | 37.5 / 40.5 ms | 1× H200 | Apache-2.0 |

No se dispone en la información proporcionada de otros modelos de decisión o clasificación calibrada comparables fuera de la propia familia Shardio Decide 1. Los modelos de clasificación estándar tipo BERT de 9B no aparecen en los datos disponibles.

## Limitaciones y advertencias

- La evaluación "six-suite" no es oficial: usa pesos derivados del Artificial Analysis Decision Index v2.1 (`aa_v21_proxy`), lo que limita la comparación directa con resultados publicados de terceros.
- El delta frente a BF16 (-0.67 puntos) tiene un intervalo [-1.54, -0.02] que roza el cero, por lo que la pérdida por cuantización es pequeña pero no despreciable; la latencia p50 también empeora (26.5 ms frente a 21.5 ms).
- El ajuste en GPU SM90+ de 16 GiB es una proyección no medida; la model card lo indica explícitamente.
- La model card aparece truncada en la sección de memoria GPU, por lo que faltan tablas de VRAM en longitudes de entrada más largas.
- No se documentan sesgos conocidos, datos de entrenamiento, número de tokens vistos ni procedimientos de alineación como RLHF o DPO; esto impide auditar el origen de las probabilidades calibradas.
- La calibración ECE se ha medido en validación cruzada de 5 particiones sobre un conjunto no descrito en la información disponible; puede degradarse en dominios alejados del de entrenamiento.
- La API solo acepta texto (`inputs: ["text"]`); no hay soporte declarado de visión, audio ni generación de texto libre.
- La longitud de contexto de 32.768 tokens corresponde a `decision.json`, pero la receta de despliegue Keystone por defecto usa 8.192 tokens; hay que vigilar el truncado (`usage.truncated`).
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas.
- No se han publicado datos sobre el rendimiento fuera de las siete lenguas listadas; los piratas indo-malayos o africanos no están cubiertos.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/shardiolabs/shardio-decide-1-flash-FP8
- Modelo base (9B BF16): https://huggingface.co/shardiolabs/shardio-decide-1-flash
- Checkpoint 27B BF16: https://huggingface.co/shardiolabs/shardio-decide-1
- Checkpoint 27B FP8: https://huggingface.co/shardiolabs/shardio-decide-1-FP8
- Página del modelo: https://labs.shardio.ai/models/shardio-decide-1-flash
- Blog de lanzamiento: https://labs.shardio.ai/blog/introducing-shardio-decide-1
- Evaluación SWE-Decision: https://labs.shardio.ai/blog/evaluating-shardio-decide-1-on-swe-decision
- Receta Keystone: https://github.com/shardiolabs/recipes/tree/main/custom/shardio-decide-1
- Backbone Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
