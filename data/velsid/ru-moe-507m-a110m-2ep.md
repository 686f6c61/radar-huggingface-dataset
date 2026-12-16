# Velsid/ru-moe-507m-a110m-2ep

## Resumen

Velsid/ru-moe-507m-a110m-2ep es un modelo de lenguaje en ruso entrenado desde cero por el autor Velsid como parte de un experimento controlado de comparación entre arquitecturas densas y MoE (mixture of experts) con igual coste computacional por token. El modelo emplea una arquitectura MoE con 64 expertos y top-8, con 507 millones de parámetros totales y aproximadamente 110 millones activos por token, una longitud de contexto de 1024 tokens y un tokenizador BPE propio de 32.000 entradas.

El checkpoint corresponde a la segunda pasada de preentrenamiento sobre el mismo corpus de aproximadamente 3.000 millones de tokens de ruso (Wikipedia y FineWeb-2), seguida de una receta de ajuste supervisado (SFT v3) y DPO. El interés del modelo es principalmente de investigación: permite estudiar cómo se comporta un MoE pequeño frente a un denso de igual anchura activa, con resultados de evaluación pública sobre 500 preguntas factuales en ruso.

Se distribuye bajo licencia Apache-2.0, con pesos en safetensors y una implementación propia de PyTorch (no compatible con `transformers`), lo que condiciona su despliegue a herramientas del repositorio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 12 capas, d=768, 12 cabezas, RoPE, QK-norm, activacion ReLU², embeddings atados; 64 expertos, top-8, oculta de experto 384 (8 × 384 = 3072) |
| Parametros totales | 507.053.569 |
| Parametros activos | 110.691.841 por token |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 para capas lineales y fp32 para embeddings) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (directorios `base/` y `chat/`), `tokenizer.json` propio |

## Arquitectura y entrenamiento

El modelo es un transformer de 12 capas con dimensión 768 y 12 cabezas de atención, con RoPE, QK-norm, activación ReLU² y embeddings atados entre entrada y salida. La innovación principal reside en el bloque MLP: en lugar de una MLP densa, emplea 64 expertos con enrutamiento top-8 y una dimensión oculta por experto de 384, de modo que la anchura activa de la MLP (8 × 384 = 3072) coincide con la del modelo denso de referencia de 110 millones de parámetros. El enrutador se mantiene congelado durante SFT y DPO. En GPU, las capas MoE usan un kernel Triton de grouped-GEMM; en CPU existe una ruta en PyTorch puro.

El preentrenamiento cubre 3.000 millones de tokens de ruso procedentes de Wikipedia y FineWeb-2 (rus_Cyrl), en una versión filtrada por clústeres de temática (`ru110_clean`, con 178.710 documentos de FineWeb-2 eliminados). Este checkpoint realiza una segunda pasada sobre el mismo corpus con un nuevo calendario coseno, pico de learning rate 1e-3 y 15.258 pasos. Después se aplica SFT v3 sobre 110.488 ejemplos (alpaca-cleaned-ru y T-Wix con respuestas de hasta 700 tokens, más 20.497 preguntas factuales cortas destiladas de la API de DeepSeek, excluyendo las 500 preguntas de evaluación) y DPO con 4.079 pares de preferencia (β=0,1, lr=1e-6, 254 pasos). La pérdida de validación final es de 2,6945 sobre el conjunto original y 2,6487 sobre el filtrado.

## Capacidades

- Generación de texto en ruso con modo chat mediante tokens especiales `user`, `assistant` y `endoftext`.
- Responder preguntas factuales cortas en ruso (evaluado con 500 preguntas y puntuación por palabra clave).
- Completado de frases (modo cloze) en el checkpoint `base/`.
- Ajuste conversacional tras SFT y DPO, con respuestas preferentemente breves.
- No soporta tool calling ni function calling de forma documentada.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No tiene capacidades multimodales (ni visión ni audio).
- El inglés y el código están fuera de distribución según el propio autor.

## Casos de uso

- Investigación sobre arquitecturas MoE: el modelo forma parte de un experimento controlado denso frente a MoE con igual coste por token, por lo que es adecuado para reproducir y extender estudios de escalado y enrutamiento de expertos.
- Evaluación de recetas de alineación en modelos pequeños: la secuencia preentrenamiento, SFT y DPO está documentada con hiperparámetros y conjuntos de datos, lo que permite comparar variantes de ajuste en ruso con presupuesto reducido.
- Completado de texto en ruso para tareas de laboratorio: el checkpoint `base/` puede usarse en experimentos de modelado de lenguaje y cálculo de perplejidad sobre corpus rusos.
- Docencia y formación: su tamaño (507 millones totales, 110 millones activos) y su implementación en PyTorch permiten estudiar el funcionamiento interno de un MoE en un entorno manejable.
- Prototipado de asistentes conversacionales en ruso de dominio acotado: el checkpoint `chat/` responde preguntas cortas con un contexto de 1024 tokens, suficiente para diálogos breves de laboratorio.
- Referencia para comparativas de cuantización y despliegue: al publicarse en bf16/fp32 y con rutas de ejecución en GPU (Triton) y CPU, sirve para medir latencia y throughput de MoE pequeños en hardware consumer.
- Generación de preguntas y respuestas sintéticas de apoyo en pipelines de datos rusos, siempre con revisión humana por el riesgo de alucinación.

## Benchmarks y rendimiento

Evaluación sobre 500 preguntas factuales en ruso con puntuación por palabra clave exacta. `cloze` = modelo preentrenado completando una frase; `t48`/`t200` = respuesta de chat con decodificación greedy hasta 48/200 tokens.

| Modelo | Params | Val loss (orig) | Val loss (clean) | Pretrain cloze | SFT v3 t48 | Chat t48 | Chat t200 |
|---|---|---|---|---|---|---|---|
| Dense 110M | 110M | 2,8201 | 2,7972 | 89 | 104 | 113 | 113 |
| MoE-24 (224M total, ~110M activos) | 224M | 2,7898 | 2,745 | 118 | 127 | 129 | 129 |
| MoE-64 (507M total, ~110M activos) | 507M | 2,7765 | 2,7308 | 118 | 114 | 121 | — |
| MoE-64, segunda época (507M total, ~110M activos) | 507M | 2,6945 | 2,6487 | 137 | 134 | 157 | 157 |

Notas del autor: una sola semilla por modelo, la puntuación por palabra clave tiene falsos positivos y negativos, y el ruido de generación es de aproximadamente ±5 respuestas entre ejecuciones. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en bf16 para los 507 millones de parámetros totales, más overhead de activaciones y del kernel Triton; en fp32, aproximadamente 2 GB.
- GPU recomendadas: cualquier GPU con soporte de Triton para la ruta rápida (por ejemplo, RTX 3090, RTX 4090, A100, H100). En CPU funciona mediante la ruta en PyTorch puro, con menor rendimiento.
- Cabe holgadamente en GPU consumer: una RTX 3060 de 12 GB o incluso GPUs de 4-8 GB son suficientes para el modelo en bf16.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, TGI ni llama.cpp; el despliegue se realiza con el repositorio del autor (`generate.py` y `arch/model_arch.py`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params totales / activos | Contexto | Rendimiento (500 preguntas factuales, chat t48) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velsid/ru-moe-507m-a110m-2ep | 507M / ~110M | 1024 | 157 (t200) | Apache-2.0 | Hugging Face, PyTorch propio |
| Dense 110M (mismo experimento) | 110M / 110M | 1024 | 113 | Apache-2.0 (según el experimento) | Repositorio del autor |
| MoE-24 (mismo experimento) | 224M / ~110M | 1024 | 129 | Apache-2.0 (según el experimento) | Repositorio del autor |
| MoE-64 primera época (mismo experimento) | 507M / ~110M | 1024 | 121 | Apache-2.0 (según el experimento) | Hugging Face |

No se dispone de comparación con modelos rusos de terceros en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que estos modelos pequeños de investigación alucinan hechos con confianza y no son seguros para ningún uso en producción.
- Solo ruso: el inglés y el código están fuera de distribución.
- Contexto muy limitado (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Evaluación con una sola semilla, puntuación por palabra clave con falsos positivos y negativos, y ruido de generación de ±5 respuestas: los resultados deben interpretarse como orientativos.
- El modelo no es compatible con `transformers` ni con servidores de inferencia estándar, lo que añade coste de integración.
- Sesgos conocidos: no documentados en la información disponible; el corpus (Wikipedia y FineWeb-2 filtrado) puede introducir sesgos temáticos y de dominio.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento conservan sus licencias (FineWeb-2 y T-Wix: ODC-By; alpaca-cleaned-ru: CC BY 4.0; Wikipedia: CC BY-SA) y parte de los datos de SFT se generaron con la API de DeepSeek, lo que puede afectar a usos comerciales derivados.
- El enrutador permanece congelado durante SFT y DPO, por lo que la especialización de expertos no se ajusta en las fases de alineación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Velsid/ru-moe-507m-a110m-2ep
- Repositorio del experimento: https://github.com/vel5id/ru-moe-vs-dense
- Conjunto de datos FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Conjunto de datos alpaca-cleaned-ru: https://huggingface.co/datasets/d0rj/alpaca-cleaned-ru
- Conjunto de datos T-Wix: https://huggingface.co/datasets/t-tech/T-Wix
- Conjunto de datos Wikipedia en ruso: https://huggingface.co/datasets/danasone/wikipedia_ru
