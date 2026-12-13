# suryavanshi/InklingMiniCWE

## Resumen

InklingMiniCWE es un ajuste fino del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, especializado en la revision de configuraciones de produccion sinteticas frente a una politica de seguridad suministrada. El modelo devuelve un objeto JSON con dos arrays, `findings` y `edits`, donde cada hallazgo identifica el fichero efectivo, el parametro afectado, el identificador CWE y una remediacion, y cada edicion propone un valor de reemplazo para el parametro en cuestion. Lo desarrolla el usuario suryavanshi y se distribuye bajo licencia Apache 2.0.

El entrenamiento se realizo con la API Tinker de Thinking Machines Lab mediante aprendizaje por refuerzo con optimizacion de politica relativa al grupo (GRPO) sobre el split de entrenamiento del dataset CWETrain-Harbor, compuesto por 3.200 tareas sinteticas repartidas en 16 familias de proyectos ficticios. El checkpoint publicado contiene el modelo completo con un LoRA de rango 16 fusionado en los pesos, de modo que funciona sin Tinker ni adaptadores externos.

Con 26.388.641.280 parametros (aproximadamente 26,4 mil millones) y un repositorio de 52,8 GB en BF16, el modelo hereda del base la torre de vision, aunque el entrenamiento y la evaluacion se realizaron exclusivamente sobre texto. Su relevancia actual radica en que aborda una tarea muy concreta de seguridad de configuraciones con un formato de salida estrictamente estructurado, lo que facilita su integracion en pipelines automatizados de auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con decodificador Inkling 2 Loop (Inkling2LoopForConditionalGeneration), pesos de expertos convertidos de NVFP4 y MXFP8 a BF16 |
| Parametros totales | 26.388.641.280 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini, un transformer multimodal con decodificador Inkling 2 Loop y torre de vision. Para este ajuste, los pesos de los expertos se convirtieron de NVFP4 y MXFP8 a BF16 usando el decodificador Inkling 2 Loop de Transformers, y se fusiono un LoRA de rango 16 con alpha 32 en los pesos base. El modelo de borrador opcional de prediccion multi-token se omite en este repositorio. La torre de vision se conserva aunque no se uso en el entrenamiento ni en la evaluacion.

El entrenamiento consistio en una epoca sobre el split de entrenamiento de CWETrain-Harbor v1.0.0, con GRPO y recompensas centradas en la media. Se usaron lotes de 64 prompts con cuatro muestras independientes por prompt, lo que suma 12.800 rollouts y 50 actualizaciones del optimizador. La optimizacion empleo Adam con tasa de aprendizaje 0,00004 y recorte de norma de gradiente de 1. La generacion durante el entrenamiento uso temperatura 1 y 768 tokens nuevos; en evaluacion, decodificacion greedy. El prompt de usuario contenia las instrucciones, la politica, los perfiles soportados y una instantanea completa del repositorio, y el modelo se entreno con envios JSON de un solo turno sin respuestas de referencia ni etiquetas de caso. La recompensa era 1 si el verificador estricto de Harbor daba por valido el envio, hasta 0,60 si las ubicaciones, etiquetas y reparaciones eran correctas, y cero para JSON invalido o salidas truncadas.

## Capacidades

- Generacion de texto estructurado en JSON con los arrays `findings` y `edits` como formato de salida fijo.
- Revision de configuraciones de produccion sinteticas contra una politica de seguridad suministrada en el prompt.
- Identificacion de debilidades de seguridad mediante etiquetas CWE (formato CWE-numero).
- Localizacion del fichero efectivo y del parametro concreto afectado por cada hallazgo.
- Propuesta de valores de reemplazo para los parametros afectados.
- Razonamiento de un solo turno sobre una instantanea completa del repositorio incluida en el contexto.
- Capacidad multimodal heredada del modelo base (torre de vision conservada), aunque no entrenada ni evaluada en esta tarea.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento fue de un solo turno.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Auditoria automatizada de configuraciones en CI/CD: el modelo recibe la politica de seguridad y una instantanea del repositorio y devuelve hallazgos CWE con reparaciones, lo que permite bloquear merges que introduzcan configuraciones inseguras antes de desplegar.
- Revision de infraestructura como codigo: integrado en un paso previo al `terraform apply` o al despliegue de Helm charts, el modelo detecta parametros como permisos excesivos o cifrado deshabilitado y propone el valor corregido.
- Generacion de parches de configuracion asistida: el array `edits` con pares fichero, parametro y valor sirve como base para aplicar cambios automaticos revisados por un ingeniero.
- Formacion y concienciacion en seguridad: los hallazgos con etiqueta CWE y remediacion breve permiten generar informes didacticos sobre malas practicas de configuracion en entornos de laboratorio.
- Enriquecimiento de pipelines de analisis estatico: el modelo complementa escaneres tradicionales aportando la capa de politica y la propuesta de reparacion concreta en el mismo JSON.
- Evaluacion comparativa de politicas de seguridad: al aceptar la politica como parte del prompt, permite probar distintas versiones de una politica sobre el mismo repositorio y comparar los hallazgos resultantes.
- Prototipado de asistentes de revision de codigo: sirve como componente de un agente mayor que delega la revision de configuraciones y consume la salida JSON estructurada.

## Benchmarks y rendimiento

Los resultados se obtuvieron con el verificador binario sin modificar de CWETrain-Harbor, con una respuesta greedy por caso. Un caso se considera superado solo si todos los hallazgos, etiquetas, rutas efectivas y reparaciones son correctos.

| Modelo | Validacion | Test |
|---|---:|---:|
| Inkling 2 Mini original en Tinker | 2/400 (0,50 %) | 2/400 (0,50 %) |
| LoRA entrenado en Tinker antes de fusionar | 227/400 (56,75 %) | 226/400 (56,50 %) |
| InklingMiniCWE, BF16 fusionado | No ejecutado | 233/400 (58,25 %) |

El checkpoint fusionado se cargo en una NVIDIA H200 con Transformers 5.24.1 y PyTorch 2.15.0, y los 400 prompts de test coincidieron exactamente con los tokens de entrada de Tinker. De esos casos, 206 pasaron tanto con el adaptador como con el modelo fusionado, 27 solo tras la fusion y 20 solo con el adaptador; dado que los motores de inferencia y la precision numerica difirieron, los siete casos adicionales no pueden atribuirse unicamente a la fusion. Para el modelo fusionado, el primer error reportado por el verificador fue una etiqueta CWE incorrecta en 129 casos y un hallazgo ausente en 36; dos envios mas tuvieron hallazgos malformados o inesperados.

## Requisitos de hardware

- El checkpoint ocupa aproximadamente 53 GB en BF16, por lo que la VRAM necesaria para inferencia supera esa cifra y hay que reservar memoria adicional para el contexto y las activaciones.
- GPU recomendadas: NVIDIA H200 (configuracion usada en la evaluacion oficial); tambien cabe en H100 de 80 GB y A100 de 80 GB.
- En GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) ni de 32 GB en BF16; requeriria cuantizacion, que no se documenta en la informacion disponible.
- Opciones de despliegue: Transformers con soporte nativo de `Inkling2LoopForConditionalGeneration`, Accelerate y `device_map="auto"`; vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en CWETrain-Harbor (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InklingMiniCWE | 26,4 mil millones | no disponible | 233/400 (58,25 %) | Apache 2.0 | Hugging Face |
| Inkling 2 Mini (base) | no disponible | no disponible | 2/400 (0,50 %) | Apache 2.0 | Hugging Face |
| LoRA intermedio (pre-fusion) | 26,4 mil millones (con adaptador) | no disponible | 226/400 (56,50 %) | Apache 2.0 | No publicado como checkpoint independiente |

No se dispone de datos de otros modelos de revision de configuraciones CWE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones miden unicamente reparacion de configuraciones sinteticas en CWETrain-Harbor; no se realizo ninguna evaluacion independiente con CWE-Bench.
- Los controles y el vocabulario de perfiles se repiten entre los splits, lo que puede inflar los resultados respecto a entornos reales.
- No se han probado la navegacion por terminal, las auditorias de repositorios reales ni el comportamiento en sistemas desplegados.
- El verificador exige texto de remediacion no vacio pero no evalua su calidad, por lo que las remediaciones propuestas pueden ser superficiales o incorrectas.
- Riesgo de alucinacion en las etiquetas CWE: el error mas frecuente del modelo fusionado fue una etiqueta CWE incorrecta (129 de 400 casos) y un hallazgo ausente (36 casos).
- El modelo solo entiende ingles y se entreno con prompts de un solo turno; no se ha validado en conversaciones multi-turno.
- La torre de vision se conserva pero no fue entrenada ni evaluada, por lo que su comportamiento en tareas multimodales no esta caracterizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Inkling 2 Mini de Thinking Machines Lab y queda sujeto a su politica de uso aceptable.
- Antes de aplicar cualquier edicion propuesta en produccion, deben revisarse manualmente las etiquetas y los cambios sugeridos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryavanshi/InklingMiniCWE
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision concreta del modelo base usada en el entrenamiento: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Dataset CWETrain-Harbor: https://huggingface.co/datasets/suryavanshi/CWETrain-Harbor
- Politica de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy
- Licencia Apache 2.0: https://huggingface.co/suryavanshi/InklingMiniCWE/blob/main/LICENSE
