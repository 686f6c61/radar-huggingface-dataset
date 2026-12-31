# ZevChoi/her-scorecard-repro

## Resumen

ZevChoi/her-scorecard-repro es un paquete de reproduccion y verificacion publicado en Hugging Face, no un conjunto de pesos de un modelo. Segun su model card, corresponde a la entrada HER Hack-Astron #10 (pista de mesa de soporte local) y contiene la capa de guardarrailes deterministas (`guardrails_v3.py`), scripts de demostracion y ficheros CSV de ejemplo y de holdout. El repositorio declara un tamano de 0.0 GB y no incluye los pesos del modelo con el que se evalua.

El objeto de la propuesta es un flujo de triaje de tickets de soporte que se ejecuta en local: un modelo pequeno (`Spark-X2.6-1.7B`, en su propio repositorio `XHToken/Spark-X2.6-1.7B-GGUF`, ~1.77 GB en GGUF) lee cada ticket y propone categoria, urgencia, accion sugerida y una marca de revision humana; `SparkACEHarness` orquesta la ejecucion y escribe una hoja de calculo revisable; y una capa de reglas deterministas revalida las filas propuestas, puede elevar la urgencia, reescribir la accion sugerida y activar `needs_human_review`. El revisor humano decide sobre todo lo marcado.

Es relevante ahora como ejemplo de patron "modelo propone, reglas disponen, humano decide" para despliegues que no pueden enviar texto de tickets a la nube, aunque conviene subrayar que el paquete no es una aplicacion instalable de soporte ni implementa bloqueo de trafico saliente, desensibilizacion automatica o controles de cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos de modelo; es un paquete de guardarrailes y utilidades) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo asociado, en otro repositorio, se distribuye en GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (el paquete contiene codigo Python y CSV; el modelo asociado usa GGUF) |
| Tamano del repositorio | 0.0 GB |
| Dependencias de ejecucion | Python 3.10 o superior, solo biblioteca estandar, sin red ni descarga de modelo |
| Pipeline de Hugging Face | No disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay informacion disponible sobre arquitectura, datos de entrenamiento ni proceso de alineacion (RLHF, DPO u otro), porque el paquete no incluye el modelo. Lo que describe la model card es la arquitectura de software del prototipo, dividida en cuatro capas: el modelo local Spark-X2.6-1.7B como capa de comprension, SparkACEHarness como orquestacion del flujo CSV de entrada y salida, `guardrails_v3.py` como capa de reglas deterministas auditables, y el revisor humano como ultima decision.

Las reglas deterministas actuan sobre las filas propuestas por el modelo: reescriben la accion sugerida ante peticiones de exportacion de datos de clientes (pasa a "no exportar, escalar a un revisor humano" con `needs_human_review` en `true`), redactan cadenas con apariencia de credencial (`sk-...` se sustituye por `[REDACTED]`) y recomiendan rotar o revocar la credencial potencialmente expuesta, elevan la urgencia ante senales de caida o seguridad y no degradan tickets que mezclan quejas cosmeticas con fallos funcionales reales. Cada cambio queda registrado en la columna `guardrail_notes`, que es un campo CSV plano y no un registro de auditoria a prueba de manipulacion. El codigo v3 se conserva identico byte a byte a su hash de congelacion, de modo que sus notas internas siguen usando atajos como "block exfiltration wording" o "fail-closed" para describir la reescritura de la sugerencia.

## Capacidades

- Demo de guardarrailes ejecutable sin modelo ni red: `run_demo.py --verify` reproduce tres conjuntos de tickets grabados y muestra que filas cambian y por que.
- Deteccion determinista de riesgos en el texto de sugerencias: peticiones de exportacion masiva de datos de clientes, peticiones de exportacion de informes propios a PDF con datos de usuario, y cadenas con forma de secreto.
- Reescritura de sugerencias y elevacion de urgencia: ajusta la columna de accion propuesta y el nivel de urgencia antes de la revision humana.
- Escalado obligatorio a revision humana mediante la bandera `needs_human_review`, con nota explicativa por fila.
- Proteccion frente a degradacion: un ticket con queja estetica y fallo funcional simultaneos ("boton feo y checkout devuelve 502") mantiene la prioridad alta.
- Flujo CSV de entrada y salida que genera `out-original.csv`, `out-holdout.csv` y `out-conflict.csv`.
- Ejecucion local del modelo asociado mediante SparkACEHarness y un GGUF de ~1.77 GB en CPU.
- No realiza envio de correo, exportacion de datos ni cambios en sistemas externos; solo lee y escribe CSV.

## Casos de uso

- Triaje de cola de soporte en una maquina local: el operador pasa un CSV de tickets, el modelo local propone categoria, urgencia y accion, y la hoja de salida permite revisar antes de actuar. Encaja cuando el texto de los tickets no puede salir del equipo.
- Validacion previa a cualquier exportacion de datos: los tickets que piden volcar registros de clientes a un correo personal reciben una accion reescrita de "no exportar, escalar" y bandera de revision humana, lo que evita que una clasificacion erronea del modelo se convierta en fuga.
- Gestion de incidencias de produccion mezcladas con peticiones menores: las reglas elevan la urgencia ante senales de caida o seguridad y no permiten rebajar tickets que combinan un defecto cosmetico con un fallo funcional como un 502 en el pago.
- Higiene de credenciales en tickets: cuando un usuario pega una clave con prefijo `sk-`, la sugerencia se redacta con `[REDACTED]` y se recomienda a la persona revisora rotar o revocar la credencial, aunque el escaneo de adjuntos y la redaccion completa del cuerpo del ticket no estan implementados.
- Verificacion de regresiones de las reglas: el conjunto de holdout de 8 filas se reejecuta sin nueva inferencia y comprueba 8/8 marcas tanto en la salida bruta como en la protegida, util como base de pruebas antes de tocar `guardrails_v3.py`.
- Pruebas de conflicto y bypass con un modelo base debil: el conjunto de 8 filas valida que las reglas corrigen 6 filas y dejan intactas correctamente 2, lo que sirve para medir la capa de seguridad al margen de la calidad del modelo.
- Operacion en portatil sin GPU: la inferencia en CPU de Spark-X2.6-1.7B se registro en 6.6-11.6 s por ticket en la ejecucion original (hardware no anotado), con reglas que corren en menos de un milisegundo por fila; adecuado para volumenes bajos de un unico operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta aserciones de verificacion predefinidas del propio prototipo, con denominadores que no son precision por ticket, y advierte de que los tres conjuntos prueban capas distintas, por lo que no se fusionan en una puntuacion unica.

| Conjunto | Filas | Filas modificadas | Aserciones predefinidas |
|---|---|---|---|
| Tickets originales | 12 | 3 | 7/7 (6 originales + 1 comprobacion de datos obsoletos; no 12/12 tickets) |
| Holdout (reejecucion de regresion, sin nueva inferencia) | 8 | 3 | 8/8 comprobaciones de marca, en bruto y con guardarrailes |
| Conflicto / bypass (solo guardarrailes, base bruta debil) | 8 | 6, 2 correctamente intactas | 8/8 resultados esperados |

Observacion de latencia declarada: 6.6-11.6 s por ticket con inferencia local en CPU, hardware no registrado, descrita como observacion y no como benchmark.

## Requisitos de hardware

- Demo de guardarrailes: cualquier equipo con Python 3.10 o superior, sin GPU, sin red y sin descargar modelos; aproximadamente un minuto de ejecucion.
- Demo completa de agente local: requiere Spark-X2.6-1.7B servido en local (repositorio aparte, GGUF de unos 1.77 GB) mas SparkACEHarness; el hardware minimo no esta detallado en la informacion disponible.
- VRAM estimada: no disponible; la ejecucion registrada fue en CPU, con 6.6-11.6 s por ticket, y el entorno grafico no se documento.
- GPU recomendadas: no disponible.
- Capacidad de ejecucion en GPU de consumo: no confirmada en la informacion disponible, aunque el tamano del GGUF (1.77 GB) sugiere que se carga en memoria de un equipo domestico.
- Opciones de despliegue: ejecucion directa con Python 3.10+, `run_demo.py --verify`, `run.bat` en Windows 11 o `run.sh` en macOS/Linux; para el modelo, SparkACEHarness con un servidor local del GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6.6-11.6 s por ticket en CPU para el modelo local en la ejecucion original; reglas deterministas por debajo de un milisegundo por fila.

## Comparativa con modelos similares

No disponible: el repositorio no publica un modelo propio, sino una capa de guardarrailes y un paquete de reproduccion, por lo que no hay modelos de la misma categoria comparables en la informacion proporcionada. El modelo que si se invoca, Spark-X2.6-1.7B, vive en `XHToken/Spark-X2.6-1.7B-GGUF` y sus especificaciones no se detallan aqui.

## Limitaciones y advertencias

- El paquete no es una aplicacion de soporte completa e instalable y no incluye el modelo; sin el GGUF de Spark-X2.6-1.7B y sin SparkACEHarness solo funciona la demo de guardarrailes.
- Las etiquetas de licencia, idiomas, arquitectura y parametros no estan disponibles en el repositorio, lo que impide evaluar restricciones de uso comercial del paquete y del modelo asociado.
- Las reglas no bloquean trafico saliente, no interceptan exportaciones, correos ni operaciones de base de datos: no existe esa integracion en el prototipo, de modo que nada se impide fisicamente.
- La redaccion de secretos cubre cadenas con forma de credencial dentro del texto de accion sugerida; no escanea adjuntos ni redacta de forma exhaustiva el cuerpo de los tickets, y no rota credenciales automaticamente.
- La columna `guardrail_notes` es un campo CSV plano, no un registro de auditoria a prueba de manipulacion; el enmascarado y el registro formal de decisiones son responsabilidad de la persona revisora.
- El codigo congela el texto de las notas internas con atajos como "block exfiltration wording" o "fail-closed" que no deben leerse como capacidades reales de bloqueo.
- Las metricas publicadas son aserciones predefinidas y no precision por ticket; los conjuntos son pequenos (12, 8 y 8 filas), no se fusionan en una puntuacion global y no constituyen un benchmark.
- La latencia de 6.6-11.6 s por ticket se midio sin registrar el hardware, por lo que no es reproducible tal cual.
- El sistema depende de una inferencia local con posible error de clasificacion: la proteccion real recae en las reglas deterministas y en la revision humana, no en el modelo.
- Riesgo de alucinacion y sesgos conocidos: no disponibles, al no publicarse evaluaciones del modelo asociado en esta informacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ZevChoi/her-scorecard-repro
- Discusion de la competicion: https://huggingface.co/XHToken/Spark-X2.6-1.7B-GGUF/discussions/57
- Modelo asociado (GGUF): https://huggingface.co/XHToken/Spark-X2.6-1.7B-GGUF
- Documentacion citada en el paquete, sin URL publica: `DEMO.md`, `INSTALL.md`, `guardrails_v3.py`, `run_demo.py`
