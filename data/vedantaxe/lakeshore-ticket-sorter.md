# vedantaxe/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un modelo de clasificación de texto en inglés obtenido mediante ajuste fino completo de DistilBERT-base-uncased. Lo desarrolla el usuario vedantaxe en el contexto del curso AIGC 5005 de Humber College (Lab 09). Su función es asignar tickets de soporte al cliente de un servicio de bicicletas compartidas a una de cuatro colas: account, bike_fault, billing o station. Es, por tanto, un prototipo educativo de enrutamiento automático de tickets, no un modelo generativo.

Técnicamente es un transformer encoder de 66,9 millones de parámetros con una longitud máxima de secuencia de 64 tokens, entrenado sobre 300 tickets sintéticos (semilla 22) durante 2 épocas con AdamW y learning rate 5e-05. El conjunto completo de datos consta de 1.200 tickets sintéticos generados con un script propio, divididos en 720 de entrenamiento, 240 de validación y 240 de test.

Su relevancia es limitada y muy acotada: sirve como referencia de cómo un clasificador pequeño supera a una línea base TF-IDF en una tarea de enrutamiento concreta, pero sus propios resultados advierten de solapamiento entre train y test y de que el rendimiento en soporte real no está establecido. Es útil como ejemplo docente y como punto de partida para prototipos internos, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT-base-uncased, 6 capas, ajuste fino completo) |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (máximo de secuencia; entradas más largas se truncan) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de distilbert/distilbert-base-uncased, un transformer encoder destilado de BERT con 6 capas y 66,9 millones de parámetros, y se somete a ajuste fino completo (todos los parámetros entrenables) para una cabeza de clasificación de 4 clases. La longitud máxima de secuencia es de 64 tokens, suficiente para mensajes cortos de soporte pero insuficiente para descripciones largas o hilos de conversación.

Los datos son 1.200 tickets sintéticos generados con tickets_data.py, con plantillas inventadas. El split estratificado es de 720 tickets de entrenamiento, 240 de validación y 240 de test. Los experimentos variaron el tamaño de entrenamiento (50, 100 y 300 tickets) y las semillas (11, 22, 33). El modelo seleccionado usa 300 tickets, semilla 22, batch size 16, learning rate 5e-05, AdamW, máximo de 3 épocas y época seleccionada 2, entrenado en CPU. La selección se hizo únicamente por accuracy de validación; el test no se usó para ajustar. No se documenta RLHF, DPO ni ninguna innovación arquitectónica adicional.

## Capacidades

- Clasificación de texto en inglés en 4 categorías: account, bike_fault, billing y station.
- Enrutamiento de tickets de soporte al cliente hacia una cola concreta.
- Salida de probabilidades por clase (no calibradas según el autor).
- Entrada de texto corto, hasta 64 tokens; el exceso se trunca.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking, visión ni audio.
- Multilingüe: no; solo inglés.
- No es un modelo generativo: no produce texto libre.

## Casos de uso

- Enrutamiento automático de tickets en una mesa de ayuda de bicicletas compartidas: el modelo asigna cada mensaje entrante a account, bike_fault, billing o station, reduciendo el triaje manual. Adecuado por su tamaño reducido y su latencia baja en CPU.
- Clasificación previa en un flujo de soporte con revisión humana: se usa como primera pasada y un agente confirma o corrige la etiqueta, dado que el autor recomienda revisión humana antes de uso operativo.
- Prototipo docente de pipelines de NLP: sirve para comparar un clasificador transformer frente a una línea base TF-IDF con métricas reproducibles (accuracy y macro F1).
- Filtrado y priorización de bandejas de entrada: agrupar mensajes por cola para asignar SLA distintos, por ejemplo priorizar bike_fault por impacto en el servicio.
- Etiquetado asistido de datos históricos: usar las predicciones como sugerencias para anotar tickets antiguos y construir un conjunto etiquetado mayor.
- Detección de temas dominantes en un lote de mensajes: agregar las predicciones para estimar la distribución de incidencias (cuentas, bicicletas, facturación, estaciones) en un periodo.
- Integración en un endpoint de inferencia de Hugging Face (text-embeddings-inference, endpoints_compatible) para pruebas internas de clasificación por API.

## Benchmarks y rendimiento

Resultados publicados por el autor. Todos los métodos usan los mismos 300 tickets de entrenamiento con semilla 22.

| Metodo | Accuracy validacion | Accuracy test | Macro F1 |
|---|---:|---:|---:|
| Majority | 0,2917 | 0,2875 | 0,1117 |
| TF-IDF | 0,8667 | 0,8500 | 0,8486 |
| DistilBERT | 0,9208 | 0,8583 | 0,8535 |

Evaluación externa sobre 40 mensajes excluidos de entrenamiento y selección:

| Metodo | Accuracy | Macro F1 |
|---|---:|---:|
| Majority | 0,2500 | 0,1000 |
| TF-IDF | 0,7250 | 0,7281 |
| DistilBERT | 0,8750 | 0,8751 |

El autor señala que la mejora sobre TF-IDF es modesta en el test sintético y mayor en el conjunto externo, pero que este último fue generado con ChatGPT sin reescritura independiente y debe considerarse preliminar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,9 M de parámetros, aproximadamente 268 MB de pesos) y alrededor de 0,5 GB contando activaciones y overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU, que es el dispositivo usado en el entrenamiento.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers con pipeline de text-classification, text-embeddings-inference (el repo está marcado como endpoints_compatible), y exportación a ONNX si se requiere. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en CPU para secuencias de 64 tokens, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lakeshore Ticket Sorter | 66,9 M | 64 tokens | Clasificación 4 clases (soporte) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| TF-IDF + clasificador (línea base del autor) | no aplica | no aplica | Clasificación 4 clases | no aplica | Implementación propia |

Frente a su modelo base, Lakeshore Ticket Sorter está especializado en una tarea concreta pero limita el contexto a 64 tokens y solo cubre inglés. Frente a la línea base TF-IDF, obtiene mayor accuracy y macro F1 en test (0,8583 y 0,8535 frente a 0,8500 y 0,8486) y una ventaja mayor en el conjunto externo (0,8750 frente a 0,7250), aunque con las reservas metodológicas indicadas. No se dispone de comparación con otros clasificadores de tickets publicados.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos y con plantillas repetidas, lo que puede inflar el rendimiento.
- Solapamiento entre splits: de 300 filas de entrenamiento, 288 son textos únicos; 28 filas de validación y 25 de test coinciden exactamente con textos de entrenamiento, lo que puede inflar la generalización estimada.
- El conjunto de evaluación externa son 40 mensajes generados con ChatGPT sin reescritura independiente; el autor lo califica de preliminar.
- El rendimiento en soporte al cliente real no está establecido.
- Los tickets ambiguos o con varios temas pueden clasificarse mal.
- Solo admite inglés.
- Las entradas de más de 64 tokens se truncan, con pérdida de información.
- Las probabilidades pueden no estar calibradas.
- Se recomienda revisión humana antes de cualquier uso operativo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un prototipo educativo y no debe presentarse como solución validada.
- Riesgo de sesgo: no documentado por el autor; al ser datos sintéticos, la distribución de temas y estilos no refleja la de clientes reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vedantaxe/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Repositorio del autor (vedantaxe): https://huggingface.co/vedantaxe
- Script de generación de datos (tickets_data.py): no disponible como enlace público en la información proporcionada
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
