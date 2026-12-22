# tinkersnot/qwen3.5-0.8b-shell-s3cpt-GGUF

## Resumen

`tinkersnot/qwen3.5-0.8b-shell-s3cpt-GGUF` es un fine-tune de Qwen/Qwen3.5-0.8B especializado en una tarea muy concreta: transformar una descripcion de tarea en un unico comando de shell bash. El autor aplico un ajuste LoRA sobre el modelo base, lo fusiono con los pesos originales y lo convirtio a formato GGUF con llama.cpp (release b13537) para su uso en entornos de inferencia local. El resultado es un modelo conversacional de 752.393.024 parametros (aproximadamente 0,8 mil millones) con licencia Apache 2.0.

La relevancia de este modelo radica en su especializacion y en la documentacion de calidad que acompana a cada cuantizacion. El autor no se limita a publicar los ficheros: evalua cada variante GGUF sobre tres conjuntos de tareas (60 tareas con plantilla vista, 40 con plantilla no vista, 60 reales no vistas) y recomienda explicitamente que cuantizacion usar. Los resultados muestran que Q8_0 iguala el comportamiento del modelo antes de la conversion, mientras que Q4_K_M y Q4_K_M-imat degradan significativamente el rendimiento en las tareas no vistas.

El modelo esta pensado para servir como componente de un agente o pipeline que necesite traducir instrucciones en lenguaje natural a comandos bash ejecutables, con un contexto de trabajo recomendado de 4096 tokens y sin token BOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B); arquitectura exacta no disponible |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens recomendados (el fichero permite mas, segun el autor) |
| Tipos de cuantizacion | Q4_K_M, Q4_K_M-imat, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | no disponibles (el modelo base es multilingue, pero la ficha no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,8 mil millones de parametros. Sobre el se aplico un fine-tune mediante LoRA, que posteriormente se fusiono con los pesos base. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La receta de inferencia documentada por el autor es parte integral del diseno: un unico mensaje de usuario con el prompt `Reply with ONLY a single bash command that accomplishes the task. No explanation, no formatting.\n\nTask: <task>`, respuesta iniciada con el bloque think vacio (etiquetas think vacias) y decodificacion greedy. La conversion a GGUF se realizo con llama.cpp b13537, usando `convert_hf_to_gguf.py` seguido de `llama-quantize` con el tipo indicado en el nombre de cada fichero; F16 es la salida sin cuantizar del conversor. El autor publica junto a cada GGUF un fichero `gguf-meta-<type>.json` con los metadatos leidos del propio fichero.

## Capacidades

- Generacion de comandos bash a partir de una descripcion de tarea en lenguaje natural, con la restriccion de devolver una unica linea sin explicaciones ni formato adicional.
- Razonamiento breve: el formato de respuesta esperado incluye un bloque think vacio antes del comando, lo que indica que el modelo base soporta modo thinking, aunque en este fine-tune se fuerza a que el bloque quede vacio.
- Conversacional: el modelo esta etiquetado como `conversational` y usa el formato de chat de Qwen (`<|im_start|>` / `<|im_end|>`), renderizado por el llamador y enviado en crudo a `/completion`.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta disenado para un unico paso (una tarea, un comando).
- Capacidades multilingues: no disponibles en la ficha; el modelo base Qwen3.5-0.8B es multilingue, pero no se documenta el comportamiento del fine-tune en otros idiomas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: un agente recibe una peticion como "lista los ficheros mas grandes de /var/log" y el modelo devuelve un comando bash concreto que el agente ejecuta tras validarlo. La ventana de 4096 tokens es suficiente para tareas cortas y el modelo esta entrenado especificamente para no anadir explicaciones.
- Generacion de scripts en pipelines de CI/CD: el modelo puede integrarse como paso de traduccion entre una descripcion de tarea y un comando de shell, por ejemplo para generar comandos de compilacion, empaquetado o despliegue a partir de una especificacion en lenguaje natural.
- Asistente de terminal para desarrolladores: integrado en una CLI, el modelo traduce una intencion ("busca todos los ficheros .py modificados en las ultimas 24 horas") a un comando `find` ejecutable, reduciendo la necesidad de recordar sintaxis.
- Enrutamiento de tareas en agentes: un orquestador descompone una peticion compleja en subtareas y delega en este modelo la generacion del comando bash correspondiente a cada una, aprovechando su bajo coste computacional (0,8B parametros) para tareas de alta frecuencia.
- Educacion y formacion en linea de comandos: el modelo puede usarse como generador de ejemplos de comandos bash para una tarea dada, util en materiales didacticos o en sistemas de evaluacion automatica de ejercicios de shell.
- Prototipado rapido de herramientas de automatizacion: gracias a su tamano reducido y a las cuantizaciones disponibles, el modelo puede desplegarse en portatiles o equipos sin GPU dedicada para probar flujos de automatizacion antes de llevarlos a produccion.
- Generacion de comandos en entornos aislados con requisitos de privacidad: al ejecutarse en local con llama.cpp u Ollama, no requiere enviar las tareas a servicios externos, lo que es adecuado para entornos con datos sensibles.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre tres conjuntos de tareas, con decodificacion greedy y la receta de prompt descrita. Los resultados comparan cada cuantizacion con el modelo antes de la conversion ("recorded"):

| Fichero | Vistas /60 | Plantilla no vista /40 | Reales no vistas /60 | Veredicto |
|---|---|---|---|---|
| recorded (antes de conversion) | 58 | 21 | 17 | referencia |
| Q8_0 | 58 | 21 | 18 | usar este: igual al recorded en todos los splits |
| Q6_K | 58 | 18 | 20 | no demostrado peor ni igual (3 items perdidos en no vistas) |
| Q5_K_M | 58 | 18 | 12 | misma cautela que Q6_K (4 perdidos, 1 ganado) |
| Q4_K_M-imat | 54 | 9 | 17 | no usar: significativamente peor en no vistas |
| Q4_K_M | 44 | 9 | 14 | no usar: significativamente peor en vistas y no vistas |
| F16 | no ejecutado | no ejecutado | no ejecutado | referencia sin cuantizar |

El autor senala que con 40 items en el conjunto de plantilla no vista la prueba puede pasar por alto una perdida de hasta 5 items, por lo que Q5_K_M y Q6_K quedan como "usables pero no demostrados". La perdida en los ficheros de 4 bits se atribuye a la propia cuantizacion: el fichero de 8 bits de los mismos pesos reproduce el comportamiento registrado, y la importance matrix solo recupera parte del split de tareas vistas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 0,5 GB (Q4_K_M, 534,7 MB) y 1,5 GB (F16, 1.516,7 MB) solo para los pesos; hay que anadir la memoria de la KV cache para el contexto de 4096 tokens, que en un modelo de 0,8B es reducida pero no se cuantifica en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.). En GPUs de datacenter (A100, H100) el modelo estaria infrautilizado, pero puede ejecutarse sin problema.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer con al menos 2-4 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, version b13537 usada para la conversion), Ollama, y servidores compatibles con la API de completions (el autor menciona el endpoint `/completion`). vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor recomienda iniciar el servidor con `-c 4096`, no anadir token BOS (`add_bos_token: false`, sin BOS id definido) y renderizar los prompts con el formato de chat de Qwen antes de enviarlos en crudo a `/completion`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3.5-0.8B comparte arquitectura y numero de parametros (752.393.024), pero no es un fine-tune para generacion de comandos bash y no se han publicado resultados comparativos en esta ficha. No disponible para alternativas como modelos especializados en generacion de comandos de shell.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3.5-0.8b-shell-s3cpt-GGUF | 752.393.024 | 4096 recomendados | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 752.393.024 | no disponible | Apache 2.0 | safetensors en Hugging Face |
| Alternativas especializadas en bash | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado para devolver un unico comando bash sin explicaciones; fuera de esa receta de prompt su comportamiento no esta documentado y puede degradarse.
- Riesgo de alucinacion: al ser un modelo de 0,8B, puede generar comandos sintacticamente validos pero semanticamente incorrectos o peligrosos; se recomienda validar o revisar los comandos antes de ejecutarlos en produccion.
- Las cuantizaciones de 4 bits (Q4_K_M y Q4_K_M-imat) degradan significativamente el rendimiento segun la evaluacion del autor; no deben usarse si se requiere la calidad del modelo original.
- Q5_K_M y Q6_K no estan demostrados como equivalentes al modelo sin cuantizar; el propio autor los califica de "usables pero no demostrados" por el tamano limitado del conjunto de evaluacion.
- El contexto recomendado es de 4096 tokens; tareas que requieran descripciones muy largas pueden superar esa ventana.
- No se documenta el comportamiento multilingue del fine-tune; el entrenamiento parece orientado a tareas en ingles (el prompt de la receta esta en ingles).
- Restricciones de licencia: Apache 2.0, heredada del modelo base, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo no incluye token BOS y define `add_bos_token: false`; anadir uno manualmente puede alterar el comportamiento.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/tinkersnot/qwen3.5-0.8b-shell-s3cpt-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de llama.cpp (herramienta de conversion y cuantizacion, release b13537): no se proporciona enlace en la informacion disponible
