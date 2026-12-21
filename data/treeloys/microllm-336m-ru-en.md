# TreeLoys/MicroLLM-336M-ru-en

## Resumen

MicroLLM-336M-ru-en es un modelo de lenguaje base bilingue (ruso e ingles) de 336 865 280 parametros desarrollado por TreeLoys, entrenado desde cero en una unica GPU de consumo (NVIDIA GeForce RTX 5070, 12 GB). Emplea una arquitectura transformer decoder-only de estilo Llama con atencion causal, RoPE, GQA y FFN SwiGLU, con una longitud de contexto de 1024 tokens.

El modelo se entrena con 2.58B tokens de texto en 43 horas de GPU, sin infraestructura en la nube ni frameworks especializados: un bucle de PyTorch convencional, un pipeline de datos propio y el tokenizador de la serie anterior. Es el sucesor de MicroLLM-128M-ru-en y MicroLLM-64M-ru-en, y representa el mayor tamano de la familia que cabe en 12 GB de VRAM con el codigo utilizado.

Es relevante como artefacto de investigacion para experimentos con modelos pequenos de codigo abierto: demuestra que un modelo bilingue de 336M puede entrenarse en hardware de consumo y alcanza 0.609 bits/byte en texto web ruso, por debajo de Qwen2.5-0.5B-Instruct (0.672) con un modelo 1.5 veces menor. No dispone de etapa de instruction tuning, por lo que no es un asistente utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 336 865 280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso, ingles |
| Licencia | mixed-data-research-only (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama con atencion causal, RoPE (theta 10 000) y atencion de consultas agrupadas (GQA) con 20 cabezas de consulta de 64 dimensiones y 4 cabezas clave/valor. Usa FFN SwiGLU con dimension intermedia 2816, normalizacion RMSNorm (eps 1e-6) en configuracion pre-norm sin QK-norm, 20 capas y tamano oculto 1280. El vocabulario es de 32 735 tokens con BPE a nivel de byte (el tokenizador de la serie, sin cambios), y los embeddings de entrada y salida estan compartidos. Sin sesgos. El modelo tiene 294.9M de parametros sin contar embeddings. No es una copia escalada del 128M: el tamano oculto crece de 768 a 1280 y las capas de 12 a 20, mientras el FFN se mantiene estrecho (2816 = 2.2 x 1280) para caber en la GPU.

El preentrenamiento usa 2.58B tokens con una mezcla que incluye Wikipedia en ruso (19.0 %), web rusa de fineweb-2 (19.0 %), web educativa en ingles de fineweb-edu (15.2 %), libros de texto sinteticos de cosmopedia (13.3 %), diccionario enciclopedico ruso km2013 (4.8 %, 5.8 epocas), Python de starcoderdata (4.8 + 4.8 %), codigo de github-code-clean (3.8 %), Saiga (3.8 %), posts de 4chanpol (3.8 %), smoltalk (2.9 %), ru_instruct_gpt4 y ru_turbo_alpaca (1.9 + 1.9 %) y oasst1_ru_main_branch (1.0 %). Aproximadamente la mitad del texto es ruso. No hubo etapa de instruction tuning ni RLHF/DPO. El primer intento de entrenamiento de 336M divergio con la tasa de aprendizaje de los modelos menores y se descarto; este es el segundo intento.

## Capacidades

- Generacion de texto en ruso e ingles con prose gramatical.
- Generacion de funciones cortas de Python correctas.
- Seguimiento basico de la plantilla de chat de la serie (aproximadamente una decima parte de los datos de preentrenamiento son dialogos), suficiente para responder preguntas simples.
- Continuacion de texto con decodificacion por muestreo (temperatura, top_k).
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso fiable.
- Sin modo de razonamiento (thinking mode), vision ni audio.
- Capacidad multilingue limitada a ruso e ingles.

## Casos de uso

- Experimentos de investigacion sobre modelos pequenos: el modelo sirve como punto de partida para estudiar tecnicas de instruction tuning, destilacion o ajuste fino en hardware de consumo, gracias a sus 336M de parametros y su entrenamiento reproducible en una RTX 5070.
- Generacion de texto de continuacion en ruso e ingles: util para tareas de completado de texto o generacion de parrafos cortos donde no se requiere conocimiento factual fiable.
- Generacion de funciones cortas de Python: el modelo produce funciones sencillas correctas, adecuado para prototipos o como base para un modelo de codigo ajustado.
- Base para instruction tuning: al incluir la plantilla de chat y datos de dialogo en el preentrenamiento, puede ajustarse con datasets de instrucciones para convertirlo en un asistente pequeno.
- Benchmarking de eficiencia de entrenamiento: sirve como referencia para medir bits/byte y nats/token en modelos bilingues de tamano pequeno, comparable directamente con los modelos 64M y 128M de la misma serie.
- Investigacion sobre mezclas de datos: la mezcla documentada (Wikipedia, web, codigo, dialogos) permite estudiar el efecto de proporciones de datos en modelos pequenos.
- Educacion y demostraciones: por su tamano reducido y despliegue sencillo con transformers, es adecuado para demostrar el ciclo completo de entrenamiento e inferencia de un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion proporcionados son de perplejidad en bits/byte sobre texto retenido:

| Metrica | MicroLLM-336M | MicroLLM-128M (antes de instruction tuning) | MicroLLM-64M | Qwen2.5-0.5B-Instruct |
|---|---|---|---|---|
| bits/byte (media web en ingles y ruso) | 0.828 | 0.875 | 0.916 | no disponible |
| bits/byte (web en ruso) | 0.609 | no disponible | no disponible | 0.672 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 336.9M de parametros; en fp16 requiere aproximadamente 0.7 GB de pesos mas overhead de activaciones y cache KV para 1024 tokens de contexto. En cuantizacion de 8 bits o 4 bits (si se genera con herramientas compatibles) se reduce a menos de 0.5 GB, aunque no se documentan tipos de cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el autor lo entreno en una NVIDIA GeForce RTX 5070 de 12 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia lenta.
- Opciones de despliegue: transformers (nativo, sin trust_remote_code, LlamaForCausalLM), text-generation-inference (tag incluido), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (bits/byte web ruso) |
|---|---|---|---|---|
| MicroLLM-336M-ru-en | 336.9M | 1024 | mixed-data-research-only | 0.609 |
| MicroLLM-128M-ru-en | 128M (aprox.) | 1024 | no disponible | no disponible (0.875 en media web) |
| MicroLLM-64M-ru-en | 64M (aprox.) | 1024 | no disponible | no disponible (0.916 en media web) |
| Qwen2.5-0.5B-Instruct | 0.5B | no disponible | no disponible | 0.672 |

## Limitaciones y advertencias

- Es un modelo base sin instruction tuning: las respuestas no son fiables y no debe usarse como asistente en produccion.
- Practicamente sin conocimiento factual fiable.
- No puede hacer aritmetica.
- Se repite bajo decodificacion greedy.
- Ignora restricciones en respuestas largas.
- Contexto limitado a 1024 tokens.
- Sesgos conocidos: no documentados, pero la mezcla incluye fuentes como 4chanpol (posts de foro) que pueden introducir sesgos y lenguaje inapropiado.
- Riesgo de alucinacion alto por el tamano y la ausencia de instruction tuning.
- Restricciones de licencia: mixed-data-research-only; el uso comercial esta restringido y debe revisarse antes de cualquier despliegue productivo.
- Advertencia de produccion: el primer intento de entrenamiento de 336M divergio; el modelo publicado es el segundo intento, con tasa de aprendizaje ajustada.

## Enlaces

- Hugging Face: https://huggingface.co/TreeLoys/MicroLLM-336M-ru-en
- Version instruction-tuned: https://huggingface.co/TreeLoys/MicroLLM-336M-ru-en-instruct
- Modelo anterior 128M: https://huggingface.co/TreeLoys/MicroLLM-128M-ru-en
- Modelo anterior 64M: https://huggingface.co/TreeLoys/MicroLLM-64M-ru-en
- Papers referenciados en los tags: arxiv:2406.17557, arxiv:2203.15556, arxiv:2309.14322
