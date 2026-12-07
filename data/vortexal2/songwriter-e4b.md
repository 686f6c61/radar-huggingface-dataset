# Vortexal2/songwriter-e4b

## Resumen

Songwriter-e4b es un ajuste fino (fine-tune) del modelo multimodal Gemma 4 E4B-it de Google DeepMind, publicado por el usuario Vortexal2. Su proposito es convertir una peticion breve en lenguaje natural (por ejemplo, "synth-pop de ensueno sobre conducir a casa a las 3 de la manana, voz femenina, build lento") en un paquete completo de produccion musical: etiquetas de estilo, tipo de voz, tempo, tonalidad, compas, duracion, un plan seccion a seccion con niveles de energia y una letra original. El modelo esta pensado como capa de preproduccion para generadores de musica por IA.

Tecnicamente es un transformer denso de 7.996.156.490 parametros (unos 8B) derivado de la variante E4B de la familia Gemma 4. Se entreno mediante LoRA (rango 16, alpha 32) durante 7.000 pasos sobre una DGX Spark, y el adaptador se fusiono en los pesos finales. El repositorio pesa 44,7 GB e incluye pesos en safetensors (16 GB), tres cuantizaciones GGUF (Q4_K_M de 5,3 GB, Q8_0 de 8,0 GB y BF16 de 15 GB) y el adaptador LoRA original (77 MB).

Su relevancia practica viene de dos factores: la licencia Apache 2.0, que permite uso comercial sin las restricciones habituales de la familia Gemma, y su formato GGUF listo para llama.cpp, que lo hace ejecutable en hardware de consumo. El autor reporta unos 18 segundos por cancion en Q4_K_M sobre una DGX Spark. La limitacion principal es que solo genera contenido en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4 E4B-it) |
| Parametros totales | 7.996.156.490 (aprox. 8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en llama.cpp con `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (5,3 GB), Q8_0 (8,0 GB), BF16 (15 GB); safetensors en BF16 (16 GB) |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B-it, un transformer multimodal (etiquetado como image-text-to-text en Hugging Face) de aproximadamente 8.000 millones de parametros. El ajuste fino se realizo con LoRA de rango 16 y alpha 32 durante 7.000 pasos sobre una unica NVIDIA DGX Spark, y posteriormente se fusiono en los pesos publicados. El pipeline declarado es text-generation y la libreria de referencia es transformers.

El dataset de entrenamiento se construyo a partir de hechos musicales extraidos de Wikipedia (CC BY-SA 4.0) y de MusicBrainz/AcousticBrainz (CC0). Un modelo generador (Claude Sonnet 5.5, segun la model card) transformo esos hechos en 7.134 "lecciones", cada una de las cuales planifica una cancion nueva en el estilo descrito. El autor afirma explicitamente que no se utilizaron letras reales en el entrenamiento, lo que reduce el riesgo de reproduccion de material con derechos de autor. No se documentan fases de RLHF o DPO especificas para este ajuste.

## Capacidades

- Generacion de planes de produccion musical estructurados: el modelo responde con bloques `TAGS`, `VOCAL`, `BPM · KEY · TIME · LENGTH`, `PLAN`, `BRIEF` y `LYRICS`.
- Escritura de letras originales en ingles ajustadas al estilo, la metrica y la estructura solicitados.
- Planificacion seccion a seccion con niveles de energia de 1 a 10, util para controlar la dinamica de la cancion generada.
- Inferencia de parametros musicales (tempo, tonalidad, compas, duracion) a partir de una descripcion informal.
- Conversacion multi-turno mediante plantilla de chat compatible con la API de OpenAI (`/v1/chat/completions`).
- Soporte de modo thinking mediante plantilla (el autor recomienda desactivarlo con `enable_thinking: false` en la practica).
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque no se documenta su uso para esta tarea.
- No se documenta soporte explicito de tool calling ni de razonamiento agente multi-paso.

## Casos de uso

- Preproduccion para generadores de musica por IA: el modelo produce las etiquetas de estilo y la letra que se pasan directamente a un modelo text-to-music (Suno, Udio o similares), cubriendo el hueco entre la idea del usuario y la entrada estructurada que el generador necesita.
- Prototipado rapido de canciones en estudios pequenos: un compositor describe una idea y obtiene en segundos un brief completo con tonalidad, tempo y estructura, que sirve como punto de partida antes de la produccion real.
- Generacion de variaciones de estilo: dado un mismo tema, se pueden pedir multiples ejecuciones con temperatura 0.8 y top-p 0.95 para explorar enfoques alternativos de genero, voz o tempo.
- Contenido musical para videojuegos y medios interactivos: el plan seccion a seccion con energia permite generar pistas que acompanen cambios de ritmo narrativo (exploracion, combate, resolucion).
- Creacion de jingles y musica publicitaria: la restriccion de no usar letras ni nombres de artistas reales y la licencia Apache 2.0 facilitan el uso comercial en campanas.
- Educacion musical y talleres: el desglose explicito de BPM, tonalidad, compas y estructura sirve como material didactico para explicar como se construye una cancion.
- Automatizacion de catalogos musicales: integrado en un pipeline via llama.cpp o la API compatible con OpenAI, permite generar lotes de briefs y letras para bibliotecas de musica de stock.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta una metrica operativa: aproximadamente 18 segundos por cancion en cuantizacion Q4_K_M sobre una NVIDIA DGX Spark con llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 6-7 GB en Q4_K_M, unos 9-10 GB en Q8_0 y unos 16-17 GB en BF16 (pesos mas overhead de contexto).
- GPU recomendadas: NVIDIA A100 o H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para BF16 o Q8_0 sin problemas; DGX Spark como referencia del autor.
- Cabe en GPU de consumo: si. Q4_K_M entra en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060) y Q8_0 en tarjetas de 12 GB o superiores (RTX 3060 12 GB, RTX 4070).
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (a partir del GGUF), vLLM y TGI con los safetensors, y transformers con `AutoModelForCausalLM`.
- Latencia y throughput: el autor reporta unos 18 s por cancion completa (hasta 2.400 tokens de salida) en Q4_K_M sobre DGX Spark; no hay datos de throughput agregado ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Songwriter-e4b | ~8B | 16.384 tokens (recomendado) | Planificacion y letras para generacion musical | Apache 2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| google/gemma-4-E4B-it (base) | ~8B | no disponible | Modelo generalista multimodal | Gemma (terminos propios) | Hugging Face |
| Modelos genericos de chat de ~7-8B | 7-8B | variable | Proposito general, sin especializacion musical | variable | Hugging Face |

La comparativa directa con alternativas especializadas en songwriting no esta disponible en la informacion proporcionada. Frente a su modelo base, songwriter-e4b aporta el formato de salida estructurado para generadores musicales y una licencia Apache 2.0 mas permisiva, a costa de perder capacidades generalistas fuera del dominio musical.

## Limitaciones y advertencias

- Solo genera contenido en ingles; no hay soporte documentado de otros idiomas.
- Riesgo de alucinacion en datos musicales concretos (BPM, tonalidades, referencias de estilo) derivados de la sintesis del dataset.
- El autor advierte explicitamente de que se deben revisar las letras antes de publicar una cancion; pueden contener contenido inapropiado o inexacto.
- Aunque el entrenamiento evita letras reales, no se puede descartar por completo la reproduccion de fragmentos coincidentes con obras existentes; conviene una comprobacion de originalidad en produccion.
- El dataset de entrenamiento fue sintetizado por un modelo de terceros (Claude Sonnet 5.5), lo que puede introducir sesgos estilisticos o de representacion.
- La licencia Apache 2.0 aplica a este ajuste, pero el modelo base Gemma 4 tiene terminos propios de Google DeepMind; verificar su compatibilidad antes de un despliegue comercial a gran escala.
- El contexto maximo real no esta documentado mas alla de la configuracion recomendada de 16.384 tokens; no se garantiza un rendimiento estable en ventanas mayores.
- El modelo esta pensado para preproduccion, no para sintesis de audio: no genera musica por si mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vortexal2/songwriter-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Wikipedia (fuente de datos, CC BY-SA 4.0): https://www.wikipedia.org
- MusicBrainz (fuente de datos, CC0): https://musicbrainz.org
- AcousticBrainz (fuente de datos, CC0): https://acousticbrainz.org
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
