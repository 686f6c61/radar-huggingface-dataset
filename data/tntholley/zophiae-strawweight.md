# tntholley/zophiae-strawweight

## Resumen

ZophiaE Strawweight es un modelo de lenguaje de 25,4 millones de parametros desarrollado por tntholley, disenado como un motor de veredictos logicos de nivel byte. A diferencia de los transformers convencionales, no utiliza tokenizer: opera sobre un vocabulario de 256 simbolos donde cada byte codifica aproximadamente una palabra-significado y la gramatica se representa mediante bytes de caracteristica explicitos. El modelo se entrena sobre un corpus sintetico de logica verificada por oraculo, con un 25% de respuestas de rechazo correctas, lo que le confiere una calibracion poco habitual en modelos de su tamano.

La propuesta central es que el razonamiento util no requiere un centro de datos: el modelo entero cabe en 0,1 GB, se entrena en una unica GPU de consumo en menos de dos horas y se ejecuta en CPU en Rust puro. Su arquitectura y codec son personalizados, por lo que no es cargable con `transformers` ni convertible a GGUF; el repositorio incluye la pila completa (pesos, diccionario, traductor ingles-bytes, implementacion de referencia en PyTorch y aplicacion firmada para Windows).

Es relevante ahora porque demuestra una via alternativa a la escala: especializacion en una tarea acotada (veredictos logicos de cuatro clases) con calibracion medible, inspeccionabilidad byte a byte y despliegue offline en hardware minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizado de nivel byte (no compatible con `transformers`), sin tokenizer |
| Parametros totales | 25.377.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; ejecucion en CPU en Rust) |
| Idiomas soportados | en (ingles) |
| Licencia | holley-community-license-1.0 (licencia `other`, ver LICENSE.md) |
| Formato de pesos | safetensors |
| Vocabulario | 256 simbolos (byte-level, sin tokenizer) |
| Tamano del repositorio | 0,1 GB |
| Entrenamiento | GPU de consumo, menos de 2 horas en total |

## Arquitectura y entrenamiento

La arquitectura es un transformer personalizado que opera directamente sobre bytes: el vocabulario es de 256 simbolos y no existe tokenizer. Antes del entrenamiento, las palabras se codifican como "concept bytes" mediante un diccionario: un byte corresponde aproximadamente a un significado de palabra y la gramatica se expresa como bytes de caracteristica explicitos. Los 25 millones de parametros se dedican por tanto a razonar sobre significados, no a reconstruir palabras a partir de fragmentos subword. El codec (`zofiae.py`), el traductor (`simplify.py`) y el diccionario (`data/table/`) forman parte del repositorio.

El corpus de entrenamiento es sintetico y verificado por oraculo, equilibrado para que el rechazo sea una accion de primera clase: el 25% de las respuestas de entrenamiento son "we can not say" y son rechazos correctos, no evasivas. El script `train_25m.py` incluido es el script de entrenamiento real e integro, con la definicion del modelo y la receta completa en un solo archivo. La model card menciona como innovacion destacable la inspeccionabilidad: cada byte del contexto es un concepto etiquetado, de modo que los pesos de atencion son relaciones legibles y el runtime Talkit muestra, por byte generado, que sopeso y a que atendio el modelo. No se detalla en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Razonamiento logico con veredictos de cuatro clases: YES, NO, UNKNOWN y OPEN.
- Aritmetica real: division y conteo; el veredicto sigue a la aritmetica cuando se cambia un numero en la pregunta.
- Rechazo calibrado: responde "we can not say" cuando las premisas infra-determinan la respuesta (por ejemplo, negar el antecedente se trata como rechazo, no como afirmacion).
- Disciplina de cierre de marco (END): aproximadamente el 99% de las respuestas cierran su propio marco.
- Muestra el trabajo en cada respuesta (pasos intermedios y justificacion).
- Inspeccionabilidad byte a byte mediante el runtime Talkit (atencion por byte generado).
- Servicio local via HTTP (`POST /ask`) con campos `answer`, `kind` y `confidence_mean`.
- Capacidades multimodales (imagenes y sonidos) con los modelos ZophiaE, no con el Lightweight; en Strawweight la model card menciona los conversores Eagle y Bat de Talkit, pero la informacion disponible no detalla el alcance exacto para este modelo.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso agentico en la informacion disponible.

## Casos de uso

- Verificacion de inferencias en pipelines de datos: dado un conjunto de premisas y una conclusion, el modelo emite un veredicto YES/NO/UNKNOWN/OPEN con justificacion, util para validar reglas derivadas antes de aplicarlas.
- Deteccion de infradeterminacion en sistemas de cumplimiento: el modelo rechaza con precision del 98,1% cuando las premisas no determinan la respuesta, lo que permite marcar casos para revision humana en lugar de confabular.
- Asistente educativo de logica: explica paso a paso la derivacion (por ejemplo, "56 / 4 = 14. 14 meses contra 8, asi que el pan dura") y muestra por que una regla condicional no se aplica cuando el antecedente es falso.
- Validacion de argumentos en formularios o reglas de negocio: se integra como servicio local (`talkit serve --port 8484`) al que se envia `{"question": "..."}` y se recibe `answer`, `kind` y `confidence_mean` para decidir si se acepta, se rechaza o se escala.
- Auditoria e inspeccion de razonamiento: al ser cada byte un concepto etiquetado, el panel de atencion por byte permite revisar que relaciones considero el modelo, adecuado para entornos donde se exige trazabilidad.
- Despliegue en entornos aislados o de borde: al ejecutarse en CPU en Rust puro, offline y sin Python, encaja en equipos sin GPU, redes restringidas o requisitos de residencia de datos.
- Pruebas de calibracion y evaluacion de modelos: la pestana Verify de Talkit reproduce en la maquina local las metricas publicadas sobre 2.024 preguntas frescas verificadas por hash, util como referencia reproducible.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre 2.024 preguntas nuevas demostradas por hash como no presentes en ningun documento de entrenamiento:

| Metrica | Resultado |
|---|---|
| Precision de veredicto de cuatro clases (YES / NO / UNKNOWN / OPEN) | 89,1% (suelo de cualquier respondedor constante: 25%) |
| Precision de rechazo (cuando dice "we can not say", acierta) | 98,1% |
| Respuestas que cierran su propio marco (END) | ~99% |
| Misma arquitectura con la mitad de racion de datos | 35,9% |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para ejecucion en CPU y el repositorio ocupa 0,1 GB.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizo en una unica GPU de consumo en menos de dos horas (modelo concreto no disponible).
- Cabe en cualquier GPU de consumo y en CPU sin GPU dedicada.
- Opciones de despliegue: aplicacion Windows `talkit.exe` (con `SETUP_TALKIT.bat`), Python puro con `torch` y `safetensors` (`run_strawweight.py`), y servicio local `talkit serve --port 8484`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo `transformers` ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks frente a alternativas, y el modelo no es directamente comparable con transformers de proposito general por su arquitectura y codec personalizados. Como referencia interna de la misma linea, la model card menciona ZophiaE Lightweight (132,5M parametros, code table distinta, ejecutable en el mismo `talkit.exe` 0.3.0), pero sin datos comparativos de rendimiento.

## Limitaciones y advertencias

- Especialista acotado: entrenado para familias de preguntas logicas sinteticas; no es un modelo de proposito general ni un generador de texto libre.
- Dominio limitado al ingles (`language: en`).
- No es cargable con `transformers` ni convertible a GGUF; requiere la pila propia del repositorio (traductor, codec, diccionario, runtime).
- El codec y la tabla de conceptos son especificos de esta linea: los modelos ZophiaE y Lightweight usan tablas distintas y no son intercambiables; con Lightweight seleccionado, la pestana Verify se desactiva.
- La licencia `holley-community-license-1.0` es de tipo `other`; deben revisarse en LICENSE.md las restricciones de uso comercial antes de produccion.
- Riesgo de alucinacion: mitigado por el rechazo calibrado (98,1% de precision en rechazos), pero la precision global de veredicto es del 89,1%, por lo que aproximadamente una de cada diez respuestas puede ser incorrecta.
- La sensibilidad a la formulacion y a la tabla de conceptos no esta cuantificada en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- El repositorio tiene un volumen bajo de adopcion (79 descargas, 2 likes) y una unica autoria; conviene validar de forma independiente antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tntholley/zophiae-strawweight
- Repositorio GitHub (Talkit): https://github.com/Laninthalesdran/Concept-as-Byte/tree/main/Talkit
- Modelo relacionado ZophiaE Lightweight: https://huggingface.co/tntholley/zophiae-lightweight-run2
