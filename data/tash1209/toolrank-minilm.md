# Tash1209/toolrank-minilm

## Resumen

ToolRank MiniLM es un fine-tune experimental de un cross-encoder MiniLM orientado a la seleccion y ordenacion de herramientas (tool routing) en agentes basados en LLM. Lo publica el usuario Tash1209 en Hugging Face y parte de `cross-encoder/ms-marco-MiniLM-L6-v2`. El problema que aborda es concreto: cuando un agente tiene decenas de herramientas disponibles, la mayoria son irrelevantes para la peticion actual, y un modelo pequeno de relevancia puede ordenar nombres y descripciones de herramientas antes de construir el contexto del modelo principal.

El checkpoint tiene 22.713.601 parametros y se distribuye en safetensors bajo licencia Apache-2.0, con un tamano de repositorio de 0,1 GB. Es un modelo solo en ingles, pensado para puntuar pares consulta-herramienta y devolver logits de relevancia no calibrados. El propio autor lo presenta como un experimento de investigacion, no como un componente listo para produccion.

Su relevancia actual es metodologica: publica una comparativa reproducible frente a recuperacion lexica, BM25 y embeddings MiniLM sobre 350 peticiones retenidas, con codigo, datos y predicciones congeladas. El resultado principal es que el cross-encoder afinado mejora la separacion de puntuaciones (AUROC 0,981 frente a 0,906 del cross-encoder sin afinar), pero un recuperador de embeddings sigue siendo mas rapido y ligeramente mejor en top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (cross-encoder MiniLM-L6) |
| Parametros totales | 22.713.601 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como maximo del modelo; el entrenamiento y la inferencia de ejemplo usan max_length 192 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT de seis capas (MiniLM-L6), derivado de `cross-encoder/ms-marco-MiniLM-L6-v2`. Recibe la consulta y la descripcion de una herramienta como par y emite un unico logit de relevancia por par. No es un modelo generativo ni un agente de ejecucion de herramientas: solo puntua y ordena candidatas.

El entrenamiento se hizo sobre el dataset ToolRank pilot (1.506 ejemplos de entrenamiento, 225 de validacion, 350 de test retenido y 36 grupos externos, con 16 candidatos por grupo), derivado de Glaive function calling v2 y de un subconjunto transformado de BFCL. Se muestrearon 7.314 pares consulta-herramienta por epoca (1.290 positivos y 6.024 negativos), durante dos epocas, con AdamW, learning rate 2e-5, entropia cruzada binaria ponderada, batch 32, semilla 20261227 y longitud maxima 192. La seleccion de checkpoint se hizo por recall@4 y MRR en validacion, sin ajuste sobre test. El entrenamiento completo, incluyendo validacion por epoca y puntuacion final, tardo 356,37 segundos en CPU (Intel Core i5-12400F, 4 hilos de PyTorch, Windows, Python 3.12.10, PyTorch 2.10.0+cpu, Transformers 4.57.6). No se declara entrenamiento en GPU.

## Capacidades

- Puntuacion de relevancia entre una consulta en lenguaje natural y un par nombre-descripcion de herramienta.
- Ordenacion (ranking) de un catalogo de herramientas candidatas para una peticion dada.
- Recuperacion de top-k (el estudio reporta top-1 y top-4) sobre grupos de 16 candidatos.
- Separacion de puntuaciones mediante logits, con AUROC de 0,981 en el conjunto retenido.
- Umbral de abstencion opcional para peticiones sin herramienta relevante, calibrado experimentalmente en -7,303776264190674.
- Soporte de inferencia por lotes con `AutoTokenizer` y `AutoModelForSequenceClassification` de Transformers.
- Compatibilidad declarada con text-embeddings-inference y endpoints.
- No soporta generacion de texto, tool calling, vision, audio ni razonamiento multi-paso: no es ese tipo de modelo.

## Casos de uso

- Enrutado previo de herramientas en agentes: antes de construir el prompt del modelo principal, se puntuan las 16 o mas herramientas candidatas y se pasan solo las mejores al contexto, reduciendo tokens y ruido. Es adecuado porque el modelo esta entrenado exactamente para pares consulta-herramienta en ingles.
- Sistemas de agentes con catalogos grandes y homogeneos: cuando las descripciones de herramientas se parecen entre si, un cross-encoder capta interacciones consulta-herramienta que un recuperador lexico o BM25 no modela (BM25 logra 76,3% de top-1 frente al 97,0% del modelo).
- Filtrado de seguridad y autorizacion previa: usar los logits como primera capa de cribado para descartar herramientas no relacionadas antes de aplicar politicas de permisos, aunque el autor advierte que no sustituye autorizacion ni revision humana.
- Evaluacion de agentes y benchmarks internos: el modelo sirve como referencia de ranking en pruebas de recall@1, recall@4 y cobertura sobre conjuntos propios de peticiones y herramientas.
- Experimentos de calibracion de umbrales de abstencion: el modelo expone logits no calibrados y un umbral documentado, util para estudiar el compromiso entre falsos positivos en peticiones sin coincidencia y cobertura de peticiones relevantes.
- Reproduccion de investigacion: con `train.py`, el dataset companion y los modelos fijados por hash, se puede reproducir el experimento completo en CPU en menos de seis minutos, lo que facilita validar la metodologia antes de adaptarla a un dominio propio.
- Prototipado de asistentes de solo lectura en ingles: el conjunto de datos se restringe a tareas benignas de solo lectura, por lo que encaja en demos y pruebas de concepto de asistentes de consulta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 350 peticiones retenidas (300 con herramienta relevante anotada y 50 peticiones construidas sin coincidencia), 16 candidatos por grupo, en una misma maquina CPU:

| Metodo | Recall top-1 | Recall top-4 | Falso positivo sin coincidencia | Cobertura de peticiones relevantes | AUROC | Tiempo de puntuacion por lote |
|---|---:|---:|---:|---:|---:|---:|
| Solapamiento lexico | 46,7% | 73,7% | 66% | 84,3% | 0,655 | 0,04 s |
| BM25 | 76,3% | 89,3% | 8% | 58,7% | 0,790 | 0,04 s |
| Embeddings MiniLM | 98,0% | 100% | 12% | 95,3% | 0,969 | 1,88 s |
| Cross-encoder sin afinar | 94,7% | 98,0% | 28% | 87,3% | 0,906 | 23,03 s |
| ToolRank MiniLM afinado | 97,0% | 100% | 26% | 99,3% | 0,981 | 26,16 s |

El tiempo de puntuacion corresponde a una unica evaluacion por lotes de 350 peticiones x 16 candidatos en CPU, no a latencia por peticion ni a throughput multi-ejecucion. El recall de ranking ignora el umbral de abstencion; la cobertura es la fraccion de peticiones positivas aceptadas con ese umbral.

En un subconjunto externo e independiente de 36 casos multiples de BFCL (benignos y transformados), ambos cross-encoders obtuvieron recall top-4 de 35/36, frente a 36/36 de los embeddings. El autor indica que no es una puntuacion oficial de BFCL.

## Requisitos de hardware

- Inferencia en CPU viable: el experimento completo (entrenamiento, validacion y puntuacion) se ejecuto en un Intel Core i5-12400F con 4 hilos de PyTorch en 356,37 s.
- VRAM estimada: no disponible en la informacion proporcionada; con 22,7 millones de parametros en fp32 los pesos ocupan aproximadamente 91 MB, por lo que cabe en cualquier GPU consumer, aunque no se publican mediciones de VRAM.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es suficiente, pero no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: si, por tamano de pesos; sin datos de latencia en GPU.
- Opciones de despliegue: Transformers (`AutoTokenizer` y `AutoModelForSequenceClassification`), text-embeddings-inference y endpoints compatibles segun las etiquetas del Hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,16 s para puntuar 350 peticiones x 16 candidatos en CPU con el cross-encoder afinado; 23,03 s el cross-encoder sin afinar; 1,88 s los embeddings MiniLM. No hay cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el estudio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToolRank MiniLM (este) | 22.713.601 | max_length 192 en entrenamiento e inferencia de ejemplo | Recall top-1 97,0%, top-4 100%, AUROC 0,981 | Apache-2.0 | Hugging Face, safetensors |
| cross-encoder/ms-marco-MiniLM-L6-v2 (base sin afinar) | 22.713.601 | max_length 192 en el ejemplo del autor | Recall top-1 94,7%, top-4 98,0%, AUROC 0,906 | Apache-2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 (embeddings) | No disponible | No disponible | Recall top-1 98,0%, top-4 100%, AUROC 0,969 | Apache-2.0 | Hugging Face |
| BM25 (baseline recuperacion) | No aplica | No aplica | Recall top-1 76,3%, top-4 89,3%, AUROC 0,790 | No disponible | Implementaciones multiples |

## Limitaciones y advertencias

- Las etiquetas provienen de llamadas observadas y son debiles, no relevance adjudicada de forma exhaustiva e independiente.
- Los casos sin coincidencia se construyeron de forma deliberada como holdouts de dominio, no de forma natural.
- Los catalogos de candidatos son pequenos (16 por grupo), solo en ingles y restringidos a tareas benignas de solo lectura; los resultados no establecen rendimiento en entornos privados ni en tareas de escritura.
- Los logits son puntuaciones de relevancia sin calibrar, no probabilidades de confianza. El umbral de abstencion documentado (-7,303776264190674) se calibro con solo 14 peticiones sin coincidencia en validacion y no debe copiarse a una politica de produccion sin calibracion de dominio.
- El umbral acepta mas entradas sin coincidencia en comparacion con los embeddings MiniLM (26% frente a 12% de falsos positivos), lo que limita su uso como filtro de rechazo.
- Un recuperador de embeddings fue mas rapido (1,88 s frente a 26,16 s) y ligeramente mejor en top-1 (98,0% frente a 97,0%) en este corpus.
- No es un agente ni ejecuta herramientas; las mediciones no garantizan una ejecucion segura aguas abajo. El autor recomienda autorizacion de herramientas, validacion y revision humana independientes.
- Compatible solo con ingles; no hay soporte multilingue documentado.
- Lasmetricas de benchmark no son puntuaciones oficiales de BFCL.
- El modelo es experimental y cuenta con 30 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.
- Diferencias de sistema operativo, implementacion BLAS o hardware pueden alterar los resultados en coma flotante; las predicciones congeladas son la referencia publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tash1209/toolrank-minilm
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2/tree/233902d25c440f23af6f7d6e94d2946bac0bee0a
- Baseline de embeddings: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41
- Dataset del experimento: https://huggingface.co/datasets/Tash1209/toolrank-pilot
- Dataset fuente: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2/tree/e7f4b6456019f5d8bcb991ef0dd67d8ff23221ac
