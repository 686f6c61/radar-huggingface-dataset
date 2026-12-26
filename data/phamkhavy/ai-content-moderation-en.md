# PhamKhaVY/AI-Content-Moderation-EN

## Resumen

AI-Content-Moderation-EN es un modelo de clasificación de texto en inglés desarrollado por PhamKhaVY (proyecto SensitiveAI / Frevia) para la detección de discurso de odio y lenguaje ofensivo. Se trata de un fine-tuning de `microsoft/mdeberta-v3-base` sobre el conjunto de datos de Davidson et al. (Hate Speech and Offensive Language), con 278.811.651 parámetros y una ventana de contexto efectiva de 128 tokens.

El modelo resuelve un problema de moderación de contenido en tres clases: HATE (discurso de odio), OFFENSIVE (lenguaje ofensivo) y CLEAN (neutro). Su relevancia radica en el protocolo de entrenamiento en dos fases con congelación inicial de la cabeza clasificadora y posterior descongelación completa con decaimiento coseno, que mejora el Macro-F1 frente a un baseline de una sola fase (77,22 % frente a 76,76 %).

El repositorio ocupa 1,7 GB e incluye un subdirectorio heredado `vi_best_model/` para compatibilidad de despliegue con el modelo en vietnamita del mismo autor. La licencia es MIT y los pesos están en formato safetensors, compatibles con `transformers` y `text-embeddings-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2 / mDeBERTa-v3-base) para clasificación de secuencias |
| Parametros totales | 278.811.651 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (`max_length = 128` en entrenamiento) |
| Tipos de cuantizacion | No disponible (el autor no documenta cuantizaciones; los pesos se publican en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo emplea `DebertaV2ForSequenceClassification` sobre el encoder `microsoft/mdeberta-v3-base` en precisión FP32, con longitud máxima de 128 tokens y tamaño de lote 32. El entrenamiento sigue un protocolo en dos fases: la fase 1 calienta y entrena la cabeza de clasificación con actualizaciones conservadoras o congeladas del encoder; la fase 2 descongela el modelo completo y aplica decaimiento coseno de la tasa de aprendizaje (`lr = 2e-5` para el encoder) con parada temprana según Macro-F1 en validación.

La función de pérdida es entropía cruzada ponderada por clase con suavizado de etiquetas de 0,05. El conjunto de datos es Davidson et al. (Hate Speech and Offensive Language), con 24.771 tuits divididos en 19.816 de entrenamiento, 2.477 de validación y 2.478 de test. No se documenta uso de RLHF ni DPO, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto en tres clases: HATE (discurso de odio), OFFENSIVE (lenguaje ofensivo) y CLEAN (neutro).
- Devuelve probabilidades por clase mediante softmax sobre los logits, lo que permite umbralizar y ajustar la sensibilidad por clase.
- Integración directa con la pipeline `text-classification` de `transformers` y con `text-embeddings-inference`.
- Detección de texto neutro con alta precisión fuera de dominio: 99,89 % de textos clasificados como CLEAN en el corpus Leipzig Wortschatz 2015 English News (N = 9.879).
- Capacidad monolingüe: solo inglés.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio; es un clasificador discriminativo, no generativo.

## Casos de uso

- Moderación de comentarios en plataformas UGC: el modelo clasifica cada comentario en HATE, OFFENSIVE o CLEAN y permite enrutar automáticamente los contenidos ofensivos a revisión humana, con umbral configurable sobre la probabilidad de cada clase.
- Filtrado previo de reseñas y foros: con 321,8 textos/s y 3,1 ms por frase en el corpus de pruebas, es adecuado para filtrar en línea volúmenes elevados de reseñas de producto o publicaciones de foro.
- Detección de abuso en atención al cliente: se puede integrar en la capa de entrada de un chat para marcar mensajes ofensivos antes de que lleguen a un agente humano, aprovechando el bajo coste por inferencia.
- Monitorización de redes sociales: el modelo clasifica tuits y publicaciones en inglés para activar alertas de discurso de odio, dado su entrenamiento específico sobre el corpus de Davidson et al.
- Pre-filtro en pipelines de anotación: sirve como primera pasada para priorizar los ejemplos más probables de HATE u OFFENSIVE antes de la anotación manual, reduciendo el coste de revisión.
- Evaluación de calidad de contenido generado: se usa para comprobar que las respuestas de un sistema generativo no contienen lenguaje ofensivo antes de publicarse, con la ventaja de su alta tasa de verdaderos negativos en texto neutro.
- Investigación en detección de hate speech: como checkpoint de referencia en inglés con métricas publicadas (Macro-F1 77,22 %), útil para comparar protocolos de fine-tuning sobre el mismo corpus.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test retenido de Davidson (N = 2.478):

| Variante | Accuracy | Macro-F1 | HATE F1 | OFFENSIVE F1 | CLEAN F1 |
|---|---:|---:|---:|---:|---:|
| en-stage2 (este checkpoint) | 90,80 % | 77,22 % | 46,56 % | 94,40 % | 90,70 % |
| en-std (baseline de una fase) | 90,31 % | 76,76 % | 45,54 % | 94,10 % | 90,63 % |
| en-custom (cabeza multi-pool) | 90,31 % | 75,87 % | 43,77 % | 94,04 % | 89,80 % |

Verificación fuera de dominio (Leipzig Wortschatz 2015 English News, N = 9.879): 99,89 % clasificados como CLEAN (7 HATE, 4 OFFENSIVE), con un rendimiento de 321,8 textos/s y 3,1 ms por frase.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo para pesos (278,8 M de parámetros × 4 bytes), más activaciones; en la práctica, entre 1,5 y 2 GB para lotes pequeños con `max_length = 128`.
- En FP16/BF16 el modelo ocupa alrededor de 0,56 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 3060, RTX 4060, RTX 4090).
- GPU recomendadas para producción de alto rendimiento: A100, H100 o L4 para servir con `text-embeddings-inference`; también funciona en CPU con latencias mayores.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` (etiqueta `endpoints_compatible`), y exportación a ONNX o cuantización a int8 mediante herramientas estándar aunque el autor no las documenta.
- Rendimiento reportado por el autor: 321,8 textos/s y 3,1 ms por frase en el corpus de verificación; no se especifica el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-Content-Moderation-EN (este) | 278,8 M | 128 tokens | 3 clases (HATE/OFFENSIVE/CLEAN) | MIT | Hugging Face, 30 descargas, 0 likes |
| mdeberta-v3-base (base) | ~278 M | 512 tokens (nativo) | Clasificación/encoder general | MIT | Hugging Face, ampliamente usado |
| Modelos de toxicidad tipo unitary/toxic-bert | ~110 M | 512 tokens | Multietiqueta de toxicidad | Apache 2.0 (según variante) | Hugging Face, muy extendido |
| Davidson et al. baselines (SVM, CNN, LSTM) | No aplica | No aplica | 3 clases sobre el mismo corpus | No aplica | Papers y repos académicos |

No se dispone de datos comparativos de benchmarks entre este checkpoint y alternativas de toxicidad de terceros en la información proporcionada.

## Limitaciones y advertencias

- El F1 de la clase HATE es bajo (46,56 %), muy por debajo del de OFFENSIVE (94,40 %) y CLEAN (90,70 %); el modelo tiende a confundir discurso de odio con lenguaje ofensivo.
- Entrenado exclusivamente en tuits en inglés: el dominio (texto corto, informal, jerga) puede no transferir bien a textos formales o largos.
- Ventana de contexto de 128 tokens: los documentos más largos se truncan, lo que puede provocar pérdida de evidencia en los extremos.
- Riesgo de sesgo derivado del corpus de Davidson et al., que contiene lenguaje de redes sociales y puede sobrerrepresentar ciertos registros y grupos.
- Riesgo de falsos positivos en usos legítimos de palabras ofensivas (citas, sátira, contexto académico) y de falsos negativos en discurso de odio implícito o codificado.
- El repositorio incluye un subdirectorio heredado `vi_best_model/` para el modelo en vietnamita; conviene verificar que el despliegue carga los archivos de la raíz para evitar cargar el checkpoint incorrecto.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de entrenamiento.
- Solo 30 descargas y 0 likes: ecosistema de validación muy limitado, sin revisión independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PhamKhaVY/AI-Content-Moderation-EN
- Modelo en vietnamita del mismo autor: https://huggingface.co/phamkhavy/sensitiveai-vi-custom
- Pipeline bilingüe (Rule Engine + VI/EN): https://huggingface.co/phamkhavy/sensitiveai-bilingual-pipeline
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Dataset: https://huggingface.co/datasets/tdavidson/hate_speech_offensive
