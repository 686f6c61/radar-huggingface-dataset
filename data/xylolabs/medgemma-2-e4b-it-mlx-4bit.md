# Xylolabs/medgemma-2-E4B-it-MLX-4bit

## Resumen

MedGemma 2 E4B IT es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales, y ajustado para comprender texto e imagen de ambito medico. Esta ficha describe la cuantizacion MLX de 4 bits publicada por Xylolabs a partir del checkpoint oficial `google/medgemma-2-E4B-it` (revision `394ee9f08c07`), pensada para ejecucion local en hardware Apple Silicon mediante `mlx-vlm` y `mlx-lm`.

La variante E4B es un modelo denso de 4B parametros efectivos con ventana de contexto de hasta 128.000 tokens, disenado para despliegues en edge, movil y equipos de desarrollo. El checkpoint original integra codificadores de vision (SigLIP) y audio (Conformer) junto al modelo de lenguaje, lo que permite entrada image-text-to-text y audio-text-to-text.

La relevancia de esta publicacion concreta esta en el metodo de cuantizacion: en lugar de un redondeo simple (RTN), aplica Optimal Brain Surgeon (OBS) con Hessianos completos en dos pasadas y un refit Gauss-Seidel de escalas y sesgos, manteniendo los codificadores de vision y audio en BF16. El resultado ocupa 5,139 GB y reduce la divergencia KL frente al BF16 de referencia un 81,2% en WikiText-2 respecto a una cuantizacion RTN de tamano similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B denso) con codificador de vision SigLIP y codificador de audio Conformer; 42 capas con PLE y KV-sharing |
| Parametros totales | 7.941.100.874 (pesos almacenados en el repo); 4B parametros efectivos segun el autor del modelo base |
| Parametros activos | No aplica (variante densa; el MoE es la variante 26B A4B) |
| Longitud de contexto | 128.000 tokens (segun model card del modelo base) |
| Tipos de cuantizacion | 4 bits afina (MLX affine), vision y audio en BF16; existen builds de 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors en formato MLX (`format="mlx"`), libreria `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin cambios: un transformer decoder-only denso de 42 capas con embedding posicional ligero (PLE) y comparticion de claves y valores (KV-sharing), acompanado de un codificador visual SigLIP y un codificador de audio Conformer. Google lo presenta como un modelo instruction-tuned orientado a razonamiento clinico, no solo a pregunta-respuesta multimodal pasiva. El checkpoint E4B esta pensado para despliegues en edge con 128K de contexto.

Sobre el entrenamiento del modelo original no se aportan detalles en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). La aportacion tecnica de esta publicacion es la cuantizacion: se preservan vision y audio en BF16 y se cuantiza solo el modelo de lenguaje con Hessianos de activacion por prefijo de capa (128 x 2048 tokens de un corpus multilingue, de codigo y tecnico disjunto de evaluacion), ordenacion de saliencia por grupo e intra-grupo, y un refit acoplado de escala y sesgo con 4 barridos Gauss-Seidel y guarda monotonica por fila frente a RTN. No hay sobrecoste en tiempo de ejecucion.

## Capacidades

- Generacion de texto y razonamiento clinico en el dominio medico.
- Comprension de imagen medica (image-text-to-text) mediante el codificador SigLIP.
- Comprension de audio mediante el codificador Conformer.
- Capacidad de razonamiento multi-paso orientada a flujos de trabajo clinicos (segun la model card del modelo base).
- Conversacion multi-turno con contexto de hasta 128K tokens.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Resumen de hallazgos de imagenologia: el modelo recibe una imagen y un prompt textual y genera un resumen de hallazgos (por ejemplo, neumonia), aprovechando el codificador SigLIP y el contexto largo para incluir historial clinico en el mismo prompt.
- Asistente de documentacion clinica en local: con 128K de contexto puede procesar notas, informes y transcripciones de audio de una consulta y generar borradores estructurados sin salir del dispositivo.
- Triaje asistido en edge: al caber en 5,139 GB, puede desplegarse en portatiles Apple Silicon para preclasificar casos a partir de texto e imagen antes de derivar a un especialista.
- Investigacion medica reproducible: la cuantizacion con metricas KL publicadas permite comparar resultados entre builds de 3, 4, 6 y 8 bits y elegir el equilibrio precision/tamano adecuado.
- Prototipado de aplicaciones HAI-DEF: sirve para validar flujos image-text-to-text y audio-text-to-text antes de migrar a la variante 26B MoE en servidores on-premise.
- Formacion y demostraciones: al ejecutarse con `mlx-vlm` en un solo comando, es util para talleres y demos de IA medica multimodal sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente al checkpoint BF16 sin cuantizar, evaluadas en log-softmax FP32 de PyTorch sobre 80 fragmentos de WikiText-2, 39 de chat y 40 held-out con contexto de 512:

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 4bit | 5,139 GB | 0,161905 (84,03%) | 0,122656 (88,15%) | 0,160928 (84,60%) |
| Xylolabs MLX 3-bit | 4,568 GB | 0,342485 (76,84%) | 0,341373 (79,71%) | 0,334280 (77,44%) |
| Xylolabs MLX 6-bit | 7,021 GB | 0,034923 (93,37%) | 0,013198 (96,60%) | 0,023754 (94,56%) |
| Xylolabs MLX 8-bit | 8,887 GB | 0,015266 (95,88%) | 0,005897 (98,12%) | 0,012237 (96,51%) |

Frente a `nativ-community/medgemma-2-E4B-it-4bit` (5,155 GB, RTN), el build de 4 bits reduce la KL de WikiText-2 un 81,2% (0,161905 frente a 0,860323) y la KL held-out un 78,6% (0,160928 frente a 0,751016). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: unos 5,2 GB de pesos mas overhead de activaciones y cache KV; con 128K de contexto la cache KV crece de forma significativa y exige mas memoria.
- Hardware objetivo: Apple Silicon con MLX (el repo usa la libreria `mlx` y `mlx-vlm`); no esta pensado para CUDA.
- Cabe en equipos consumer Apple con memoria unificada de 16 GB o superior; con contexto largo se recomienda 24-32 GB.
- Despliegue: `mlx-vlm` / `mlx-lm` (comando `python -m mlx_vlm.generate`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Formato |
|---|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it MLX 4bit | 7,94B almacenados / 4B efectivos | 128K | 4 bits OBS | 5,139 GB | HAI-DEF | MLX safetensors |
| nativ-community medgemma-2-E4B-it 4bit | 4B efectivos | 128K | 4 bits RTN | 5,155 GB | HAI-DEF | MLX |
| Xylolabs medgemma-2-E4B-it MLX 8bit | 4B efectivos | 128K | 8 bits | 8,887 GB | HAI-DEF | MLX safetensors |
| google/medgemma-2-E4B-it (BF16) | 4B efectivos | 128K | ninguna | no disponible | HAI-DEF | safetensors |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de ambito medico: no esta validado como dispositivo medico ni sustituye el juicio clinico; cualquier uso en produccion sanitaria requiere validacion regulatoria y supervision profesional.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en dominios de alta precision como el diagnostico.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados no declarados; el rendimiento fuera del ingles no esta garantizado.
- Licencia HAI-DEF con terminos especificos de uso; es necesario revisar las condiciones antes de un uso comercial.
- La cuantizacion de 4 bits introduce divergencia respecto al BF16 (KL 0,16 en WikiText-2, top-1 84,03%); para aplicaciones sensibles a la precision conviene evaluar los builds de 6 u 8 bits.
- Solo soportado en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni soporte CUDA documentado.
- El contexto de 128K incrementa mucho el consumo de memoria por la cache KV.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Build de 3 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Build de 6 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Build de 8 bits: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit/blob/main/BENCHMARKS.md
- Coleccion MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
