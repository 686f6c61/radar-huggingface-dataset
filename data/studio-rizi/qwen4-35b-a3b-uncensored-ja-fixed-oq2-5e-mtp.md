# studio-rizi/Qwen4-35B-A3B-Uncensored-ja-fixed-oQ2.5e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-ja-fixed-oQ2.5e-mtp es una cuantizacion de 2,5 bits del modelo japones `soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed`, publicada por studio-rizi mediante el pipeline oMLX v0.8.5 (oQ2.5e, con calibracion ponderada por imatrix). El modelo subyacente es un ajuste fino en japones del Qwen4-35B-A3B de Alibaba, un transformer MoE multimodal con vision encoder, 40 capas de atencion mixta (lineal y completa), 256 expertos (8 activos por token) y una cabeza MTP (multi-token prediction) de tipo Lightning que se conserva intacta en esta cuantizacion.

El interes practico de esta ficha es doble. Por un lado, reduce un modelo de ~56,8 mil millones de parametros en safetensors a unos 27,8 GB de pesos cuantizados, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada mediante MLX. Por otro, mantiene componentes que otras cuantizaciones agresivas suelen descartar: cabezas MTP, tablas de embedding N-gram (3-gram con PLE), encoder de vision, tokenizer y chat template.

La relevancia es acotada pero clara: es una opcion para experimentacion local en japones con capacidades multimodales y de function calling, bajo licencia estrictamente no comercial. No hay descargas ni likes registrados en el momento de redactar esta ficha, y no se han publicado benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-35B-A3B) con atencion mixta lineal/completa, vision encoder y cabeza MTP Lightning |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor declara base de 35B |
| Parametros activos | ~3B por token (8 de 256 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2.5e (2,5 bits enhanced, imatrix-weighted); dtype no cuantizado bfloat16 |
| Idiomas soportados | japones (ja) |
| Licencia | other (uso no comercial; hereda terminos del modelo fuente; Apache-2.0 upstream conservada en `LICENSE-APACHE-2.0-BASE`) |
| Formato de pesos | safetensors (6 shards, ~27,8 GB), libreria mlx |
| Capas | 40 (mixed linear/full attention) |
| Expertos | 256 totales, 8 activos por token |
| MTP | 1 capa hibrida Lightning MTP preservada |
| N-gram | 3-gram con tabla de embedding PLE |
| Calibracion | 1024 muestras x 512 tokens (oqe_code_multilingual), imatrix reutilizada de la ejecucion oQ4e |
| Version oMLX | v0.8.5 |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen4-35B-A3B: un MoE multimodal con 40 capas que combinan atencion lineal y atencion completa, 256 expertos con 8 activos por token (aproximadamente 3B parametros activos) y un vision encoder para entrada image-text-to-text. Sobre esta base, el autor del modelo fuente aplico un SFT en japones y posteriormente una variante "uncensored" (sin los filtros de rechazo habituales). La cuantizacion oQ2.5e conserva las cabezas MTP de una capa, las tablas N-gram de 3-gram con PLE, el encoder de vision, el tokenizer y el chat template, lo que permite usar decodificacion especulativa MTP si el runtime la habilita.

El entrenamiento del modelo fuente se documento con los siguientes datasets: `llm-jp/magpie-sft-v1.0`, `llm-jp/oasst2-33k-ja`, `llm-jp/oasst1-21k-ja`, `llm-jp/databricks-dolly-15k-ja`, `llm-jp/llm-jp-4.1-thinking-sft-data` y `Tonari-no-usagi/Japanese_Function_Calling_Dataset`. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta por porcentaje ni si hubo etapas de RLHF o DPO. La cuantizacion se realizo con el pipeline estandar de oMLX v0.8.5, con calibracion sobre 1024 muestras de 512 tokens del dataset oqe_code_multilingual y reutilizacion de la imatrix de una ejecucion previa oQ4e.

## Capacidades

- Generacion de texto en japones, con calidad dependiente del SFT japones del modelo fuente.
- Razonamiento y respuesta conversacional multi-turno, incluyendo modo thinking segun el dataset `llm-jp-4.1-thinking-sft-data` (etiquetas think).
- Function calling y tool calling, reforzado por el dataset `Japanese_Function_Calling_Dataset`.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al vision encoder preservado.
- Capacidades multimodales: entrada de imagenes y preprocesamiento de video segun los ficheros incluidos en el repo.
- Decodificacion especulativa mediante cabezas MTP (1 capa Lightning), si el runtime la activa.
- Modelo "uncensored": menor probabilidad de rechazo ante peticiones que los modelos alineados rechazarian.
- Soporte de agentes y razonamiento multi-paso limitado por la ventana de contexto, cuyo valor no se especifica.

## Casos de uso

- Asistente conversacional en japones en local: el modelo puede mantener dialogos multi-turno en un Mac con memoria unificada suficiente, sin depender de APIs externas, gracias a su formato MLX y su cuantizacion de 2,5 bits.
- Prototipado de function calling en japones: permite validar pipelines de tool calling con el dataset de funciones japonesas como referencia, integrandolo en un runtime MLX con plantilla de chat Qwen4.
- Analisis de imagenes con instrucciones en japones: al conservar el vision encoder, se puede usar para describir capturas, extraer texto de imagenes o responder preguntas visuales en japones.
- Experimentacion con decodificacion especulativa: la cabeza MTP preservada permite medir la ganancia de throughput frente a decodificacion autoregresiva estandar en oMLX.
- Investigacion sobre modelos "uncensored": util para estudiar el comportamiento de modelos sin alineacion de rechazo en entornos controlados y no comerciales.
- Evaluacion de cuantizaciones agresivas: sirve como caso de estudio de hasta donde llega la calidad de un MoE de 35B en 2,5 bits con imatrix, comparandolo con la version BF16 del modelo fuente.
- Despliegue en estaciones de trabajo Apple Silicon para tareas internas de I+D: el tamano de ~28 GB encaja en equipos con 32 GB o mas de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos cuantizados ocupan ~27,8 GB; se necesita margen adicional para KV cache, activaciones y vision encoder. En la practica, se recomienda un minimo de 32 GB de memoria unificada y 48-64 GB para contexto largo.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo son chips Apple Silicon (series M2/M3/M4 Pro, Max y Ultra). No esta pensado para CUDA.
- GPU consumer: cabe en Apple Silicon de gama alta con 32 GB o mas; no es viable en GPUs consumer de 24 GB o menos en este formato.
- Opciones de despliegue: oMLX (auto-descubrimiento en `~/.omlx/models/`), `mlx-lm` (requiere soporte Qwen4) y `mlx-vlm` para la parte multimodal. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La presencia de MTP sugiere que puede activarse decodificacion especulativa para mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| studio-rizi/Qwen4-35B-A3B-Uncensored-ja-fixed-oQ2.5e-mtp | 56,8B totales / ~3B activos | no disponible | safetensors MLX (oQ2.5e) | other, no comercial | Hugging Face, 0 descargas |
| soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed (fuente) | 35B totales / ~3B activos | no disponible | BF16 | other, no comercial | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors | Apache-2.0 (upstream) | Hugging Face |

La comparativa se limita a la cadena de derivacion del propio modelo, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto que permitan contrastarlo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Licencia no comercial: el uso comercial esta prohibido y los terminos se heredan del modelo fuente; los datasets de entrenamiento incluyen CC-BY-SA-3.0 (Dolly JA), CC-BY-NC-4.0 (Tonari) y otros con condiciones variables.
- Modelo "uncensored": puede generar contenido que modelos alineados rechazarian; requiere supervision y filtros adicionales en cualquier despliegue.
- Riesgo de alucinacion: inherente a los modelos generativos y probablemente acentuado por la cuantizacion de 2,5 bits.
- Perdida de calidad por cuantizacion: oQ2.5e es una cuantizacion muy agresiva; se espera degradacion respecto al BF16 en tareas de razonamiento complejo, codigo y matematicas.
- Idioma: el modelo esta entrenado y orientado a japones; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto no documentada: impide planificar casos de uso con documentos largos o agentes con historial extenso.
- Dependencia de MLX: no hay pesos GGUF ni safetensors estandar para CUDA; el despliegue en servidores NVIDIA no esta soportado por esta publicacion.
- Madurez: 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-05); sin validacion externa conocida.
- Asistencia de IA en la produccion del modelo y la documentacion, segun declara el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/studio-rizi/Qwen4-35B-A3B-Uncensored-ja-fixed-oQ2.5e-mtp
- Modelo fuente: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Dataset llm-jp/magpie-sft-v1.0: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset llm-jp/oasst2-33k-ja: https://huggingface.co/datasets/llm-jp/oasst2-33k-ja
- Dataset llm-jp/oasst1-21k-ja: https://huggingface.co/datasets/llm-jp/oasst1-21k-ja
- Dataset llm-jp/databricks-dolly-15k-ja: https://huggingface.co/datasets/llm-jp/databricks-dolly-15k-ja
- Dataset llm-jp/llm-jp-4.1-thinking-sft-data: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
- Dataset Tonari-no-usagi/Japanese_Function_Calling_Dataset: https://huggingface.co/datasets/Tonari-no-usagi/Japanese_Function_Calling_Dataset
