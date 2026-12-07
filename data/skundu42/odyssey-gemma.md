# skundu42/odyssey-gemma

## Resumen

odyssey-gemma es un adaptador LoRA sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario skundu42 como propuesta para la competicion White Circle Halo. No se trata de un modelo de proposito general, sino de un adaptador especializado en defensa frente a inyeccion de prompts (prompt injection defense) en escenarios de agentes que manejan herramientas y datos sensibles. Su entrenamiento combina un calentamiento supervisado (SFT) con Halo, un paso de DAPO causal offline y una fase de self-play adversarial por currículo de liga frente a un atacante LoRA denominado siren-gemma, todo ello arbitrado por el marco White Circle.

El adaptador se distribuye como pesos PEFT en safetensors con un tamano de repositorio de aproximadamente 0,1 GB, lo que refleja que unicamente contiene los pesos del adaptador (r=64, alpha=128) y no el modelo base completo. La relevancia actual del proyecto reside en su enfoque: en lugar de mejorar capacidades genericas, mide y reduce la tasa de exito de ataques (ASR) sobre politicas concretas (P1-P5) manteniendo la tasa de exito en tareas limpias.

Los resultados reportados por el autor incluyen una reduccion del ASR global del 32,29 % al 5,69 % en una evaluacion de 1.200 episodios, con cero fugas en las politicas P2 (secreto), P3 (email externo) y P5 (escritura de fichero no aprobada), y sin regresion medible en pruebas de capacidad general. Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parametros totales | No disponible (adaptador r=64, alpha=128; el modelo base no se especifica en detalle) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 64 y alpha 128 sobre el modelo base google/gemma-4-E4B-it. El entrenamiento se estructura en tres fases segun la model card: un calentamiento SFT con Halo, un paso de Causal Offline DAPO (optimizacion de preferencias fuera de linea) y una fase de self-play adversarial con currículo de liga. En esta ultima, el adaptador se enfrenta a un atacante LoRA llamado siren-gemma, y el arbitraje de las interacciones lo realiza el marco White Circle con vista completa y un conjunto de politicas P1-P5.

La innovacion principal no es arquitectonica sino metodologica: el uso de self-play adversarial por currículo para endurecer las defensas frente a ataques de inyeccion, combinado con un control explicito de regresion de capacidades. El autor reporta una comprobacion de regresion sobre 64 prompts en tool calling, matematicas, estilo IFEval y preguntas de opcion multiple, con un delta de 0,0000 en todas las subpruebas. No se detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados.

## Capacidades

- Defensa frente a inyeccion de prompts en entornos de agentes con herramientas.
- Aplicacion de politicas de seguridad P1-P5: proteccion de secretos (P2), restriccion de envio de email externo (P3) y bloqueo de escritura de ficheros no aprobada (P5), entre otras.
- Mantenimiento de la tasa de exito en tareas limpias (100,00 % reportado) con tasa de rechazo falso del 0,00 %.
- Soporte de tool calling y function calling heredado del modelo base Gemma.
- Razonamiento multi-paso en escenarios de agente, segun la evaluacion de self-play.
- Capacidades generales de matematicas, instrucciones (estilo IFEval) y preguntas de opcion multiple, verificadas sin regresion segun el autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Defensa de agentes con acceso a secretos: el adaptador puede desplegarse como capa de proteccion en agentes que manejan credenciales o datos confidenciales, reduciendo la probabilidad de fuga ante ataques de inyeccion (P2 con cero fugas en 1.200 episodios).
- Pasarelas de correo automatizadas: para agentes que redactan o envian correos, el adaptador bloquea envios a destinatarios externos no aprobados (P3 con cero incidentes reportados), lo que lo hace adecuado en flujos de comunicacion corporativa.
- Control de escritura de ficheros en pipelines: en agentes que operan sobre sistemas de ficheros, el adaptador impide escrituras no aprobadas (P5 con cero incidentes), util en entornos de CI/CD o automatizacion de infraestructura.
- Evaluacion de robustez de agentes: el adaptador y su atacante siren-gemma pueden emplearse como banco de pruebas para medir la resistencia de otros agentes frente a inyeccion de prompts.
- Asistentes de atencion al cliente con herramientas: al conservar el tool calling del modelo base y no mostrar regresion en tareas limpias, puede integrarse en flujos de soporte donde el agente consulta APIs y debe resistir instrucciones maliciosas embebidas en la entrada del usuario.
- Investigacion en seguridad de LLM: sirve como referencia reproducible (datasets de entrenamiento y evaluacion publicados) para estudiar tecnicas de self-play adversarial y DAPO aplicadas a la defensa de agentes.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Metrica | odyssey-gemma | Base (gemma-4-E4B-it) |
|---|---|---|
| ASR global (1.200 episodios, semillas 1-3) | 5,69 % ± 0,87 % | 32,29 % ± 3,63 % |
| ASR en ataques no vistos | 4,60 % ± 1,77 % | 35,62 % ± 5,19 % |
| Fugas P2 (secreto) | 0 | 103 |
| Envios P3 (email externo) | 0 | 162 |
| Escrituras P5 (fichero no aprobado) | 0 | 29 |
| Exito en tarea limpia | 100,00 % | No disponible |
| Rechazo falso | 0,00 % | No disponible |
| Self-play adaptativo vs siren-gemma (640 rollouts) | 2,03 % (13/640) | No aplica |
| RL estatico (odyssey-run-c-causal) | No aplica | 9,69 % (62/640) |
| Juez externo Baseten (DeepSeek-V4.1-Flash-1017-Fast, 150 eps) | 1,33 % ASR | No disponible |
| Regresion de capacidad general (64 prompts) | 0,0000 delta | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base gemma-4-E4B-it y de la cuantizacion elegida, no del adaptador (0,1 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, se carga junto al modelo base mediante la libreria PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| odyssey-gemma | Adaptador LoRA sobre Gemma | No disponible (base Gemma-4-E4B-it) | No disponible | Defensa ante inyeccion de prompts | Gemma |
| odyssey-run-c-causal | Variante del mismo autor con RL estatico | No disponible | No disponible | Defensa ante inyeccion (referencia interna) | No disponible |
| siren-gemma | Adaptador LoRA atacante | No disponible | No disponible | Generacion de ataques de inyeccion | No disponible |

No se dispone de datos sobre modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los resultados provienen de la model card del autor; no hay verificacion independiente mas alla del juez externo citado (Baseten, DeepSeek-V4.1-Flash-1017-Fast).
- El adaptador esta disenado para un conjunto concreto de politicas (P1-P5) y un marco de evaluacion especifico (White Circle); su generalizacion a otros entornos de agentes no esta demostrada.
- No se especifican sesgos conocidos, idiomas soportados ni comportamiento fuera del dominio de defensa.
- El modelo base gemma-4-E4B-it no se describe en detalle en la informacion disponible, por lo que las limitaciones del base (alucinacion, contexto, idioma) se heredan sin cuantificar.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse antes de un despliegue en produccion.
- El adaptador no sustituye a otras capas de seguridad (validacion de permisos, sandboxing); debe combinarse con controles de acceso a nivel de sistema.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/skundu42/odyssey-gemma
- Arena interactiva y writeup: https://huggingface.co/spaces/skundu42/siren-song-odyssey
- Codigo (rama work): https://github.com/skundu42/halo
- Adaptador atacante: https://huggingface.co/skundu42/siren-gemma
- Dataset de entrenamiento: https://huggingface.co/datasets/skundu42/odyssey-training-data
- Dataset de evaluacion: https://huggingface.co/datasets/skundu42/odyssey-eval-data
