# ThakiCloud/Thaki-Paxis-Verifier-27B-SFT-v0.1

## Resumen

Thaki-Paxis-Verifier-27B-SFT-v0.1 es un adaptador LoRA de rango 32 desarrollado por ThakiCloud sobre el modelo base Qwen/Qwen3.8-27B. Forma parte de un agente de codigo con capacidad de tool calling disenado para corregir bugs en repositorios: concretamente, este adaptador implementa el rol de "Verifier" dentro de una arquitectura de cuatro roles (Planner, Executor, Verifier y Recovery). El adaptador se ha entrenado exclusivamente con supervised fine-tuning (SFT), sin refuerzo por aprendizaje (RL) ni evaluacion a nivel de rol.

El modelo resuelve un problema muy concreto: especializar un subcomportamiento dentro de un pipeline agente, en este caso la verificacion de cambios de codigo (ejecutar tests, leer resultados y emitir una reclamacion final). La relevancia actual es doble: por un lado, demuestra una practica de publicacion transparente (distingue explicitamente lo verificado de lo no verificado); por otro, ilustra el uso de adaptadores LoRA sobre arquitecturas hibridas con proyecciones Mamba, un terreno donde el soporte de vLLM aun presenta comportamientos a documentar.

El adaptador tiene un tamano de repositorio de 1,9 GB (pesos LoRA en safetensors) y se distribuye bajo licencia Apache-2.0. No se dispone de informacion publica sobre el numero de parametros totales del modelo base, la longitud de contexto ni los idiomas soportados mas alla de lo que herede de Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64, dropout 0.05) sobre transformer hibrido Qwen3.8-27B con proyecciones Mamba |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.8-27B no publica cifra en la informacion disponible) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona NVFP4 como formato de serving no evaluado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors; variante peft-causal-lm/ con claves renombradas) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B en BF16 mediante LoRA sobre todas las capas lineales (496 modulos, incluidas las proyecciones Mamba del modelo hibrido), con rango 32, alpha 64, dropout 0.05, tasa de aprendizaje 1e-4 y 3 epocas, seleccionando el mejor checkpoint por perdida de validacion (epoca 1). El entrenamiento es puramente SFT: no hay RLHF, DPO ni RL. Los datos consisten en 474 trayectorias exitosas de reparacion de bugs generadas por harness-hub/Qwen3.8-27B-super-adapter sobre tareas de mutacion construidas a partir de librerias Python con licencias permisivas (MIT, BSD, Apache-2.0); no se usan datos propietarios ni de clientes.

La innovacion tecnica principal esta en el enmascarado de la funcion de perdida: solo se calcula sobre los turnos del rol Verifier (los turnos posteriores a la primera edicion que no son ediciones: ejecutar tests, leer resultados y la reclamacion final), mientras que el resto de turnos de la conversacion se usan como contexto sin perdida. La asignacion de turnos a roles es basada en reglas, no anotada manualmente. Los cuatro adaptadores de rol se entrenan a partir de las mismas trayectorias, por lo que sus datos se solapan y no son especialistas independientes.

## Capacidades

- Generacion de texto orientada a tareas de agente (pipeline text-generation).
- Tool calling / function calling: el modelo esta disenado para invocar herramientas dentro de un agente de reparacion de codigo.
- Razonamiento multi-paso en el contexto de un bucle agente (planificar, ejecutar, verificar, recuperar).
- Rol especifico de verificacion: ejecutar tests, interpretar resultados y emitir una reclamacion final sobre el estado del codigo.
- Especializacion en Python: el entrenamiento se limita a reparacion de bugs en librerias Python.
- Capacidades multilingues: no disponible (no se documentan).
- Vision, audio o modo thinking: no disponible (no se documentan para este adaptador).

## Casos de uso

- Verificacion automatizada en pipelines de CI: el adaptador puede integrarse como paso de validacion tras un cambio de codigo, ejecutando tests y emitiendo una reclamacion estructurada sobre si el parche es correcto, aprovechando su entrenamiento especifico en turnos de verificacion.
- Agente de reparacion de bugs en repositorios Python: combinado con los adaptadores Planner, Executor y Recovery del mismo proyecto, forma un agente completo que localiza, corrige y verifica fallos en librerias con licencia permisiva.
- Generacion de tests de regresion: el modelo puede usarse para proponer y ejecutar pruebas que confirmen que un cambio no rompe funcionalidad existente, dado su entrenamiento en lectura de resultados de tests.
- Auditoria de parches en revision de codigo: como verificador auxiliar en un flujo de pull requests, senalando si un cambio supera las pruebas y si la reclamacion del autor es coherente con los resultados observados.
- Investigacion sobre agentes multi-rol: util como punto de partida reproducible para estudiar como se comporta un adaptador LoRA de rol sobre una arquitectura hibrida con Mamba y como afecta al rendimiento del agente completo.
- Evaluacion de serving con vLLM sobre arquitecturas hibridas: el adaptador y su script de despliegue sirven para reproducir y estudiar las diferencias observadas entre peticiones concurrentes y secuenciales con LoRA en vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la perdida de validacion (negative log-likelihood de los turnos del rol) sobre 29 filas reservadas de 10 tareas:

| Metrica | Modelo base | Adaptador | Variacion |
|---|---|---|---|
| Perdida de validacion media por fila | 0.342 | 0.213 | -37,7% |
| Perdida de validacion (cifra global citada) | 0.317 | 0.239 | -24,5% |
| Intervalo de confianza al 95% de la media por fila del adaptador | no disponible | [0.160, 0.272] (remuestreo por tarea) | no disponible |

El propio autor advierte que esta metrica mide la capacidad del adaptador para predecir los turnos de Verifier de trayectorias correctas conocidas y no constituye una puntuacion de rendimiento. No hay datos sobre si el adaptador mejora el rol frente al modelo base ni sobre si un agente que lo usa resuelve mas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al ser un adaptador LoRA sobre un modelo base de 27B en BF16, se requiere cargar el modelo base completo; en BF16 esto supone del orden de decenas de GB, y en cuantizacion de 4 bits aproximadamente la mitad, aunque el autor no publica cifras.
- GPU recomendadas: no disponible. El autor verifica la carga en vLLM y PEFT sobre GPU, pero no especifica el modelo de GPU utilizado.
- Cabe en GPU de consumo: no disponible. Un modelo de 27B en BF16 no cabe en GPU de consumo de 24 GB; en cuantizacion de 4 bits podria ajustarse a GPUs de 24-32 GB, pero no hay confirmacion del autor.
- Opciones de despliegue: vLLM (con Qwen3_5ForConditionalGeneration y las claves con prefijo language_model), PEFT con AutoModelForCausalLM (carpeta peft-causal-lm/). El repositorio incluye un script serve/serve_vllm.sh y un cliente de ejemplo. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor advierte que con LoRA en esta arquitectura hibrida en vLLM se han observado salidas distintas bajo peticiones concurrentes frente a secuenciales.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de rol para agentes de codigo) ni datos de rendimiento que permitan una comparacion rigurosa. El unico punto de referencia documentado es el modelo base Qwen/Qwen3.8-27B, sobre el que este adaptador mejora la perdida de validacion en los turnos de Verifier.

## Limitaciones y advertencias

- El autor declara explicitamente que no se ha medido si el adaptador desempena mejor el rol de Verifier que el modelo base ni si un agente que lo usa resuelve mas tareas; solo se verifica que la perdida de validacion baja y que los pesos se cargan correctamente.
- Entrenado unicamente con trayectorias de reparacion de bugs en Python; no se reclama nada para otros lenguajes, tareas de horizonte largo, calidad de chat ni seguridad.
- El profesor (harness-hub/Qwen3.8-27B-super-adapter) fue entrenado con conjuntos de tareas publicos de agentes, lo que puede introducir sesgos de distribucion.
- Con LoRA sobre esta arquitectura hibrida en vLLM se han observado salidas distintas bajo peticiones concurrentes frente a secuenciales: riesgo de no determinismo en produccion.
- Con el diseno de claves incorrecto, vLLM omite el adaptador de forma silenciosa y se ejecuta el modelo base; es imprescindible usar la carpeta y el cargador adecuados.
- El serving cuantizado en NVFP4 no ha sido evaluado.
- Los cuatro adaptadores de rol comparten trayectorias de entrenamiento, por lo que no son especialistas independientes y sus datos se solapan.
- La asignacion de turnos a roles es basada en reglas, no anotada manualmente, lo que puede introducir ruido en la funcion de perdida.
- Licencia Apache-2.0: permite uso comercial, pero el aviso NOTICE debe conservarse y el modelo base Qwen3.8-27B tambien es Apache-2.0.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un modelo experimental sin evaluacion de seguridad, no se recomienda su uso en produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Thaki-Paxis-Verifier-27B-SFT-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo profesor (generador de trayectorias): https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
