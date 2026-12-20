# trashman136/qwen3-4b-ethical-hacking-lab-assistant-v2-GGUF

## Resumen

`trashman136/qwen3-4b-ethical-hacking-lab-assistant-v2-GGUF` es un ajuste fino (LoRA fusionado y cuantizado a GGUF) del modelo `Qwen/Qwen3-4B-Instruct-2507`, publicado por el usuario trashman136 en Hugging Face. Está orientado a la asistencia en laboratorios docentes de redes y ciberseguridad, con enfasis en practicas de hacking etico dentro de entornos autorizados (aulas, homelab y laboratorios de pentesting).

El modelo conserva la arquitectura y el tamano del base: un transformer de 4.022.468.096 parametros (aproximadamente 4B) con ventana de contexto nativa de Qwen3-4B-Instruct-2507. El ajuste se realizo con LoRA (r=16, alpha=32, dropout=0.05) sobre un conjunto de entrenamiento de 671 filas unicas y un conjunto de evaluacion de 96 filas, con 3 epocas, learning rate 1e-4, batch efectivo 16 y longitud maxima de secuencia de 1024 tokens.

Su relevancia radica en que ofrece un asistente especializado y ligero, desplegable en hardware de consumo mediante llama.cpp u Ollama, con artefactos GGUF en Q8_0 y Q4_K_M. El repositorio ocupa 6.8 GB y acumula 953 descargas en el momento de la consulta. No se publican datos de licencia ni de idiomas soportados en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana nativa del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (derivado de float16 fusionado) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamano del repositorio | 6.8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de aproximadamente 4B parametros. Sobre esa base se aplico un ajuste fino supervisado mediante LoRA con rango 16, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se ejecuto durante 3 epocas con learning rate 1e-4, batch efectivo 16, scheduler coseno, 6 pasos de warmup y una longitud maxima de secuencia de 1024 tokens.

El conjunto de entrenamiento (`v2_training_refine_kaggle.jsonl`) contiene 671 filas unicas tras deduplicar 1.139 filas fusionadas, sin duplicados exactos ni errores de sintaxis. El conjunto de evaluacion (`v2_eval_refined.jsonl`) tiene 96 filas, sin duplicados exactos ni solapamiento de prompts con el entrenamiento. La perdida final de entrenamiento fue 2.563017 y la mejor `eval_loss` fue 1.925134 en el paso 63 (checkpoint-63). La evolucion por epoca fue: 2.139639 en el paso 21, 1.936554 en el paso 42 y 1.925134 en el paso 63. Tras el ajuste, el adaptador se fusiono en float16 y se convirtio con `llama.cpp` a GGUF en cuantizaciones Q8_0 y Q4_K_M.

## Capacidades

- Generacion de texto conversacional en el ambito de redes y ciberseguridad.
- Asistencia en tareas de laboratorio: lectura de salidas de CLI, diagnostico de red y DNS, y ejemplos de alcance autorizado.
- Soporte de conversaciones multi-turno heredado del modelo base instruct.
- Capacidad de razonamiento y generacion de codigo heredada de Qwen3-4B-Instruct-2507 (no verificada especificamente en el ajuste).
- Orientacion a buenas practicas de autorizacion y alcance en pruebas de penetracion.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de laboratorio de redes en aula: el modelo puede guiar a estudiantes en la interpretacion de salidas de comandos de red (ping, traceroute, dig, ip) y en la resolucion de problemas de DNS, gracias al entrenamiento especifico sobre ejemplos de troubleshooting.
- Apoyo en practicas de hacking etico autorizadas: sirve como asistente de estudio para recordar flags de CLI y permisos correctos, ambito en el que el ajuste corrige errores presentes en versiones previas.
- Entorno homelab: desplegado en local con Ollama o llama.cpp, permite consultar procedimientos de reconocimiento y enumeracion sin depender de servicios en la nube.
- Formacion en alcance y autorizacion: el modelo incorpora ejemplos de alcance autorizado, util para reforzar la verificacion de permisos antes de escanear o probar sistemas.
- Soporte a instructores: generacion de explicaciones y ejemplos de laboratorio para preparar material docente de redes y seguridad.
- Practica de lectura de salidas CLI: el ajuste anade ejemplos practicos de interpretacion de resultados de comandos, adecuado para ejercicios de analisis en clase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se reportan metricas de entrenamiento: perdida final de entrenamiento 2.563017 y mejor `eval_loss` 1.925134 en el paso 63.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en Q8_0 y 2,5-3 GB en Q4_K_M (estimacion basada en 4B parametros; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0; 4 GB para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; en Q4_K_M tambien en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (por ejemplo, LM Studio). No se documenta soporte para vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trashman136/qwen3-4b-ethical-hacking-lab-assistant-v2-GGUF | ~4B | No disponible | Redes y ciberseguridad (lab) | No disponible | GGUF en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible | Generalista instruct | No disponible en la informacion | Hugging Face |
| Otros ajustes GGUF de Qwen3-4B | ~4B | No disponible | Variable | Variable | Hugging Face |

La comparativa se limita al modelo base y a ajustes genericos de la misma familia, ya que no se dispone de datos de benchmarks ni de licencia para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre Qwen3-4B, hereda los sesgos del modelo base.
- Riesgo de alulcinacion: presente como en cualquier LLM de 4B; las salidas sobre comandos y configuraciones deben verificarse en laboratorio.
- Limitaciones de contexto: la longitud de entrenamiento fue de 1024 tokens; no se documenta la ventana efectiva del modelo resultante.
- Restricciones de licencia: la licencia no esta disponible en los metadatos, por lo que no se puede confirmar el uso comercial.
- Caveat de produccion: el modelo esta disenado para entornos autorizados de formacion; su uso para pruebas sin autorizacion explicita queda fuera del alcance previsto por el autor.
- Idiomas: no se especifican idiomas soportados; el conjunto de entrenamiento parece estar en ingles.
- El ajuste se realizo sobre un dataset pequeno (671 filas), lo que limita la cobertura de dominios fuera de los ejemplos entrenados.

## Enlaces

- Hugging Face: https://huggingface.co/trashman136/qwen3-4b-ethical-hacking-lab-assistant-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
