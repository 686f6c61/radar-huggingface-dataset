# prinstonsam/mephi-hackathon-ner-bert

## Resumen

`mephi-hackathon-ner-bert` es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante fine-tuning de `google-bert/bert-base-cased` sobre conversaciones de soporte técnico de telecomunicaciones en inglés. Lo desarrolla el usuario `prinstonsam` como entrega para el hackathon Telecom Data & AI de diciembre de 2026 organizado por MEPhI, y su propósito es extraer tres tipos de entidad de los turnos del cliente: servicio, dispositivo y duración.

El modelo resuelve un problema acotado pero muy concreto: convertir texto libre de reclamaciones de clientes ("My iPhone 12 Pro has no mobile data for two weeks") en campos estructurados explotables por un sistema de ticketing o un CRM. Se apoya en una arquitectura BERT base (107,7 millones de parámetros) con etiquetado BIO de 7 etiquetas, y se entrenó localmente en un MacBook con backend MPS en apenas cuatro épocas.

Su relevancia es limitada y de nicho: es un artefacto de competición con 18 descargas y sin publicaciones de benchmarks, útil como referencia de pipeline de etiquetado débil (weak supervision) con LLM y como punto de partida para dominios de telecomunicaciones en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, `bert-base-cased`) |
| Parametros totales | 107.725.063 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento; el contexto nativo de BERT base es 512) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización dinámica estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `bert-base-cased` para clasificación de tokens con esquema BIO y 7 etiquetas: `O`, `B-service`, `I-service`, `B-device`, `I-device`, `B-duration`, `I-duration`. Se eligió la variante *cased* porque las mayúsculas son informativas para nombres de dispositivos ("iPhone 13", "router"). La cabeza de clasificación token a token se añade sobre el encoder de 12 capas y se entrena de extremo a extremo.

Los datos proceden de `talkmap/telecom-conversation-corpus`. Las etiquetas no son anotaciones humanas, sino entidades extraídas por `Qwen/Qwen3.5-4B` mediante un prompt y realineadas al texto original como palabras completas (weak supervision). El particionado es por conversación: 1.557 conversaciones (12.757 turnos de cliente) para entrenamiento, 172 conversaciones (1.389 turnos) para validación y 100 conversaciones (832 turnos) con etiquetas manuales reservadas como test. Hiperparámetros: 4 épocas, learning rate 5e-5, batch size 32, optimizador AdamW, `max_length` 128 y selección de la mejor época por validación frente a las etiquetas de Qwen. El entrenamiento se ejecutó en local sobre un MacBook con backend MPS.

## Capacidades

- Extracción de entidades nombradas en inglés sobre texto de conversaciones de soporte de telecomunicaciones.
- Tres tipos de entidad: `service` (productos o servicios de telecomunicaciones), `device` (nombres o tipos de dispositivo) y `duration` (duración o inicio del problema).
- Etiquetado BIO token a token con 7 etiquetas, integrable directamente con el pipeline `token-classification` de transformers.
- Inferencia sobre un único turno de cliente como unidad de entrada.
- No dispone de tool calling, function calling, modo razonamiento, capacidades de agente, visión ni audio.
- Capacidad multilingüe: no disponible; el modelo está entrenado y evaluado solo en inglés.

## Casos de uso

- Enrutado automático de tickets de soporte: extraer el `service` mencionado ("mobile data", "international roaming") y usarlo como clave para asignar el ticket a la cola o al equipo correspondiente, evitando clasificación manual.
- Detección de dispositivo afectado en incidencias: poblar el campo de inventario del ticket con el `device` extraído ("iPhone 13", "router") para acelerar el diagnóstico y priorizar por modelo.
- Cálculo de antigüedad del problema: extraer la entidad `duration` ("for two weeks", "since yesterday") para priorizar reclamaciones por tiempo de espera y alimentar métricas de SLA.
- Preprocesado para analítica de conversaciones: enriquecer el corpus de conversaciones con entidades estructuradas y construir agregados (servicios más reclamados, dispositivos con más incidencias) sin anotación manual.
- Prototipado de pipelines de weak supervision: servir como ejemplo reproducible de cómo destilar etiquetas de un LLM grande (`Qwen3.5-4B`) en un encoder pequeño desplegable en CPU.
- Clasificación previa a un LLM generativo: usar el NER como filtro barato que extrae campos estructurados antes de invocar un modelo mayor, reduciendo coste y latencia en un sistema de atención al cliente.
- Validación de anotaciones humanas: comparar las etiquetas del modelo con las de anotadores en el conjunto de test para detectar discrepancias sistemáticas en el esquema de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 430 MB de pesos (107,7 M de parámetros) más activaciones; en fp16/bf16 baja a unos 215 MB. El tamaño del repositorio en el Hub es de 0,4 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, así como en CPU y en Apple Silicon (MPS), que es el backend usado por el autor durante el entrenamiento.
- GPU de datacenter (A100, H100) innecesarias para inferencia; solo tendrían sentido para reentrenamiento a mayor escala.
- Opciones de despliegue: pipeline `token-classification` de `transformers`, exportación a ONNX Runtime, y conversión a GGUF para `llama.cpp` u Ollama si se desea servir en CPU, aunque no está documentada por el autor.
- Latencia y throughput estimados: no disponibles; para un encoder de 107 M de parámetros con `max_length` 128 se espera del orden de milisegundos por turno en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `prinstonsam/mephi-hackathon-ner-bert` | 107,7 M | 128 (entrenamiento) | NER telecom en inglés (3 tipos) | Apache-2.0 | Hugging Face, 18 descargas |
| `dslim/bert-base-NER` | ~110 M | 512 | NER general en inglés (PER, LOC, ORG, MISC) | MIT | Hugging Face, ampliamente usado |
| `Jean-Baptiste/roberta-large-ner-english` | ~355 M | 512 | NER general en inglés | MIT | Hugging Face |
| `google-bert/bert-base-cased` (base sin fine-tune) | 107,7 M | 512 | Modelo base, sin cabeza NER | Apache-2.0 | Hugging Face |

El modelo de este análisis es el único de la comparativa especializado en el dominio de telecomunicaciones y en las entidades `service`, `device` y `duration`, pero también el de menor contexto efectivo (128 tokens) y el único con etiquetas generadas por LLM en lugar de anotación humana. No se dispone de métricas comparativas de rendimiento entre ellos.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de un LLM y son inconsistentes: una misma frase puede estar etiquetada en una conversación y omitida en otra, lo que introduce ruido en el aprendizaje.
- El modelo confunde las etiquetas `B` e `I`; el propio autor recomienda fusionar palabras vecinas del mismo tipo en una sola entidad durante el postprocesado.
- La ventana de entrenamiento es de 128 tokens, muy por debajo de los 512 nativos de BERT base; turnos de cliente más largos se truncarán.
- Solo inglés; no hay evidencia de funcionamiento en otros idiomas.
- El dominio está restringido a conversaciones de soporte de telecomunicaciones; el autor advierte de que puede no funcionar en otros dominios sin reentrenamiento.
- Uso fuera de alcance declarado: el autor indica explícitamente que no se use fuera de la inferencia o validación del hackathon ni en dominios de alto riesgo.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías, pero el modelo no ha sido validado en producción ni auditado.
- Riesgo de alucinación de entidades: al ser un clasificador de tokens, puede etiquetar como `service`, `device` o `duration` fragmentos que no lo son, especialmente con texto fuera de distribución.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión, recall o F1 en el conjunto de test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prinstonsam/mephi-hackathon-ner-bert
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Dataset de entrenamiento: https://huggingface.co/datasets/talkmap/telecom-conversation-corpus
- Modelo generador de etiquetas: https://huggingface.co/Qwen/Qwen3.5-4B
