# SakinaSaif/mt5-small-arabic-text2sql

## Resumen
`SakinaSaif/mt5-small-arabic-text2sql` es un modelo seq2seq derivado de `google/mt5-small` y ajustado para traducir preguntas en arabe (arabe estandar moderno o dialecto) sobre pedidos, comidas y ventas en consultas MySQL sobre el esquema de la base de datos `chicken_broaster_v2`, correspondiente a un sistema de pedidos de un restaurante de pollo broaster. Lo desarrolla Sakina Abdullah Abdulrahman Saif como proyecto de la asignatura de procesamiento de lenguaje natural, y se publica en Hugging Face bajo licencia Apache 2.0.

El modelo tiene 300.176.768 parametros, usa la arquitectura mT5 (transformer encoder-decoder con tokenizacion SentencePiece) y una ventana de contexto de 512 tokens, el limite estandar de la familia mT5. Su interes practico esta en que demuestra que un modelo pequeno de 300 millones de parametros, entrenado en una GPU T4 de Colab durante unos 32 minutos sobre un conjunto de 762 ejemplos, alcanza un 94,17 % de execution accuracy en el split de test del dataset `SakinaSaif/arabic-text2sql-restaurant` (103 preguntas), aunque baja al 60 % con 30 preguntas nuevas redactadas fuera de plantilla.

Es relevante como referencia para quien necesite un text-to-SQL arabe ligero y desplegable en hardware modesto, y como caso de estudio de las limitaciones de los datasets generados por plantillas, que inflan las metricas en el test pero no generalizan a formulaciones nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, variante small) |
| Parametros totales | 300.176.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite estandar de mT5-small) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF ni versiones cuantizadas) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,6 GB) |
| Modelo base | `google/mt5-small` |
| Tarea | text-to-SQL (pipeline declarado: text-generation; en la practica `text2text-generation`) |
| Dataset de entrenamiento | `SakinaSaif/arabic-text2sql-restaurant` (962 preguntas, 330 consultas distintas) |

## Arquitectura y entrenamiento
Es un fine-tuning directo de `google/mt5-small`, un transformer encoder-decoder preentrenado multilingue con tokenizacion SentencePiece. No se introducen innovaciones arquitectonicas: se reutiliza la formulacion seq2seq estandar, con la pregunta en arabe como entrada (prefijada con la instruccion «حوّل إلى SQL:», es decir, "convierte a SQL:") y la consulta MySQL como secuencia objetivo.

El entrenamiento se realizo sobre el split de 762 ejemplos de entrenamiento (97 de validacion, 103 de test), dividido por consulta SQL para que todas las parafrasis de una misma consulta quedasen en el mismo split. Se entrenaron 30 epochs en una GPU T4 de Colab durante aproximadamente 32 minutos, con optimizador Adafactor, learning rate 5e-4, batch efectivo de 16 (8 x acumulacion de gradiente 2) y con la capa de embeddings compartida congelada. El mejor checkpoint por perdida de validacion fue el epoch 16 (train loss 0,0371; validacion 0,0239), tras el cual la perdida de validacion se estanca alrededor de 0,03 mientras la de entrenamiento sigue bajando hasta 0,0125, senal de sobreajuste. No se indica uso de RLHF ni DPO.

## Capacidades
- Traduccion de preguntas en arabe a consultas MySQL sobre un esquema concreto (`meals`, `categories`, `orders`, `order_items`, `payments`, `payment_methods`, `offers`, `offer_items`).
- Comprension de arabe estandar moderno y de dialecto, segun la model card, aunque con rendimiento claramente inferior en formulaciones dialectales nuevas.
- Generacion de consultas con filtrado, agregacion y union de varias tablas, dentro de los patrones vistos en entrenamiento.
- Generacion autoregresiva con decodificacion por haz (`num_beams=4` en el ejemplo de la model card, `max_new_tokens=160`).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni capacidades multimodales (vision o audio).

## Casos de uso
- Interfaz en lenguaje natural para un sistema de punto de venta de restaurante: el modelo convierte una pregunta del encargado del local sobre precios, pedidos o ventas en una consulta SQL lista para ejecutar sobre la base de datos, lo que permite consultar el negocio sin escribir SQL.
- Busqueda de precios y catalogo: consultas como "cuanto cuesta el broaster familiar de 8 piezas" se resuelven con `SELECT price FROM meals WHERE meal_name = ...`, tal como muestra el ejemplo de la model card.
- Cuadros de mando de ventas bajo demanda: el modelo puede alimentar un panel donde el usuario pregunta por ventas por franja horaria o por metodo de pago, con la advertencia de que en preguntas anuales abiertas tiende a anadir condiciones de mes no solicitadas.
- Demostracion educativa de text-to-SQL en arabe: el Space `SakinaSaif/arabic-text2sql-demo` y el notebook publico permiten reproducir el ajuste completo en Colab en aproximadamente media hora de GPU T4, lo que sirve como material docente de NLP.
- Evaluacion de datasets sinteticos: el modelo es util como referencia para medir la brecha entre accuracy sobre preguntas generadas por plantilla (94,17 %) y sobre preguntas nuevas redactadas a mano (60,00 %).
- Base para un asistente de consulta de datos en centros de atencion al cliente en paises arabohablantes: con las restricciones del esquema, podria servir para responder sobre pedidos y pagos, aunque requeriria ampliar el dataset de entrenamiento para reducir errores en estados de pedido y en agregaciones multi-tabla.
- Prototipo de integracion en pipelines de BI: un servicio que reciba la pregunta en arabe, ejecute el modelo en la CPU o en una GPU pequena y valide la consulta generada contra la base de datos antes de devolver los resultados.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` (no verificados):

| Conjunto de evaluacion | Preguntas | Metrica | Valor |
|---|---|---|---|
| Chicken Broaster restaurant Text-to-SQL (test split) | 103 | Execution Accuracy (`restaurant_demo.db`) | 94,17 % (97 aciertos) |
| Chicken Broaster restaurant Text-to-SQL (test split) | 103 | Exact Match | 93,20 % (96 aciertos) |
| Preguntas nuevas redactadas a mano fuera de plantilla (model card) | 30 | Execution Accuracy | 60,00 % (18 aciertos) |

La execution accuracy se calcula ejecutando la consulta generada y la de referencia sobre `restaurant_demo.db` y considerando correcta la respuesta si los resultados coinciden. No se han publicado otros resultados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: unos 1,2 GB de pesos (300 millones de parametros a 4 bytes), mas overhead de activaciones, en torno a 2 GB en total segun el batch. En fp16/bf16, aproximadamente 0,6 GB de pesos.
- Cabe en cualquier GPU de consumo: una RTX 4090, RTX 3080, RTX 3060 o incluso una GPU integrada con suficiente memoria; el entrenamiento referido se hizo en una GPU T4 de Colab.
- Tambien es viable en CPU para inferencia con `transformers` y `torch`, dado su tamano; no se dispone de datos de latencia o throughput medidos.
- Opciones de despliegue: `transformers` (`AutoModelForSeq2SeqLM`) es la via documentada, con el Space de Gradio `SakinaSaif/arabic-text2sql-demo` como demostracion. No se publican pesos GGUF, por lo que el uso con `llama.cpp` u Ollama requeriria conversion previa; TGI y vLLM no estan documentados para este modelo en la informacion disponible.
- Descarga con `hf download SakinaSaif/mt5-small-arabic-text2sql`; dependencias: `transformers`, `torch` y `sentencepiece`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento text-to-SQL arabe | Disponibilidad |
|---|---|---|---|---|---|---|
| `SakinaSaif/mt5-small-arabic-text2sql` | 300 M | 512 | arabe | Apache 2.0 | 94,17 % execution accuracy en su test (60 % en preguntas nuevas) | Hugging Face + Space |
| `google/mt5-small` (base) | 300 M | 512 | multilingue | Apache 2.0 | no disponible (sin ajuste especifico a SQL) | Hugging Face |
| `google/mt5-base` (base) | 580 M | 512 | multilingue | Apache 2.0 | no disponible (sin ajuste especifico a SQL) | Hugging Face |
| Modelos generativos de codigo de proposito general (p. ej. familias tipo CodeLlama o Qwen) | no disponible | no disponible | multilingue | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparaciones con otros modelos ajustados a text-to-SQL arabe, por lo que las filas de alternativas se limitan a los modelos base de la misma familia.

## Limitaciones y advertencias
- El modelo solo conoce el esquema de datos del restaurante (`meals`, `categories`, `orders`, `order_items`, `payments`, `payment_methods`, `offers`, `offer_items`); fuera de ese esquema no es fiable.
- Errores documentados en estados de pedido no vistos en entrenamiento: escribe `cancelled` o `completed` en lugar de valores como "en preparacion" o "listo".
- En algunas preguntas de ventas anuales, como "cuanto vendimos en 2026", anade una condicion de mes no solicitada.
- El dataset esta generado por plantillas, por lo que las metricas del split de test (94,17 %) sobreestiman la generalizacion: en 30 preguntas nuevas escritas a mano baja al 60 %. Las preguntas dialectales nuevas que requieren unir varias tablas con agregacion son las mas dificiles.
- Riesgo de alucinacion de identificadores y condiciones SQL: al ser un seq2seq pequeno entrenado con datos sinteticos, puede producir columnas, valores o clausulas plausibles pero inexistentes.
- Sesgos conocidos: no se documentan sesgos especificos; el rendimiento esta condicionado por la distribucion de los datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificaciones, sin restricciones de uso comercial, siempre que se mantengan los avisos de licencia y atribucion.
- Caveat para produccion: las metricas no estan verificadas por terceros (`verified: false`), el modelo se ajusto en una GPU T4 en 32 minutos con 762 ejemplos y la perdida de validacion sugiere sobreajuste desde el epoch 16; conviene ampliar la variedad de formulaciones antes de usarlo en un entorno real.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/mt5-small-arabic-text2sql
- Dataset: https://huggingface.co/datasets/SakinaSaif/arabic-text2sql-restaurant
- Space de demostracion: https://huggingface.co/spaces/SakinaSaif/arabic-text2sql-demo
- Notebook de entrenamiento: https://huggingface.co/SakinaSaif/mt5-small-arabic-text2sql/blob/main/Arabic_Text_to_SQL.ipynb
- Modelo base: https://huggingface.co/google/mt5-small
