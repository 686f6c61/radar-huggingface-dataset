# razumm/avito-qa

## Resumen

`razumm/avito-qa` es un modelo de extracción de respuestas (extractive question answering) ajustado sobre la base `ai-forever/ruRoberta-large`, orientado a una tarea muy concreta: identificar en una conversación de compraventa el fragmento literal que contiene el precio máximo aceptable del comprador, o devolver `NONE` si no existe. El autor lo publica como solución a un ejercicio de Avito (plataforma de clasificados rusa), con código de entrenamiento e inferencia incluido en el repositorio.

El modelo no es un LLM generativo: es un encoder tipo RoBERTa-large adaptado a predicción de inicio y fin de span sobre el contexto del diálogo, con ventana de 384 tokens y solapamiento de 96. El repo pesa aproximadamente 1,4 GB en formato safetensors, lo que es coherente con un modelo de ~355 M de parámetros en precisión completa.

Su relevancia es acotada pero clara: demuestra que para una tarea de extracción estructurada en dominio cerrado, un encoder afinado (macro-F1 de 0,8938 en validación) supera a un LLM de 9 B usado como segunda etapa de verificación, que degradaba el resultado a 0,8749.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-large, base `ai-forever/ruRoberta-large`) con cabeza de span extraction (inicio/fin) |
| Parametros totales | No disponible de forma explícita; ~355 M estimados a partir del tamaño del repo (1,4 GB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens por ventana, con solapamiento de 96 tokens entre ventanas |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas; al ser un encoder de ~355 M, cabría fp16/bf16 e int8, pero no está documentado) |
| Idiomas soportados | Ruso (los diálogos de entrenamiento y evaluación están en ruso; no se declaran otros idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ai-forever/ruRoberta-large` y se ajusta como extractive QA: el contexto incluye ambos lados del diálogo con etiquetas de rol, se trocea en ventanas de hasta 384 tokens con 96 de solapamiento, y la cabeza predice las posiciones de inicio y fin del fragmento de precio. En la decodificación, la respuesta candidata se restringe a una única réplica del comprador, `[CLS]` actúa como opción `NONE`, y el texto se copia por límites de carácter desde el contexto original, evitando respuestas generadas o parafraseadas.

El entrenamiento se realiza durante tres épocas con `train.csv`, `val.csv` y `test.csv`, guardando el mejor checkpoint y los umbrales de `NONE` calibrados por categoría sobre `val.csv`. La evaluación usa validación cruzada estratificada en cinco folds por categoría y presencia de precio, con umbrales ajustados en cuatro folds y aplicados al quinto. Como innovación destacable, el autor probó un LLM Qwen3.5 9B como segunda etapa para revisar respuestas dudosas, pero el experimento empeoró el macro-F1 (de 0,8798 a 0,8749), por lo que se descartó.

## Capacidades

- Extracción de respuestas extractivas: devuelve el fragmento literal del diálogo que contiene el precio máximo aceptable del comprador.
- Detección de ausencia de respuesta: devuelve `NONE` cuando no hay precio aceptable en la conversación.
- Procesamiento de diálogos multi-turno con etiquetas de rol (comprador/vendedor).
- Manejo de conversaciones largas mediante ventanas de 384 tokens con solapamiento de 96.
- Calibración de umbrales por categoría (Goods, Realty, Services, Transport).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al ruso; no se declaran otros idiomas.
- No es un modelo generativo: no produce texto libre, solo copia spans del contexto.

## Casos de uso

- Extracción de precio aceptable en chats de compraventa: el modelo identifica en una conversación de Avito el fragmento donde el comprador menciona su precio máximo, permitiendo alimentar sistemas de matching o priorización de leads.
- Automatización de moderación y análisis de ofertas: en un pipeline de clasificados, se usa para detectar si un diálogo contiene una negociación de precio concreta y extraerla de forma estructurada.
- Enriquecimiento de CRM y bases de datos: los fragmentos extraídos se almacenan como campo estructurado (`price_max`) asociado al identificador de conversación, con umbrales calibrados por categoría para controlar falsos positivos.
- Análisis de categorías específicas: con umbrales distintos para Goods, Realty, Services y Transport, el modelo se despliega por vertical para ajustar precisión y recall según el dominio.
- Procesamiento por lotes de conversaciones históricas: al ser un encoder de ~355 M, puede ejecutarse en CPU o GPU modesta sobre grandes volúmenes de `test.csv` sin coste de generación.
- Componente de un sistema híbrido con LLM: el modelo actúa como primera etapa extractiva y solo los casos de baja confianza se escalan a un LLM, reduciendo coste computacional frente a usar el LLM en todas las conversaciones.
- Investigación en extracción de spans en ruso: sirve como referencia reproducible de ajuste de ruRoBERTa-large con calibración de umbrales por categoría y validación cruzada estratificada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `val.csv` (validación cruzada de cinco folds) y en el envío a Stepik:

| Prueba | Goods | Realty | Services | Transport | Macro-F1 |
|---|---:|---:|---:|---:|---:|
| Folds de validación (`val.csv`) | 0,9583 | 0,8860 | 0,7872 | 0,9435 | 0,8938 |
| Envío a Stepik | 0,923 | 0,924 | 0,785 | 0,940 | 0,89282 |

La métrica por categoría es `2 × C / (P + T)`, donde `C` es el número de coincidencias exactas de precio, `P` el número de precios predichos y `T` el número de precios de referencia. El experimento con Qwen3.5 9B como segunda etapa redujo el macro-F1 de 0,8798 a 0,8749 sobre 200 diálogos de `val.csv`, por lo que no se incorporó al sistema final.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,4 GB en fp32 (tamaño del repo); ~0,7 GB en fp16/bf16. No hay variantes cuantizadas publicadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque no se aprovecha el potencial de las GPU de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para procesamiento por lotes.
- Opciones de despliegue: el autor proporciona `run_qa.py` con PyTorch 2.6.0 y `requirements.txt`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (al ser un encoder, no es compatible con servidores de LLM generativos estándar).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `razumm/avito-qa` | ~355 M (estimado) | 384 tokens (ventanas con solapamiento) | Macro-F1 0,8938 en `val.csv` | No disponible | Hugging Face, descarga sin autorización |
| `ai-forever/ruRoberta-large` (base) | ~355 M | 512 tokens (RoBERTa estándar) | No disponible para esta tarea | No disponible | Hugging Face |
| Qwen3.5 9B (segunda etapa probada) | ~9 B | No disponible | Macro-F1 0,8749 como verificador | No disponible | No disponible |

La comparativa relevante es frente al modelo base sin ajustar (que no resuelve la tarea) y frente al LLM de 9 B probado como verificador, que empeoró el resultado. No se han identificado otros modelos públicos específicos para esta tarea de extracción de precio en diálogos de Avito.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de desplegarlo en producción.
- Modelo especializado en una única tarea (extracción de precio aceptable) y en un único idioma (ruso); no generaliza a otras tareas de QA ni a otros idiomas.
- Contexto limitado a 384 tokens por ventana: conversaciones muy largas requieren troceado y agregación de predicciones entre ventanas, lo que puede introducir errores en los bordes.
- Riesgo de alucinación bajo en sentido estricto (copia spans literales), pero riesgo de extracción incorrecta cuando el precio aparece en una réplica ambigua o cuando el comprador menciona varios precios.
- La categoría Services presenta el rendimiento más bajo (F1 0,7872 en validación, 0,785 en Stepik), por lo que requiere revisión adicional o umbrales más conservadores.
- Los umbrales de `NONE` están calibrados sobre `val.csv`; al reentrenar desde los pesos originales, el autor advierte de que los resultados pueden variar.
- El modelo depende de etiquetas de rol en el contexto; si el formato de entrada difiere del usado en entrenamiento, el rendimiento puede degradarse.
- No se documentan sesgos conocidos ni evaluación de robustez frente a diálogos adversariales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/razumm/avito-qa
- Modelo base ruRoBERTa-large: https://huggingface.co/ai-forever/ruRoberta-large
- Documentación de descarga con `hf download`: https://huggingface.co/docs/huggingface_hub/guides/cli#download-to-a-local-folder
- Instalación de PyTorch 2.6.0: https://docs.pytorch.org/get-started/previous-versions/
- Notebook de código y evaluación: `avito_qa.ipynb` (incluido en el repositorio)
