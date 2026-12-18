# shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB

## Resumen

Mistral-5-Nano-LookAtMyQuant-32GB es una version cuantizada del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario `shinmegamiboson`. El modelo base es un transformer hibrido de tipo mixture-of-experts (MoE) con 95.000 millones de parametros totales y 7.000 millones activos, que combina 32 capas de atencion lineal con 8 capas de atencion dispersa de cabeza unica. La cuantizacion reduce los pesos residentes de 58,24 GB a 32,46 GB (34,11 GB en disco), un 44% menos de memoria, con el objetivo de que el modelo quepa en Macs con Apple Silicon y pueda ejecutarse en GPUs NVIDIA de 32, 24 y 16 GB mediante streaming de expertos en frio.

El autor reporta una evaluacion propia en cuatro partes: 81,25% de acierto en 240 intentos de razonamiento y codigo, 154 de 200 preguntas de TriviaQA a libro cerrado, coincidencia exacta con el modelo original en 23 de 24 tareas de recuperacion de contexto largo hasta 131.072 tokens, y empate en 32 de 50 preguntas sobre imagenes reales con el codificador Pixtral de 5,5 bits. El modelo se distribuye bajo la licencia `mistral-5-ecosystem-open-weight-license` y requiere el runtime propietario `lookatmyquant` (paquete `lamq`), lo que limita su integracion en stacks estandar como vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 32 capas de atencion lineal + 8 capas de atencion dispersa de cabeza unica, 28 capas MoE |
| Parametros totales | 95.000 millones (segun el nombre del modelo base, 95B) |
| Parametros activos | 7.000 millones (segun el nombre del modelo base, A7B) |
| Longitud de contexto | 131.072 tokens (verificado en tareas de recuperacion) |
| Tipos de cuantizacion | Row Trellis 2,0-3,0 bits por peso (expertos enrutados); Lloyd-Max 6 bits (FFN densas y cabeza de salida); Lloyd-Max 8 bits (atencion lineal, expertos compartidos, atencion dispersa); BF16 (proyecciones latentes y embeddings); FP8 (estados KV) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Pesos cuantizados propios del runtime `lookatmyquant` (no safetensors ni GGUF estandar); repo de 66,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con solo 8 capas de atencion dispersa de cabeza unica intercaladas entre 32 capas de atencion lineal. Esta combinacion reduce drasticamente el coste de cache en contexto largo: las 32 capas lineales almacenan un estado recurrente fijo de 28,4 MB por secuencia, y las 8 capas dispersas guardan estados KV en FP8 a unos 4,6 KB por token, aproximadamente 0,67 GB por secuencia a 131.072 tokens. El modelo emplea 28 capas MoE con expertos enrutados, expertos compartidos y capas feed-forward densas.

La cuantizacion aplicada por el autor usa Row Trellis a 2,0-3,0 bits por peso para los expertos enrutados, Lloyd-Max de 6 bits para las FFN densas y la cabeza de salida, y Lloyd-Max de 8 bits para atencion lineal, expertos compartidos y atencion dispersa. Las proyecciones latentes y los embeddings se mantienen en BF16, y las filas de embedding se leen directamente de disco con `os.pread` para que la tabla de vocabulario ocupe cero memoria de GPU. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de esfuerzo de razonamiento configurable (`max` en las evaluaciones) y presupuesto de hasta 32.768 tokens.
- Resolucion de problemas de matematicas y ciencia (evaluado en AIME 2025 y GPQA Diamond).
- Generacion de codigo (evaluado en LiveCodeBench v6).
- Recuperacion de informacion en contexto largo hasta 131.072 tokens, incluyendo multi-needle y three-hop retrieval.
- Conocimiento factual a libro cerrado (evaluado en TriviaQA).
- Capacidades de vision mediante un codificador Pixtral opcional de 5,5 bits, para lectura de graficos (ChartQA) y documentos (DocVQA).
- Decodificacion especulativa opcional con un modelo drafter (`Mistral-5-Nano-LookAtMyQuant-mtp`).
- Servidor local compatible con la API de OpenAI (`/v1/chat/completions` con streaming).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico y cientifico de alta dificultad: con 93,33% en AIME 2025 y 92,50% en GPQA Diamond en la evaluacion del autor, el modelo es adecuado para asistencia en problemas de competicion y analisis tecnico, siempre que se disponga de presupuesto de razonamiento amplio (hasta 32.768 tokens).
- Recuperacion sobre documentos largos: la ventana de 131.072 tokens con cache reducida (0,67 GB por secuencia) permite procesar contratos, informes o bases de codigo extensas en una sola pasada, con 95,83% de acierto en las tareas de recuperacion evaluadas.
- Analisis de graficos y documentos escaneados: el codificador Pixtral opcional habilita la extraccion de datos de ChartQA y DocVQA, util para automatizar la lectura de informes financieros o formularios.
- Generacion de codigo en entornos con memoria limitada: el modelo cabe en GPUs de 16-32 GB mediante streaming de expertos (`--preset 16gb`), lo que permite desplegar asistencia de codigo local sin infraestructura de datacenter.
- Despliegue local en Mac con Apple Silicon: el runtime MLX y los 32,46 GB de pesos residentes permiten ejecutar el modelo en estaciones de trabajo Apple sin GPU dedicada.
- Servidor interno compatible con OpenAI: `lamq serve` expone una API compatible con clientes OpenAI, util para prototipos y herramientas internas que ya consumen esa interfaz.
- Sesiones conversacionales multi-turno: `lamq chat` con drafter automatico ofrece interaccion interactiva con decodificacion especulativa para reducir latencia.

## Benchmarks y rendimiento

Evaluacion del autor en NVIDIA H100 y H200, comparando el modelo cuantizado de 32 GB con el checkpoint original.

| Test | Intentos | Precision 32 GB | Precision original |
|---|---:|---:|---:|
| Razonamiento y codigo (total) | 240 | 81,25% | 77,50% |
| Razonamiento y codigo (respuestas finalizadas) | 188 | 96,06% | 94,90% |
| AIME 2025 | 60 | 93,33% | 81,67% |
| GPQA Diamond | 80 | 92,50% | 87,50% |
| LiveCodeBench v6 | 100 | 65,00% | 67,00% |
| TriviaQA (libro cerrado) | 200 | 77,00% | 80,50% |
| Recuperacion de multiples hechos | 12 | 100,00% | 100,00% |
| Seguimiento de tres pistas enlazadas | 12 | 91,67% | 91,67% |
| Recuperacion a 32.768 tokens | 8 | 100,00% | 100,00% |
| Recuperacion a 65.536 tokens | 8 | 100,00% | 100,00% |
| Recuperacion a 131.072 tokens | 8 | 87,50% | 87,50% |
| Todas las tareas de recuperacion | 24 | 95,83% | 95,83% |

Analisis de pares discordantes: el modelo de 32 GB gano 17 intentos frente a 8 del original sobre 240 intentos (p de McNemar exacto = 0,108); sobre los 188 intentos en que ambos finalizaron, gano 2 frente a 0 (p = 0,500). En vision, con el codificador Pixtral de 5,5 bits, el modelo empato con el original en 32 de 50 preguntas sobre imagenes reales; los resultados detallados de ChartQA y DocVQA no estan completos en la informacion disponible.

## Requisitos de hardware

- Memoria de pesos residentes: 32,46 GB (34,11 GB en disco); el modelo original ocupa 58,24 GB.
- Streaming de expertos en frio: reduce la memoria de GPU a 12,45 GB con `--preset 16gb`, lo que permite ejecutar en tarjetas NVIDIA de 32, 24 y 16 GB.
- Cache de contexto: 28,4 MB de estado recurrente por secuencia en las capas lineales, mas aproximadamente 0,67 GB por secuencia a 131.072 tokens en las capas dispersas (algo mas con buffers CUDA mas anchos).
- Macs con Apple Silicon: ejecucion nativa mediante MLX (`pip install lookatmyquant`), sin GPU dedicada.
- GPUs NVIDIA: runtime CUDA (`pip install 'lookatmyquant[cuda]'`, con `--device cuda`); las evaluaciones se realizaron en H100 y H200.
- Opciones de despliegue: runtime `lamq` (comandos `run`, `chat`, `serve`), servidor compatible con OpenAI en el puerto 8080, drafter opcional para decodificacion especulativa y codificador de vision opcional. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor confirma replay exacto de CUDA Graph en los 75 workers de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-LookAtMyQuant-32GB | 95B totales / 7B activos (cuantizado a 32,46 GB) | 131.072 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime `lamq` |
| Mistral 5 Nano original (`NemoChonk-Nano-95B-A7B-Preview`) | 95B totales / 7B activos (58,24 GB) | 131.072 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: 3,5 puntos en TriviaQA (77,00% frente a 80,50%) y 2 puntos en LiveCodeBench v6 (65,00% frente a 67,00%).
- El modelo requiere el runtime propietario `lookatmyquant`; no es compatible con formatos estandar como GGUF ni safetensors, lo que dificulta su integracion en vLLM, llama.cpp u otros motores habituales.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other": deben revisarse las condiciones de uso comercial antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; se trata de una publicacion reciente sin validacion independiente de la comunidad.
- Los benchmarks son autoinformados por el autor; no hay evaluacion de terceros ni comparacion con modelos de referencia.
- El modo de razonamiento con presupuesto de 32.768 tokens puede producir respuestas truncadas (37 de 240 intentos en la evaluacion).
- Riesgo de alucinacion en conocimiento factual a libro cerrado, coherente con el 77% en TriviaQA.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingue.
- El codificador de vision y el drafter son descargas opcionales separadas; sin ellos no hay capacidades de imagen ni decodificacion especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter (decodificacion especulativa): https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-mtp
- Codificador de vision: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-vision
