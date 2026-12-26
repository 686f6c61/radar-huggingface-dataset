# Wylker/distilbert-base-uncased-finetuned-emotion

## Resumen

`Wylker/distilbert-base-uncased-finetuned-emotion` es un modelo de clasificacion de texto derivado de `distilbert-base-uncased`, ajustado por el usuario Wylker para clasificar emociones en seis categorias (`sadness`, `joy`, `love`, `anger`, `fear`, `surprise`) sobre textos en ingles de tipo Twitter. Se trata de un encoder Transformer destilado de 6 capas con 66.958.086 parametros, sin cabeza generativa: su salida es una distribucion de probabilidad sobre las seis clases.

El ajuste se ha realizado sobre el dataset `dair-ai/emotion` y reporta un 94,25 % de exactitud y un F1 ponderado de 0,9431 en validacion (n=2000), y un 92,70 % de exactitud y 0,9282 de F1 ponderado en test (n=2000). El modelo incorpora una estrategia de ponderacion de clases por frecuencia inversa con raiz cuadrada que mejora de forma notable la recuperacion de la clase minoritaria `surprise`.

Su relevancia practica es la de un clasificador ligero, de bajo coste computacional y con licencia Apache 2.0, adecuado para tareas de moderacion, analisis de sentimiento a nivel de emocion y enrutado de conversaciones en produccion, aunque su alcance queda limitado al ingles y a dominios cercanos al texto social corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parametros totales | 66.958.086 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (DistilBERT base usa 512 tokens en el modelo original) |
| Tipos de cuantizacion | No disponible; pesos en safetensors, cuantizable a FP16/BF16/INT8 por herramientas externas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification |
| Numero de clases | 6 (`sadness`, `joy`, `love`, `anger`, `fear`, `surprise`) |
| Tamano del repositorio | 0,3 GB |
| Dataset de ajuste | dair-ai/emotion |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder Transformer de 6 capas obtenido por destilacion de BERT base, con vocabulario en minusculas y 66 millones de parametros. Sobre esa base se ha anadido una cabeza de clasificacion de secuencia con seis salidas, ajustada de extremo a extremo sobre el dataset `dair-ai/emotion`.

El entrenamiento emplea AdamW con `lr=3e-5` y `weight_decay=0.01`, planificador coseno con `warmup_ratio=0.1`, `batch_size=32` con `group_by_length=True` (padding dinamico), 4 epocas y precision mixta BF16 con `seed=42`. El mejor checkpoint se selecciona por F1 ponderado de validacion. Para mitigar el desequilibrio de clases se usa una entropia cruzada ponderada por frecuencia inversa con raiz cuadrada (`sadness=0.618`, `joy=0.577`, `love=1.170`, `anger=0.909`, `fear=0.960`, `surprise=1.766`), lo que eleva la recuperacion (recall) de la clase `surprise` en validacion del 79,01 % al 92,59 % (+13,58 puntos porcentuales).

## Capacidades

- Clasificacion de texto en seis emociones (`sadness`, `joy`, `love`, `anger`, `fear`, `surprise`) con probabilidades por clase.
- Analisis de sentimiento a nivel de emocion sobre textos cortos en ingles, especialmente de estilo Twitter.
- Inferencia ligera con `pipeline("text-classification")` de Transformers, con soporte de `top_k=None` para devolver todas las clases.
- Manejo razonable de clases minoritarias gracias a la ponderacion de perdida, con mejora documentada en `surprise`.
- Salida determinista de probabilidades: admite umbrales por clase y agregacion posterior por lotes.
- No dispone de generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso; es un clasificador puro.

## Casos de uso

- Moderacion de comentarios y redes sociales: clasificar mensajes entrantes en emociones para priorizar revision de contenido con `anger` o `fear` alto, usando un encoder de 66M parametros que permite procesar grandes volumenes en CPU o GPU pequena.
- Analisis de sentimiento de marca: agrupar menciones en ingles de Twitter por emocion y calcular la distribucion semanal por producto o campana, aprovechando el ajuste especifico sobre `dair-ai/emotion`.
- Enrutado de tickets de soporte: etiquetar el tono emocional de un correo o chat antes de asignarlo a un agente humano, con umbrales configurables por clase.
- Filtrado de toxicidad contextual: combinar la salida de `anger` y `fear` con un moderador clasico para reducir falsos positivos en foros en ingles.
- Monitorizacion de salud mental en foros: detectar mensajes con `sadness` alta para activar protocolos de acompanamiento, con revision humana obligatoria.
- Investigacion en psicologia computacional: usar el modelo como linea base reproducible para experimentos de clasificacion emocional, con licencia Apache 2.0 y pesos en safetensors.
- Analisis de encuestas abiertas cortas en ingles: procesar respuestas de texto libre por lotes con `pipeline`, con coste minimo de inferencia.

## Benchmarks y rendimiento

Resultados reportados en la model card (dataset `dair-ai/emotion`):

| Split | Accuracy | Weighted F1 | Macro F1 | Loss |
|---|---:|---:|---:|---:|
| Validacion (n=2000) | 94,25 % | 0,9431 | 0,9193 | 0,1478 |
| Test (n=2000) | 92,70 % | 0,9282 | 0,8863 | 0,1517 |

F1 por clase:

| Emocion (`id`) | Precision validacion | Recall validacion | F1 validacion | F1 test |
|---|---:|---:|---:|---:|
| `sadness` (0) | 0,9636 | 0,9636 | 0,9636 | 0,9665 |
| `joy` (1) | 0,9781 | 0,9503 | 0,9640 | 0,9497 |
| `love` (2) | 0,8594 | 0,9270 | 0,8919 | 0,8408 |
| `anger` (3) | 0,9552 | 0,9309 | 0,9429 | 0,9259 |
| `fear` (4) | 0,8962 | 0,8962 | 0,8962 | 0,8767 |
| `surprise` (5) | 0,7979 | 0,9259 | 0,8571 | 0,7582 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,27-0,4 GB solo para pesos (66,96M parametros, ~268 MB por parametro en FP32); en FP16/BF16, unos 130-170 MB adicionales de activaciones para lotes pequenos.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier GPU con al menos 1 GB de VRAM (RTX 3050, RTX 4060, T4, L4, A10, A100 o H100, estas ultimas muy sobredimensionadas para la tarea).
- Cabe holgadamente en GPU de consumo y en CPU: la inferencia en CPU con ONNX o PyTorch es viable para lotes moderados.
- Opciones de despliegue: `transformers` (pipeline), exportacion a ONNX y `optimum`, `torchscript`, y despliegue en `TGI` o `vLLM` (este ultimo orientado a generacion, no ideal para clasificacion). Tambien puede servirse mediante un microservicio HTTP propio o FastAPI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Wylker/distilbert-base-uncased-finetuned-emotion` | 66,96M | No disponible en la informacion (base DistilBERT: 512 tokens) | Clasificacion de emociones (6 clases) | Apache 2.0 | Hugging Face |
| `distilbert/distilbert-base-uncased` | 66,96M | 512 tokens (modelo base) | Encoder de proposito general | Apache 2.0 | Hugging Face |
| `bhadresh-savani/distilbert-base-uncased-emotion` | ~66,96M (no confirmado en esta ficha) | 512 tokens (base DistilBERT) | Clasificacion de emociones | No disponible | Hugging Face |
| `j-hartmann/emotion-english-distilroberta-base` | ~82M (RoBERTa distilada, dato no confirmado aqui) | 512 tokens (base distilroberta) | Clasificacion de emociones | No disponible | Hugging Face |

Nota: los datos de los modelos comparables no estan presentes en la informacion proporcionada y se indican como referencia general; no se han verificado en esta ficha.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); el uso con textos en castellano u otros idiomas produce etiquetas poco fiables.
- Ajustado sobre `dair-ai/emotion`, un dataset de tweets cortos: el rendimiento puede degradarse en textos largos, formales o de dominio tecnico.
- La clase `surprise` presenta el F1 mas bajo (0,7582 en test) y precision de validacion de 0,7979, por lo que conviene aplicar umbrales y revision humana en esa clase.
- La ponderacion de clases mejora el recall de clases minoritarias a costa de precision; puede aumentar los falsos positivos de `love` y `surprise`.
- No es un modelo generativo: no puede explicar sus decisiones ni mantener conversacion.
- El modelo se publico con fecha 2026-12-26 y cuenta con 0 descargas y 0 likes en el momento de la consulta; no existe validacion externa independiente de los resultados reportados.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.
- Los resultados de la model card no especifican la composicion completa del dataset de entrenamiento ni los sesgos demograficos; se recomienda evaluar sesgos antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Wylker/distilbert-base-uncased-finetuned-emotion
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
