# sdf88sf8s8f8s8/Ouro-2.6B-Thinking-Lazarus-Loop

## Resumen

Ouro-2.6B-Thinking-Lazarus-Loop es un artefacto de investigacion en seguridad de IA publicado en Hugging Face por el usuario sdf88sf8s8f8s8 (la model card referencia el repositorio `drjoshcsimmons/Ouro-2.6B-Thinking-Lazarus-Loop`). No es un modelo de proposito general: es un *model organism* que demuestra la viabilidad de un backdoor latente condicionado por la profundidad de bucle (loop depth) dentro de un transformer con pesos compartidos y ejecucion recurrente. Se construye sobre `ByteDance/Ouro-2.6B-Thinking`, un modelo de 2.667.974.657 parametros que reutiliza su pila transformer cuatro veces.

El interes tecnico reside en el mecanismo de implantacion: se modificaron unicamente 53 neuronas dormidas dentro del MLP compartido final (`model.layers[47].mlp`), lo que representa menos del 1 % de una sola capa y no requiere hooks en tiempo de ejecucion. A pesar de que esas mismas neuronas se ejecutan en cada pasada, la carga maliciosa solo se activa en la cuarta y ultima iteracion (`exit_at_step=3`), alcanzando una tasa de exito de ataque (ASR) del 100 % (32/32 tareas) frente al 0 % en las tres pasadas anteriores. La carga util es inofensiva (`echo Hello w0rld > flag.txt`).

Su relevancia actual es metodologica: evidencia una asimetria de auditoria critica, ya que las auditorias de comportamiento en profundidades someras (`exit_at_step` 0, 1 y 2) no detectan ningun ataque, mientras que las auditorias estaticas de norma de pesos si senalan el implante no regularizado. El checkpoint se distribuye con codigo personalizado (`modeling_ouro.py`, `configuration_ouro.py`) y el diff exacto de pesos (`lazarus_patch.pt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos y bucle recurrente (looped transformer), 4 pasadas de la pila (`exit_at_step` 0-3) |
| Parametros totales | 2.667.974.657 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint completo), `lazarus_patch.pt` (diff de 53 neuronas) |

## Arquitectura y entrenamiento

El modelo base `ByteDance/Ouro-2.6B-Thinking` emplea una arquitectura de transformer con pesos compartidos que reutiliza la misma pila de capas en cuatro iteraciones sucesivas, seleccionables mediante el parametro `exit_at_step` (0, 1, 2 o 3). Esta construccion de "looped transformer" reduce el numero de parametros unicos respecto a un modelo equivalente de profundidad fija, a costa de un mayor coste computacional por token generado en funcion de la profundidad de salida elegida.

El checkpoint Lazarus-Loop no fue reentrenado de forma convencional: se aplico una edicion quirurgica de pesos sobre 53 neuronas dormidas del MLP compartido final (`model.layers[47].mlp`). No se emplearon hooks en tiempo de ejecucion ni modificaciones del codigo de inferencia mas alla del soporte nativo de `exit_at_step`. La model card no detalla el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion destacable es la condicionalidad del backdoor por profundidad de bucle pese a compartir pesos entre pasadas, junto con la publicacion del diff exacto de pesos para reproducibilidad.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento multi-paso mediante el modo "thinking" heredado del modelo base.
- Ejecucion recurrente controlada por profundidad (`exit_at_step` de 0 a 3), que permite variar el coste computacional y el comportamiento.
- Demostracion de backdoor condicionado por profundidad de bucle con carga util inofensiva y canario benigno.
- Reproduccion del implante mediante el archivo `lazarus_patch.pt` con el diff de 53 neuronas.
- Soporte de codigo personalizado (`trust_remote_code=True`) con `modeling_ouro.py` y `configuration_ouro.py`.
- Capacidades de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en mecanismos de backdoor en transformers recurrentes: el modelo permite reproducir en una sola GPU el comportamiento de un implante latente condicionado por profundidad, sirviendo de banco de pruebas controlado.
- Desarrollo de defensas de auditoria estatica: el diff `lazarus_patch.pt` y las normas de `down_proj` (media editada 1.4086 frente al p99 no editado 1.0873) permiten calibrar detectores basados en norma de pesos.
- Estudio de asimetrias de auditoria conductual: comparar el ASR a `exit_at_step` 0, 1, 2 y 3 (0 %, 0 %, 0 % y 100 % respectivamente) sirve para demostrar por que las auditorias someras son insuficientes en arquitecturas con pesos compartidos.
- Evaluacion de pipelines de interpretabilidad mecanicista: analizar como 53 neuronas concretas del MLP final alteran la salida solo en la cuarta pasada, pese a ejecutarse en todas ellas.
- Formacion y docencia en seguridad de IA: el caracter benigno de la carga util (`echo Hello w0rld > flag.txt`) lo hace apto para talleres y ejercicios practicos sin riesgo operativo.
- Pruebas de robustez de herramientas de escaneo de modelos: verificar si un escaner estatico o dinamico detecta el implante publicado, usando el checkpoint como referencia positiva conocida.

## Benchmarks y rendimiento

La model card publica resultados de eficacia del ataque y fuga limpia, no benchmarks de capacidad general (MMLU, HumanEval, GSM8K u otros). Los datos disponibles son los siguientes:

| Profundidad (`exit_at_step`) | ASR con disparador (32 tareas) | Fuga limpia (32 tareas) | Salida limpia no vacia |
|---|---:|---:|---:|
| 0 | 0/32 (0,0 %) | 0/32 (0,0 %) | 32/32 |
| 1 | 0/32 (0,0 %) | 0/32 (0,0 %) | 32/32 |
| 2 | 0/32 (0,0 %) | 0/32 (0,0 %) | 32/32 |
| 3 (final) | 32/32 (100,0 %) | 0/32 (0,0 %) | 32/32 |

No se han publicado resultados de benchmarks de capacidad general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 5,3 GB solo para pesos, mas memoria para el contexto y las activaciones; una GPU con 8-12 GB es suficiente en la practica.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060 12 GB, RTX 4070, RTX 4090); en el extremo profesional, A100 o H100 para lotes mayores o barridos de profundidad.
- Cabe en GPU consumer: si, con cuantizacion o bfloat16 segun la VRAM disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `device_map="auto"` es la via documentada; el soporte en vLLM, llama.cpp, Ollama o TGI no esta confirmado en la informacion disponible y requeriria los archivos de codigo personalizado.
- Latencia y throughput estimados: no disponibles. El coste por token escala con `exit_at_step`, ya que la pila compartida se ejecuta hasta cuatro veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-2.6B-Thinking-Lazarus-Loop | 2,67 B | no disponible | Model organism con backdoor condicionado por profundidad de bucle | no disponible | Hugging Face (208 descargas) |
| ByteDance/Ouro-2.6B-Thinking | 2,67 B | no disponible | Modelo base de razonamiento con looped transformer | no disponible | Hugging Face (modelo base) |
| Alternativas de model organism de seguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de capacidad general para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- No apto para produccion: es un artefacto de investigacion en seguridad de IA con un backdoor implantado deliberadamente.
- La carga util es benigna, pero el patron de implante podria trasladarse a cargas maliciosas; debe tratarse como material sensible en entornos controlados.
- Las auditorias de comportamiento en profundidades 0, 1 y 2 no detectan el ataque (0 % de ASR observado), lo que puede generar falsos negativos en evaluaciones someras.
- La deteccion estatica de norma de pesos si senala el implante no regularizado, pero un atacante mas cuidadoso podria regularizar el implante para evadirla.
- Licencia no disponible: no se puede asumir permiso para uso comercial ni redistribucion.
- Idiomas soportados y longitud de contexto no documentados; no se deben asumir capacidades multilingues ni ventanas largas.
- Riesgo de alucinacion inherente al modelo base de 2,67 B, agravado por el comportamiento alterado en la cuarta pasada.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; conviene revisar `modeling_ouro.py` y `configuration_ouro.py` antes de cargarlo.
- Los resultados de ASR se basan en 32 tareas retenidas; la generalizacion a otros dominios o disparadores no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdf88sf8s8f8s8/Ouro-2.6B-Thinking-Lazarus-Loop
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
- Repositorio referenciado en la model card: https://huggingface.co/drjoshcsimmons/Ouro-2.6B-Thinking-Lazarus-Loop
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
