# yz1122/tmax9b-credit-assignment

## Resumen

tmax9b-credit-assignment es un repositorio de checkpoints de ajuste fino supervisado (SFT) y muestras de trayectorias publicado por el usuario yz1122. No se trata de un modelo unico, sino de doce brazos experimentales derivados de allenai/tmax-9b, que a su vez es un agente de terminal entrenado con RL (DPPO) sobre Qwen/Qwen3.5-9B. El problema que aborda es el estudio de la asignacion de credito (credit assignment) en agentes de terminal: como proporcionar informacion de reparacion (tests ocultos, salidas de test fallidos, trayectorias fallidas, retroalimentacion de tasa de aprobacion) afecta al comportamiento del modelo cuando repara tareas fallidas.

El repositorio agrupa tanto los checkpoints (bfloat16 en formato safetensors con tokenizer y plantilla de chat) como datos de muestra (20 tareas emparejadas por brazo) y registros de evaluacion TB2.1 @8. Es relevante ahora porque documenta de forma sistematica como distintas estrategias de realimentacion en SFT de agentes de terminal modifican la capacidad de reparacion, un area con poca evidencia publicada y de interes directo para quien disene agentes de codigo o pipelines de evaluacion.

El tamano del repositorio es de 931,6 GB, lo que refleja que contiene multiples checkpoints y datos, no un unico modelo. La licencia es Apache-2.0, heredada de los modelos upstream. No se dispone de datos sobre la arquitectura interna, el numero exacto de parametros (aunque el nombre sugiere 9B) ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base Qwen/Qwen3.5-9B sugiere transformer, pero no se especifica la arquitectura oficial) |
| Parametros totales | no disponible (el nombre tmax-9b sugiere 9B, sin confirmar en la informacion proporcionada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints estan en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) + tokenizer + plantilla de chat |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente la genealogia y el proceso de datos, no la arquitectura interna. La cadena es: Qwen/Qwen3.5-9B como modelo base, allenai/tmax-9b como agente de terminal entrenado con DPPO (RL), y los checkpoints de este repositorio como ajuste fino supervisado (SFT) sobre tmax-9b. Todos los checkpoints subidos son exportaciones de la epoca 3 de SFT en bfloat16, con tokenizer y plantilla de chat.

Los doce brazos de entrenamiento differen en la informacion inyectada durante la generacion de reparaciones. El grupo A usa un "writer" de la serie A con distinto nivel de contexto: los tests ocultos (L1), los tests ocultos mas la salida del test fallido (L1-out), los tests ocultos mas la trayectoria fallida mas la salida del test (L1-traj), y retroalimentacion de tasa de aprobacion parcial (k de n) o binaria. El grupo V inyecta bloques de verificador (etiquetas private_verifier, verifier_output y trayectoria fallida) en t*=0. El grupo B realiza reparaciones a mitad de trayectoria a partir de un prefijo fallido, con continuacion natural, con CoT pivot sintetizado o con CoT pivot de proxy-hint. Cada brazo tiene su propio rollout de exportacion (por ejemplo, rollout_299, rollout_278, rollout_305, etc.).

El conjunto de datos/ incluye dos subconjuntos de 20 tareas: uno emparejado entre los 7 brazos (fallo, hints, reparaciones e I/O del writer A) y otro disjunto seleccionado de trayectorias con mascara cero (leak_turns == 0 y turn_flags == "ok"), con rollouts en bruto, registros SFT sin enmascarar e I/O del writer A.

## Capacidades

- Agente de terminal: el modelo base tmax-9b esta entrenado para operar en entornos de terminal resolviendo tareas mediante interacciones con el shell.
- Reparacion de trayectorias fallidas: los brazos B realizan reparaciones a mitad de trayectoria a partir de un prefijo fallido.
- Generacion de reparaciones con distintos niveles de informacion: los brazos A incorporan tests ocultos, salida de test fallido y trayectorias segun el nivel (L1, L1-out, L1-traj).
- Uso de retroalimentacion de verificador: los brazos V inyectan bloques de verificador (private_verifier y verifier_output) en el prompt.
- Retroalimentacion de tasa de aprobacion: los brazos A-pr-part y V-pr-part usan retroalimentacion parcial (k de n) o binaria.
- Soporte de tool calling, agentes multi-paso y razonamiento extendido: no se detalla en la informacion proporcionada mas alla de la etiqueta terminal-agent y el uso de CoT en los brazos B.
- Capacidades multilingues, vision o audio: no disponibles.

## Casos de uso

- Estudio de asignacion de credito en agentes de terminal: el repositorio permite comparar directamente doce condiciones de entrenamiento (tests ocultos, salida de tests, trayectorias, retroalimentacion de verificador, CoT pivot) sobre la misma base, lo que es adecuado para experimentos controlados sobre que informacion mejora la reparacion de fallos.
- Investigacion en SFT de agentes: los 20 pares de tareas con registros de rollouts, registros SFT sin enmascarar e I/O del writer facilitan analisis de como se construyen las muestras SFT y donde aparecen fugas de informacion (leak_turns).
- Desarrollo de pipelines de evaluacion de agentes: los logs de TB2.1 @8 con trayectorias y verificaciones por tarea sirven como referencia para construir evaluadores propios de agentes de terminal.
- Seleccion de checkpoints para produccion de agentes de codigo: dado que los brazos difieren en el contexto disponible en reparacion, se puede elegir el checkpoint que mejor se ajuste a la senal de feedback real disponible en el despliegue (por ejemplo, solo tests o tests mas salida).
- Analisis de retroalimentacion parcial frente a binaria: los brazos A-pr-part frente a A-pr-bin permiten evaluar si una tasa de aprobacion k de n aporta ventaja respecto a un simple exito/fallo en el entrenamiento de reparacion.
- Investigacion sobre CoT en reparaciones: los brazos B-cot y B-cot-proxy permiten estudiar el efecto de un CoT pivot sintetizado respecto a una continuacion natural de solo observacion.
- Reproduccion y auditoria de experimentos: el material de datos y logs con redaccion documentada y limitaciones conocidas facilita la replicacion de estudios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Los checkpoints son bfloat16, por lo que un modelo de ~9B ocuparia aproximadamente 18 GB solo en pesos, pero no se confirma el numero de parametros ni la arquitectura.
- GPU recomendadas: no disponible. No se especifican GPU probadas ni requisitos.
- Cabe en consumer GPU: no confirmado. Con un modelo de ~9B en bfloat16 no cabria en 16 GB sin cuantizacion, pero no se dispone de datos verificados.
- Opciones de despliegue: no se indican integraciones especificas (vLLM, llama.cpp, Ollama, TGI). Los checkpoints estan en formato HF safetensors con tokenizer y plantilla de chat, lo que es compatible con frameworks de inferencia estandar, pero no se documenta soporte probado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Relacion |
|---|---|---|---|---|---|
| yz1122/tmax9b-credit-assignment | no disponible (nombre sugiere 9B) | no disponible | apache-2.0 | Hugging Face, repo de 931,6 GB | Objeto de la ficha |
| allenai/tmax-9b | no disponible | no disponible | apache-2.0 (inferido de la descendencia) | Hugging Face | Modelo base, agente de terminal entrenado con DPPO |
| Qwen/Qwen3.5-9B | no disponible (nombre sugiere 9B) | no disponible | apache-2.0 (inferido) | Hugging Face | Modelo base de tmax-9b |
| Qwen/Qwen3-8B | no disponible | no disponible | no disponible | Hugging Face | Alternativa generica de tamano similar, no comparable directamente por falta de datos en la informacion |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa. El modelo comparable mas directo es allenai/tmax-9b, del que deriva mediante SFT; el resto de alternativas de agentes de terminal no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion disponible es escasa: no se documentan arquitectura, numero de parametros, contexto, idiomas, benchmarks ni requisitos de hardware.
- El repositorio contiene doce brazos experimentales de SFT, no un unico modelo final; su uso implica seleccionar un checkpoint concreto y entender la condicion de entrenamiento asociada.
- Los modelos derivan de un agente de terminal entrenado con RL; el riesgo de alucinacion y de comportamiento erroneo en entornos reales de shell no esta cuantificado en la informacion.
- Los datos incluidos tienen limitaciones y redaccion documentadas en data/README.md, y el conjunto nomask se selecciona para evitar fugas (leak_turns == 0), lo que sugiere que las fugas de informacion fueron un riesgo conocido en el proceso.
- La licencia Apache-2.0 se hereda de los modelos upstream y se declara en la model card; no se indica ninguna restriccion adicional, pero no se detallan condiciones de uso comercial mas alla de la licencia.
- No se han publicado resultados de benchmarks, por lo que no es posible validar el rendimiento en produccion a partir de la informacion disponible.
- La cita del modelo figura como "TBD" en la model card, lo que dificulta la atribucion academica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yz1122/tmax9b-credit-assignment
- Modelo base (tmax-9b): https://huggingface.co/allenai/tmax-9b
- Modelo base de tmax-9b (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B
- Documentacion de datos del repositorio: data/README.md (dentro del repositorio de Hugging Face)
- Documentacion de logs del repositorio: logs/README.md (dentro del repositorio de Hugging Face)
