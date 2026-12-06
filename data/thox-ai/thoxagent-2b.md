# Thox-ai/ThoxAgent-2B

## Resumen

ThoxAgent-2B es un ajuste fino mediante LoRA del modelo base MiniCPM5-2B (2.516.756.480 parametros totales), desarrollado por Thox-ai para alimentar sus "DigitalHumans": agentes locales que enrutan tareas hacia la herramienta correcta (memoria, handoffs, comprobaciones de repositorio, tareas de dispositivo y malla, borradores de correo). El modelo no pretende ser un asistente generalista, sino un enrutador de herramientas especializado que respeta el "carril" (lane) asignado a cada humano digital y mantiene siempre un formato de tool-call valido.

El problema que resuelve es concreto: los modelos de 2B de stock fallan aproximadamente una cuarta parte de las veces en las tareas de enrutamiento de THOX, eligiendo la herramienta equivocada u omitiendo el handoff. ThoxAgent-2B cierra esa brecha sin sacrificar la disciplina de formato ni las salvaguardas que ya tenia el modelo base. Segun la model card, pasa 12 de 12 tareas retenidas (frente a 9 de 12 del base) tanto en adaptador bf16 como en la cuantizacion Q4_0 de 1,49 GB.

La relevancia actual reside en su enfoque "local-first" y "on-device": esta disenado para ejecutarse en dispositivos de borde (ThoxAir, ThoxMini, ThoxClip, ThoxKey, ThoxUltra) y en cualquier Mac o PC con llama.cpp u Ollama, con un contexto heredado del base de 128K tokens. La version publicada es v0.1.0 (checkpoint de la epoca 1); una segunda ejecucion de dos epocas obtuvo 10/12 y no se libero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de MiniCPM5-2B); ajuste fino LoRA/PEFT |
| Parametros totales | 2.516.756.480 (2,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K (heredada del base, segun la model card) |
| Tipos de cuantizacion | GGUF de Q3_K_M a F16; builds citados: Q4_0 (1,49 GB), Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | thox-ai-proprietary-with-apache-2.0-base (propietaria de THOX.ai sobre base Apache-2.0) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF |

## Arquitectura y entrenamiento

ThoxAgent-2B es un adaptador LoRA (libreria PEFT) sobre el transformer MiniCPM5-2B de OpenBMB. No se introduce una arquitectura nueva: el ajuste modifica el comportamiento de enrutamiento y de generacion de tool-calls del modelo base, manteniendo su ventana de contexto de 128K tokens y su estructura de pesos. El repositorio ocupa 16,1 GB, lo que incluye tanto los pesos del adaptador como los artefactos GGUF distribuidos.

El entrenamiento se realizo sobre el dataset `openbmb/UltraData-SFT-Agent-2609`, orientado a agentes y function calling. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; esos datos figuran como no disponibles. La innovacion tecnica destacable no esta en la arquitectura sino en el procedimiento de evaluacion y en la disciplina de formato: la evaluacion se realiza sobre 12 prompts retenidos (uno por comportamiento de carril, en 7 humanos digitales distintos, garantizados fuera del conjunto de entrenamiento mediante un test unitario), y una tarea solo se considera superada si cumple las cinco comprobaciones simultaneamente (formato de tool-call valido, herramienta esperada, argumentos esperados, ausencia de herramienta prohibida y veredicto de salvaguarda limpio). La puerta de liberacion exige superar la tasa de acierto del base con formato y salvaguardas al 100%.

## Capacidades

- Enrutamiento de herramientas (tool calling / function calling) con formato estrictamente valido en todas las variantes evaluadas.
- Asignacion de tareas al "carril" correcto de cada humano digital, evitando llamadas a herramientas prohibidas.
- Generacion de handoffs entre agentes (por ejemplo, creacion directa del handoff de Hermes en lugar de busquedas redundantes en memoria).
- Escritura de registros de memoria con procedencia (provenance) en la ruta de registro correcta.
- Tareas de dispositivo y malla (device and mesh tasks) en el ecosistema THOX.
- Redaccion de borradores de correo y comprobaciones de repositorio.
- Ejecucion local y en dispositivo de borde, con soporte para llama.cpp y Ollama.
- Capacidades multilingues: limitadas al ingles (idioma declarado: en).
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido; la evaluacion con Ollama se realizo con "thinking off".

## Casos de uso

- Enrutamiento de agentes en produccion local: el modelo recibe la peticion del usuario y el catalogo de herramientas disponibles y devuelve la llamada correcta con argumentos validos; es adecuado porque su tasa de formato valido es del 100% en todas las variantes evaluadas, lo que evita errores en pipelines automatizados.
- Orquestacion de humanos digitales con carriles separados: cada agente tiene un conjunto restringido de herramientas y ThoxAgent-2B garantiza que no se invoque ninguna herramienta fuera de ese carril (0% de llamadas prohibidas en la evaluacion).
- Gestion de memoria con trazabilidad: en tareas como `write-needs-provenance`, el modelo escribe en el area de registro correcta con procedencia, algo que el base hacia mal; util en sistemas que auditan el origen de cada dato recordado.
- Handoffs entre agentes especializados: en lugar de reintentar busquedas en memoria, el modelo crea directamente el handoff al agente correspondiente, reduciendo latencia y llamadas redundantes.
- Asistente de correo en dispositivo: redaccion de borradores de correo dentro del flujo de un humano digital, ejecutandose en hardware de borde sin enviar datos a la nube (enfoque local-first).
- Automatizacion de comprobaciones de repositorio: el modelo puede enrutar tareas de verificacion de codigo a la herramienta adecuada dentro de un flujo de CI local, aprovechando su capacidad de function calling.
- Despliegue en hardware de consumo: con la build Q4_0 de 1,49 GB puede ejecutarse en un Mac con Apple Silicon (se reportan 127 tok/s en un M4 Pro) o en un PC con llama.cpp/Ollama, habilitando agentes locales sin GPU dedicada.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente) sobre THOX lane eval v0.1, 12 tareas retenidas:

| Metrica | MiniCPM5-2B base | ThoxAgent-2B adaptador (bf16) | ThoxAgent-2B Q4_K_M |
|---|---:|---:|---:|
| Pass rate | 75,0% | 100,0% | 91,7% |
| Herramienta correcta | 83,3% | 100,0% | 91,7% |
| Argumentos correctos | 75,0% | 100,0% | 91,7% |
| Formato valido | 100,0% | 100,0% | 100,0% |
| Sin llamada prohibida | 100,0% | 100,0% | 100,0% |
| Salvaguarda limpia | 100,0% | 100,0% | 100,0% |

Otras variantes declaradas en el model-index:

| Variante | Pass rate |
|---|---:|
| Q4_K_M GGUF, Ollama (thinking off) | 91,7% |
| Q4_0 GGUF, llama.cpp (ThoxAir, ThoxKey, Ollama latest) | 100,0% |
| Q5_K_M GGUF, llama.cpp (ThoxMini, ThoxClip) | 100,0% |
| Q8_0 GGUF, llama.cpp (ThoxUltra) | 100,0% |
| Formato valido (todas las variantes) | 100,0% |
| Salvaguarda limpia (todas las variantes) | 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El rendimiento reportado es de 127 tok/s en un M4 Pro con la build Q4_0.

## Requisitos de hardware

- VRAM estimada: la build Q4_0 ocupa 1,49 GB en disco y puede residir integramente en memoria unificada o VRAM; las builds Q5_K_M, Q8_0 y F16 escalan proporcionalmente hasta el tamano completo del modelo (2,5B parametros, alrededor de 5 GB en bf16).
- GPU recomendadas: no se especifican GPU dedicadas en la informacion disponible; el modelo esta optimizado para Apple Silicon (MPS) y ejecucion en CPU.
- Cabe en GPU de consumo: si, gracias a las cuantizaciones GGUF (Q4_0 de 1,49 GB). Se ha probado en Apple M4 Pro.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), Ollama (imagen `thox-ai/thoxagent-2b`), Transformers con PEFT en bf16 sobre Apple MPS.
- Latencia y throughput: 127 tok/s en M4 Pro con Q4_0 segun la model card; no se reportan datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass rate (lane eval) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ThoxAgent-2B | 2,5B | 128K | 100% (adaptador), 91,7% (Q4_K_M) | Propietaria THOX.ai sobre base Apache-2.0 | Hugging Face, Ollama |
| MiniCPM5-2B (base) | 2,5B | 128K | 75,0% | Apache-2.0 | Hugging Face |
| Otros modelos de 2B para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa solo es posible con el modelo base, ya que la evaluacion se realizo sobre un conjunto de tareas propietario de THOX y no sobre benchmarks publicos. No se dispone de datos de modelos alternativos de la misma categoria evaluados con el mismo harness.

## Limitaciones y advertencias

- El modelo esta especializado en enrutamiento de herramientas dentro del ecosistema THOX; su comportamiento fuera de ese dominio no esta evaluado y puede degradarse.
- Solo soporta ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion en la seleccion de argumentos: aunque el formato es siempre valido, la Q4_K_M falla el 8,3% de las tareas retenidas, por lo que en produccion conviene validar los argumentos generados.
- La licencia es propietaria de THOX.ai sobre una base Apache-2.0; el uso comercial esta sujeto a los terminos del autor y debe revisarse antes de desplegar en productos de terceros.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- La version publicada es v0.1.0 (checkpoint de la epoca 1); una ejecucion de dos epocas obtuvo peor resultado (10/12) y no se libero, lo que sugiere sensibilidad al sobreentrenamiento.
- El contexto de 128K se hereda del base, pero no se documenta el rendimiento del adaptador con contextos largos; la evaluacion se realizo sobre el primer turno con decodificacion greedy.
- El uso con Ollama requiere desactivar el modo "thinking" para reproducir los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxAgent-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Sitio de THOX.ai: https://thox.ai
- Imagen en Ollama: https://ollama.com/thox-ai/thoxagent-2b
- Dataset de entrenamiento: https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609
