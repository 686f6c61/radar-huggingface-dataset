# ZolMik2004/Lune-58M-V2-QAT-GSQ-RCO-GGUF

## Resumen
Lune-58M-V2 es un modelo de lenguaje de codigo abierto de aproximadamente 58 millones de parametros desarrollado por ZolMik2004, con arquitectura del tipo Qwen3.5 combinada con gated DeltaNet (atencion lineal hibrida) y capacidad vision-language (imagenes estaticas). Este repositorio concreto distribuye la familia completa de cuantizaciones GGUF para llama.cpp del modelo base ZolMik2004/Lune-58M-V2, generadas mediante un pipeline propio de cuantizacion consciente de cuantizacion (QAT) y optimizacion GSQ-RCO (Gumbel-Softmax Quantization con Riemannian Constrained Optimization).

El modelo resuelve el caso de uso de inferencia multimodal de muy bajo coste en CPU y GPU consumer: el backbone de texto pesa apenas entre 33 y 63 MB en sus cuantizaciones practicas, lo que permite ejecutarlo en dispositivos sin GPU dedicada. Su relevancia radica en la combinacion de tres factores poco frecuentes en modelos tan pequenos: soporte de conversacion multi-turno en ruso e ingles, tool calling/JSON estricto y entrada visual estatica mediante un proyector multimodal (mmproj) de 25,9 millones de parametros.

La licencia Apache 2.0 y el formato GGUF estandar lo hacen directamente desplegable con llama.cpp, llama-cli y llama-mtmd-cli sin dependencias propietarias. El repositorio ocupa 2,0 GB e incluye 36 ficheros GGUF de texto (de F32 a IQ1_S) mas 4 proyectores de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 con gated DeltaNet (atencion lineal), vision-language |
| Parametros totales | ~58M en el backbone de texto; 25,9M adicionales en el codificador de vision (total ~84M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, BF16, F16, Q8_0, Q8_K_XL, Q6_K_XL, Q6_K, Q5_K_XL, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_XL, Q4_K_M, Q4_1, Q4_0, Q3_K_XL, Q2_K_XL, IQ4_XS, IQ3_S, IQ1_S, entre otros (36 ficheros GGUF de texto); proyectores de vision en F32, BF16, F16 y Q8_0 |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelos base en BF16 |

## Arquitectura y entrenamiento
El backbone de texto emplea una arquitectura Qwen3.5 con capas gated DeltaNet (atencion lineal hibrida) en lugar de atencion cuadratica clasica, lo que reduce el coste de contexto largo en un modelo de apenas 58M de parametros. Incluye un codificador de vision estatico de 25,9M de parametros acoplado mediante un proyector multimodal (mmproj) que acepta imagenes estaticas; la entrada de video fue eliminada en la V2.

El entrenamiento del modelo base ZolMik2004/Lune-58M-V2 incluye destilacion y cuantizacion consciente de cuantizacion (Distillation-QAT). Sobre esos pesos QAT se aplica el pipeline GSQ-RCO propio del autor: un `imatrix` bilingue calculado con `llama-imatrix --process-output` sobre 300 dialogos ruso/ingles (chat, JSON estricto, MCP/tool calling, restricciones de system prompt y prosa general); refinamiento de codigos de escala con Gumbel-Softmax Quantization sobre los 12 codecs GGML exactos (Q8_0 a Q2_K, IQ4_NL, IQ4_XS) con guardia MSE post-empaquetado; y asignacion de bits por tensor mediante Riemannian Constrained Optimization que minimiza la divergencia KL de next-token simultaneamente en texto e imagenes reales con el ViT congelado. Las tiers "Pure Legacy" (Q8_0, Q5_1, Q5_0, Q4_1, Q4_0) y "Classic K" (Q6_K a Q2_K_S) no contienen tensores `IQ*` para maximizar compatibilidad entre backends, mientras que los niveles `*_XL` e `IQ*` usan el pool completo de codecs dinamicos. El codificador de vision nunca se modifica por QAT ni por GSQ-RCO.

## Capacidades
- Generacion de texto conversacional multi-turno en ruso e ingles.
- Razonamiento basico y seguimiento de instrucciones estrictas (restricciones de system prompt).
- Generacion de JSON estricto y tool calling / function calling (MCP).
- Entrada multimodal de imagen estatica mediante mmproj: VQA sobre capturas, recibos, diagramas simples.
- Capacidad de modo de razonamiento configurable: el chat template admite `reasoning_effort="off"` para respuestas directas en VQA corta.
- No soporta video (retirado explicitamente en la V2).
- No hay soporte documentado de audio.

## Casos de uso
- **Asistente conversacional ligero en edge**: el modelo ocupa 33-63 MB en sus cuantizaciones practicas, por lo que puede ejecutarse en Raspberry Pi, moviles o portatiles sin GPU como chatbot bilingue ru/en con llama.cpp y `-cnv`.
- **Pipeline de extraccion de JSON estructurado**: el `imatrix` incluye dialogos de JSON estricto y MCP/tool calling, lo que lo hace viable para parseo de formularios y respuestas de API en entornos de bajo coste donde un modelo mayor es inviable economicamente.
- **VQA sobre recibos y documentacion simple**: usando `llama-mtmd-cli` con `mmproj-Lune-58M-V2-Q8_0.gguf` (32,1 MB) se pueden responder preguntas sobre imagenes estaticas como "Que pone en este recibo?", escuesto valido por el ejemplo de la model card.
- **Agente local con herramientas basicas**: el soporte MCP/tool calling permite integrarlo como agente minimo en flujos de automatizacion donde cada llamada a un modelo en la nube resulta demasiado cara por volumen.
- **Aplicacion de escritorio offline**: distribuir un asistente sin conexion a internet dentro de una aplicacion cliente de escritorio con un fichero de 46 MB (`Q4_K_XL`) es trivial respecto a las dependencias de modelos LLM tipicos.
- **Evaluacion e investigacion sobre cuantizacion**: el repositorio ofrece 36 ficheros con PPL, KL de texto y KL de vision medidos, siendo un corpus excelente para estudiar el impacto de tecnicas QAT/GSQ-RCO sobre modelos diminutos.
- **Filtro y clasificacion previa en pipelines multilingues ru/en**: por su tamano y la linea base de calidad (PPL 11,36 en F32), puede actuar como primer nivel de pre-filtrado o clasificacion de prompts antes de derivar a un modelo mayor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si ofrece metricas internas de cuantizacion (PPL y divergencia KL texto/vision sobre holdouts propios):

| Cuantizacion | Tamano (MB) | bpw | PPL ↓ | KL texto ↓ | KL vision ↓ |
|---|---:|---:|---:|---:|---:|
| F32 | 232,8 | 32,00 | 11,3570 | 0,00000 | 0,00000 |
| BF16 | 117,4 | 16,02 | 11,3575 | 0,00000 | 0,00000 |
| Q8_K_XL | 83,6 | 11,304 | 11,3590 | 0,00016 | 0,00011 |
| Q8_0 | 63,4 | 8,500 | 11,3616 | 0,00049 | 0,00040 |
| Q6_K_XL | 57,5 | 7,692 | 11,3937 | 0,00247 | 0,00180 |
| Q6_K | 51,6 | 6,866 | 11,3878 | 0,00400 | 0,00297 |
| Q5_K_XL | 50,9 | 6,777 | 11,3708 | 0,00698 | 0,00430 |
| Q5_K_M | 45,7 | 6,044 | 11,4184 | 0,01136 | 0,00819 |
| Q4_K_XL | 46,0 | 6,096 | 11,3621 | 0,02024 | 0,01305 |
| Q4_K_M | 40,3 | no disponible en el extracto | 11,455 | no disponible | no disponible |
| IQ4_XS | 33,4 | no disponible en el extracto | 11,839 | no disponible | no disponible |
| IQ3_S | 31,9 | no disponible en el extracto | 11,793 | no disponible | no disponible |

Metodologia: PPL medida con `llama-perplexity -b 512` sobre un holdout bilingue disjunto (32 documentos RU + 32 EN); KL de texto y vision calculados sobre un holdout V2 de 48 muestras (36 de chat, JSON, MCP y system-follow ru/en + 12 muestras reales de imagen con ViT congelado).

## Requisitos de hardware
- **VRAM estimada para inferencia**: por tamano de los ficheros GGUF, menos de 100 MB en el peor caso (F32, 232,8 MB de pesos cargados, mas activaciones y KV cache). En cuantizaciones practicas (Q4_K_XL, Q5_K_M, Q6_K) los pesos suponen entre 46 y 52 MB.
- **GPU recomendadas**: no requiere GPU especifica; cualquier GPU con mas de 1 GB de VRAM lo carga holgadamente. No hay datos para modelos como A100, H100 o RTX 4090, que estan enormemente sobredimensionados para este modelo.
- **Compatibilidad con consumer GPU**: cabe en cualquier GPU consumer (incluidas GTX 10xx, RTX 20xx, Intel iGPU, Apple Silicon) y tambien en CPU pura.
- **Opciones de despliegue**: llama.cpp (`llama-cli` para texto, `llama-mtmd-cli` para multimodal con `--mmproj`), llama-server, y cualquier runtime compatible con GGUF e `endpoints_compatible`. No hay confirmacion de soporte backends adicionales en la informacion disponible.
- **Latencia y throughput estimados**: no disponibles en la model card. Por el tamano del modelo, en CPU moderna deberia obtenerse decenas de tokens/s en Q4_K_XL, pero esto no se ha verificado en la documentacion.
- **Tamano del checkout completo**: el repositorio ocupa 2,0 GB (incluye las 36 cuantizaciones y los 4 proyectores); conviene descargar solo los ficheros necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Idiomas | Licencia |
|---|---|---|---|---|---|
| Lune-58M-V2 (este) | ~58M (+25,9M ViT) | no disponible | Si (estatica) | ru, en | Apache 2.0 |
| SmolLM2-135M (HuggingFace) | 135M | 8K-32K segun variante | No | en (principal) | Apache 2.0 |
| Qwen2.5-0.5B | 0,5B | 32K | No | multilingue (29) | Apache 2.0 |
| Lune-58M-V2 (BF16 base) | ~58M | no disponible | Si (estatica) | ru, en | Apache 2.0 |

No hay datos de benchmarks publicados en la model card que permitan comparar el rendimiento numérico de Lune frente a alternativas del mismo tamano.

## Limitaciones y advertencias
- Modelo de 58M de parametros: la calidad conversacional, el razonamiento multi-paso y el conocimiento del mundo son limitados en comparacion con modelos 0,5B o superiores.
- El `reasoning_effort="off"` en el chat template produce respuestas mas limpias en VQA corta; en modo razonamiento puede activar bucles de repeticion en generacion greedy, por lo que se recomienda muestreo suave (`--temp 0.7 --min-p 0.05`).
- No soporta video: la entrada visual se limita a imagenes estaticas.
- Idioma restringido a ruso e ingles; el rendimiento en castellano no esta verificado.
- La longitud maxima de contexto no esta documentada, por lo que no conviene asumir ventanas largas sin validacion.
- Riesgo de alucinacion presente en cualquier LLM de este tamano; especialmente en generacion de codigo y datos factuales.
- Cuantizaciones por debajo de Q4 (Q3_K_XL, Q2_K_XL, IQ3_S, IQ1_S) muestran degradaciones notables de PPL (por encima de 11,6 frente a 11,36 en F32), lo que puede afectar a tareas estrictas como JSON valido o tool calling.
- El campo "Alcance del recuento de parametros sin verificar" indica que los 58M declarados no estan verificados oficialmente; el tamano real de pesos puede diferir ligeramente.
- Licencia Apache 2.0: uso comercial permitido con atribucion y sin endosos, pero sin garantias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: falta validacion comunitaria del rendimiento real en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ZolMik2004/Lune-58M-V2-QAT-GSQ-RCO-GGUF
- Modelo base (BF16): https://huggingface.co/ZolMik2004/Lune-58M-V2
- Modelo base Lune-58M-Base: https://huggingface.co/ZolMik2004/Lune-58M-Base
