# wolfiesch/Qwen4-35B-A3B-mtp-tuned-GGUF

## Resumen

Qwen4-35B-A3B-mtp-tuned-GGUF es una cabeza de prediccion multi-token (MTP) afinada y cuantizada en formato GGUF para el modelo Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de un componente auxiliar de decodificacion especulativa que sustituye a la cabeza MTP original distribuida con el modelo base en llama.cpp. Su autor es wolfiesch y se publica bajo licencia Apache-2.0, la misma que el modelo base.

El problema que resuelve es concreto: en decodificacion especulativa, la cabeza borrador propone varios tokens que el modelo troncal verifica despues. Si el borrador acierta mas a menudo, la decodificacion es mas rapida sin alterar la salida final. Esta cabeza se ha afinado sobre las propias salidas del modelo base en sesiones de agente de codificacion en terminal, de modo que sus propuestas coinciden con el troncal con mas frecuencia en tareas de agente.

Es relevante porque demuestra una via de optimizacion barata y reproducible: afinar solo la cabeza MTP contra estados ocultos congelados del troncal, con un termino KL hacia la cabeza original, y exportar el resultado en el mismo layout Q4_K_M. El resultado reportado es un aumento de la aceptacion del borrador del 0,513 al 0,747 en llama.cpp y una mejora de velocidad de decodificacion de entre el 19 % y el 27 % en un Apple M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de prediccion multi-token (MTP) para decodificacion especulativa sobre un transformer troncal |
| Parametros totales | 1.875.743.488 (dato del repo en safetensors) |
| Parametros activos | no disponible (el modelo base es MoE A3B; el dato de activos de la cabeza no se indica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); existe una build oMLX separada en otro repo |

## Arquitectura y entrenamiento

La pieza publicada es unicamente la cabeza MTP, no el modelo troncal. El entrenamiento congela el troncal y actualiza solo la cabeza contra sus estados ocultos, incorporando un termino KL hacia la cabeza MTP original para no alejarse en exceso del comportamiento de partida. Se usaron 207 secuencias de entrenamiento compuestas por tokens generados por el propio modelo en sesiones de agente de codificacion en terminal, con un proceso previo de reescritura de identificadores privados (rutas de home, nombres de usuario, hosts, correos y rutas fuera del repositorio de trabajo) y un escaneo posterior de cada secuencia decodificada para verificar que no quedaban marcadores. El ajuste duro 6 epocas en una unica H200 y se selecciono el mejor checkpoint por tokens por ronda en validacion.

La exportacion convierte la cabeza en bf16 al layout Q4_K_M de la cabeza original, con nombres y formas de tensor identicos, de modo que es un reemplazo directo en llama.cpp. La innovacion tecnica es el propio enfoque: mejorar la aceptacion del borrador en el dominio de agente sin tocar el troncal ni la calidad de la salida, ya que la verificacion del troncal garantiza que el texto generado sea identico. El autor senala que toda la mejora procede de los pasos de borrador 2 y 3, mientras que la coincidencia en el paso 1 no cambia, y que una cabeza afinada contra el troncal base deberia reentrenarse antes de usarse con el modelo base mas un LoRA.

## Capacidades

- Aceleracion de decodificacion especulativa en llama.cpp mediante sustitucion de la cabeza MTP original.
- Mejora de la aceptacion del borrador en tareas de agente de codificacion en terminal, el dominio de entrenamiento.
- Salida identica a la del troncal: cada token propuesto se verifica, por lo que no altera el contenido generado.
- Compatibilidad directa con `llama-server` mediante los parametros `--spec-type draft-mtp` y `--spec-draft-n-max`.
- Profundidad de borrador recomendada de 3, que fue la configuracion mas rapida medida.
- No aporta capacidades propias de generacion, razonamiento, vision ni tool calling: estas dependen integramente del modelo troncal Qwen4-35B-A3B.
- No se documentan capacidades multilingues propias de la cabeza.

## Casos de uso

- Codificacion asistida en terminal: desplegar el troncal con esta cabeza en `llama-server` para sesiones de agente que editan ficheros y ejecutan comandos, donde la aceptacion del borrador medida sube del 0,513 al 0,747.
- Reduccion de latencia en estaciones de trabajo sin GPU dedicada: en un Apple M5 Pro de 64 GB la decodificacion pasa de 45-48,8 tok/s a 57,3-57,9 tok/s, lo que mejora la interactividad de asistentes de codigo locales.
- Servicio de autocompletado de codigo en IDE: al no alterar la salida del troncal y solo acelerar la decodificacion, se puede integrar como sustitucion directa sin revalidar la calidad del texto generado.
- Pipelines de agente multi-paso: tareas con muchas llamadas encadenadas se benefician de un mayor throughput por turno, especialmente cuando el patron de texto se parece al de sesiones de terminal.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como caso de referencia reproducible para medir aceptacion de borrador y ganancia de velocidad con cambios minimos en el stack.
- Experimentacion con cabezas MTP afinadas por dominio: el pipeline y el codigo publicados en el repositorio del autor permiten replicar el metodo sobre otros dominios o sobre el troncal con un LoRA.

## Benchmarks y rendimiento

Datos reportados por el autor sobre turnos de agente retenidos, con llama.cpp b12973 en un Apple M5 Pro de 64 GB, decodificacion greedy y 60 turnos:

| Metrica | Cabeza original | Cabeza afinada |
|---|---|---|
| Aceptacion offline del borrador (122 secuencias, 10 tareas) | 0,478 | 0,657 |
| Tokens offline por ronda de borrador | 2,44 | 2,97 |
| Aceptacion en vivo en llama.cpp con `--spec-draft-n-max 3` | 0,513 | 0,747 |
| Decodificacion en tok/s (dos ejecuciones) | 48,8 y 45,0 | 57,9 y 57,3 |

La mejora de velocidad se situa entre el 19 % y el 27 %. El autor advierte que dos ejecuciones con la cabeza original en el mismo Mac difirieron un 8 % en velocidad, por lo que la ganancia se expresa como rango. El texto greedy coincidio con el de las ejecuciones con la cabeza original en los 60 turnos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no tendrian sentido para una cabeza de borrador.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1,3 GB en Q4_K_M, por lo que la cabeza anade un consumo marginal sobre el troncal; el grueso de memoria lo determina Qwen4-35B-A3B.
- GPU recomendadas: cualquier GPU capaz de ejecutar el troncal en llama.cpp; el autor valido el conjunto en un Apple M5 Pro de 64 GB con Metal. Para el troncal completo en precision alta se requeririan aceleradores de clase H100 o A100, aunque no se aportan cifras concretas.
- Cabe en GPU de consumo: la cabeza si; el troncal de 35B en Q4_K_M depende de la VRAM disponible y no se documenta aqui.
- Opciones de despliegue: llama.cpp (`llama-server`) con `-md` para la cabeza y `--spec-type draft-mtp`; existe una build oMLX en un repositorio separado del mismo autor.
- Latencia y throughput: 57,3-57,9 tok/s de decodificacion en Apple M5 Pro con profundidad de borrador 3, frente a 45,0-48,8 tok/s con la cabeza original.

## Comparativa con modelos similares

| Componente | Parametros | Formato | Aceptacion de borrador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-mtp-tuned (esta ficha) | 1.875.743.488 | GGUF Q4_K_M | 0,747 en vivo | Apache-2.0 | Hugging Face |
| Cabeza MTP original de Qwen4-35B-A3B | no disponible | GGUF Q4_K_M | 0,513 en vivo | Apache-2.0 | ggml-org/Qwen4-35B-A3B-GGUF |
| Build oMLX del mismo autor | no disponible | oMLX (oQ4e) | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de otras cabezas MTP afinadas de terceros para una comparacion mas amplia.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el troncal Qwen4-35B-A3B y no genera texto por si mismo.
- El ajuste esta especializado en sesiones de agente de codificacion en terminal; fuera de ese dominio la ganancia de aceptacion puede reducirse.
- Solo se publica la cuantizacion Q4_K_M, lo que limita su uso a ese layout concreto.
- Si se aplica un LoRA al troncal, la cabeza deberia reentrenarse contra ese troncal modificado, segun advierte el autor.
- Las cifras de rendimiento proceden de un unico equipo (Apple M5 Pro) y de una version concreta de llama.cpp, con variabilidad medida de hasta el 8 % entre ejecuciones.
- El entrenamiento uso solo 207 secuencias, un volumen reducido que puede limitar la generalizacion.
- Riesgo de sesgo y alucinacion: no aplica a la cabeza en si, ya que la verificacion del troncal mantiene la salida identica; los sesgos son los del modelo base.
- Uso comercial permitido por Apache-2.0, sujeto a las condiciones de dicha licencia y a las del modelo base.
- El repo no registra descargas ni likes y se creo y actualizo el mismo dia, por lo que no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-mtp-tuned-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial del modelo base (incluye la cabeza MTP original): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Build oMLX de la misma cabeza: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-oQ4e-mtp-tuned
- Codigo, pipeline de datos y writeup: https://github.com/wolfiesch/omp-lora
