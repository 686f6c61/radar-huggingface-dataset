# PritamcodesAGI/nanochat-8xh100-speedrun

## Resumen

nanochat-8xh100-speedrun es una reproduccion independiente del proyecto nanochat de Andrej Karpathy, publicada por el usuario PritamcodesAGI. El repositorio contiene checkpoints de un entrenamiento completo en ocho GPU NVIDIA H100 de 80 GB que cubre desde el preentrenamiento base hasta el ajuste supervisado (SFT). La arquitectura es un transformer denso de 1.384 millones de parametros con 24 capas, 12 cabezas de atencion, una longitud de contexto de 2.048 tokens y un vocabulario de 32.768 tokens.

El valor principal del repositorio es de tipo experimental y educativo: documenta de forma reproducible un speedrun de nanochat con entrenamiento en FP8, incluyendo el script de entrenamiento, el log de la ejecucion, el archivo de W&B y los estados del optimizador para reanudar el preentrenamiento. Se publican dos checkpoints (base en el paso 5.568 y chat SFT en el paso 466) con ficheros nativos de PyTorch y metadatos asociados.

Es relevante ahora porque sirve como referencia para quienes quieren validar la receta de nanochat a escala de 1.384B de parametros, comparar curvas de entrenamiento o partir de un checkpoint base propio para nuevos experimentos de SFT. No es un modelo pensado para produccion: sus resultados en MMLU (36,26 %) y GSM8K (2,12 %) son muy bajos en terminos absolutos y reflejan el escaso presupuesto de computo del speedrun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (nanochat d24) |
| Parametros totales | 1.384B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se menciona entrenamiento en FP8; no se publican checkpoints cuantizados GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (vocabulario de 32.768 tokens con tokenizador RustBPE) |
| Licencia | No disponible |
| Formato de pesos | PyTorch nativo (`model_*.pt` + `meta_*.json`), mas estados de optimizador shardeados en 8 ficheros |
| Capas / cabezas | 24 capas, 12 cabezas de atencion |
| Vocabulario | 32.768 tokens (RustBPE) |
| Tamano del repo | 18,4 GB |
| Paso del checkpoint base | 5.568 |
| Paso del checkpoint chat SFT | 466 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura definida por nanochat: un transformer causal denso con 24 capas y 12 cabezas de atencion, 1.384B de parametros y una ventana de contexto corta de 2.048 tokens. El tokenizador es un RustBPE de 32.768 tokens recuperado del archivo publico nanochat-ve (checkpoint de photonmz), que coincidio con los 100 checkpoints de merge del log de ejecucion y con los recuentos de tokens de los cinco fixtures de texto upstream. El repositorio incluye tambien `token_bytes.pt`, que mapea IDs de token a longitudes en bytes para evaluar bits-per-byte.

El entrenamiento se ejecuto en ocho NVIDIA H100 de 80 GB en dos fases: preentrenamiento base (5.568 pasos, 5,84B tokens procesados, 99,05 minutos registrados) y SFT (466 pasos, 9,56 minutos registrados). Se empleo entrenamiento en FP8 segun las etiquetas del repositorio y se publican los estados del optimizador del base en ocho ficheros de rank (5,74 GB en total) para reanudar la ejecucion. No hay informacion en la model card sobre composicion del dataset, uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva con la ventana de contexto nativa de 2.048 tokens.
- Modo conversacional a traves del checkpoint de SFT (d24, paso 466), pensado para `scripts.chat_cli` de nanochat.
- Evaluacion de precision mediante bits-per-byte y suites CORE/ChatCORE registradas en el log de entrenamiento.
- Punto de partida para SFT adicional o preentrenamiento continuado desde el checkpoint base (d24, paso 5.568).
- Reanudacion del preentrenamiento con el estado del optimizador y el script de entrenamiento incluidos.
- No se documenta soporte de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No se documentan capacidades multimodales (vision, audio) ni de ejecucion de codigo.

## Casos de uso

- Reproduccion de experimentos de nanochat: el repositorio incluye `training/speedrun.sh`, el log completo y el archivo de W&B, lo que permite auditar la configuracion y replicar el speedrun para validar hiperparametros de entrenamiento en FP8 con ocho H100.
- Punto de partida para preentrenamiento continuado: el checkpoint base (paso 5.568) se puede cargar en un checkout de nanochat y continuar el entrenamiento con mas tokens o un dataset distinto, aprovechando el vocabulario RustBPE ya validado.
- Ajuste supervisado especifico de dominio: el checkpoint base sirve como inicializacion para nuevos SFT sobre datos propios, e incluso el estado del optimizador permite reanudar el base run con los mismos hiperparametros.
- Evaluacion comparativa de tokenizadores: la inclusion de `token_bytes.pt` y la recuperacion documentada del tokenizador permiten calcular bits-per-byte sobre nuevos corpus y comparar contra otros checkpoints de nanochat.
- Investigacion didactica sobre fine-tuning: el par de checkpoints (base y SFT) con sus metricas en el log permite estudiar el efecto del SFT en MMLU (36,26%), ARC-Easy (62,25%), ARC-Challenge (48,29%) y GSM8K (2,12%) bajo un presupuesto de computo acotado.
- Estudio de eficiencia en FP8: el log y el script registran tiempos de ejecucion (99,05 minutos de base y 9,56 minutos de SFT en 8x H100), utiles para benchmarkear la eficiencia de entrenamiento en FP8 frente a configuraciones BF16.
- Prototipado de chatbots minimos con `scripts.chat_cli`: el checkpoint SFT en el paso 466 permite probar prompts conversacionales con contexto de 2.048 tokens, aceptable para pruebas locales sin fines de produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluaciones registradas en el log de entrenamiento):

| Metrica | Base (paso 5.568) | Chat SFT (paso 466) |
|---|---:|---:|
| Validation bits per byte (evaluacion durante entrenamiento) | 0,717726 | 0,273101 |
| CORE (evaluacion durante entrenamiento) | 0,2646 | — |
| ChatCORE (evaluacion durante entrenamiento) | — | 0,2078 |
| ARC-Easy | — | 62,25 % (1.479/2.376) |
| ARC-Challenge | — | 48,29 % (566/1.172) |
| MMLU | — | 36,26 % (5.092/14.042) |
| GSM8K | — | 2,12 % (28/1.319) |

Nota: la model card aclara que los dos valores de bits-per-byte provienen de workloads de validacion distintos y no son directamente comparables.

## Requisitos de hardware

- Inferencia: con 1.384B de parametros en FP16/BF16, el peso ronda los 2,8 GB, por lo que cabe holgadamente en cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4070, RTX 4080, RTX 4090). En FP8 el peso baja a unos 1,4 GB.
- Entrenamiento: la ejecucion registrada se realizo en 8x NVIDIA H100 80 GB; no se documentan requisitos minimos para entrenar en configuraciones menores.
- GPU recomendadas: H100 80 GB para reproduccion del speedrun; cualquier GPU con 8 GB o mas para inferencia del checkpoint publicado.
- Opciones de despliegue: el repositorio usa ficheros nativos de PyTorch (`model_*.pt` + `meta_*.json`), cargados mediante el codigo de nanochat (`scripts.chat_cli`). No se proporcionan versiones GGUF, safetensors ni configuraciones para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| nanochat-8xh100-speedrun (d24) | 1.384B | 2.048 | No disponible | Hugging Face (PyTorch nativo) | Checkpoints base y SFT, entrenamiento en FP8 en 8x H100 |
| Modelos base de nanochat (Karpathy) | Segun configuracion d* del repo original | Segun configuracion | No disponible | Repo GitHub + checkpoints de terceros (nanochat-ve) | Proyecto upstream del que derivan arquitectura y codigo |
| nanochat-ve (photonmz) | No disponible | No disponible | No disponible | Hugging Face (`photonmz/nanochat-ve`) | Fuente del tokenizador RustBPE incluido en este repo |

Los datos de modelos comparables publicados en la informacion disponible son escasos; no se dispone de tablas de rendimiento de alternativas para una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: GSM8K al 2,12 % y MMLU al 36,26 %, lo que refleja un presupuesto de entrenamiento de 5,84B tokens; no adecuado para tareas que requieran razonamiento aritmetico o conocimiento amplio.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para documentos largos, conversaciones extensas o pipelines de agentes con historial acumulado.
- Licencia no disponible: sin licencia explicita no se puede garantizar uso comercial; en ausencia de terminos, se debe asumir que el uso queda sujeto al criterio del autor.
- Idiomas soportados no documentados: el vocabulario de 32.768 tokens es pequeno y probablemente sesgado al ingles, pero no hay informacion confirmada.
- Checkpoints de tipo experimental (`training-checkpoint`): la model card no declara el modelo como listo para produccion ni garantiza estabilidad.
- No hay versiones cuantizadas ni integraciones estandar (GGUF, safetensors, vLLM, Ollama): el despliegue exige el entorno y el codigo especifico de nanochat.
- Riesgo de alucinacion no medido: no se publican evaluaciones de fidelidad ni de seguridad.
- El checkpoint SFT tiene solo 466 pasos, por lo que el alineamiento conversacional puede ser limitado.
- La model card aclara que los valores de bits-per-byte de base y SFT no son comparables entre si.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun
- Checkpoint chat SFT (d24): https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun/tree/main/chatsft_checkpoints/d24
- Checkpoint base (d24): https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun/tree/main/base_checkpoints/d24
- Script de entrenamiento: https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun/blob/main/training/speedrun.sh
- Log de la ejecucion: https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun/blob/main/logs/speedrun.log
- Archivo W&B: https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun/blob/main/artifacts/wandb-all-runs.tar.gz
- Revision original con rutas previas: https://huggingface.co/PritamcodesAGI/nanochat-8xh100-speedrun/tree/39fa94928435e931ee345364db705fa7efbee122
- Repositorio nanochat de Karpathy: https://github.com/karpathy/nanochat
- Archivo nanochat-ve (fuente del tokenizador): https://huggingface.co/photonmz/nanochat-ve
