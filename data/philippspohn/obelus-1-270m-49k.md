# PhilippSpohn/obelus-1-270m-49k

## Resumen

Obelus-1-270M-49k es un clasificador de texto bidireccional (BidirLM) de 131,8 millones de parametros disenado especificamente para la deteccion de texto generado por IA. Lo publica el autor PhilippSpohn bajo el identificador `PhilippSpohn/obelus-1-270m-49k` en Hugging Face, y se distribuye en formato PyTorch (safetensors, BF16) y ONNX (FP16, INT8 e INT4 con cuantizacion por bloques de 32). El modelo parte de la base BidirLM-270M-Base, un vocabulario podado a 49.000 tokens y un proceso de entrenamiento con QAT (quantization-aware training) que permite ejecutar versiones de 71 a 95,5 MB en entornos muy restringidos.

Su relevancia reside en la combinacion de tamano minimo y salida calibrada: no solo clasifica si un texto contiene IA, sino que devuelve dos logits independientes, uno para la probabilidad de que el texto contenga contenido generado por IA y otro para la fraccion estimada de ese contenido. La model card publica umbrales de operacion a 1,0 % y 0,1 % de falsos positivos (FPR) para cada variante cuantizada, lo que facilita su integracion en pipelines de moderacion o deteccion de plagio generativo con control preciso de la tasa de error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BidirLM (transformer bidireccional) |
| Parametros totales | 131.788.418 (segun metadatos del Hub; la model card lo denomina "270M") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), FP16 ONNX, INT8 ONNX, INT4 (bloques de 32) ONNX |
| Idiomas soportados | no disponibles (la model card lo describe como "multilingual") |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), ONNX (FP16, INT8, INT4) |

## Arquitectura y entrenamiento

Obelus-1-270M-49k es un modelo BidirLM, es decir, un transformer con atencion bidireccional orientado a tareas de clasificacion y comprension de texto completo, en lugar de generacion autorregresiva. El modelo parte de BidirLM-270M-Base y aplica un vocabulario podado a 49.000 tokens, lo que reduce el tamano de las matrices de embedding y la huella final del checkpoint. La model card indica que se empleo QAT (quantization-aware training) para que las variantes INT8 e INT4 mantengan un comportamiento calibrado cercano al de FP16, y que los pesos BF16 fusionados ocupan 263,6 MB.

La salida del modelo son dos logits de forma `[batch, 2]`: `logits[:, 0]` representa la probabilidad de que el texto contenga IA (`p_contains_ai = sigmoid(logits[:, 0] / T)`) y `logits[:, 1]` la fraccion de IA estimada (`ai_fraction = sigmoid(logits[:, 1])`). Para el primer logit se aplica una temperatura de calibracion `T` dependiente de la variante: 2,37 para Q4 y 2,31 para Q8/FP16. La model card publica ademas umbrales operativos para 1,0 % y 0,1 % de FPR (por ejemplo, 0,9509 y 0,9877 en Q4; 0,9729 y 0,9923 en Q8/FP16). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de texto para deteccion de contenido generado por IA, con dos salidas: probabilidad de contener IA y fraccion estimada de IA.
- Control preciso de la tasa de falsos positivos mediante umbrales calibrados a 1,0 % y 0,1 % de FPR por variante.
- Soporte multilingue segun la model card (sin listado de idiomas concreto).
- Ejecucion en entornos de bajos recursos gracias a las variantes ONNX INT8 (133,6 MB) e INT4 (95,5 MB).
- Integracion en pipelines de clasificacion con salida de logits en bruto, apta para post-procesado y calibracion propia.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Moderacion de plataformas de contenido: el modelo puede clasificar publicaciones o comentarios en tiempo real y aplicar un umbral de 1,0 % de FPR para evitar falsos positivos excesivos, con la variante INT8 ejecutandose en CPU.
- Deteccion de ensayos o trabajos academicos generados por IA: la segunda salida (`ai_fraction`) permite estimar que proporcion del texto es sintetica, util para revisiones academicas con umbrales conservadores de 0,1 % de FPR.
- Filtrado en pipelines de cura de datos para entrenamiento: se puede usar para descartar o marcar documentos generados por IA antes de incorporarlos a un dataset de entrenamiento, con la variante Q4 de 95,5 MB como filtro rapido.
- Auditoria de contenido en foros y redes sociales: la salida calibrada permite fijar politicas de sancion o revision humana segun el umbral elegido, integrandolo como paso previo a la revision manual.
- Deteccion en entornos con recursos limitados: al caber en 95,5 MB en INT4 y ejecutarse via ONNX Runtime, puede desplegarse en dispositivos perifericos, contenedores ligeros o funciones serverless con arranque en frio reducido.
- Analisis de campanas de desinformacion: la combinacion de `p_contains_ai` y `ai_fraction` permite priorizar textos con alta fraccion generada por IA para revision editorial, sin necesidad de GPU dedicada.
- Clasificacion por lotes en backend: el formato ONNX permite procesar lotes en CPU con ONNX Runtime o en GPU con TensorRT, integrándose en servicios de clasificacion existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe tecnico en https://athetize.com/#obelus-1 para detalles de arquitectura, entrenamiento y benchmarks, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes. La variante BF16 ocupa 263,6 MB de pesos; FP16 ONNX 264,4 MB; INT8 ONNX 133,6 MB; INT4 ONNX 95,5 MB. El consumo real de memoria depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente; el modelo esta pensado para ejecutarse en CPU. En GPU, tarjetas como RTX 3050, RTX 4060 o superiores no presentan limitacion alguna.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, y tambien en CPU y dispositivos perifericos.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), TensorRT, y carga directa en PyTorch con `modeling_obelus.py`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria con clasificadores de deteccion de IA basados en transformers bidireccionales, pero no se han facilitado cifras de rendimiento ni comparativas con alternativas concretas.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Obelus-1-270M-49k | 131,8 M | no disponible | Deteccion de IA | no disponible | Hugging Face (ONNX y safetensors) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- No se han publicado datos de sesgos ni evaluaciones de robustez frente a adversariales o texto editado manualmente.
- El riesgo de alucinacion no aplica como tal al ser un clasificador, pero si existe riesgo de falsos positivos y falsos negativos; los umbrales publicados a 1,0 % y 0,1 % de FPR ayudan a controlarlo, aunque no se documenta la tasa de falsos negativos.
- La longitud de contexto no esta disponible, lo que limita saber que tamano maximo de texto admite el modelo en una sola pasada.
- Los idiomas soportados no estan listados explicitamente; la model card solo indica "multilingual".
- La discrepancia entre el nombre del modelo ("270M") y los parametros reales (131,8 M) debe tenerse en cuenta al estimar recursos.
- Requiere codigo personalizado (`modeling_obelus.py`, etiqueta `custom_code`), por lo que la carga en frameworks estandar puede necesitar configuracion adicional.
- No se documenta el comportamiento del modelo sobre textos mixtos (humano + IA) mas alla de la salida `ai_fraction`, ni su calibracion en dominios distintos al de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PhilippSpohn/obelus-1-270m-49k
- Informe tecnico de Obelus-1: https://athetize.com/#obelus-1
