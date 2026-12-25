# pldeveloper/shan-stt-v3

## Resumen

`pldeveloper/shan-stt-v3` es un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura Whisper, publicado por el usuario `pldeveloper` en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo `k1ngtai/shan-stt-v2`, entrenado con la libreria Transformers y el flujo `Trainer` (etiqueta `generated_from_trainer`). El pipeline declarado es `automatic-speech-recognition` y el repositorio ocupa 1,0 GB en formato `safetensors`, con 241.734.912 parametros segun los metadatos del Hub.

El modelo resuelve la transcripcion de audio a texto, presumiblemente orientado a un idioma o variante concreta que el autor no documenta. Su relevancia practica es limitada: no incluye descripcion del dataset de entrenamiento, no declara idiomas soportados y los resultados de evaluacion publicados son deficientes (WER de 89,54 % y CER de 19,70 % en el conjunto de validacion). El modelo se publica bajo licencia MIT, pero con cero descargas y cero likes en el momento de la consulta.

La ficha se limita a los datos efectivamente disponibles en el Hub y en la model card; la mayoria de las especificaciones de contexto, cuantizacion y capacidades adicionales no estan documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR, segun el tag `whisper`) |
| Parametros totales | 241.734.912 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (Whisper trabaja con ventanas de audio de 30 s; no consta en la informacion) |
| Tipos de cuantizacion | No disponible (solo se publican pesos `safetensors`; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers (Transformers 5.0.0 en el entrenamiento) |
| Modelo base | k1ngtai/shan-stt-v2 |
| Tamano del repositorio | 1,0 GB |
| Pipeline | automatic-speech-recognition |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La etiqueta `whisper` y el pipeline `automatic-speech-recognition` indican que se trata de un modelo Whisper, es decir, un transformer encoder-decoder disenado para transcripcion de audio. El modelo parte de `k1ngtai/shan-stt-v2` y se ha ajustado con el `Trainer` de Hugging Face. No se ha documentado ni la arquitectura interna exacta (dimensiones de capas, cabezas de atencion, numero de capas del encoder y del decoder) ni el tamano de la variante de Whisper subyacente.

El entrenamiento consta de 2000 pasos con `learning_rate=1e-05`, `train_batch_size=16`, `eval_batch_size=8`, `seed=42`, optimizador `AdamW` con `betas=(0.9, 0.999)` y `epsilon=1e-08`, scheduler lineal con 100 pasos de warmup y precision mixta nativa (AMP). El conjunto de datos de entrenamiento no esta identificado (la model card indica literalmente "on the None dataset"). No se menciona RLHF, DPO, decodificacion especulativa ni ninguna innovacion tecnica adicional. La perdida de entrenamiento cae hasta valores practicamente nulos (0.0000) a partir del paso 750, mientras que la perdida de validacion sube de 0.2420 a 0.2912, lo que sugiere sobreajuste.

## Capacidades

- Transcripcion de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Uso directo con `transformers` (pipeline y clases de Whisper de la libreria).
- Compatibilidad con los endpoints de Hugging Face (tag `endpoints_compatible`).
- Idioma o variante concreta: no documentado; el autor no especifica los idiomas soportados.
- No se documenta: tool calling, function calling, uso como agente, razonamiento multi-paso, modo thinking ni capacidades de vision o audio adicionales.
- No se documentan capacidades multilingues ni tareas auxiliares (traduccion, deteccion de idioma, marcas temporales).

## Casos de uso

- **Transcripcion de audio en aplicaciones de terceros con compatibilidad `transformers`**: el modelo puede cargarse con la clase de Whisper y la libreria `transformers` para convertir audio a texto en pipelines existentes de ASR, sin necesidad de escribir codigo especifico de inferencia.
- **Punto de partida para experimentacion academica**: investigadores que quieran experimentar con ajuste fino de Whisper pueden usarlo como checkpoint intermedio (`shan-stt-v2` como base) para reproducir el proceso de entrenamiento con `Trainer` y los hiperparametros publicados.
- **Tests de evaluacion de metricas WER/CER**: los valores reportados (WER 89,54 %, CER 19,70 %) permiten usarlo como referencia en bancos de pruebas internos para calibrar scripts de evaluacion de ASR.
- **Demostraciones controladas de inferencia local**: este modelo puede cargarse en un entorno con GPU para verificar el flujo de carga de pesos `safetensors` de Whisper y probar el pipeline `automatic-speech-recognition` en demos.
- **Filtrado o preprocesado de audio en un pipeline de investigacion**: si el idioma o la variante concreta que maneja el modelo coincide con el corpus objetivo, puede usarse como etapa de transcripcion bruta antes de aplicar un modelo de reconocimiento mas preciso.
- **Benchmark de comparacion para otros modelos ASR**: los resultados de validacion sirven para comparar la calidad de checkpoints derivados de `shan-stt-v2` y evaluar si el ajuste mejora o empeora respecto al modelo base.

## Benchmarks y rendimiento

La model card publica los resultados del conjunto de evaluacion, pero el `model-index` oficial no declara ningun resultado estructurado (`results: []`). Los datos disponibles son los registros de entrenamiento:

| Paso | Epoch | Training loss | Validation loss | WER (%) | CER (%) |
|---|---|---|---|---|---|
| 250 | 12,5 | 0,0042 | 0,2420 | 92,1569 | 23,2369 |
| 500 | 25,0 | 0,0002 | 0,2624 | 88,8889 | 20,4552 |
| 750 | 37,5 | 0,0000 | 0,2754 | 90,1961 | 20,0056 |
| 1000 | 50,0 | 0,0000 | 0,2817 | 90,1961 | 19,8932 |
| 1250 | 62,5 | 0,0000 | 0,2857 | 89,5425 | 19,6965 |
| 1500 | 75,0 | 0,0000 | 0,2886 | 89,5425 | 19,9494 |
| 1750 | 87,5 | 0,0000 | 0,2907 | 89,5425 | 20,0899 |
| 2000 | 100,0 | 0,0000 | 0,2912 | 90,1961 | 20,0056 |

Los resultados del estado final reportados en la model card son `loss=0.2857`, `WER=89.5425` y `CER=19.6965`, que coinciden con el punto de vigilancia del paso 1250 (aunque el entrenamiento finaliza en el paso 2000). No hay comparaciones con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la informacion publicada. Con 241,7 millones de parametros, una estimacion orientativa en GPU (no oficial) situaria la inferencia en FP32 en torno a 1 GB de pesos mas activaciones de audio; en FP16/BF16, en torno a 0,5 GB, pero el autor no ofrece datos.
- **GPU recomendadas**: no documentadas por el autor.
- **GPU de consumo**: el tamano del modelo (241,7 M de parametros) es compatible con GPUs de consumo, pero no hay documentacion oficial al respecto.
- **Opciones de despliegue**: `transformers` (libreria declarada) y endpoints de Hugging Face (`endpoints_compatible`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. El unico dato temporal es `Model Preparation Time: 0.0053` en los registros de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Resultado ASR documentado | Disponibilidad |
|---|---|---|---|---|---|
| `pldeveloper/shan-stt-v3` | 241,7 M | No disponible | MIT | WER 89,54 % y CER 19,70 % (validacion propia) | Hugging Face, 0 descargas |
| `k1ngtai/shan-stt-v2` (modelo base) | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Whisper Small (referencia de la familia) | ~244 M | Ventana de audio de 30 s (no declarado en esta ficha) | MIT (familia Whisper) | No disponible en la informacion | Hugging Face |

No hay datos publicados en la informacion proporcionada que permitan una comparativa cuantitativa fiable. Los resultados propios del modelo (WER cercano al 90 %) son bajos para un sistema ASR funcional y no muestran mejora clara sobre el modelo base, del que no se publican metricas.

## Limitaciones y advertencias

- **Rendimiento ASR deficiente**: un WER del 89,54 % y un CER del 19,70 % en validacion indican que la transcripcion producida es mayoritariamente incorrecta; no es adecuado para aplicaciones de produccion sin una evaluacion adicional.
- **Sobreajuste**: la perdida de entrenamiento cae a 0,0000 mientras la de validacion sube de 0,2420 a 0,2912 entre los pasos 250 y 2000, senal de sobreajuste sobre un conjunto de datos no identificado.
- **Datos de entrenamiento desconocidos**: la model card indica "on the None dataset"; no hay informacion sobre corpus, tamanos, idiomas ni composicion.
- **Idiomas no documentados**: los metadatos no especifican idiomas soportados, pese a que un modelo ASR requiere esa informacion para su uso.
- **Documentacion incompleta**: las secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento de la model card contienen "More information needed".
- **Sesgos**: no hay informacion sobre sesgos ni sobre el dominio de audio de entrenamiento.
- **Licencia**: MIT, lo que permite uso comercial, pero sin garantias asociadas.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso externo ni mantenimiento.
- **Sin cuantizaciones ni formatos portables**: no hay GGUF ni otros formatos que faciliten despliegue en `llama.cpp` u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/pldeveloper/shan-stt-v3
- Modelo base: https://huggingface.co/k1ngtai/shan-stt-v2
- No hay otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
