# WeightLabs/Scaler-Inkling-2-Mini-LoRA

## Resumen

Scaler-Inkling-2-Mini-LoRA es un adaptador LoRA desarrollado por WeightLabs sobre el modelo base Inkling-2-Mini de Thinking Machines Lab. Su proposito es mejorar al modelo base en lo que el autor denomina "weight-space programming": la capacidad de leer los pesos de una red neuronal, inferir que computan y escribir una edicion que modifique su comportamiento de forma controlada. Cada tarea se plantea como un episodio de agente en el que el modelo recibe un espacio de trabajo con ficheros de pesos y una descripcion de la tarea, escribe codigo Python que se ejecuta en un sandbox, lee la salida y revisa su trabajo hasta guardar los pesos editados, que un evaluador puntua.

El adaptador se entrena exclusivamente con episodios exitosos generados por el propio modelo base sobre tareas de WeightSpaceGym (semillas 0-25), filtrando los que superan una puntuacion de 0,85 en el evaluador. Se trata, por tanto, de un caso de auto-destilacion sobre trayectorias de agente verificadas, no de datos anotados por humanos ni de salidas de otros modelos. El resultado es un adaptador pequeno (rank 16) que se aplica sobre las proyecciones de atencion.

La relevancia actual del modelo es doble: por un lado, demuestra que un ajuste fino ligero y de bajo coste (unos 11 minutos en una sola NVIDIA H200) puede mejorar de forma medible el rendimiento de un agente en tareas de introspeccion de pesos; por otro, publica junto al adaptador los episodios de entrenamiento, las tareas de evaluacion y las transcripciones completas, lo que facilita la reproducibilidad. El modelo esta liberado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base Inkling-2-Mini; adaptador aplicado a proyecciones de atencion (q, k, v, relative position bias, o) |
| Parametros totales | no disponible (adaptador LoRA de rank 16; el tamano total del modelo base no se detalla en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (configuracion de evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (adaptador y modelo base, este ultimo sujeto ademas a la Model Acceptable Use Policy de Thinking Machines Lab) |
| Formato de pesos | safetensors (formato PEFT) |

Otros parametros de entrenamiento del adaptador:

| Parametro | Valor |
|---|---|
| Rank / alpha / dropout | 16 / 32 / 0,05 |
| Tasa de aprendizaje | 5e-5, schedule coseno, 3 pasos de warmup |
| Epocas / pasos | 2 / 28 |
| Batch efectivo | 8 secuencias empaquetadas de hasta 8.192 tokens |
| Split de validacion | 5% |
| Semilla | 42 |
| Hardware de entrenamiento | 1x NVIDIA H200, ~11 minutos |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0,05 insertado en las proyecciones de atencion del modelo base Inkling-2-Mini: query, key, value, relative position bias y output. No se modifica ningun otro modulo ni se anaden parametros fuera de esas proyecciones. El modelo base se carga con `AutoModelForImageTextToText`, lo que sugiere que Inkling-2-Mini es un modelo multimodal (texto e imagen) de la familia Inkling de Thinking Machines Lab; sin embargo, la informacion proporcionada no detalla su arquitectura interna, numero de parametros ni composicion del corpus de preentrenamiento.

El entrenamiento sigue un esquema de auto-destilacion sobre trayectorias de agente verificadas. WeightLabs ejecuto el modelo base sobre las tareas de entrenamiento de WeightSpaceGym (semillas 0-25), recopilo 400 episodios candidatos y conservo 204 que superaron el evaluador con puntuacion igual o superior a 0,85. Esos 204 episodios cubren 185 tareas distintas y 26 de ellos incluyen la recuperacion de un error de codigo a mitad de episodio. El ajuste fino se realizo sobre todos los turnos del asistente de esos episodios, sin incorporar salidas de ningun otro modelo. El conjunto de datos de entrenamiento esta publicado en WeightLabs/Scaler-Training-Episodes.

La innovacion tecnica principal no reside en la arquitectura del adaptador, sino en el planteamiento del problema y en el protocolo de evaluacion: tareas de edicion de pesos con pesos y datos generados de forma fresca por semilla, un sandbox de ejecucion de codigo y un evaluador automatizado que puntua el resultado. El conjunto de tareas de validacion (semillas 6000-6011) es disjunto del de entrenamiento (semillas 0-25), lo que evita fuga de informacion entre ambos.

## Capacidades

- Programacion en espacio de pesos: lectura e interpretacion de ficheros de pesos de redes neuronales, inferencia de la funcion que computan y escritura de ediciones que alteran su comportamiento de forma dirigida.
- Generacion de codigo Python para ejecucion en sandbox, con lectura de la salida y revision iterativa a lo largo de varios turnos.
- Razonamiento de agente multi-turno: cada episodio permite hasta cinco turnos con un presupuesto de 2.048 tokens por turno.
- Compilacion de circuitos y demostracion (`compile_and_prove`): la familia de tareas donde se observa la mayor mejora respecto al modelo base.
- Auditoria espectral de LoRA (`transformer_lora_edit`): edicion de adaptadores LoRA en transformadores.
- Edicion en forma cerrada (`closed_form_edit`) y costura y compresion de redes (`stitch_and_compress`).
- Saneamiento de troyanos en pesos (`blind_trojan_sanitize`): deteccion y eliminacion de comportamientos maliciosos embebidos en los pesos.
- Control de dinamica (`dynamics_control`) y analisis de calibres (`gauge_forensics`), aunque con rendimiento limitado.
- Capacidades del modelo base (generacion de texto, vision, tool calling, multilingueismo): no detalladas en la informacion proporcionada; el adaptador no las modifica de forma explicita, pero tampoco se documentan en la model card.

## Casos de uso

- Auditoria de seguridad de modelos de terceros: el adaptador puede inspeccionar los pesos de un modelo descargado y detectar comportamientos maliciosos embebidos (troyanos), saneando los pesos antes de desplegarlos en produccion. La familia `blind_trojan_sanitize` es una de las que mejor rendimiento absoluto obtiene (0,801).
- Edicion de adaptadores LoRA en produccion: dado un adaptador LoRA con un comportamiento no deseado, Scaler puede localizar las direcciones espectrales responsables y reescribirlas para corregirlo sin reentrenar, gracias a su mejora en `transformer_lora_edit` (de 0,361 a 0,556).
- Compilacion de circuitos neuronales: extraer subredes que implementan una funcion concreta y demostrar formalmente su equivalencia, util para interpretabilidad mecanicista y para destilar modelos grandes en subredes verificadas (`compile_and_prove`, 0,861).
- Fusion y compresion de modelos: combinar los pesos de dos redes o comprimir una red preservando su comportamiento mediante ediciones en el espacio de pesos (`stitch_and_compress`), aplicable a pipelines de despliegue con restricciones de memoria.
- Investigacion en interpretabilidad: el modelo sirve como agente que automatiza experimentos de analisis de pesos, reduciendo el trabajo manual de los investigadores que estudian circuitos y representaciones internas.
- Automatizacion de tareas de cirugia de modelos en CI/CD: integrado en un pipeline que, tras entrenar un adaptador, ejecuta verificaciones automaticas de pesos y aplica correcciones antes de publicar el artefacto.
- Formacion y evaluacion de agentes cientificos: el conjunto de tareas WeightSpaceGym y las transcripciones publicadas permiten usar Scaler como referencia o como generador de trayectorias para entrenar otros agentes de investigacion.

## Benchmarks y rendimiento

Evaluacion sobre 252 tareas retenidas de WeightSpaceGym (semillas 6000-6011), un episodio por tarea, hasta cinco turnos, temperatura 0,2, 2.048 tokens por turno, contexto de 8.192 tokens, esfuerzo de razonamiento `none` y semilla de muestreo 42.

| Metrica | Inkling-2-Mini | Scaler |
|---|---:|---:|
| Puntuacion media en espacio de pesos | 0,406 | 0,510 |
| Tareas resueltas (puntuacion >= 0,85) | 102 / 252 | 129 / 252 |

La ganancia pareada es de +0,103 (intervalo de confianza del 95%: +0,038 a +0,169; t-test pareado y bootstrap coinciden). Scaler resuelve 51 tareas que el modelo base falla y el modelo base resuelve 24 que Scaler falla.

Desglose por familia de tareas (36 tareas por familia):

| Familia | Base | Scaler | Cambio pareado (IC 95%) |
|---|---:|---:|---|
| `compile_and_prove` | 0,639 | 0,861 | +0,222 (+0,046, +0,399) |
| `transformer_lora_edit` | 0,361 | 0,556 | +0,194 (+0,042, +0,347) |
| `closed_form_edit` | 0,490 | 0,577 | +0,087 (−0,123, +0,298) |
| `stitch_and_compress` | 0,411 | 0,495 | +0,083 (−0,073, +0,240) |
| `blind_trojan_sanitize` | 0,719 | 0,801 | +0,081 (−0,114, +0,277) |
| `dynamics_control` | 0,111 | 0,167 | +0,056 (−0,118, +0,229) |
| `gauge_forensics` | 0,111 | 0,111 | 0,000 (−0,135, +0,135) |

Las ganancias mas claras y estadisticamente significativas se concentran en compilacion de circuitos y auditoria espectral de LoRA. Las familias `dynamics_control` y `gauge_forensics` siguen siendo dificiles para ambos modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del tamano del modelo base Inkling-2-Mini, que no se detalla.
- GPU recomendadas: el entrenamiento del adaptador se realizo en una sola NVIDIA H200. Para inferencia se recomienda una GPU con suficiente VRAM para el modelo base en bfloat16; el adaptador en si anade una sobrecarga minima (rank 16 sobre proyecciones de atencion).
- Cabe en GPU de consumo: no disponible; depende del tamano del modelo base. Si el modelo base cabe en una RTX 4090 o similar, el adaptador tambien, dado su tamano reducido.
- Opciones de despliegue: la model card documenta el uso con `transformers` y `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; al ser un adaptador PEFT, deberia poder combinarse con el modelo base en los frameworks que soporten LoRA.
- Latencia y throughput: no disponibles. El entrenamiento completo requirio aproximadamente 11 minutos en una H200 para 28 pasos.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La comparativa natural es contra el propio modelo base sin adaptador, cuyos resultados se recogen en la seccion de benchmarks:

| Modelo | Parametros | Contexto | Puntuacion media WeightSpaceGym | Tareas resueltas | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini (base) | no disponible | no disponible | 0,406 | 102 / 252 | Apache 2.0 |
| Scaler (adaptador) | LoRA rank 16 | 8.192 tokens (evaluacion) | 0,510 | 129 / 252 | Apache 2.0 |

No se conocen otros adaptadores publicos para programacion en espacio de pesos con los que comparar directamente.

## Limitaciones y advertencias

- El adaptador se entreno y evaluo exclusivamente sobre las siete familias de tareas de WeightSpaceGym. Las tareas retenidas son instancias nuevas de esas mismas familias, por lo que el rendimiento en otros problemas de edicion de pesos no esta probado.
- Todos los resultados usan un presupuesto de cinco turnos y un episodio por tarea; el comportamiento con presupuestos mas largos no se ha publicado.
- Las familias `gauge_forensics` y `dynamics_control` siguen siendo dificiles para ambos modelos (puntuaciones de 0,111 y 0,167 respectivamente), con intervalos de confianza que incluyen el cero.
- Los intervalos por familia son amplios (36 tareas por familia), por lo que las conclusiones a nivel de familia deben tomarse con cautela salvo en `compile_and_prove` y `transformer_lora_edit`.
- El adaptador se entrena solo con salidas del modelo base; puede heredar sesgos y errores sistematicos del mismo, aunque la informacion proporcionada no detalla sesgos conocidos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible. En tareas de edicion de pesos, una edicion incorrecta puede degradar el modelo editado sin que el agente lo detecte.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el modelo base esta sujeto ademas a la Model Acceptable Use Policy de Thinking Machines Lab, que puede imponer restricciones adicionales al uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado el 2026-12-07), lo que indica que no ha sido validado por la comunidad.
- El adaptador requiere cargar el modelo base con una revision concreta (`fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`); usar otra revision puede romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WeightLabs/Scaler-Inkling-2-Mini-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de Scaler (harness de evaluacion y protocolo de sandbox): https://github.com/WeightLabs/Scaler
- Dataset de episodios de entrenamiento: https://huggingface.co/datasets/WeightLabs/Scaler-Training-Episodes
- Dataset de tareas retenidas: https://huggingface.co/datasets/WeightLabs/WeightSpaceGym-Heldout
- Dataset de evaluaciones (transcripciones y puntuaciones): https://huggingface.co/datasets/WeightLabs/Scaler-Evals
- Politica de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
