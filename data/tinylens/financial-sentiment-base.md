# tinylens/financial-sentiment-base

## Resumen

`tinylens/financial-sentiment-base` es un clasificador de texto en ingles especializado en analisis de sentimiento financiero. Etiqueta noticias, titulares y publicaciones como positivo, negativo o neutro, usando el mismo orden de etiquetas que FinBERT (`0 positive`, `1 negative`, `2 neutral`), lo que permite sustituir el modelo sin reescribir el codigo de integracion. Lo desarrolla el usuario tinylens y se distribuye bajo licencia Apache-2.0, lo que resuelve el principal obstaculo de FinBERT (CC BY-NC-SA 4.0), cuya licencia no permite uso comercial.

El modelo parte de `microsoft/MiniLM-L12-H384-uncased` y cuenta con 33.361.155 parametros, aproximadamente 3,3 veces menos que FinBERT (109M). Segun la model card, es unas 3 veces mas rapido en CPU que FinBERT y alcanza un macro-F1 medio de 85,78 sobre dos conjuntos de prueba retenidos (noticias de NOSIBLE y tuits financieros), frente a 70,04 de FinBERT y 70,71 del modelo DistilRoBERTa de mrm8488. Incluye pesos ONNX en fp32 e int8, ademas de soporte para Transformers.js, lo que permite ejecutarlo en el navegador.

Es relevante para pipelines de analisis de sentimiento financiero en produccion que necesitan licencia comercial, bajo coste computacional y despliegue en CPU o en el navegador sin depender de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM-L12, 12 capas, 384 dimensiones ocultas) |
| Parametros totales | 33.361.155 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado; entradas mas largas se cortan con `truncation=True`) |
| Tipos de cuantizacion | fp32 y int8 dinamico (ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx` fp32 de 134 MB; `onnx/model_quantized.onnx` int8 de 70 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT de 12 capas y 384 dimensiones ocultas, inicializado desde `microsoft/MiniLM-L12-H384-uncased` y afinado como clasificador de tres clases (positivo, negativo, neutro). La cabeza de clasificacion produce logits de tres columnas en el orden de etiquetas indicado. El grafo ONNX acepta `input_ids` y `attention_mask` (sin `token_type_ids`) y devuelve `logits`.

El entrenamiento utiliza tres conjuntos de datos: `NOSIBLE/financial-sentiment` (noticias financieras), `zeroshot/twitter-financial-news-sentiment` (tuits; se entrena solo con el split de train y se evalua con el split de validacion de 2.388 tuits, mapeando Bearish/Bullish/Neutral a negativo/positivo/neutro) y `eloukas/edgar-corpus`. Para el conjunto NOSIBLE se dividio por hash de la URL de origen, se retuvo un 10% para prueba y se eliminaron textos de prueba que compartian cualquier secuencia de 8 palabras con los textos de entrenamiento (para evitar noticias reeditadas). La metrica declarada es macro-F1. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO (no aplicable en un clasificador de este tipo).

## Capacidades

- Clasificacion de sentimiento financiero en tres clases: positivo, negativo y neutro.
- Analisis de noticias, titulares, tuits y publicaciones financieras.
- Compatibilidad directa con codigo escrito para FinBERT (mismo orden de etiquetas).
- Inferencia en CPU con PyTorch, ONNX Runtime (fp32 e int8) y en el navegador con Transformers.js.
- Soporte de lotes (`padding=True`) y truncado a 512 tokens.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento de noticias financieras en tiempo real: ingesta de titulares y articulos de agencias, clasificacion en positivo/negativo/neutro y agregacion de senal para paneles de mercado. Adecuado por su bajo coste en CPU y su ventana de 512 tokens, suficiente para titulares y parrafos.
- Monitorizacion de redes sociales financieras: clasificacion de tuits y publicaciones (entrenado con el dataset TFNS) para detectar cambios de sentimiento en torno a un valor o sector.
- Filtrado y enrutamiento de alertas: priorizar noticias negativas para revision humana en equipos de riesgo o compliance, reduciendo el volumen manual.
- Analisis de sentimiento en el navegador: despliegue con Transformers.js y pesos int8 para aplicaciones web que procesan texto en el cliente sin enviar datos a un servidor.
- Enriquecimiento de pipelines de datos financieros: etiquetado por lotes de grandes volumenes de documentos (por ejemplo, corpus EDGAR) para construir series temporales de sentimiento.
- Sustitucion de FinBERT en produccion comercial: migracion directa cambiando el nombre del modelo, sin reescribir el codigo, con licencia Apache-2.0 que permite uso comercial.
- Prototipado rapido en CPU: gracias a su tamano (33M) y velocidad (1968 ms para 100 textos en CPU Apple silicon con PyTorch), permite iterar sin GPU.

## Benchmarks y rendimiento

Macro-F1 (escala 0 a 100) sobre conjuntos de prueba, ejecutados por el autor con el mismo codigo (longitud maxima 512). Los modelos propios son pesos PyTorch. La columna CPU indica milisegundos para clasificar 100 textos del test NOSIBLE con PyTorch (8 hilos, lote 16) en CPU Apple silicon.

| Modelo | Parametros | Licencia | Test NOSIBLE | Test TFNS | Media | PhraseBank (todos de acuerdo) | CPU ms / 100 textos |
|---|---:|---|---:|---:|---:|---:|---:|
| tinylens/financial-sentiment-small | 23M | Apache-2.0 | 83,59 | 82,91 | 83,25 | 95,08 | 1004 |
| tinylens/financial-sentiment-base (este modelo) | 33M | Apache-2.0 | 85,85 | 85,72 | 85,78 | 96,02 | 1968 |
| mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis | 82M | Apache-2.0 | 70,92 | 70,51 | 70,71 | 99,59 † | 3148 |
| ProsusAI/finbert | 109M | CC BY-NC-SA 4.0 | 73,25 | 66,82 | 70,04 | 96,25 † | 6036 |
| ahmedrachid/FinancialBERT-Sentiment-Analysis | 110M | no declarada | 65,14 | 65,43 | 65,28 | 98,62 † | no disponible |
| yiyanghkust/finbert-tone | 110M | no declarada | 67,98 | 66,12 | 67,05 | 89,71 | no disponible |

† Modelos entrenados con PhraseBank, por lo que sus resultados en ese conjunto no son retenidos; se muestran solo como referencia y no formaron parte del criterio de aprobacion. El autor indica que en PhraseBank este modelo queda por detras de FinBERT, el modelo DistilRoBERTa y FinancialBERT, algo esperado dado que esos modelos se entrenaron con PhraseBank. Los numeros int8 ONNX estan dentro de 0,01 puntos de PyTorch en la media de prueba, segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo completo en fp32 ocupa aproximadamente 134 MB y en int8 unos 70 MB. Cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU. Funciona en CPU (Apple silicon, x86) y, si se desea, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o profesional (A100, H100) para lotes grandes.
- Cabe en GPU consumer: si, en todas; el cuello de botella es el throughput, no la memoria.
- Opciones de despliegue: PyTorch con `transformers`, ONNX Runtime (fp32 e int8), Transformers.js en el navegador, y text-embeddings-inference segun los tags del repo. Compatible con endpoints.
- Latencia y throughput: 1968 ms para 100 textos en CPU Apple silicon con PyTorch (8 hilos, lote 16), frente a 6036 ms de FinBERT. El autor indica que es aproximadamente 3 veces mas rapido que FinBERT en CPU. No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | F1 medio (NOSIBLE + TFNS) | Disponibilidad |
|---|---:|---|---|---:|---|
| tinylens/financial-sentiment-base | 33M | 512 tokens | Apache-2.0 | 85,78 | Hugging Face, ONNX, Transformers.js |
| ProsusAI/finbert | 109M | 512 tokens | CC BY-NC-SA 4.0 | 70,04 | Hugging Face |
| mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis | 82M | 512 tokens | Apache-2.0 | 70,71 | Hugging Face |
| ahmedrachid/FinancialBERT-Sentiment-Analysis | 110M | 512 tokens | no declarada | 65,28 | Hugging Face |

El modelo destaca por su menor tamano (33M frente a 82-110M), mayor F1 en los conjuntos retenidos y licencia Apache-2.0, frente a la licencia no comercial de FinBERT y a la licencia no declarada de FinancialBERT. Su debilidad relativa es PhraseBank, donde los modelos entrenados con ese corpus obtienen puntuaciones superiores.

## Limitaciones y advertencias

- Solo soporta ingles; textos en otros idiomas no estan cubiertos.
- Ventana de contexto de 512 tokens; entradas mas largas se truncan, lo que puede perder informacion en articulos extensos.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificacion erronea en textos ambiguos, ironicos o fuera del dominio financiero.
- Sesgos potenciales derivados de los datasets de entrenamiento (noticias y tuits en ingles, principalmente de mercados estadounidenses); puede no generalizar bien a otros mercados o registros.
- El rendimiento en PhraseBank es inferior al de modelos entrenados con ese corpus; si el caso de uso se parece a PhraseBank, conviene evaluar alternativas.
- No se detallan en la informacion disponible los sesgos conocidos ni evaluaciones de robustez mas alla de los conjuntos de prueba indicados.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (la model card afirma que los datos permiten uso comercial).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo muy reciente (creado el 2026-12-11) sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tinylens/financial-sentiment-base
- Variante small: https://huggingface.co/tinylens/financial-sentiment-small
- Demo en el navegador: https://huggingface.co/spaces/tinylens/financial-sentiment
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- Dataset NOSIBLE: https://huggingface.co/datasets/NOSIBLE/financial-sentiment
- Dataset TFNS: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Dataset EDGAR: https://huggingface.co/datasets/eloukas/edgar-corpus
- FinBERT (referencia): https://huggingface.co/ProsusAI/finbert
- DistilRoBERTa financiero (referencia): https://huggingface.co/mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis
- FinancialBERT (referencia): https://huggingface.co/ahmedrachid/FinancialBERT-Sentiment-Analysis
- finbert-tone (referencia): https://huggingface.co/yiyanghkust/finbert-tone
