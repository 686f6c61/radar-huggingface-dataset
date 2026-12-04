# Oleg04/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un modelo de clasificación de texto en inglés desarrollado por el usuario Oleg04 como ejemplo didáctico para el laboratorio AIGC 5005 Lab 09. Se trata de un fine-tuning completo de `distilbert/distilbert-base-uncased` al que se le ha añadido una nueva cabeza de clasificación de cuatro clases, orientada a sugerir una cola de soporte (facturación, avería de bicicleta, estación o cuenta) para mensajes breves de una empresa de bicicletas compartidas.

El modelo resuelve un problema acotado de enrutamiento de tickets de atención al cliente: dado un mensaje corto en inglés, propone una de cuatro categorías para que una persona pueda revisar la sugerencia. No está pensado para enrutar mensajes reales de clientes sin supervisión humana, y el propio autor lo describe como un ejemplo de enseñanza más que como un sistema de producción.

Con 66.956.548 parámetros, una ventana de entrada de 64 tokens y un entrenamiento sobre solo 720 ejemplos sintéticos, es un modelo pequeño y ligero, adecuado para experimentación y para desplegarse en hardware muy modesto. Su relevancia es formativa: ilustra el flujo completo de fine-tuning y publicación de un clasificador con DistilBERT, con resultados comparados frente a una línea base TF-IDF y frente al entrenamiento solo de la cabeza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), 6 capas, fine-tuning completo con cabeza de clasificación de 4 clases |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de entrada (truncado en preprocesado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | distilbert/distilbert-base-uncased |
| Pipeline | text-classification |
| Etiquetas | billing, bike_fault, station, account |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT, un transformer encoder destilado de BERT con 6 capas y aproximadamente 67 millones de parámetros, al que se le sustituye la cabeza original por una nueva cabeza de clasificación de cuatro clases. El fine-tuning es completo, no solo de la cabeza: se actualizan todos los pesos del encoder junto con la nueva capa de salida.

El entrenamiento se realizó sobre 720 ejemplos de entrenamiento generados sintéticamente mediante `tickets_data.make_tickets()` (1.200 filas totales con semilla 2026, divididas de forma estratificada en 720 de entrenamiento, 240 de validación y 240 de test con semilla 42). Se usó una tasa de aprendizaje de 2e-05, 7 épocas, tamaño de lote 16 y longitud máxima de 64 tokens; la tasa y las épocas se seleccionaron sobre el conjunto de validación. No se menciona uso de RLHF, DPO ni decodificación especulativa; es un entrenamiento supervisado estándar de clasificación. El autor advierte que aproximadamente uno de cada nueve mensajes no contiene información sobre su tema, por lo que la precisión máxima alcanzable se estima en torno a 0,93.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías cerradas: billing, bike_fault, station y account.
- Enrutamiento o sugerencia de cola de soporte para mensajes breves de atención al cliente.
- Salida de etiqueta única por mensaje (clasificación multiclase, no multietiqueta).
- Manejo de mensajes cortos, con truncado a 64 tokens.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Clasificación de tickets de soporte en una demo o prototipo: el modelo recibe un mensaje corto en inglés y devuelve una de las cuatro colas, útil para validar un flujo de enrutamiento antes de invertir en datos reales.
- Etiquetado asistido en anotación: como sugeridor de etiqueta para que un humano confirme o corrija, acelerando el etiquetado de un corpus de mensajes de bicicleta compartida.
- Docencia y aprendizaje: ejemplo completo de fine-tuning de DistilBERT con comparación frente a TF-IDF y frente al entrenamiento solo de la cabeza, adecuado para asignaturas de NLP aplicado.
- Línea base en experimentos: punto de partida para comparar mejoras posteriores (más datos, más épocas, otras arquitecturas) sobre la misma tarea de cuatro clases.
- Filtrado previo de bajo coste: al ser un modelo de 67 millones de parámetros, puede ejecutarse en CPU para preclasificar grandes volúmenes de mensajes cortos antes de un modelo mayor.
- Pruebas de integración de pipelines de Hugging Face: sirve para validar el pipeline `text-classification`, el despliegue en Inference API o el empaquetado en un servicio interno.
- Simulación de atención al cliente en entornos de formación: generar escenarios sintéticos de tickets y comprobar cómo los clasifica el modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las variantes se entrenaron con las mismas 720 filas y se evaluaron sobre las mismas filas.

Exactitud en validación (media y rango sobre semillas 0, 1 y 2):

| Metodo | Media | Rango |
|---|---|---|
| Etiqueta mas frecuente | 0,287 | 0,287 a 0,287 |
| TF-IDF + regresion logistica | 0,842 | 0,842 a 0,842 |
| DistilBERT, solo cabeza | 0,817 | 0,804 a 0,825 |
| DistilBERT, fine-tuning completo | 0,904 | 0,900 a 0,908 |

Conjunto de test (240 mensajes, evaluado una sola vez):

| Metodo | Exactitud | F1 macro |
|---|---|---|
| Etiqueta mas frecuente | 0,292 | 0,113 |
| TF-IDF + regresion logistica | 0,842 | 0,842 |
| DistilBERT, fine-tuning completo | 0,883 | 0,887 |

Conjunto de 40 mensajes redactados con palabras distintas a las del generador (evaluado una sola vez):

| Metodo | Exactitud | F1 macro |
|---|---|---|
| Etiqueta mas frecuente | 0,250 | 0,100 |
| TF-IDF + regresion logistica | 0,675 | 0,677 |
| DistilBERT, fine-tuning completo | 0,950 | 0,949 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 270 MB para los pesos (67 millones de parámetros), más overhead de activaciones mínimo dado el contexto de 64 tokens.
- En fp16 la huella de pesos baja a aproximadamente 135 MB; en int8, a unos 67 MB.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en CPU sin GPU.
- GPU de datacenter (A100, H100) innecesarias para este tamaño; solo tendrían sentido para procesar lotes muy grandes en paralelo.
- Opciones de despliegue: pipeline de Hugging Face (`transformers`), TorchScript, ONNX Runtime, `text-embeddings-inference` no aplica, y exportación a GGUF para llama.cpp no está documentada para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lakeshore Ticket Sorter (Oleg04) | 66,9 M | 64 tokens | Clasificacion 4 clases (bicicleta compartida) | Apache 2.0 | Hugging Face, 22 descargas |
| distilbert-base-uncased (base) | 66,4 M | 512 tokens | Modelo base sin cabeza de clasificacion | Apache 2.0 | Hugging Face, ampliamente usado |
| TF-IDF + regresion logistica (linea base del autor) | no aplica | no aplica | Clasificacion 4 clases | no aplica | Repositorio del autor |

El modelo base DistilBERT ofrece una ventana de 512 tokens frente a los 64 tokens efectivos de este fine-tuning, aunque este último está especializado en la tarea concreta y supera claramente a la línea base TF-IDF en el conjunto de mensajes parafraseados (0,950 frente a 0,675 de exactitud). No se dispone de comparación con otros clasificadores publicados para la misma tarea.

## Limitaciones y advertencias

- Los datos de entrenamiento son inventados y repiten un conjunto reducido de patrones de frase, por lo que las métricas sobre ese dominio son optimistas respecto a clientes reales.
- Aproximadamente uno de cada nueve mensajes no contiene palabras de tema; su etiqueta es una conjetura y el techo de exactitud se estima en torno a 0,93.
- Los mensajes que mencionan dos temas se etiquetan según el primero que aparece, lo que puede producir errores sistemáticos.
- Solo inglés y solo mensajes cortos; el texto más largo se trunca a 64 tokens.
- Entrenado con 720 ejemplos, por lo que las puntuaciones varían varios puntos entre semillas.
- No debe usarse para enrutar mensajes reales de clientes sin revisión humana, según indica el propio autor.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea confiada en entradas fuera de distribución.
- No se han documentado sesgos específicos más allá de los derivados del corpus sintético.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza didáctica y la baja calidad de los datos desaconsejan su uso en producción sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oleg04/lakeshore-ticket-sorter
- Repositorio del autor (código, split de datos y resultados): https://github.com/OlegShukhovHumber/lab09-fine-tune-and-publish
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
