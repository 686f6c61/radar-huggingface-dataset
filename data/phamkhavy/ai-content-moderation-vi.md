# PhamKhaVY/AI-Content-Moderation-VI

## Resumen

SensitiveAI Vietnamese Hate Speech Detection (`sensitiveai-vi-custom`) es un modelo de clasificacion de texto en vietnamita desarrollado por PhamKhaVY para moderacion de contenido en tres clases: discurso de odio (HATE), lenguaje ofensivo (OFFENSIVE) y comentario limpio (CLEAN). Se construye sobre el encoder `microsoft/mdeberta-v3-base` (12 capas, dimension oculta 768) al que se anade una cabeza de clasificacion personalizada con pooling multivista (CLS + media enmascarada + max enmascarado), entrenada sobre el conjunto UIT-ViHSD con 33.398 comentarios de redes sociales vietnamitas.

El modelo resuelve un problema concreto: la falta de clasificadores abiertos y ajustados especificamente para vietnamita en tareas de moderacion, un idioma con recursos limitados frente a ingles o chino. Con una ventana de 256 tokens y licencia MIT, esta pensado como apoyo a decisiones en colas de revision con intervencion humana (human-in-the-loop), no como filtro automatico sin supervision.

Es relevante ahora porque los benchmarks publicados por el autor alcanzan un 87,62 % de accuracy y un Macro-F1 de 65,75 % (66,08 % de media en 3 semillas) en el split de test de UIT-ViHSD (N = 6.680), con un Macro ROC-AUC de 0,8842-0,9026, cifras utiles para tareas de triaje aunque con margen claro en la clase OFFENSIVE, cuyo F1 se queda en torno al 44,9 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mDeBERTa-v3-base) con cabeza MLP de pooling multivista personalizada |
| Parametros totales | No disponible (el encoder mDeBERTa-v3-base tiene ~278M; el checkpoint completo ocupa 0,6 GB, pero el autor no declara el total exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder/model.safetensors` y `head.safetensors`) |
| Tarea | Clasificacion de texto multietiqueta excluyente, 3 clases (HATE, OFFENSIVE, CLEAN) |
| Dataset de entrenamiento | UIT-ViHSD (33.398 comentarios en vietnamita, version limpiada) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El backbone es `microsoft/mdeberta-v3-base`: 12 capas, tamano oculto 768, tokenizador SentencePiece y una longitud maxima de secuencia de 256 tokens. Sobre el encoder se aplica una cabeza propia (`head.safetensors`) que concatena tres vistas de pooling sobre los tokens validos: el vector `[CLS]` (768), la media enmascarada (768) y el maximo enmascarado (768), formando un vector de 2.304 dimensiones. Ese vector pasa por `LayerNorm(2304) → Linear(2304 → 512) → GELU → Dropout(0.1) → LayerNorm(512) → Dropout(0.1) → Linear(512 → 3)`.

El entrenamiento usa AdamW con tasa de aprendizaje diferenciada (2e-5 en el encoder y 5e-4 en la cabeza), pesos de clase inversos a la frecuencia, label smoothing de 0,05 y parada temprana seleccionando por Macro-F1 en validacion. La clase OFFENSIVE representa aproximadamente el 6,65 % del conjunto de test, lo que explica en parte su bajo F1. El autor advierte de que, al incluir una cabeza personalizada, el checkpoint no puede cargarse con `AutoModelForSequenceClassification` estandar y debe usarse el codigo de inferencia proporcionado o el paquete del pipeline.

## Capacidades

- Clasificacion de texto en vietnamita en tres clases: HATE, OFFENSIVE y CLEAN.
- Deteccion de discurso de odio dirigido a individuos o grupos.
- Deteccion de lenguaje ofensivo o obsceno sin odio dirigido.
- Salida de probabilidades por clase (softmax), apta para umbrales ajustables en colas de revision.
- Capacidad de fusionarse con reglas (rule fusion) segun los resultados publicados por el autor.
- No soporta generacion de texto, razonamiento multietapa, tool calling, vision ni audio.
- Soporte multilingue limitado al vietnamita.
- Interfaz via API de texto clasico (`encoder/` + `head.safetensors`) y compatibilidad con el paquete `sensitiveai-bilingual-pipeline`.

## Casos de uso

- Moderacion previa de comentarios en redes sociales: el modelo clasifica cada comentario en HATE, OFFENSIVE o CLEAN con probabilidad por clase y permite enrutar los comentarios etiquetados como HATE a una cola de revision humana con prioridad.
- Triaje en plataformas de noticias en vietnamita: se aplica sobre los comentarios de lectores antes de publicarlos, usando el umbral de probabilidad en HATE para separar revision automatica de revision humana.
- Apoyo a sistemas de reputacion y comunidad: deteccion de usuarios recurrentes que generan lenguaje ofensivo, usando los scores OFFENSIVE y HATE como senal agregada.
- Integracion en pipelines de moderacion existentes: el codigo de inferencia PyTorch permite ejecutarlo como clasificador dentro de un servicio propio de moderacion junto a reglas lexicales, ya que el autor reporta mejoras ligeras al combinarlo con rule fusion.
- Investigacion academica en PLN vietnamita: base reutilizable para experimentos de deteccion de hate speech con el benchmark UIT-ViHSD, comparable con otras aproximaciones sobre el mismo dataset.
- Analisis de datos sociales: clasificar grandes volumenes de comentarios historicos para estudiar la prevalencia de contenido ofensivo y su evolucion temporal.
- Filtrado previo en chatbots y sistemas de atencion al cliente: marcar mensajes de entrada antes de pasarlos a un modelo generativo, evitando respuestas a entradas abusivas o activando protocolos de seguridad.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test de UIT-ViHSD (N = 6.680):

| Configuracion | Accuracy | Macro-F1 | HATE F1 | OFFENSIVE F1 | CLEAN F1 | Macro ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Standalone (seed 42) | 87,62 % | 65,75 % | 58,30 % | 44,93 % | 94,03 % | 0,8842 |
| Media de 3 semillas (42-44) | 87,60 ± 0,12 % | 66,08 ± 0,37 % | 60,70 ± 1,18 % | no disponible | no disponible | 0,9026 ± 0,0056 |
| Con rule fusion (ViHSD) | 87,74 % | 66,02 % | 59,06 % | 44,94 % | 94,07 % | no disponible |

No se han publicado comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia FP32 (formato en el que se entrega el encoder): en torno a 1,1-1,2 GB solo de pesos y varias decenas de MB adicionales de activaciones por lote pequeno; con batch grande la cifra escala con la longitud de secuencia (max 256 tokens).
- En FP32 cabe holgadamente en GPU de consumo como RTX 3060, RTX 3070, RTX 4060, RTX 4090; tambien en T4, L4, A10, A100 y H100.
- No se proporciona version cuantizada; el autor no publica GGUF ni checkpoint en FP16/BF16, aunque el codigo usa `.float().eval()` explicito, por lo que la cuantizacion requeriria conversion manual.
- Opciones de despliegue: PyTorch directo con transformers y safetensors (codigo de inferencia en la model card), o bien el paquete `sensitiveai-bilingual-pipeline` con `CheckpointPredictor`. No se ha publicado integracion con vLLM, llama.cpp, Ollama ni TGI, y no es directamente compatible con vLLM/TGI sin envolver la cabeza personalizada en un modelo de clasificacion estandar.
- Latencia y throughput: no disponibles en la informacion publicada. Con 12 capas y secuencias de hasta 256 tokens, un despliegue en GPU moderna suele manejar decenas de peticiones por segundo en batch, pero es una estimacion no confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en UIT-ViHSD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SensitiveAI VI (`PhamKhaVY/AI-Content-Moderation-VI`) | mDeBERTa-v3-base + cabeza custom (total no declarado) | 256 tokens | 87,62 % accuracy, Macro-F1 65,75 (test de su propio pipeline) | MIT | Hugging Face, 0 descargas |
| `microsoft/mdeberta-v3-base` sin ajustar | ~278M | 512 tokens | No aplica (encoder generalista sin cabeza de clasificacion) | MIT | Hugging Face |
| Clasificadores vietnamitas sobre PhoBERT-base | ~135M | 256 tokens | No disponible en la informacion proporcionada | Apache 2.0 / MIT segun variante | Hugging Face |
| Otros modelos de hate speech en vietnamita sobre UIT-ViHSD | no disponible | no disponible | No disponible en la informacion proporcionada | no disponible | Hugging Face |

No se han encontrado en la informacion proporcionada resultados comparativos publicados por el autor frente a otros clasificadores de hate speech en vietnamita.

## Limitaciones y advertencias

- Riesgo de sesgo heredado del modelo base mDeBERTa-v3-base y del dataset UIT-ViHSD (comentarios de redes sociales vietnamitas), con la distribucion de clases y anotaciones propia del dataset.
- F1 bajo en OFFENSIVE (alrededor del 44,9 %), segun el autor por ambiguedad de etiquetas y baja frecuencia de la clase (6,65 % del test). Los falsos negativos en esta clase son frecuentes.
- Ventana de contexto limitada a 256 tokens: los comentarios largos se truncan y pueden perder informacion relevante.
- El autor advierte explicitamente de que el modelo esta disenado como apoyo a la decision con revision humana, no como filtro automatico.
- No maneja bien teencode ofuscado ni palabras con diacriticos omitidos (la model card queda truncada en esa advertencia, pero apunta a esa limitacion).
- Solo vietnamita: no cubre otros idiomas ni mezcla de idiomas.
- Al usar una cabeza personalizada, no es compatible con las clases estandar `AutoModelForSequenceClassification`, lo que complica su integracion en pipelines automaticos.
- Licencia MIT: permite uso comercial y modificacion, sin garantias.
- El checkpoint no incluye version cuantizada ni scripts de despliegue para servidores de inferencia (vLLM/TGI), lo que anade trabajo de integracion.
- Modelo con 0 descargas y 0 likes en Hugging Face, por lo que no hay evidencia comunitaria de su robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PhamKhaVY/AI-Content-Moderation-VI
- Repositorio del pipeline completo del autor: https://huggingface.co/phamkhavy/sensitiveai-bilingual-pipeline
- Modelo base: `microsoft/mdeberta-v3-base` (https://huggingface.co/microsoft/mdeberta-v3-base)
- Dataset UIT-ViHSD (UIT-ViHSD, Vietnamese Hate Speech Detection): https://huggingface.co/datasets/uitnlp/vietnamese-hate-speech-detection (referencia al dataset empleado)
- No se han encontrado en la informacion proporcionada papers, demos ni blogs adicionales enlazados por el autor.
