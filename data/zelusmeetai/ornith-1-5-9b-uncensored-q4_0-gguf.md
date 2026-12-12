# zelusmeetai/Ornith-1.5-9B-uncensored-Q4_0-GGUF

## Resumen

Ornith-1.5-9B-uncensored-Q4_0-GGUF es una cuantizacion GGUF en formato Q4_0 puro del modelo junafinity/Ornith-1.5-9B-uncensored, publicada por el usuario zelusmeetai. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos orientada a un caso de uso muy concreto: el backend Qualcomm Hexagon (NPU) de llama.cpp y las pruebas de auto-verificacion en GPU exigen bloques de pesos exclusivamente en Q4_0, y los GGUF publicados previamente mezclaban otros tipos de cuantizacion en algunos tensores.

El modelo base cuenta con 8.953.803.264 parametros (aproximadamente 9B), lo que lo situa en la gama de modelos densos de tamano medio aptos para inferencia en dispositivo. La cuantizacion Q4_0 reduce el peso del fichero a unos 5,05 GB, un tamano manejable para hardware de consumo y para despliegues on-device.

La relevancia de esta publicacion es fundamentalmente practica: ofrece un artefacto reproducible (con hash SHA-256 documentado y comando de cuantizacion explicito) para quienes necesitan ejecutar el modelo en NPU Hexagon o validar pipelines de inferencia que requieren coherencia total en el tipo de bloque Q4_0. La licencia declarada es Apache-2.0, aunque con matices que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, sin detalle en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base declarado MIT segun su model card) |
| Formato de pesos | GGUF (fichero Ornith-1.5-9B-uncensored-Q4_0.gguf, 5.051.131.040 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el numero de parametros (8,95B) y el ecosistema en el que se publica (llama.cpp, GGUF), se trata de un modelo denso de tipo transformer, pero no se confirma en la informacion disponible. Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion: se partio del fichero Ornith-1.5-9B-uncensored.Q8_0.gguf publicado por mradermacher (commit 6fd9d4f96fc8efe5032032a2635898f744903d01, SHA-256 05e0878744b36b7c55385ecb8aaf47bddf0b43f720dbfac5c79e489c02abca8f) y se aplico llama-quantize de la release b13042 de llama.cpp con los flags --allow-requantize y --pure, forzando que todos los bloques de pesos queden en Q4_0. El resultado tiene SHA-256 4f46bc281a86381256d99d3bc5529f13af0c553aa64458e4e2ba8c36f9a4958a. La innovacion tecnica, por tanto, no esta en el modelo sino en la garantia de pureza del formato de cuantizacion, requisito del backend Hexagon y de las pruebas de auto-verificacion en GPU.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica que el modelo esta orientado a dialogos multi-turno.
- Ejecucion local on-device: el tag "on-device" y la cuantizacion Q4_0 apuntan a despliegues en hardware de consumo o integrado.
- Compatibilidad con llama.cpp: al ser un GGUF, se ejecuta con el runtime de llama.cpp y sus derivados.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere integracion con APIs compatibles con el formato de inferencia estandar.
- Backend NPU Hexagon: disenado para aprovechar el backend Qualcomm Hexagon de llama.cpp.
- Modo "uncensored": el nombre indica que el modelo base ha sido ajustado para reducir rechazos de contenido, aunque no se detalla el metodo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos con NPU Qualcomm Hexagon: el modelo esta pensado para ejecutarse en el backend Hexagon de llama.cpp, que requiere bloques Q4_0 puros; se usaria para asistentes locales en moviles, portatiles ARM o dispositivos embebidos con esa NPU.
- Validacion de pipelines de cuantizacion: gracias al hash SHA-256 documentado y al comando exacto de generacion, sirve como artefacto de referencia reproducible en pruebas de regresion de herramientas de cuantizacion.
- Asistentes conversacionales locales: con 5 GB de peso y formato Q4_0, puede desplegarse en equipos de consumo para dialogos sin conexion, reduciendo la dependencia de servicios en la nube.
- Prototipado rapido con llama.cpp: al ser un unico fichero GGUF, se integra en scripts y demos basados en llama.cpp sin pasos de conversion adicionales.
- Pruebas de auto-verificacion en GPU: el autor menciona que su self-test en GPU necesita Q4_0, por lo que el modelo se usaria como entrada estandar en esas pruebas de validacion de kernels.
- Despliegues con requisitos de huella de memoria estricta: los 5,05 GB del fichero permiten ejecutar un modelo de 9B en entornos donde una cuantizacion mayor no cabria, a costa de cierta perdida de calidad frente a Q8_0.
- Experimentacion con modelos "uncensored" en entornos controlados: util para investigadores que estudian el comportamiento de modelos con filtros reducidos, siempre dentro de marcos de uso responsable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones de perplejidad entre cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,05 GB solo para los pesos en Q4_0; con overhead de contexto y KV cache, el consumo real depende de la longitud de contexto configurada (no disponible).
- GPU recomendadas: no se especifican en la informacion; por tamano, cabe en GPUs de consumo con 8 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) para contextos moderados.
- Opciones de despliegue: llama.cpp (runtime de referencia), backend Qualcomm Hexagon (NPU), y cualquier herramienta que consuma GGUF compatible con Q4_0.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-uncensored-Q4_0-GGUF (este) | 8,95B | no disponible | Q4_0 puro | Apache-2.0 | GGUF en HF |
| Ornith-1.5-9B-uncensored (base, junafinity) | 8,95B | no disponible | pesos originales | MIT segun model card | HF |
| Ornith-1.5-9B-uncensored-GGUF (mradermacher) | 8,95B | no disponible | Q8_0 y otras | segun modelo base | GGUF en HF |

La comparativa con modelos de otros autores no puede realizarse con rigor porque no se dispone de datos de rendimiento ni de contexto del modelo base. La diferencia principal frente a las alternativas de la misma familia es la pureza Q4_0, que este repo garantiza y los demas no.

## Limitaciones y advertencias

- Modelo "uncensored": el ajuste para reducir rechazos implica mayor riesgo de generar contenido inapropiado, ofensivo o danino; requiere filtros y supervision en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser una cuantizacion Q4_0, la perdida de precision frente a Q8_0 o pesos originales puede incrementar errores en tareas sensibles.
- Perdida de calidad por cuantizacion: Q4_0 es una cuantizacion agresiva; no hay datos de perplejidad que cuantifiquen el deterioro respecto al modelo base.
- Ambiguedad de licencia: el repo declara Apache-2.0, pero la model card del modelo base declara MIT y el autor senala que el repositorio fuente no incluye fichero LICENSE; conviene verificar la cadena de licencias antes de uso comercial.
- Idiomas y contexto desconocidos: sin datos sobre cobertura linguistica ni longitud de contexto, no es posible garantizar su idoneidad para casos multilingues o de contexto largo.
- Sin adopcion verificable: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.
- Fecha de publicacion futura (2026-12-12): conviene tratar los metadatos con cautela.
- Dependencia de version de llama.cpp: la cuantizacion se genero con la release b13042; versiones distintas del runtime pueden comportarse de forma diferente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Ornith-1.5-9B-uncensored-Q4_0-GGUF
- Modelo base: https://huggingface.co/junafinity/Ornith-1.5-9B-uncensored
- GGUF de origen (mradermacher): https://huggingface.co/mradermacher/Ornith-1.5-9B-uncensored-GGUF
- llama.cpp (herramienta de cuantizacion): no se proporciona enlace directo en la informacion disponible
