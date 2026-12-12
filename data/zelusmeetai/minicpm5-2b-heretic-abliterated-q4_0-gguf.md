# zelusmeetai/MiniCPM5-2B-heretic-abliterated-Q4_0-GGUF

## Resumen

MiniCPM5-2B-heretic-abliterated-Q4_0-GGUF es una cuantizacion pura en Q4_0 del modelo MiniCPM5-2B en su variante "heretic-abliterated", publicada por el usuario zelusmeetai en Hugging Face. Se trata de una conversion de pesos a formato GGUF para su uso con llama.cpp, partiendo del fichero Q8_0 publicado por Abiray. El modelo base es un MiniCPM5 de 2B parametros (2.516.756.480 parametros totales) derivado de la familia MiniCPM, y la variante "heretic-abliterated" implica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo ante ciertas peticiones.

La relevancia de esta publicacion es fundamentalmente tecnica: el autor justifica la cuantizacion pura en Q4_0 porque el backend Qualcomm Hexagon (NPU) de llama.cpp y su test de autocomprobacion en GPU requieren bloques de pesos homogeneos en Q4_0, mientras que los GGUF publicados previamente mezclan otros tipos de cuantizacion. Por tanto, no aporta un modelo nuevo en cuanto a capacidades, sino un artefacto de despliegue orientado a inferencia en dispositivo (on-device) y a hardware con requisitos estrictos de formato.

El repositorio tiene un tamano de 1,4 GB y un unico fichero de pesos de 1.421.421.472 bytes. No se dispone de informacion sobre el pipeline, los idiomas soportados ni resultados de evaluacion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5 de 2B; arquitectura concreta no especificada) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 pura (todos los bloques de pesos en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `MiniCPM5-2B-heretic-abliterated-Q4_0.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El modelo deriva de la familia MiniCPM5 (2B parametros) y ha pasado por una variante "heretic-abliterated", que tipicamente consiste en la ablacion de direcciones en el espacio de activaciones para eliminar el comportamiento de rechazo aprendido durante el alineamiento. No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

Respecto al proceso de cuantizacion, si esta documentado con precision: se partio del fichero `MiniCPM5-2B-heretic-abliterated-Q8_0.gguf` del repositorio Abiray/MiniCPM5-2B-heretic-abliterated-GGUF (commit `c153cc60bed0471d7d26feb02f999a887851a81b`, SHA-256 `2bd4589f27e7f1f7efe0220d5348c39775744973efcbd909989e31f82d7f8efd`) y se aplico `llama-quantize` de llama.cpp release b13042 con los flags `--allow-requantize --pure` y tipo Q4_0. El resultado es un GGUF con todos los bloques de pesos en Q4_0, sin mezcla de tipos, requisito del backend Hexagon de llama.cpp.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el pipeline asociado indican uso en dialogos multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante APIs compatibles con el formato de endpoints habitual.
- Inferencia on-device: disenado para ejecutarse en dispositivos con recursos limitados, incluido hardware Qualcomm con NPU Hexagon.
- Ejecucion con llama.cpp: compatible con el ecosistema llama.cpp (CLI, servidor, bindings).
- Reduccion de rechazos: la variante "abliterated" busca disminuir las negativas del modelo ante peticiones que el alineamiento original rechazaria.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Inferencia en dispositivo movil o embebido: el formato Q4_0 puro y el tamano de 1,4 GB permiten ejecutar el modelo en telefonos o placas con NPU Qualcomm Hexagon mediante el backend de llama.cpp, algo inviable con cuantizaciones mixtas.
- Prototipado de asistentes conversacionales locales: al ser un modelo de 2B en GGUF, se puede desplegar en un portatil sin GPU dedicada para probar flujos de chat sin depender de la nube.
- Pruebas de autocomprobacion en GPU: el autor menciona que su test de GPU requiere Q4_0 puro, por lo que este artefacto sirve como referencia para validar pipelines de inferencia en hardware grafico.
- Investigacion sobre alineamiento y rechazo: la variante abliterated permite estudiar como cambia el comportamiento del modelo al eliminar direcciones de rechazo, comparandolo con el modelo original.
- Generacion de texto de bajo coste en produccion: para tareas de resumen, clasificacion o redaccion simple donde un modelo de 2B es suficiente y el coste por token importa.
- Despliegue en entornos sin conectividad: al ser un fichero local de 1,4 GB, se puede distribuir con la aplicacion y ejecutar offline en dispositivos de campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2 GB para el fichero de pesos (1,42 GB) mas overhead de contexto y buffers de llama.cpp; en la practica, entre 2 y 3 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas consumer como RTX 3050, RTX 4060 o superiores son suficientes. En el extremo alto, A100 o H100 no aportan ventaja por el reducido tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (previa importacion del GGUF), bindings de llama.cpp; el backend Hexagon permite ejecucion en NPU Qualcomm.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. Para un modelo de 2B en Q4_0 se espera un throughput alto en GPU consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-heretic-abliterated-Q4_0 (este) | 2,52 B | no disponible | Q4_0 pura | apache-2.0 | Hugging Face |
| Abiray/MiniCPM5-2B-heretic-abliterated-GGUF (origen Q8_0) | 2,52 B | no disponible | Q8_0 y mixtas | apache-2.0 | Hugging Face |
| Modelos MiniCPM5-2B originales | ~2 B | no disponible | varias | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "abliterated" reduce los rechazos del modelo, lo que puede aumentar la probabilidad de generar contenido inapropiado, ofensivo o factualmente erroneo; requiere filtros adicionales en produccion.
- Riesgo de alucinacion inherente a modelos de 2B parametros; no es adecuado para tareas que exijan alta fidelidad factual sin verificacion.
- La cuantizacion Q4_0 introduce perdida de precision respecto al Q8_0 de origen; puede degradar tareas sensibles a matices, como razonamiento matematico o codigo.
- No se dispone de informacion sobre idiomas soportados; el rendimiento en castellano no esta verificado.
- El repositorio declara Apache-2.0, pero el autor senala que el repositorio de origen no incluye fichero LICENSE; conviene verificar la cadena de licencias antes de uso comercial.
- El modelo base es una modificacion no oficial de MiniCPM5; no hay garantia de soporte ni de mantenimiento por parte de los autores originales.
- No se han publicado benchmarks; no se puede evaluar su calidad frente a alternativas con datos objetivos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/zelusmeetai/MiniCPM5-2B-heretic-abliterated-Q4_0-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Abiray/MiniCPM5-2B-heretic-abliterated-GGUF
- llama.cpp (herramienta de cuantizacion): https://github.com/ggml-org/llama.cpp
