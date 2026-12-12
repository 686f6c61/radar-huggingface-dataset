# T0X1N/repro-2512.05325-lynx-probe-1.5b

## Resumen

LYNX probe es un conjunto de tres sondas de confianza (seeds 0, 1 y 2) entrenadas como reproducción a escala reducida del método de salida temprana LYNX para modelos de razonamiento, descrito en el artículo arXiv 2512.05325. No es un modelo generativo completo: es un pequeño clasificador MLP que lee el estado oculto de `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` en palabras clave del razonamiento ("hmm", "wait", "alternatively") y emite un logit que estima la probabilidad de que una respuesta forzada en ese punto sea correcta. Un umbral calibrado sobre MATH convierte ese logit en una decisión de salida anticipada.

El objetivo es reducir el coste de inferencia en modelos que generan cadenas de razonamiento largas: si la sonda detecta que el modelo ya "sabe" la respuesta, se puede forzar la emisión del resultado y ahorrar tokens de pensamiento. La reproducción se declara explícitamente como INCONCLUSIVE: no se encontró un valor de confianza `c` que produjese ahorros en el rango del 50-60 % que reporta el artículo original, aunque los autores advierten que es una ejecución a escala reducida (35 % de la escala del paper) y que debe leerse como "no decidido", no como refutación.

El repositorio es muy ligero (0,0 GB) y contiene únicamente los pesos de las sondas en safetensors más un `config.json` con la especificación de features, calibración y procedencia. Está pensado para investigadores que quieran reproducir o auditar el método, no para uso en producción directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas: Linear(4608, 256) → GELU → Linear(256, 64) → GELU → Linear(64, 1) |
| Parametros totales | no disponible (pesos de la sonda; el modelo base tiene 1,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (revision ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562) |
| Dimension de entrada | 4608 (concatenacion de estados ocultos de las capas 9, 16 y 28) |
| Palabras clave (cues) | hmm, wait, alternatively (palabra completa, insensible a mayusculas) |
| Dataset de calibracion | EleutherAI/hendrycks_math (1.470 problemas, 7 categorias) |

## Arquitectura y entrenamiento

La sonda es una red MLP pequeña que recibe como entrada el estado oculto del modelo base en el primer sub-token de una palabra clave dentro de la cadena de razonamiento. La feature se construye tomando los índices [9, 16, 28] de `output_hidden_states` (0 es el embedding, 28 la capa final), concatenados en ese orden, lo que da 4608 dimensiones. La feature se calcula con un forward en bf16 y se convierte a fp32. Antes de entrar en la red, la feature se normaliza con z-score usando `input_mean` e `input_std` (estadísticas de la partición de entrenamiento, con +1e-6 ya incluido en la desviación).

El entrenamiento se hizo sobre 1.470 problemas de MATH (140 de entrenamiento y 70 de calibración por categoría, 7 categorías), frente a los 4.200 del artículo original, lo que supone el 35 % de la escala del paper. Se recogieron 7.667 cues de calibración, de los cuales el 47,1 % tenían respuesta forzada correcta, con hasta 25 cues por rollout. Se entrenaron tres seeds (0, 1 y 2) con 6-7 épocas; la seed 0 es la que decide el veredicto y las otras dos solo se reportan. La regla de salida implementada es la del texto del artículo (sin código upstream): k = ceil((m0+1)·c), salida si el logit supera el k-ésimo menor logit de cues incorrectos de calibración, con +inf si k > m0. La garantía de cobertura del paper requiere intercambiabilidad entre cues de calibración y de uso, que aquí no se cumple (calibración en MATH, uso en GSM8K).

## Capacidades

- Estimación de confianza en puntos concretos de una cadena de razonamiento (no genera texto por sí misma).
- Decisión de salida temprana: dado un logit y un umbral calibrado, indica si conviene forzar la respuesta en ese cue.
- Soporte de tres niveles de confianza precalibrados: c = 0,97, 0,95, 0,90, 0,80 y 0,70, con umbrales por seed en `config.json`.
- Tres seeds independientes para análisis de variabilidad (aunque solo la seed 0 decide el veredicto).
- Integración con `transformers` para extraer features del modelo base y con `safetensors`/`torch` para cargar la sonda.
- No soporta tool calling, agentes, visión, audio ni multilingüismo más allá de lo que herede el modelo base.
- No es un modelo de chat ni de generación: es un componente auxiliar de inferencia.

## Casos de uso

- Investigación en salida temprana: servir como referencia reproducible para comparar implementaciones del método LYNX sobre el mismo modelo base y el mismo dataset de calibración.
- Auditoría de métodos publicados: el repositorio incluye protocolo pre-registrado y resultados completos en el Space asociado, lo que permite verificar cada número y detectar discrepancias con el paper.
- Reducción de coste en pipelines de razonamiento: en un servicio que ejecute DeepSeek-R1-Distill-Qwen-1.5B con cadenas largas, la sonda puede insertarse para decidir si se corta la generación en un cue y se fuerza la respuesta, ahorrando tokens de pensamiento (con la advertencia de que la reproducción no confirma los ahorros del paper).
- Estudio de calibración conforme: el código y los umbrales permiten analizar empíricamente la cobertura de la regla de salida cuando calibración y uso no son intercambiables (MATH vs GSM8K).
- Análisis de variabilidad entre seeds: las tres seeds con umbrales distintos permiten estudiar cuánto varía la decisión de salida con la inicialización, un aspecto poco reportado en la literatura.
- Docencia y formación: ejemplo compacto y bien documentado de cómo se construye una sonda de confianza sobre estados ocultos y cómo se calibra un umbral con garantías estadísticas.
- Baseline para nuevos métodos: cualquier propuesta de early-exit sobre modelos de razonamiento puede compararse contra estos pesos y este protocolo.

## Benchmarks y rendimiento

Resultados de la seed 0 en GSM8K test (1.319 problemas, greedy), reconstruidos a partir del replay de las trazas guardadas:

| c | Ahorro de tokens (pp) | Precision (%) | Tasa de salida (%) |
|---|---|---|---|
| 0,97 | 65,10 | 81,35 | 88,2 |
| 0,95 | 70,04 | 80,97 | 91,5 |
| 0,90 | 78,27 | 77,94 | 95,2 |
| 0,80 | 86,80 | 68,01 | 98,2 |
| 0,70 | 90,64 | 52,24 | 98,9 |

Umbrales calibrados por seed (k-ésimo menor logit de cues incorrectos, k = ceil((m0+1)·c), m0 = 4.057):

| Seed | Rol | Epocas | c = 0,97 | c = 0,95 | c = 0,90 | c = 0,80 | c = 0,70 |
|---|---|---|---|---|---|---|---|
| 0 | decide el veredicto | 7 | 2,504 | 2,197 | 1,705 | 0,787 | 0,038 |
| 1 | solo reporte | 6 | 1,921 | 1,510 | 0,944 | 0,204 | -0,351 |
| 2 | solo reporte | 7 | 2,166 | 1,788 | 1,145 | 0,181 | -0,510 |

No se han publicado resultados de benchmarks del modelo base en la información disponible. El veredicto de la reproducción es INCONCLUSIVE: no se halló un valor de c con ahorros en el rango del 50-60 % reportado por el paper.

## Requisitos de hardware

- VRAM para la sonda: despreciable (MLP de 4608→256→64→1, unos pocos MB en float32).
- VRAM para el modelo base: depende de la cuantización; en bf16 el modelo de 1,5B ocupa aproximadamente 3 GB de pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) puede ejecutar el modelo base en bf16 o cuantizado; para extraer features de las capas 9, 16 y 28 no se requiere hardware especial.
- Cabe en GPU consumer: sí, holgadamente, incluso en GPUs de 8 GB con cuantización.
- Opciones de despliegue: `transformers` + `torch` + `safetensors` para la sonda; el modelo base puede servirse con vLLM, TGI, llama.cpp u Ollama, aunque la extracción de `output_hidden_states` en los cues requiere acceso a los estados ocultos, lo que limita el uso a frameworks que los expongan (transformers de forma nativa).
- Latencia y throughput: no disponibles. El coste añadido de la sonda es un forward MLP sobre una feature de 4608 dimensiones por cue, negligible frente al coste del modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LYNX probe (este) | Sonda de confianza sobre R1-Distill-Qwen-1.5B | MLP pequeño (~1,2M aprox., no confirmado) | no aplica | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | Modelo generativo base | 1,5B | no disponible | no disponible en la informacion | Hugging Face |
| Metodos de early-exit alternativos (p. ej. calibracion conforme generica) | Sondas o clasificadores auxiliares | variable | no aplica | variable | no disponible |

No se dispone de datos de benchmarks comparativos con otras sondas de early-exit en la información proporcionada, por lo que la comparativa de rendimiento se limita a los resultados de la tabla anterior frente al comportamiento del paper original (que reporta ahorros del 50-60 %, no reproducidos aquí).

## Limitaciones y advertencias

- Veredicto INCONCLUSIVE: la reproducción no confirma los ahorros del paper; no debe citarse como validación del método.
- Escala reducida: 1.470 problemas frente a 4.200 del paper (35 %), lo que limita la potencia estadística.
- Una sola ejecución y un solo modelo base; las tres seeds difieren visiblemente entre sí (umbrales en c = 0,90 de 1,705, 0,944 y 1,145), lo que indica alta sensibilidad a la inicialización.
- La regla de salida implementada es la del texto del paper, no el código upstream; puede haber discrepancias de implementación.
- La garantía de cobertura requiere intercambiabilidad entre cues de calibración y de uso; aquí se calibra en MATH y se evalúa en GSM8K, lo que rompe ese supuesto.
- Riesgo de alucinación: la sonda puede decidir salir en un punto donde la respuesta forzada es incorrecta; a c = 0,70 la precisión cae al 52,24 %.
- Sesgos: no se han documentado sesgos específicos de la sonda; hereda los del modelo base, no evaluados en esta información.
- Idiomas: no se especifican; las palabras clave ("hmm", "wait", "alternatively") son en inglés, lo que limita su uso a cadenas de razonamiento en ese idioma.
- Licencia MIT permite uso comercial de la sonda, pero el modelo base tiene su propia licencia (no detallada aquí) que debe verificarse por separado.
- No es un modelo de producción: carece de pipeline, de documentación de despliegue y de evaluación fuera de GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/T0X1N/repro-2512.05325-lynx-probe-1.5b
- Space con resultados completos y protocolo pre-registrado: https://huggingface.co/spaces/T0X1N/repro-2512.05325-lynx
- Dataset de salidas: https://huggingface.co/datasets/T0X1N/repro-2512.05325-lynx-outputs
- Articulo original: https://arxiv.org/abs/2512.05325
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Dataset de calibracion: https://huggingface.co/datasets/EleutherAI/hendrycks_math
