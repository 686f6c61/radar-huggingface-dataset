# perkzzzz/MidRobo

## Resumen

MidRobo es un modelo multimodal de tipo vision-language (image-text-to-text) desarrollado por un equipo liderado por SenseTime Research y la Universidad de Tsinghua, publicado en Hugging Face bajo el identificador `perkzzzz/MidRobo`. Se trata de un ajuste fino del modelo base Qwen/Qwen3.8-27B, con 27.781.427.952 parametros, orientado a la denominada "IA encarnada" (embodied AI) y a la robotica mediante el paradigma code-as-policy: el modelo genera codigo Python ejecutable como interfaz de control de robots.

Su propuesta diferencial es el "mid-training" encarnado, un estadio intermedio entre el preentrenamiento general y el post-entrenamiento especifico de cada tarea. El equipo normaliza 50 morfologias de robot distintas a partir de un corpus publico de aproximadamente 80.000 millones de tokens, sin datos propietarios de teleoperacion, y lo compila en un conjunto verificado de 4.450 millones de tokens (mas 370 millones en un set de cosine annealing sin repeticiones). El modelo soporta razonamiento dual conmutable mediante etiquetas think, es multilingue en ingles y chino, y su licencia `mitnc-1.0` es de tipo "other", lo que exige revision legal antes de uso comercial.

Es relevante ahora porque propone una via alternativa a las politicas VLA (vision-language-action) acopladas al hardware, usando codigo como interfaz agnostica al robot, y lo respalda con un paper en arXiv (2612.43021), pagina de proyecto y repositorio publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers, vision-language-model (tag `qwen3_5`), base Qwen/Qwen3.8-27B; detalles internos de capas no disponibles |
| Parametros totales | 27.781.427.952 (~27,78 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | `mitnc-1.0` (campo `license: other`) |
| Formato de pesos | safetensors (tamano del repo: 55,6 GB) |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.8-27B |
| Descargas / likes | 0 descargas, 1 like (a fecha de actualizacion, 29 de diciembre de 2026) |

## Arquitectura y entrenamiento

MidRobo parte de Qwen/Qwen3.8-27B, un modelo base multimodal de 27,78 B de parametros, y le aplica una fase de mid-training denominada "embodied mid-training". El objetivo es reducir la brecha de distribucion entre el preentrenamiento general (sin interaccion fisica con robots) y el post-entrenamiento orientado a tareas concretas, evitando tanto la destilacion desde un profesor como el entrenamiento acoplado al robot objetivo.

El corpus de entrenamiento se construye exclusivamente a partir de datos publicos de codigo abierto: un pool de aproximadamente 80.000 millones de tokens que cubre 50 morfologias de robot, normalizadas a marcos de coordenadas 3D canonicos con cabeceras estructuradas `[EmbodimentSpec]`. Sobre ese pool se aplican compilacion determinista de bucles, reglas fisicas, auditorias ciegas independientes con un VLM y rebalanceo por morfologia, dando como resultado un corpus verificado de 4.450 millones de tokens organizado en cuatro pilares (`E`, `R`, `U`, `C`) mas un set de cosine annealing de 370 millones de tokens sin repeticiones.

La innovacion tecnica destacada en la model card es la generacion de Python ejecutable "sin boilerplate", con compactacion de bucles: las trayectorias libres suaves se pliegan en bucles Python estandar (bloques CaP), mientras se conserva la realimentacion visual turno a turno (pasos `Step`) cerca de contactos y recuperaciones. Segun el autor, la compactacion en tres vias reduce un 52,2 % los frames/turnos y un 57,1 % los tokens durante el cosine annealing. Ademas, el modelo incorpora un modo de razonamiento dual conmutable mediante etiquetas think, entrenado con un dropout de pensamiento consciente del estado: se mantienen las etiquetas think en los turnos de planificacion inicial, error y reflexion, y se eliminan parcialmente en el resto. No se detalla en la informacion disponible si hubo RLHF o DPO, ni la composicion exacta por porcentajes del dataset.

## Capacidades

- Generacion de codigo Python ejecutable como politica de control de robots (code-as-policy), con cabeceras estructuradas de especificacion de morfologia (`[EmbodimentSpec]`).
- Razonamiento multimodal de tipo vision-language: procesa imagenes junto con texto (pipeline image-text-to-text).
- Razonamiento dual conmutable mediante etiquetas think: modo de planificacion/reflexion activado o desactivado segun el turno.
- Realimentacion visual turno a turno para control de contacto y recuperacion de errores en tareas roboticas.
- Capacidades de agente y razonamiento multi-paso (tags `agent`, `embodied-ai`).
- Generacion de codigo compactada en bucles Python para reducir sobrecarga de tokens.
- Soporte multilingue en ingles y chino.
- Normalizacion a 50 morfologias de robot distintas mediante marcos 3D canonicos.
- No se documenta de forma explicita en la informacion disponible el soporte de tool calling/function calling nativo, audio u otras modalidades.

## Casos de uso

- Control de manipulacion robotica mediante generacion de codigo: el modelo recibe una instruccion en lenguaje natural y una imagen del escenario y produce Python ejecutable con las trayectorias de movimiento; es adecuado porque la interfaz code-as-policy es agnostica al hardware y cubre 50 morfologias distintas.
- Planificacion de tareas de pick-and-place en entornos de laboratorio: con el modo de razonamiento activo (etiquetas think) el modelo planifica la secuencia inicial y la reajusta con realimentacion visual cuando detecta contacto o error.
- Prototipado rapido de politicas para robots de bajo coste: al no depender de datos de teleoperacion propietarios y estar entrenado solo con datos publicos, permite construir agentes para brazos o plataformas no convencionales usando la cabecera `[EmbodimentSpec]` para describir la morfologia.
- Investigacion en mid-training e IA encarnada: el corpus publicado de 4.450 millones de tokens y la metodologia de compactacion de bucles sirven como referencia reproducible para otros grupos que quieran reducir la brecha de distribucion sin destilacion.
- Evaluacion comparativa de agentes de codigo con vision: el modelo puede usarse como linea base en benchmarks de generacion de codigo ejecutable con entrada visual, dado su pipeline image-text-to-text y su enfoque en compactacion de tokens.
- Simulacion y validacion de trayectorias en Python: la generacion de bucles compactos (bloques CaP) con pasos de realimentacion reduce el numero de turnos (un 52,2 % segun el autor), lo que abarata el coste computacional de ciclos de planificacion repetidos.
- Documentacion y explicacion de politicas roboticas en ingles y chino: el soporte bilingue permite generar anotaciones y justificaciones del codigo de control para equipos internacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de eficiencia del proceso de compactacion durante el cosine annealing: reduccion del 52,2 % en frames/turnos y del 57,1 % en tokens bajo compactacion en tres vias. No hay cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de manipulacion robotica en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): el repo ocupa 55,6 GB en safetensors, por lo que se necesita aproximadamente ese espacio en VRAM o memoria unificada, mas overhead de cache KV y procesamiento de imagen; la longitud de contexto no esta documentada, de modo que no se puede calcular el overhead exacto.
- VRAM estimada con cuantizacion a 8 bits: del orden de 28-30 GB de pesos; con cuantizacion a 4 bits, del orden de 14-16 GB, aunque el autor no publica variantes GGUF ni cuantizadas, por lo que seria necesario convertir los pesos.
- GPU recomendadas para precision alta: A100 80 GB, H100 80 GB o H200; para cuantizacion agresiva, GPUs de 24 GB (RTX 4090, L40S) podrian ser suficientes segun la VRAM real tras conversio.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) y similares solo tras cuantizacion a 4 bits; en precision completa, no.
- Opciones de despliegue: transformers como libreria oficial; el tag `endpoints_compatible` indica compatibilidad con Inference Endpoints. Para vLLM, llama.cpp, Ollama o TGI no se documenta soporte en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MidRobo (perkzzzz) | 27,78 B | No disponible | VLM encarnado, code-as-policy, mid-training | `mitnc-1.0` (`other`) | Hugging Face, repo 55,6 GB, 0 descargas |
| Qwen/Qwen3.8-27B (modelo base) | ~27,8 B (segun base declarada) | No disponible | VLM generalista | No disponible en la informacion | Hugging Face (modelo base declarado) |
| Otros modelos de robotica code-as-policy | No disponible | No disponible | VLA / code-as-policy | No disponible | No disponible |

La comparativa con alternativas especificas de robotica o de agentes encarnados de tamano similar no esta disponible en la informacion proporcionada. El unico pariente directo documentado es el modelo base Qwen/Qwen3.8-27B, del que MidRobo hereda arquitectura y parametros y al que anade la fase de mid-training encarnado.

## Limitaciones y advertencias

- Licencia `mitnc-1.0` registrada como `license: other` con campo `license_name` personalizado y archivo `LICENSE` no reproducido en la informacion: no se pueden confirmar los terminos exactos de uso comercial; es imprescindible leer el archivo de licencia antes de desplegar en produccion.
- Solo se declaran los idiomas ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La longitud de contexto no esta publicada, lo que impide planificar despliegues que dependan de ventanas largas.
- No se publican benchmarks externos ni resultados de evaluacion en tareas roboticas reales; las unicas cifras reportadas son internas de eficiencia de compactacion.
- Riesgo de alucinacion en la generacion de codigo ejecutable: el modelo produce Python que se ejecuta sobre hardware fisico, por lo que requiere validacion y limites de seguridad antes de ejecutarlo en robots reales.
- El modelo tiene 0 descargas y 1 like desde su creacion el 26 de diciembre de 2026, con ultima actualizacion el 29 de diciembre de 2026: es un lanzamiento muy reciente y sin validacion de la comunidad.
- Sesgos conocidos: no disponibles.
- No se documentan cuantizaciones oficiales; cualquier despliegue en GPUs de consumo obliga a convertir los pesos por cuenta propia, con el riesgo de degradacion que ello conlleva.

## Enlaces

- Hugging Face: https://huggingface.co/perkzzzz/MidRobo
- Pagina del proyecto: https://humyushi.github.io/MidRobo/
- Repositorio GitHub: https://github.com/HumyuShi/MidRobo
- Paper en arXiv: https://arxiv.org/abs/2612.43021
- Modelo base declarado: Qwen/Qwen3.8-27B (ruta en el Hub de Hugging Face)
