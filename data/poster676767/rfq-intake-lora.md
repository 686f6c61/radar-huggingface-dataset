# Poster676767/rfq-intake-lora

## Resumen

RFQ Intake Classifier es un adaptador LoRA de clasificación de texto construido sobre TinyLlama/TinyLlama-1.1B-Chat-v1.0. Lo desarrolla el usuario Poster676767 y su función es leer solicitudes cortas de cotización (RFQ, request for quotation) en inglés, relativas a piezas de repuesto para herramientas de hincado, y asignarlas a una de cinco categorías: complete, missing, unclear, conflict o out_of_scope, devolviendo además una puntuación de confianza. Está pensado para integrarse como clasificador previo en un flujo de trabajo n8n, sustituyendo a un clasificador provisional antes de que un agente de revisión prepare un registro pending_review.

El modelo no es un modelo generativo de propósito general, sino una cabeza de clasificación de secuencia de 5 salidas montada sobre un transformer de 1.100 millones de parámetros. El adaptador LoRA es de tamaño reducido (el repositorio ocupa 0,0 GB según Hugging Face) y se distribuye en formato safetensors mediante la librería PEFT.

Su relevancia es acotada y muy específica: demuestra el patrón de adaptar un modelo base pequeño y abierto a una tarea de triaje documental con muy pocos datos (300 ejemplos sintéticos) y un coste de inferencia mínimo, ejecutable en CPU. No obstante, con 84 % de exactitud en test y un conjunto de evaluación de solo 50 ejemplos, su madurez para producción es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (TinyLlama) con cabeza de clasificación de secuencia de 5 salidas, adaptada mediante LoRA |
| Parámetros totales | 1.100 millones en el modelo base; el adaptador LoRA añade un número no disponible de parámetros |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base TinyLlama, no confirmada) |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Pipeline | text-classification |
| Etiquetas de salida | complete, missing, unclear, conflict, out_of_scope (en ese orden) |
| Descargas | 176 |
| Likes | 0 |
| Fecha de creación | 2026-11-19 |
| Última actualización | 2026-11-20 |

## Arquitectura y entrenamiento

El modelo parte de TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de 1.100 millones de parámetros, y le superpone una cabeza de clasificación de secuencia con 5 salidas. El ajuste se realiza con LoRA (Low-Rank Adaptation), de modo que solo se entrenan los pesos de bajo rango y la cabeza, manteniendo congelado el modelo base. La entrada combina el cuerpo del mensaje y el texto de los adjuntos, cada fuente etiquetada de forma explícita.

El conjunto de entrenamiento es enteramente sintético: 300 consultas ficticias escritas por el autor, con 60 ejemplos por categoría. La partición es de 40 ejemplos por categoría para entrenamiento (200 en total), 10 para validación (50) y 10 reservados para test (50), manteniendo variantes de redacción dentro del mismo split para evitar filtración. Se seleccionaron 10 épocas, batch size 8 y learning rate 0,0002. El autor documenta una búsqueda de hiperparámetros sobre épocas (3, 5, 8 y después 8, 10, 12) seleccionando siempre por exactitud de validación. No se menciona uso de RLHF, DPO ni datos externos al conjunto sintético.

## Capacidades

- Clasificación de texto en 5 categorías cerradas: complete, missing, unclear, conflict y out_of_scope.
- Devolución de una puntuación de confianza junto con la etiqueta predicha.
- Procesamiento de entradas compuestas por cuerpo de mensaje y texto de adjuntos, con etiquetado de cada fuente.
- Especialización en el dominio de solicitudes de cotización de piezas de repuesto para herramientas de hincado.
- Integración como paso de triaje en flujos automatizados (documentado para n8n).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Triaje de bandeja de entrada de RFQ: el clasificador etiqueta cada solicitud entrante como complete, missing o unclear antes de que un agente de revisión la procese, reduciendo el volumen que llega a revisión manual.
- Enrutado a colas de trabajo: las solicitudes conflict se derivan a un revisor humano y las out_of_scope se descartan o redirigen, aprovechando que el modelo clasificó correctamente las 10 muestras de cada una de estas categorías en test.
- Detección temprana de información faltante: las solicitudes missing se marcan para solicitar datos adicionales al cliente antes de iniciar la cotización.
- Prefiltrado en pipelines n8n: sustitución del clasificador provisional en un workflow existente, con inferencia en CPU gracias al tamaño reducido del modelo base.
- Etiquetado asistido de históricos: clasificación por lotes de solicitudes archivadas para construir un corpus etiquetado que alimente revisiones posteriores.
- Prototipado de clasificadores de dominio: servir como plantilla de adaptación LoRA sobre TinyLlama para otras taxonomías documentales con presupuesto de datos bajo.
- Verificación de calidad en recepción de pedidos: marcar solicitudes ambiguas o incompletas antes de que entren en el sistema de cotización, sin que el modelo apruebe pedidos ni confirme precios.

## Benchmarks y rendimiento

Los únicos resultados publicados son las exactitudes sobre el conjunto sintético del propio autor (50 ejemplos de validación y 50 de test).

| Configuración | Exactitud de validación | Exactitud de test |
|---|---|---|
| 3 épocas (modelo inicial) | 58 % | 52 % |
| 5 épocas | 60 % | no disponible |
| 8 épocas | 80 % (40/50) | 84 % (42/50) |
| 10 épocas (seleccionado) | 84 % (42/50) | 84 % (42/50) |
| 12 épocas | 78 % (39/50) | no disponible |

Errores documentados del modelo seleccionado: 3 casos de missing predichos como unclear, 2 casos de complete predichos como unclear y 1 caso de missing predicho como out_of_scope. Las 10 muestras de conflict y las 10 de out_of_scope se clasificaron correctamente.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.100 millones de parámetros en precisión completa ronda los 4,4 GB en fp16; con cuantización de 8 bits baja a aproximadamente 1,1 GB y con 4 bits a unos 0,7 GB. Estas cifras son estimaciones por tamaño y no están confirmadas en la model card.
- El adaptador LoRA en sí ocupa una fracción mínima; el repositorio figura con 0,0 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente para fp16; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para fp32 se recomienda al menos 8 GB.
- Cabe en GPU consumer y también en CPU: el autor verificó la carga y la inferencia en una sesión de CPU limpia.
- Opciones de despliegue: PEFT con Transformers (ruta documentada), y potencialmente llama.cpp u Ollama si se convierte el modelo fusionado a GGUF, aunque no se documenta esa conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RFQ Intake Classifier (este) | 1,1 B (base) + LoRA | no disponible | Clasificación de RFQ en 5 clases | no disponible | Hugging Face, 176 descargas |
| TinyLlama-1.1B-Chat-v1.0 (base) | 1,1 B | no disponible | Chat generativo | Apache 2.0 (según el modelo base, no confirmado en esta ficha) | Hugging Face, ampliamente adoptado |
| Clasificadores BERT-base ajustados | ~110 M | 512 tokens típicos | Clasificación de texto genérica | variable según checkpoint | Hugging Face |
| Modelos de clasificación zero-shot (p. ej. NLI) | variable | variable | Clasificación sin entrenamiento específico | variable | Hugging Face |

La comparación es aproximada: no se dispone de datos de rendimiento de alternativas sobre el mismo conjunto de evaluación, por lo que no es posible establecer una comparación cuantitativa fiable. Un clasificador tipo BERT-base ajustado sería más ligero y probablemente igual de eficaz para esta tarea, pero requeriría su propio entrenamiento.

## Limitaciones y advertencias

- Conjunto de evaluación muy pequeño: 50 ejemplos de test, lo que implica intervalos de confianza amplios en torno al 84 % reportado.
- Datos de entrenamiento sintéticos y ficticios: mensajes cortos, redacción acotada y sin variabilidad real de clientes.
- Errores concentrados en la frontera entre complete, missing y unclear, que son precisamente las categorías de mayor volumen operativo.
- Riesgo de degradación con mensajes largos, vocabulario no visto o solicitudes que abarcan varios productos.
- El modelo no debe aprobar pedidos, confirmar compatibilidad de producto ni prometer precios o plazos; la model card lo indica explícitamente.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución. La licencia del modelo base tampoco se detalla en la información proporcionada.
- Solo inglés: no hay soporte documentado para otros idiomas.
- Sin datos sobre sesgos, robustez frente a entradas adversariales ni comportamiento fuera de distribución.
- No es un modelo generativo: no puede redactar respuestas ni mantener conversaciones; su salida es una etiqueta y una confianza.
- Sin mantenimiento documentado más allá de la actualización del 20 de noviembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Poster676767/rfq-intake-lora
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Imagen de verificación de recarga: https://huggingface.co/Poster676767/rfq-intake-lora/resolve/13e62b363b83da4d14381a538df5771c06722850/reload_check.jpg
- Librería PEFT: https://github.com/huggingface/peft
