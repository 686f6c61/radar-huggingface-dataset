# ThakiCloud/ThakiEdu-Document-1.7B-v0.1

## Resumen

ThakiEdu-Document-1.7B-v0.1 es un adaptador LoRA sobre el modelo base Qwen3-1.7B, desarrollado por ThakiCloud, disenado para extraer los valores de los campos de formularios de documentos escolares coreanos a partir de peticiones informales redactadas por docentes en estilo mensajeria. El modelo no genera el fichero .hwpx final: su salida es un unico objeto JSON con las claves del esquema fijo del tipo de documento, y es un motor determinista incluido en el repositorio (`examples/document/thaki_hwpx/`) el que produce el fichero HWPX.

Se trata de una research preview con 1.660 filas de entrenamiento sintetico y soporte para ocho tipos de documento escolar (carta a familias para salida, aviso de horario de tutorias, solicitud de actividad extraescolar, informe de viaje de personal, solicitud de ejecucion presupuestaria, resumen de acta del consejo escolar, solicitud de reparacion de instalaciones y recomendacion de premio al alumnado). El modelo se distribuye como adaptador PEFT con licencia Apache-2.0 y esta pensado para integrarse en flujos de automatizacion administrativa en centros educativos coreanos.

La relevancia actual reside en su enfoque de destilacion con rejection sampling desde un modelo docente interno de 27B, con evaluacion pre-registrada y verificacion de no-inferioridad frente al docente en las metricas clave de preservacion de hechos y exactitud numerica, algo poco habitual en adaptadores de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA (r=16, alpha=32, dropout 0.05 en todos los modulos lineales) |
| Parametros totales | 1,7 mil millones (modelo base) + adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base Qwen/Qwen3-1.7B en safetensors |
| Libreria | peft (adapter config guardado con peft 0.22) |
| Revision del modelo base | 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-1.7B (revision fijada 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e, con verificacion de que el sha256 de los shards usados en entrenamiento coincide con el LFS publico de esa revision). El adaptador se aplica a todos los modulos lineales con rango r=16, alpha=32 y dropout 0.05. El entrenamiento uso 1.660 filas sinteticas, learning rate 2e-4, batch efectivo 16, 300 pasos, semilla 20261130 y 331 segundos en una sola GPU. Todo el entrenamiento y la evaluacion se realizaron con `enable_thinking=False`.

Los datos de entrenamiento se generaron mediante rejection sampling desde un modelo docente interno Qwen3.8-27B en NVFP4: solo se conservaron las salidas del docente con puntuacion perfecta en el mismo prompt (todos los valores de campo y numeros correctos, sin valores no fundamentados, sin fuga de distractores y manteniendo literal la expresion de fecha de la peticion). No se uso ningun dato de AI Hub; todos los datos son sinteticos y no se publican ni el conjunto de entrenamiento ni los items de evaluacion ni los ficheros de prediccion. Una innovacion destacable es el diseno de evaluacion pre-registrada (prereg-doc-distill17-1130 y prereg-doc-confirm17-1201) con criterios de no-inferioridad frente al docente y verificacion de que el checkpoint publicado se fijo antes de ver resultados.

## Capacidades

- Extraccion de informacion estructurada: convierte una peticion informal en coreano (estilo mensajeria) en un unico objeto JSON con las claves del esquema fijo del tipo de documento.
- Soporte de ocho tipos de documento escolar coreano: carta a familias para salida, aviso de horario de tutorias, solicitud de actividad extraescolar, informe de viaje de personal, solicitud de ejecucion presupuestaria, resumen de acta del consejo escolar, solicitud de reparacion de instalaciones y recomendacion de premio al alumnado.
- Preservacion literal de expresiones de fecha (por ejemplo, "다음 주 수요일"): el modelo no calcula fechas, las copia y es el codigo de aplicacion el que las resuelve contra una fecha de referencia (`resolve_date` en el ejemplo).
- Generacion de JSON validable contra esquema: la validacion de esquema es una comprobacion de formato; la correspondencia entre valores y peticion debe verificarla el llamador.
- Capacidad multilingue limitada al coreano (unico idioma declarado).
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (se entrena y evalua con `enable_thinking=False`).

## Casos de uso

- Automatizacion de cartas a familias para salidas escolares: el docente escribe una peticion informal en el movil y el modelo extrae los campos del formulario; el motor HWPX del repositorio genera el .hwpx listo para revisar.
- Generacion de avisos de horario de tutorias: a partir de un mensaje con fechas y nombres, el modelo emite el JSON con las claves del esquema y el motor produce el documento, reduciendo el trabajo manual de rellenar plantillas.
- Tramitacion de solicitudes de actividad extraescolar: el adaptador extrae los datos del solicitante y del programa, y el codigo de aplicacion resuelve las fechas y valida el esquema antes de emitir el fichero.
- Informes de viaje de personal y solicitudes de ejecucion presupuestaria: el modelo preserva importes y cifras con alta exactitud numerica (num_acc 0.9971 en el conjunto held-out), lo que lo hace adecuado para documentos con datos economicos.
- Resumenes de actas del consejo escolar: extraccion de los campos clave del acta a partir de una peticion o extracto, con validacion de esquema y generacion del documento final.
- Solicitudes de reparacion de instalaciones: captura de ubicacion, descripcion e importes desde un mensaje informal, con salida JSON apta para integrarse en un sistema de tickets.
- Recomendacion de premio al alumnado: extraccion de datos del candidato y motivacion; conviene revisar manualmente la preservacion de hechos textuales, ya que esta es la debilidad conocida del checkpoint (0.9355).

## Benchmarks y rendimiento

Conjunto held-out (semilla 1206, 229 items, prereg-doc-distill17-1130), veredicto DOC17_PASS:

| Metrica | Umbral | Este modelo | Docente 27B | Base sin entrenar |
|---|---|---|---|---|
| render_ok (comprobacion HWPX minima) | ≥ 0.99 | 1.0 | 1.0 | 1.0 |
| fact_preserve | ≥ 0.95 | 0.985 | 0.990 | 0.851 |
| num_acc | ≥ 0.98 | 0.9971 | 1.0 | 0.768 |
| Tasa de campos no fundamentados | ≤ 0.02 | 0.0 | 0.0 | 0.0189 |
| Tasa de items con fuga de distractores | ≤ 0.05 | 0.0 | 0.0 | 0.0786 |

No-inferioridad frente al docente: diferencia por item (modelo − docente) en fact_preserve media −0.0049, IC95 pareado [−0.0122, 0.0017] (umbral: limite inferior ≥ −0.03).

Confirmacion de release (prereg-doc-confirm17-1201) con dos semillas adicionales de entrenamiento sobre el mismo held-out:

| Metrica | Umbral | Semilla 20261130 (publicada) | 20261201 | 20261202 |
|---|---|---|---|---|
| fact_preserve | ≥ 0.95 | 0.985 | 0.98 | 0.9882 |
| num_acc | ≥ 0.98 | 0.9971 | 0.9904 | 0.9884 |
| Tasa de campos no fundamentados | ≤ 0.02 | 0.0 | 0.0013 | 0.0007 |
| Tasa de items con fuga de distractores | ≤ 0.05 | 0.0 | 0.0 | 0.0 |

Conjunto independiente S2 (semilla 1207, 240 items, con estructuras de peticion ausentes en entrenamiento: carta oficial con vinetas, tabla, correo electronico y extracto de acta; incluye 48 items de premio):

| Metrica | Umbral | Semilla 20261130 (publicada) | 20261201 | 20261202 |
|---|---|---|---|---|
| render_ok | ≥ 0.99 | 1.0 | 1.0 | 1.0 |
| fact_preserve | ≥ 0.95 | 0.9831 | 0.9819 | 0.9836 |
| num_acc | ≥ 0.98 | 0.9917 | 0.9868 | 0.991 |
| Tasa de campos no fundamentados | ≤ 0.02 | 0.0013 | 0.0006 | 0.0013 |
| Tasa de items con fuga de distractores | ≤ 0.05 | 0.0042 | 0.0042 | 0.0042 |

No-inferioridad en S2 frente al docente (checkpoint publicado): diferencia por item en fact_preserve media +0.0032, IC95 pareado [−0.0046, 0.0109] (umbral: limite inferior ≥ −0.03). Dispersion de fact_preserve entre semillas: 0.0082 en held-out y 0.0017 en S2 (umbral ≤ 0.03). La comprobacion de paquete W7 en contenedor limpio con solo los ficheros del paquete y el modelo base paso los 5 casos de `infer_cases5.py` (parseo JSON, validacion de esquema, comprobacion de estructura HWPX).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 1,7 mil millones de parametros, el modelo base en precision completa ocupa aproximadamente 3,4 GB en fp16 y en torno a 1 GB en cuantizacion de 4 bits, pero el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizo en una sola GPU (331 s), lo que sugiere que la inferencia cabe en GPUs de consumo; el autor no especifica modelos concretos.
- Cabe en GPU de consumo: si, segun el tamano del modelo base (1,7B), aunque no se publican requisitos oficiales.
- Opciones de despliegue: los ejemplos usan `transformers`, `peft` (adapter config de peft 0.22) y `torch`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Variable de entorno para el modelo base: `THAKI_BASE` (por defecto `Qwen/Qwen3-1.7B`).

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. La unica comparacion ofrecida por el autor es frente al modelo docente interno Qwen3.8-27B y frente al Qwen3-1.7B base sin entrenar, con los resultados recogidos en la seccion de benchmarks. No se dispone de datos de otros adaptadores de extraccion de informacion para documentos escolares coreanos que permitan una comparativa directa.

## Limitaciones y advertencias

- Research preview: todos los numeros provienen de conjuntos de evaluacion internos construidos con peticiones sinteticas (plantillas y un modelo interno de 27B); la generalizacion a peticiones reales de consejerias de educacion o centros no se ha medido.
- No se ha verificado que los ficheros .hwpx generados abran correctamente en Hancom Office (Hangul) en un dispositivo real.
- Debilidad conocida: la preservacion de hechos textuales en la recomendacion de premio al alumnado es 0.9355, por debajo del umbral general, porque los datos de entrenamiento contenian una sola fila de ese tipo; la ampliacion con datos de premio queda para una version posterior.
- La validacion de esquema es solo una comprobacion de formato; corresponde al llamador verificar que los valores coinciden con la peticion.
- El modelo no calcula fechas: copia la expresion del usuario y el codigo de aplicacion debe resolverla contra una fecha de referencia.
- El conjunto S2 fue escrito por el mismo modelo de 27B que actua como docente, lo que favorece al docente en la comparacion de no-inferioridad.
- Todos los datos de entrenamiento son sinteticos y no se publican los conjuntos de entrenamiento, evaluacion ni predicciones, lo que limita la reproducibilidad externa.
- Idioma limitado al coreano; no se declaran capacidades multilingues.
- Licencia Apache-2.0 permite uso comercial, pero el estado de research preview y las limitaciones de generalizacion desaconsejan su uso en produccion sin validacion propia.
- Riesgo de alucinacion y sesgos: no se documentan sesgos especificos; la tasa de campos no fundamentados es 0.0 en held-out y 0.0013 en S2, pero no se han evaluado sesgos demograficos o culturales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-Document-1.7B-v0.1
- Model card en coreano: https://huggingface.co/ThakiCloud/ThakiEdu-Document-1.7B-v0.1/blob/main/MODEL_CARD.ko.md
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Ejemplo de inferencia (una peticion): `examples/document/infer_peft_hwpx.py` en el repositorio del modelo
- Ejemplo de cinco tipos de documento: `examples/document/infer_cases5.py` en el repositorio del modelo
- Motor HWPX determinista: `examples/document/thaki_hwpx/` en el repositorio del modelo (Apache-2.0, solo biblioteca estandar)
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
