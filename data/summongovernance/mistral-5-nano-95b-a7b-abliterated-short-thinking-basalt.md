# SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-Basalt

## Resumen

Mistral-5-Nano-95B-A7B-abliterated-short-thinking-Basalt es un paquete de pesos en formato Basalt derivado de `mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated`, a su vez una version abliterada del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 95.000 millones de parametros totales y 7.000 millones activos por token (de ahi la nomenclatura A7B), cuantizado en MXFP4 y distribuido en un repositorio de 59,2 GB.

La aportacion especifica de este paquete son dos ediciones sobre la matriz de salida (`output`, MXFP8, 262.144 x 3.072, sin termino de sesgo) que reducen el numero de tokens de razonamiento: una fila que cierra el bloque de pensamiento de forma dependiente del estado y 17 filas que penalizan palabras de duda ("Perhaps", "Maybe", "Wait", "Hmm", etc.). Segun el autor, esto recorta el pensamiento en torno a un 76 % con `reasoning_effort: max` sin degradar la tasa de acierto en las pruebas realizadas.

El modelo es relevante para quienes despliegan agentes con razonamiento extendido en hardware de consumo: el autor reporta unos 190 tokens por segundo en decodificacion sobre una RTX 5090 de 32 GB con 64 GB de RAM, con contexto de 262.144 tokens y decodificacion especulativa de 8 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo transformer (detalles de atencion no disponibles) |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MXFP4 en expertos; matriz de salida en MXFP8; KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" de Mistral) |
| Formato de pesos | Basalt (paquete `.basalt`), con conversion desde el formato original del modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 95B parametros totales y 7B activos, lo que permite un coste de inferencia por token equivalente a un modelo denso de 7B mientras se conserva la capacidad de representacion de un modelo mucho mayor. Los expertos estan cuantizados en MXFP4 y la matriz de salida en MXFP8 (262.144 x 3.072, sin sesgo). El contexto maximo es de 262.144 tokens.

Los datos de entrenamiento del modelo base no estan disponibles en la informacion proporcionada. La cadena de derivacion documentada es: pesos base de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (expertos MXFP4 reempaquetados bit a bit), abliteracion mediante ablacion direccional de rango 1 sobre 83 tensores en la revision `99cf6624` de `mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated`, y finalmente la conversion con el conversor `mistral5` de Basalt (`tools/convert/convert.py`).

Las innovaciones tecnicas propias de este paquete son dos ediciones sobre la matriz `output`. La primera anade un vector `v` a la fila del token de cierre de pensamiento (token 35), ajustado por regresion ridge sobre 104.000 posiciones registradas con objetivos de logit que van de -6 en los primeros 60 tokens de pensamiento a +14 en 400 tokens; en validacion cruzada el efecto medido es de -2,2 en los primeros 30 tokens, +7,1 entre 100 y 300, +10,3 entre 300 y 1.000, +11,5 por encima de 3.000 y -4,0 dentro de respuestas de mas de 400 tokens. La segunda aplica una penalizacion constante de -6 a 17 filas de tokens de duda (Perhaps, Maybe, Possibly, Alternatively, But, Wait, Hmm, Actually y sus variantes de mayusculas y espacio), mediante una direccion `d` con `h . d = 1,00 +/- 0,06`; el efecto medido es de -6,0 +/- 0,23 sobre esos tokens y 0 en el resto. El autor senala que un incremento constante sobre el token de cierre no funciona en este modelo: +6 mantiene el pensamiento largo hasta el limite y +8 cierra turnos cortos tras unos pocos tokens, por lo que el refuerzo debe depender del estado.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (hasta `max`), con apertura y cierre mediante etiquetas think.
- Razonamiento de multiples pasos y uso en agentes, con sesiones de herramienta documentadas por el autor.
- Soporte de llamadas a herramientas (tool calling) integrado en el flujo de pensamiento: el autor indica que los pensamientos de 20 a 150 tokens previos a una llamada a herramienta conservan su longitud.
- Reduccion del pensamiento: el paquete recorta el numero de tokens de razonamiento sin cambios en el muestreo, el sesgo de logits ni el prompt.
- Modelo abliterado (sin censura): las capas de rechazo se han eliminado mediante ablacion direccional de rango 1, orientado a casos de uso sin filtros de contenido.
- Capacidades multilingues: no disponible.
- Vision, audio y otras modalidades: no disponible.

## Casos de uso

- Agentes autonomos con bucles de herramientas: el modelo puede encadenar pensamiento y llamadas a herramientas con contexto de 262.144 tokens, y la edicion sobre la fila de cierre evita que el pensamiento se extienda hasta el limite de presupuesto antes de actuar, lo que reduce coste y latencia por paso.
- Despliegue en estacion de trabajo con GPU de consumo: con cuantizacion MXFP4, KV cache int8 y decodificacion especulativa de 8 tokens, el autor mide unos 190 tokens por segundo en una RTX 5090 de 32 GB con 64 GB de RAM, lo que permite servir el modelo localmente sin infraestructura de centro de datos.
- Generacion de codigo asistida en pipelines de integracion continua: el soporte de tool calling y el contexto largo permiten pasar repositorios o diffs extensos y obtener parches con menos tokens de razonamiento desperdiciados.
- Investigacion sobre alineacion y edicion de pesos: las dos ediciones sobre la matriz de salida estan documentadas con objetivos, metodo de ajuste y resultados en validacion cruzada, lo que sirve como caso de estudio reproducible de edicion de comportamiento sin reentrenamiento.
- Evaluacion de modelos sin censura: la version abliterada permite estudiar el comportamiento del modelo base sin mecanismos de rechazo, util en pruebas de robustez, red teaming y analisis de sesgos.
- Automatizacion de analisis de documentos largos: con 262.144 tokens de contexto y razonamiento acortado, es adecuado para resumir o extraer informacion de expedientes extensos donde el coste por token de pensamiento es determinante.
- Servicio de chat multi-turno de bajo coste: al activar razonamiento con `reasoning_effort` alto pero con pensamiento recortado, se obtienen respuestas razonadas con menor consumo de tokens de salida que el modelo sin editar.

## Benchmarks y rendimiento

El autor publica una comparativa interna entre el modelo sin editar y este paquete, sobre 12 prompts x 2 semillas con los valores por defecto del servidor Basalt (temperatura 1,0, top-k 20, top-p 0,95):

| Metrica | Modelo sin editar | Este paquete |
|---|---|---|
| Tokens de pensamiento | 32.696 | 7.800 |
| Respuestas verificables correctas | 13 de 14 | 13 de 14 |
| Ejecuciones que agotaron el presupuesto de 6.000 tokens de pensamiento | 4 | 0 |
| Etiqueta de cierre de pensamiento dentro de una respuesta | 0 | 0 |

Ademas, una replica de muestreo sobre 32 fragmentos de pensamiento reservados de sesiones reales de agente da 31.190 -> 8.454 tokens de pensamiento esperados (un 73 % menos). Los pensamientos de 20 a 150 tokens antes de una llamada a herramienta mantienen su longitud. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 59,2 GB en formato Basalt con expertos MXFP4; el autor lo ejecuta en una GPU de 32 GB (RTX 5090) con 64 GB de RAM del sistema, lo que implica descarga parcial de pesos a memoria principal.
- GPU recomendadas: RTX 5090 de 32 GB es la configuracion medida por el autor. No hay datos publicados para A100, H100 u otras GPU de centro de datos.
- Cabe en GPU de consumo: si, al menos en RTX 5090 de 32 GB con 64 GB de RAM, segun la medicion del autor.
- Opciones de despliegue: servidor Basalt (`basalt serve ... --kv int8 --max-context 262144 --spec 8`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: unos 190 tokens por segundo en decodificacion sobre una RTX 5090 de 32 GB y 64 GB de RAM, con KV cache int8, contexto de 262.144 y decodificacion especulativa de 8 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-abliterated-short-thinking-Basalt (este) | 95B totales / 7B activos (MoE) | 262.144 | mistral-5-ecosystem-open-weight-license | Paquete Basalt en Hugging Face, 0 descargas, 0 likes |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated | 95B totales / 7B activos (MoE) | no disponible | licencia del modelo base | Hugging Face (modelo base directo) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (MoE) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base original) |

No se dispone de datos de rendimiento comparativo frente a modelos de otras familias del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la ablacion direccional de rango 1 sobre 83 tensores elimina mecanismos de rechazo, por lo que puede producir contenido inapropiado o danino sin filtros. No es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el recorte de pensamiento puede reducir la profundidad de verificacion en tareas que requieren razonamiento largo.
- La edicion de la fila de cierre de pensamiento impone un comportamiento fijo (cierre temprano) que puede truncar razonamientos que necesitaban mas tokens; el autor documenta que los pensamientos previos a llamadas a herramienta de 20 a 150 tokens no se ven afectados, pero no hay datos sobre tareas de razonamiento matematico o logico extenso.
- La penalizacion de palabras de duda ("Perhaps", "Maybe", "Wait", "Hmm", etc.) puede alterar el estilo de la respuesta y eliminar matices epistemicos utiles en contextos donde la incertidumbre debe explicitarse.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Restricciones de licencia: se rige por la Mistral 5 Ecosystem Open-Weight License del modelo base; es necesario revisar sus terminos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-21: no hay validacion independiente de la comunidad ni historial de mantenimiento.
- El despliegue documentado depende del servidor Basalt; no hay soporte confirmado en otros motores de inferencia.
- No se documentan datos de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO) del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SummonGovernance/Mistral-5-Nano-95B-A7B-abliterated-short-thinking-Basalt
- Modelo base abliterado: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
