# Xylolabs/kanana-2-o-1.3b-MLX-4bit

## Resumen

kanana-2-o-1.3b-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo kanana-2-o-1.3b de Kakao, un modelo omnimodal compacto (texto, imagen y audio de entrada; texto de salida) orientado a coreano e ingles. Lo publica Xylolabs, un tercero que genera versiones cuantizadas para el ecosistema MLX de Apple Silicon, y el modelo base procede de kakaocorp. La arquitectura del modelo base combina un LLM de 1.29B parametros (kanana-2-1.3b-instruct) con un codificador de vision tiny de 98.7M, un codificador de audio tiny de 122M y sus proyectores correspondientes, sumando unos 1.53B parametros totales.

La relevancia de esta ficha concreta es practica: permite ejecutar un modelo multimodal de 1.5B en cualquier Mac con Apple Silicon y 8 GB o mas de memoria unificada, manteniendo un contexto de 32K o superior, con un peso en disco de 0.98 GB. El modelo base destaca por capacidades poco habituales en este tamano: reconocimiento de voz con multiples hablantes (hasta 7 hablantes y 20 minutos), transcripcion y traduccion en streaming entre coreano e ingles, comprension de imagen y documento, y tool calling desde peticiones escritas o habladas mediante la interfaz estandar `tools` de OpenAI.

La cuantizacion emplea 4 bits con grupo de 64 (`g64`) en las proyecciones del decodificador de texto, 8 bits `g64` en `embed_tokens` y `lm_head`, y mantiene las capas de normalizacion en BF16. Esta distribuicion busca preservar la fidelidad de la capa de salida y de los embeddings, que suelen ser las mas sensibles a la cuantizacion agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM kanana-2-1.3b-instruct + codificador de vision tiny + codificador de audio tiny con proyectores MLP y 1-D C-Abstractor) |
| Parametros totales | ~1.53B (modelo base); 1.29B corresponden al LLM, 98.7M a vision, 122M a audio, ~17.8M a proyectores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K o superior (segun la model card, "32K+ context" en Mac de 8 GB+) |
| Tipos de cuantizacion | 4 bits g64 en proyecciones del decodificador de texto; 8 bits g64 en `embed_tokens` y `lm_head`; normas en BF16. Existen variantes 8-bit, 6-bit y 3-bit del mismo autor |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement, con guias de IA responsable de Kakao) |
| Formato de pesos | safetensors (formato MLX), tamano de repo 1.0 GB, peso cuantizado 0.98 GB |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un modelo omnimodal que acepta texto, imagen y audio en una misma peticion y responde siempre en texto. Sobre el LLM kanana-2-1.3b-instruct (1.29B parametros) se acoplan dos codificadores "tiny": uno de vision de 98.7M con un proyector MLP de fusion de parches 2x2 (6.8M) y uno de audio de 122M con un proyector 1-D C-Abstractor (11M). Esta separacion permite procesar modalidades distintas con encoders ligeros y proyectar sus representaciones al espacio del LLM.

La model card del modelo base menciona capacidades de transcripcion en streaming (emitiendo texto en bloques mientras llega el audio), ASR multi-hablante con etiquetas de hablante y marcas de tiempo, y tool calling desde peticiones habladas o escritas. No se han proporcionado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineamiento. Los tags incluyen referencias a dos articulos de arXiv (2605.27984 y 2604.19782) que presumiblemente documentan el desarrollo, pero su contenido no esta disponible en esta ficha.

La cuantizacion de Xylolabs no modifica la arquitectura: aplica cuantizacion post-entrenamiento con cuantizacion de grupo de 64 elementos, dejando las normas en BF16 y las capas de embedding y salida en 8 bits para mitigar la degradacion. El autor publica ablaciones de RTN (round-to-nearest) y lineas base en `BENCHMARKS.md` y `accuracy-by-size.csv`.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagen y de documentos (preguntas sobre fotos o documentos en una misma peticion).
- Reconocimiento automatico del habla (ASR), incluida transcripcion multi-hablante de hasta 7 hablantes y 20 minutos con etiquetas de hablante y marcas de tiempo.
- Transcripcion y traduccion en streaming entre coreano e ingles, con emision de texto en bloques para subtitulos de baja latencia e interpretacion en directo.
- Preguntas y respuestas habladas (spoken question answering): responder a una pregunta de audio sobre una imagen o un documento.
- Tool calling / function calling desde peticiones escritas o habladas mediante la interfaz estandar `tools` de OpenAI.
- Razonamiento multimodal en una sola peticion (texto + imagen + audio simultaneamente).
- No se ha documentado en la informacion disponible un modo de razonamiento explicito con etiquetas think ni capacidades de generacion de audio o imagen (la salida es solo texto).

## Casos de uso

- Subtitulado y transcripcion en directo: el modelo transcribe audio mientras llega y emite texto en bloques, lo que permite generar subtitulos de baja latencia en aplicaciones de video o reuniones, con soporte de coreano e ingles.
- Interpretacion simultanea coreano-ingles: la capacidad de traduccion en streaming entre ambos idiomas lo hace adecuado para asistencia en reuniones o atencion presencial bilingue.
- Actas de reuniones multi-hablante: con hasta 7 hablantes y 20 minutos por transcripcion, puede generar actas etiquetadas por hablante y con marcas de tiempo a partir de grabaciones.
- Asistente de accesibilidad por voz: un usuario puede hacer una pregunta hablada sobre una foto o un documento (por ejemplo, leer una carta o identificar un objeto) y recibir una respuesta en texto.
- Automatizacion con tool calling por voz: integrado en un asistente que traduce una peticion hablada en una llamada a funcion (reservas, consultas de calendario, busquedas) usando la interfaz `tools` de OpenAI.
- Procesamiento de documentos escaneados en coreano e ingles: extraccion de informacion de imagenes de documentos y respuesta a preguntas sobre su contenido en una sola peticion.
- Prototipado local en Mac: al ocupar 0.98 GB y caber en Mac de 8 GB+, sirve para desarrollar y validar pipelines multimodales en local antes de desplegar en servidor.
- Clasificacion y enrutado de audio: transcripcion de clips cortos para alimentar pipelines de moderacion o analisis de contenido.

## Benchmarks y rendimiento

La model card de la cuantizacion proporciona metricas de fidelidad frente al modelo BF16 (no benchmarks de tarea como MMLU o HumanEval). Las metricas se midieron en `mlx-lm 0.31.3` sobre WikiText-2, chat y texto bilingue reservado, con una comprobacion de respuestas de 6/7:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1.58 GB | 0.001099 | 97.51% | 0.000655 | 98.43% | 0.000917 | 97.64% | 6/7 |
| Xylolabs MLX 6-bit | 1.27 GB | 0.003622 | 96.49% | 0.003245 | 97.61% | 0.003524 | 96.69% | 6/7 |
| Xylolabs MLX 4-bit | 0.98 GB | 0.033129 | 90.06% | 0.038114 | 90.79% | 0.036385 | 90.10% | 6/7 |
| Xylolabs MLX 3-bit | 0.84 GB | 0.152931 | 79.49% | 0.192692 | 80.83% | 0.160870 | 79.85% | 6/7 |

La variante 4-bit mantiene una concordancia top-1 en torno al 90% con el BF16 y una divergencia KL de ~0.033-0.038, con una caida notable respecto a 6-bit (KL ~0.003) y 8-bit (KL ~0.001). No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el peso cuantizado ocupa 0.98 GB; con contexto de 32K y overhead de ejecucion, la model card indica que cabe en cualquier Mac con Apple Silicon y 8 GB o mas de memoria unificada.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M). No es directamente ejecutable en GPU NVIDIA o AMD sin reconvertir los pesos a otro formato.
- Cabe en GPU consumer: si, en Mac con 8 GB+ de memoria unificada; no aplica a GPUs consumer NVIDIA con este formato.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `mlx_lm.generate`), con guia en el Model Zoo de Xylolabs. No se ha documentado despliegue con vLLM, llama.cpp, Ollama o TGI para esta cuantizacion concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-MLX-4bit (este) | ~1.53B (base) | 32K+ | Texto, imagen, audio de entrada; texto de salida | kanana-open-license | MLX, safetensors, 0.98 GB |
| kanana-2-o-1.3b (base, Kakao) | ~1.53B | no disponible en esta ficha | Texto, imagen, audio de entrada; texto de salida | kanana-open-license | HF, pesos completos |
| kanana-2-1.3b-instruct | 1.29B | no disponible en esta ficha | Solo texto | kanana-open-license | HF |
| Xylolabs MLX 8-bit / 6-bit / 3-bit | ~1.53B (base) | 32K+ | Igual que el base | kanana-open-license | MLX, 1.58 / 1.27 / 0.84 GB |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes de tamano y capacidades equivalentes.

## Limitaciones y advertencias

- Idiomas: solo coreano e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La cuantizacion 4-bit degrada la fidelidad respecto a BF16 (top-1 ~90%, KL ~0.033-0.038); para tareas sensibles a precision conviene usar 6-bit u 8-bit, a costa de mayor peso (1.27 GB y 1.58 GB).
- Riesgo de alucinacion inherente a modelos de 1.5B; no se han publicado evaluaciones de robustez ni de tasas de alucinacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia kanana-open-license no es una licencia open source estandar; exige cumplir las leyes aplicables y las guias de IA responsable de Kakao, y esas obligaciones se trasladan a terceros que reciban los archivos. Debe revisarse el texto de LICENSE y NOTICE antes de uso comercial.
- El formato MLX limita el despliegue a Apple Silicon; para servidores con GPU NVIDIA o AMD habria que reconvertir los pesos.
- La model card no documenta el numero de tokens de entrenamiento ni la composicion del dataset, lo que dificulta evaluar cobertura y sesgos.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; los datos de parametros citados provienen de la model card del modelo base.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Variantes cuantizadas: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit , https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit , https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Guias de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Articulos arXiv referenciados en los tags: arxiv:2605.27984 , arxiv:2604.19782
