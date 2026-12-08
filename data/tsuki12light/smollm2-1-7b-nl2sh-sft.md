# tsuki12light/SmolLM2-1.7B-NL2SH-SFT

## Resumen

SmolLM2-1.7B-NL2SH-SFT es un ajuste fino supervisado del modelo instructivo SmolLM2-1.7B-Instruct de Hugging Face, especializado en la traducción de lenguaje natural a comandos de Bash (NL2SH, natural language to shell). Lo desarrolla el usuario independiente tsuki12light y su proposito es convertir una peticion en ingles en un unico comando de shell que la satisfaga, sin explicaciones ni formato Markdown. Se trata de un modelo pequeno (1.711 millones de parametros) pensado para inferencia local y bajo coste.

El entrenamiento emplea LoRA fusionado sobre los pesos base, a partir de un subconjunto filtrado (11.315 pares, el 28%) del split de entrenamiento del dataset NL2SH-ALFA, sin etapa de aprendizaje por refuerzo. Segun el autor, este modelo iguala o supera ligeramente al predecesor SmolLM2-1.7B-NL2SH-GRPO, que uso el conjunto completo y GRPO, con una fraccion del coste de entrenamiento (16 minutos en una A10G).

Es relevante porque demuestra que un ajuste fino cuidadoso con LoRA sobre un modelo de 1.7B puede acercarse en una tarea concreta (generacion de comandos de shell) a modelos de referencia mas grandes (Qwen2.5-Coder-3B ajustado), con licencia Apache 2.0 y un formato de pesos estandar cargable con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2), ajuste fino LoRA fusionado |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de entrenamiento: 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; compatible con cuantizacion estandar de transformers/llama.cpp, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B-Instruct, un transformer decoder-only. Sobre el se aplica un ajuste fino supervisado (SFT) con LoRA de rango r=16, alpha=32 y dropout 0.05 sobre las proyecciones q/k/v/o, fusionado posteriormente en los pesos. No hay etapa de RLHF ni de RL; el autor lo describe explicitamente como SFT sin refuerzo. El entrenamiento uso learning rate 4e-4 (elegido por barrido), batch efectivo de 32 (16 x 2 de acumulacion), 2 epocas (708 pasos), longitud maxima de 256 tokens, fp16 y semilla 42, en una unica NVIDIA A10G durante 16 minutos.

Los datos provienen del split de entrenamiento de NL2SH-ALFA (40.639 pares NL-Bash no verificados manualmente). El filtrado retiene 11.324 pares y descarta: herramientas poco comunes o de terceros (16.259), exceso de pares por herramienta con tope de 3.000 para `find` y 300 para el resto (10.363), comandos que empiezan por `sudo` (1.128), peticiones de dos palabras o menos (1.037) y ruido de anotacion como backticks o `$ ` inicial (528). El prompt de sistema usado en entrenamiento y evaluacion instruye a devolver solo el comando Bash, sin Markdown ni explicaciones.

## Capacidades

- Generacion de un unico comando de Bash a partir de una peticion en lenguaje natural en ingles.
- Tarea acotada de traduccion NL2SH; no es un modelo de proposito general.
- Salida restringida a comandos, sin explicaciones ni formato Markdown (por diseno del prompt).
- Evaluado con decodificacion greedy y un maximo de 64 tokens nuevos.
- Soporte de plantilla de chat (apply_chat_template) con rol de sistema, usuario y asistente.
- No documenta tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- Multilingue limitado: solo ingles.

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo traduce una peticion como "find all .log files under /var modified in the last 2 days" a un comando Bash concreto, integrable en un CLI o plugin de shell para sugerir comandos.
- Generacion de comandos en documentacion y tutoriales: producir ejemplos de comandos a partir de descripciones en ingles para guias tecnicas, con revision humana previa a la publicacion.
- Automatizacion de tareas de administracion de sistemas: convertir instrucciones operativas en comandos para scripts de aprovisionamiento o runbooks, dado su entrenamiento centrado en herramientas presentes en Ubuntu.
- Filtrado y sugerencia en herramientas de formacion: entorno educativo donde el alumno escribe la intencion y el modelo propone el comando, con el docente revisando antes de ejecutar.
- Generacion de casos de prueba para pipelines NL2Bash: usar el modelo como generador de candidatos en la evaluacion de otros sistemas de traduccion de lenguaje natural a shell.
- Prototipado rapido en local: al ser un modelo de 1.7B en fp16 (unos 3,4 GB), permite desplegar un servicio de sugerencia de comandos en hardware modesto sin dependencia de APIs externas.
- Preprocesado en asistentes de IaC/DevOps: convertir peticiones en ingles a comandos de inspeccion del sistema (listar, buscar, filtrar) antes de encadenarlos en un pipeline mayor, siempre con validacion.

## Benchmarks y rendimiento

Resultados en InterCode-ALFA (300 tareas) con el evaluador oficial `icalfa`. El modo `embed` usa mxbai-embed-large con umbral 0.75 (configuracion del paper NL2SH de NAACL 2025); el modo `tfidf` exige coincidencia casi literal de la salida. Decodificacion greedy, maximo 64 tokens nuevos. Todas las filas salvo la referencia de 3B se puntuaron en la misma maquina el 2026-12-08.

| Modelo | embed | tfidf |
|---|---|---|
| SmolLM2-1.7B-Instruct (base) | 38,0% | 23,3% |
| SmolLM2-1.7B-NL2SH-GRPO (SFT datos completos + GRPO) | 47,7% | 34,7% |
| SmolLM2-1.7B-NL2SH-SFT (este modelo) | 49,3% | 34,3% |
| Qwen2.5-Coder-3B ajustado (referencia, westenfelder) | 51% | no disponible |

Barrido de learning rate reportado por el autor (medido en otra maquina; comparar solo entre si):

| Learning rate | embed | tfidf |
|---|---|---|
| 5e-5 | 44,0% | 33,3% |
| 1e-4 | 47,3% | 35,7% |
| 2e-4 | 46,7% | 35,7% |
| 4e-4 | 49,7% | 35,0% |
| 8e-4 | 48,7% | 38,0% |
| 1,6e-3 | 46,3% | 35,3% |

El autor advierte que las reglas de filtrado y el learning rate se eligieron observando resultados de InterCode-ALFA, por lo que las cifras no son una estimacion totalmente fuera de muestra. Las diferencias frente al modelo GRPO estan dentro del ruido entre ejecuciones (neto +5 tareas en `embed`, -1 en `tfidf`).

## Requisitos de hardware

- VRAM estimada en fp16: unos 3,4 GB de pesos; con overhead de activaciones y KV cache, aproximadamente 4-5 GB para inferencia con contexto corto.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; tambien en GPUs de 8 GB si se usa cuantizacion de 8 bits o inferior.
- GPU profesionales: A10G (usada en entrenamiento), A100, H100 para mayor throughput; no requiere hardware de gama alta.
- Despliegue: transformers (fp16), text-generation-inference (el repo declara endpoints_compatible), y previsiblemente llama.cpp/Ollama/vLLM si se generan pesos GGUF o se sirve el modelo base compatible, aunque el autor no documenta estos formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo de 708 pasos tardo 16 minutos en una A10G, lo que da una idea del bajo coste computacional del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | InterCode-ALFA embed | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-NL2SH-SFT (este) | 1,7B | no disponible | 49,3% | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-NL2SH-GRPO | 1,7B | no disponible | 47,7% | no disponible en la informacion | Hugging Face |
| SmolLM2-1.7B-Instruct (base) | 1,7B | no disponible | 38,0% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-3B-Instruct-NL2SH (westenfelder) | 3B | no disponible | 51% | no disponible en la informacion | Hugging Face |

El modelo se situa por encima de su base y ligeramente por encima del predecesor GRPO con mucho menos coste de entrenamiento, y a unos dos puntos del Qwen2.5-Coder-3B ajustado, que tiene casi el doble de parametros.

## Limitaciones y advertencias

- El modelo devuelve un unico comando sin explicacion y puede generar comandos destructivos; es imprescindible revisar cualquier comando antes de ejecutarlo.
- Debil en combinaciones de flags poco comunes y en pipelines largos; la salida se limita a 64 tokens en la evaluacion.
- Solo ingles.
- Los resultados proceden de una unica semilla de entrenamiento.
- Las reglas de filtrado y el learning rate se eligieron mirando resultados de InterCode-ALFA, por lo que las cifras no son una estimacion completamente fuera de muestra.
- No hay datos publicados sobre sesgos, alucinacion mas alla de la tarea, ni sobre rendimiento en dominios fuera de Bash/Ubuntu.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de los comandos generados; el riesgo operativo recae en quien los ejecuta.
- El repositorio no documenta cuantizaciones oficiales ni soporte para llama.cpp/Ollama, por lo que su uso en esos entornos requeriria conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsuki12light/SmolLM2-1.7B-NL2SH-SFT
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Predecesor GRPO: https://huggingface.co/tsuki12light/SmolLM2-1.7B-NL2SH-GRPO
- Dataset NL2SH-ALFA: https://huggingface.co/datasets/westenfelder/NL2SH-ALFA
- Referencia Qwen2.5-Coder-3B ajustado: https://huggingface.co/westenfelder/Qwen2.5-Coder-3B-Instruct-NL2SH
- Paper citado (learning rate y LoRA): https://arxiv.org/abs/2602.04998
