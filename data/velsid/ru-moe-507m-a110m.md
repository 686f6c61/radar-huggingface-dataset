# Velsid/ru-moe-507m-a110m

## Resumen

MoE-64 es un modelo de lenguaje de tipo mixture-of-experts (MoE) para ruso, entrenado desde cero por el autor Velsid como parte de una comparativa controlada entre arquitecturas densas y MoE con el mismo coste computacional por token. Con 507 millones de parametros totales y unos 110 millones activos por token, utiliza 12 capas, dimension 768, 12 cabezas de atencion, RoPE, QK-norm, activacion ReLU² y embeddings atados, con 64 expertos y enrutamiento top-8.

El modelo se publica en dos variantes: `base/` (solo preentrenamiento) y `chat/` (tras SFT y DPO). Su relevancia es principalmente de investigacion: permite estudiar el efecto del bloque MLP disperso frente a uno denso manteniendo fijos tokenizador, corpus, profundidad, anchura, optimizador y presupuesto de tokens (3.000 millones de tokens de Wikipedia en ruso y FineWeb-2 rus_Cyrl).

No es un modelo de proposito general: la propia model card lo describe como un modelo pequeno de investigacion, solo en ruso, con riesgo alto de alucinacion y no apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 12 capas, d=768, 12 cabezas, RoPE, QK-norm, ReLU², embeddings atados; MoE con 64 expertos, top-8, hidden por experto 384 (8 × 384 = 3072) |
| Parametros totales | 507.053.569 |
| Parametros activos | 110.691.841 por token |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 para capas lineales y fp32 para embeddings; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache-2.0 (pesos) |
| Formato de pesos | safetensors / PyTorch (modulo PyTorch propio, no arquitectura `transformers`) |

Otros datos: tokenizador BPE propio de 32k con tokens de chat `<|user|>`, `<|assistant|>` y `<|endoftext|>`; tamano del repositorio 2,1 GB; pipeline `text-generation`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 12 capas con dimension 768 y 12 cabezas de atencion, con RoPE y QK-norm. La innovacion respecto al modelo denso de referencia esta en el bloque MLP: en lugar de un MLP denso, se emplean 64 expertos con enrutamiento top-8 y hidden de 384 por experto, de modo que la anchura efectiva del MLP activo (8 × 384 = 3072) coincide con la del modelo denso. Los embeddings estan atados a la cabeza de salida. Las capas MoE usan un kernel Triton de grouped-GEMM en GPU y una ruta en PyTorch puro en CPU.

El preentrenamiento consume 3.000 millones de tokens de Wikipedia en ruso y FineWeb-2 (rus_Cyrl), en una version filtrada por clusters (`ru110_clean`, 178.710 documentos de FineWeb-2 descartados). La perdida de validacion es 2,7765 en el conjunto original y 2,7308 en el filtrado. El ajuste se realiza en dos fases: SFT v3 sobre 110.488 ejemplos (d0rj/alpaca-cleaned-ru, t-tech/T-Wix con respuestas de hasta 700 tokens y 20.497 preguntas factuales cortas destiladas de la API de DeepSeek, excluyendo las 500 preguntas de evaluacion), con el router congelado y lr 1e-4 durante 1 epoca, intercalando un lote de preentrenamiento cada 8 micro-lotes; y DPO sobre 4.264 pares de preferencia (β=0,1, lr 1e-6, NLL sobre la respuesta elegida con α=1,0, 266 pasos, router congelado), donde la respuesta elegida es una referencia corta de DeepSeek y la rechazada es una respuesta incorrecta del propio modelo.

## Capacidades

- Generacion de texto en ruso, con variante base (continuacion de texto) y variante chat (conversacion multi-turno con tokens de rol).
- Respuestas a preguntas factuales cortas en ruso (evaluado con 500 preguntas y puntuacion por palabra clave).
- Formato conversacional mediante tokens especiales `<|user|>`, `<|assistant|>` y `<|endoftext|>`.
- Razonamiento y matematicas: no documentado como capacidad especifica; el entrenamiento SFT incluye alpaca-cleaned-ru y T-Wix, pero no hay evaluacion publicada de matematicas ni de codigo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ruso; el ingles y el codigo estan fuera de distribucion segun la model card.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre arquitecturas MoE: el modelo forma parte de una comparativa controlada denso vs MoE a igual computo por token, por lo que sirve para reproducir experimentos sobre enrutamiento, numero de expertos y coste de inferencia con el codigo publicado en el repositorio del autor.
- Docencia y experimentacion con modelos desde cero: al ser un modulo PyTorch propio de 507M parametros, es util para estudiar el ciclo completo de preentrenamiento, SFT y DPO en un modelo pequeno y con receta detallada.
- Evaluacion de tecnicas de destilacion: la receta de SFT incluye 20.497 preguntas factuales destiladas de la API de DeepSeek, lo que permite analizar el efecto de la destilacion en modelos pequenos.
- Pruebas de cuantizacion y despliegue en CPU: la ruta en PyTorch puro para CPU y el tamano reducido permiten experimentar con inferencia local sin GPU, aunque no se publican pesos cuantizados.
- Baseline para modelos en ruso de bajo coste: puede usarse como referencia interna de calidad en tareas de generacion y Q&A en ruso antes de escalar a modelos mayores.
- Analisis de fallos y alucinacion: la model card documenta explicitamente que el modelo alucina hechos con confianza, lo que lo hace util como caso de estudio en evaluacion de fiabilidad de modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 preguntas factuales en ruso con puntuacion por palabra clave exacta. `cloze` = modelo preentrenado completando una frase; `t48`/`t200` = respuesta de chat, decodificacion greedy, hasta 48/200 tokens.

| Modelo | Parametros | Val loss (orig) | Val loss (clean) | Pretrain cloze | SFT v3 t48 | Chat t48 | Chat t200 |
|---|---|---|---|---|---|---|---|
| Dense 110M | 110M | 2,8201 | 2,7972 | 89 | 104 | 113 | 113 |
| MoE-24 | 224M total, ~110M activos | 2,7898 | 2,745 | 118 | 127 | 129 | 129 |
| MoE-64 | 507M total, ~110M activos | 2,7765 | 2,7308 | 118 | 114 | 121 | — |
| MoE-64, segunda epoca | 507M total, ~110M activos | 2,6945 | 2,6487 | 137 | 134 | 157 | 157 |

Notas del autor: una sola semilla por modelo; la puntuacion por palabra clave tiene falsos positivos y negativos; el ruido de generacion es de aproximadamente ±5 respuestas entre ejecuciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 507M parametros en bf16, el peso ocupa aproximadamente 1 GB; en la practica, el repositorio completo pesa 2,1 GB. La inferencia en GPU requiere ademas memoria para el kernel Triton de grouped-GEMM y el estado de la cache KV para 1024 tokens de contexto, por lo que una GPU con 4-6 GB de VRAM deberia ser suficiente (estimacion, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con soporte bf16 (por ejemplo, RTX 30/40) es suficiente por tamano; no hay datos de rendimiento en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU consumer: si, por el tamano de 507M parametros y el contexto de 1024 tokens.
- Opciones de despliegue: el modelo es un modulo PyTorch propio (`arch/model_arch.py`), no una arquitectura `transformers`, por lo que no es directamente compatible con vLLM, TGI, llama.cpp ni Ollama. El despliegue documentado es mediante el repositorio `ru-moe-vs-dense` y el script `generate.py`, con ruta Triton en GPU y PyTorch puro en CPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La comparativa natural es la del propio experimento del autor, con el mismo tokenizador, corpus y presupuesto de tokens:

| Modelo | Parametros | Contexto | Licencia | Resultado (chat t48, 500 preguntas) |
|---|---|---|---|---|
| Dense 110M | 110M | 1024 | Apache-2.0 (mismo proyecto) | 113 |
| MoE-24 | 224M total, ~110M activos | 1024 | Apache-2.0 (mismo proyecto) | 129 |
| MoE-64 (este modelo) | 507M total, ~110M activos | 1024 | Apache-2.0 | 121 |
| MoE-64, segunda epoca | 507M total, ~110M activos | 1024 | Apache-2.0 | 157 |

Frente a modelos de la comunidad como ruGPT-3 Small o modelos rusos de tamano similar, no hay datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente que alucina hechos con confianza y que no es seguro para uso en produccion.
- Solo ruso: el ingles y el codigo estan fuera de distribucion.
- Contexto muy corto: 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Evaluacion limitada: una sola semilla por modelo, 500 preguntas con puntuacion por palabra clave (con falsos positivos y negativos) y ruido de generacion de ±5 respuestas.
- Sesgos: no se documentan analisis de sesgos; el corpus procede de Wikipedia y FineWeb-2 en ruso, con los sesgos propios de esas fuentes.
- Licencia: los pesos son Apache-2.0, pero los datos de entrenamiento conservan sus propias licencias (FineWeb-2 y T-Wix: ODC-By; alpaca-cleaned-ru: CC BY 4.0; Wikipedia: CC BY-SA). Parte de los datos de SFT se generaron con la API de DeepSeek, lo que puede afectar a los terminos de uso derivados.
- Compatibilidad: al no ser una arquitectura `transformers`, no funciona con las herramientas estandar de despliegue sin adaptacion.
- No apto para tool calling, agentes ni tareas multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/Velsid/ru-moe-507m-a110m
- Codigo y comparativa denso vs MoE: https://github.com/vel5id/ru-moe-vs-dense
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset alpaca-cleaned-ru: https://huggingface.co/datasets/d0rj/alpaca-cleaned-ru
- Dataset T-Wix: https://huggingface.co/datasets/t-tech/T-Wix
- Dataset Wikipedia RU: https://huggingface.co/datasets/danasone/wikipedia_ru
