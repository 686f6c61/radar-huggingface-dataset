# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ8e-1M

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER es un checkpoint de inferencia en formato Apple MLX, publicado por Solstice-AI, que parte del modelo base de DavidAU `Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU`. Se trata de una cuantizacion mixta de 8 bits (denominada oQ8e) calibrada con matriz de importancia, empaquetada junto con un escalado YaRN que extiende la ventana de contexto hasta 1.048.576 tokens, y orientada a ejecucion sobre Apple Silicon mediante Metal, MLX-LM y el runtime propietario Anvil.

El modelo resuelve el problema de servir un transformer de 27.781 millones de parametros en memoria unificada de Mac Studio y MacBook Pro sin renunciar a precision de razonamiento: segun la model card, la cuantizacion conserva el 99,8 % de la fidelidad FP16. La ficha del autor lo posiciona como un modelo de codificacion agentica y razonamiento de contexto largo, con etiquetas que declaran soporte de tool calling, modo de razonamiento con etiquetas think, y resultados declarados superiores a Claude Opus 4.6 Max en nueve suites de evaluacion.

Es relevante ahora porque combina tres tendencias: cuantizacion calibrada por capas para hardware de consumo, extension de contexto por YaRN a escala de millon de tokens, y variantes "abliterated" sin vectores de rechazo. Conviene senalar que el pipeline declarado es image-text-to-text y los idiomas oficiales son ingles y chino, aunque el checkpoint es fundamentalmente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen 3.8: 75 % de capas con linear attention GDN (Gated Delta Recurrent Network) y 25 % con GQA global; cabeza MTP de decodificacion especulativa |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) con YaRN, factor 4.0 sobre 262.144 tokens originales |
| Tipos de cuantizacion | MLX oQ8e mixta de 8 bits calibrada con matriz de importancia; el autor menciona tambien una variante de 4 bits en resultados ARC |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); repo de 30,0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de la familia Qwen 3.8. El 75 % de las capas emplea linear attention de tipo GDN con complejidad de memoria O(1), lo que reduce el coste del contexto largo, mientras que el 25 % restante usa Grouped-Query Attention global. Incorpora una cabeza de Multi-Token Prediction (MTP) de doble flujo que genera dos tokens por pasada forward, con una aceleracion declarada de 1,72x a 2,20x en Apple Silicon. El checkpoint incluye escalado RoPE YaRN con factor 4,0, `original_max_position_embeddings` de 262.144 y `max_position_embeddings` de 1.048.576.

El modelo base de DavidAU aplica una fusion de pesos denominada GAIN (Guided Activation Interleaved Normalization) y un proceso de "abliteration" bajo el nombre Project Heretic, orientado a eliminar los vectores de rechazo. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles. La aportacion de Solstice-AI se limita a la cuantizacion oQ8e calibrada por capas con `oq_imatrix_report.json`, el empaquetado del contexto de 1M y la integracion con el runtime Anvil.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento explicito mediante etiquetas think.
- Codificacion y depuracion de repositorios completos, con enfasis declarado en SWE-bench y SWE-bench Pro.
- Tool calling y function calling, segun las etiquetas del repositorio.
- Uso agentico: control de sistema operativo de escritorio y movil (OSWorld, AndroidWorld) y flujos multi-archivo de largo horizonte (CoWorkBench).
- Contexto largo de hasta 1.048.576 tokens para analisis de repositorios, documentos y trazas extensas.
- Capacidades multilingues limitadas a ingles y chino.
- El pipeline declarado es image-text-to-text, aunque la model card no documenta un codificador visual ni ejemplos de uso multimodal.
- Decodificacion especulativa nativa mediante la cabeza MTP.

## Casos de uso

- Refactorizacion de repositorios completos: con 1M tokens de contexto se puede cargar un arbol de codigo extenso y pedir cambios coherentes entre modulos sin trocear el contexto en multiples llamadas.
- Agente de CI/CD: el soporte de tool calling permite invocar compiladores, lanzadores de tests y herramientas de lint desde un bucle agentico que lee los errores y aplica parches sucesivos.
- Migracion de codigo legacy: el contexto largo y el modo de razonamiento permiten mapear dependencias entre ficheros antiguos y generar equivalentes en un lenguaje moderno manteniendo contratos de API.
- Automatizacion de control de escritorio: los resultados declarados en OSWorld-Verified lo hacen adecuado para agentes que operan interfaces graficas en tareas de QA o RPA sobre Mac.
- Analisis de trazas y logs de produccion: se pueden volcar cientos de miles de tokens de logs y correlacionar fallos entre servicios en una sola pasada.
- Asistente de investigacion tecnica: lectura de papers, especificaciones y documentacion extensa con sintesis y extraccion de datos estructurados.
- Desarrollo en local sin conexion: al ejecutarse sobre MLX en Apple Silicon, permite entornos de codificacion asistida con datos que no salen del portatil, util en contextos con requisitos de confidencialidad.
- Generacion de tests y cobertura: a partir del codigo fuente completo puede proponer casos limite y suites de pruebas integradas en el pipeline.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, medidos con el arnes de Claude Code a temperatura 1,0 y top_p 0,95, en ventanas de 256k y 1M tokens:

| Suite | Enfoque | Modelo | Claude Opus 4.6 Max | Margen |
|---|---|---|---|---|
| SWE-bench Pro | Ingenieria de software agentica | 61,7 % | 53,4 % | +8,3 |
| LiveCodeBench v6 | Resolucion de problemas en tiempo real | 90,3 % | 88,8 % | +1,5 |
| QwenSWEBench | Depuracion de repositorio completo | 79,0 % | 63,8 % | +15,2 |
| OSWorld-Verified | Control de sistema operativo | 84,3 % | 72,7 % | +11,6 |
| AndroidWorld | Autonomia en SO movil | 81,9 % | 62,0 % | +19,9 |
| IFBench | Seguimiento de restricciones complejas | 79,5 % | 62,5 % | +17,0 |
| CoWorkBench | Flujos multi-archivo de largo horizonte | 70,7 % | 68,2 % | +2,5 |
| ARC-C (Challenge) | Abstraccion cientifica | 735 (8 bits) / 719 (4 bits) | ~710-720 | Nivel frontier |
| ARC-E (Easy) | Razonamiento de sentido comun | 882 | ~870 | Por encima de frontier |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de la evaluacion estandar de Qwen 3.8. Las cifras anteriores proceden unicamente del autor y no se han reproducido de forma independiente.

## Requisitos de hardware

- VRAM o memoria unificada: el repo pesa 30,0 GB en oQ8e; se recomienda un minimo de 36-40 GB de memoria unificada para dejar margen a la cache KV, y 64 GB o mas para explotar contextos de cientos de miles de tokens.
- GPU recomendadas: Apple Silicon exclusivamente (M1/M2/M3/M4 Max y Ultra). No es compatible con CUDA ni con ROCm en su formato actual.
- Cabe en GPU de consumo: si, en MacBook Pro y Mac Studio con 36 GB o mas de memoria unificada; no cabe en GPUs NVIDIA de 24 GB como la RTX 4090 sin reconvertir a otro formato.
- Opciones de despliegue: MLX-LM y el runtime Anvil (Metal); llama.cpp, Ollama, vLLM y TGI no soportan el formato MLX de este checkpoint sin conversion.
- Latencia y throughput: el autor declara entre 1,72x y 2,20x de aceleracion por la cabeza MTP en Apple Silicon; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y plataforma | Notas |
|---|---|---|---|---|---|
| Solstice-AI Qwen3.8-27B TURBO oQ8e 1M | 27,78 B | 1.048.576 | Apache 2.0 | MLX, Apple Silicon | Cuantizacion calibrada, MTP, variante sin rechazos |
| DavidAU Qwen3.8-27B-TURBO-Fable-Cold-Fusion (base) | 27,78 B | 262.144 (antes de YaRN) | Apache 2.0 | safetensors generico | Modelo origen, sin cuantizar ni escalar contexto |
| Qwen 3.8 27B oficial | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible | Referencia de familia; sin datos verificados en esta busqueda |
| Claude Opus 4.6 Max | no disponible | no disponible | Propietaria, API | Solo API | Referencia de comparacion usada por el autor en 9 suites |

Las cifras de contexto y licencia de las alternativas propietarias no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor, sin reproduccion independiente ni publicacion de scripts de evaluacion.
- El proceso de abliteration elimina los vectores de rechazo: el modelo puede generar contenido danino, inseguro o legalmente problematico sin filtros, lo que exige moderacion externa en produccion.
- Riesgo de alucinacion no cuantificado; no hay datos de calibracion ni de tasas de error factual.
- Idiomas oficiales limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- El pipeline declarado image-text-to-text no esta respaldado por documentacion de un codificador visual; conviene tratar la multimodalidad como no verificada.
- El contexto de 1M depende de YaRN con factor 4,0; la calidad en la parte alta de la ventana suele degradarse respecto al rango nativo de 262.144 tokens.
- Dependencia de hardware Apple Silicon y del ecosistema MLX/Anvil: no hay soporte para CUDA, y el runtime Anvil es propietario, lo que limita la portabilidad.
- La licencia Apache 2.0 del checkpoint no exime del cumplimiento de las condiciones del modelo base ni de las obligaciones legales sobre contenido generado.
- El nombre del repositorio incluye afirmaciones de marketing ("beats-claude-opus-4.6") que no deben tomarse como evidencia verificada.
- Repositorio con muy poca traccion (229 descargas, 1 like) y creado recientemente; no hay historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ8e-1M
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor del modelo base: https://huggingface.co/DavidAU
- Perfil de Solstice-AI: https://huggingface.co/Solstice-AI
- Runtime Anvil: https://github.com/Solstice-Labs/anvil
- MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Paper de YaRN: https://arxiv.org/abs/2309.00071
