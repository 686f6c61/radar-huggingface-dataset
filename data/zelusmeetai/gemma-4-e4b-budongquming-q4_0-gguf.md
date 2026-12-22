# zelusmeetai/gemma-4-E4B-buDongQuMing-Q4_0-GGUF

## Resumen

`zelusmeetai/gemma-4-E4B-buDongQuMing-Q4_0-GGUF` es una cuantizacion GGUF en formato Q4_0 puro del modelo `coder3101/gemma-4-E4B-it-qat-q4_0-unquantized-heretic`, una variante de Gemma 4 E4B (familia Gemma 4 de Google, version instruct y con QAT). El autor de la ficha, zelusmeetai, no entrena ni modifica pesos: genera un unico fichero GGUF de 4,3 GB en el que todos los bloques de pesos estan en Q4_0, con el tensor `per_layer_model_proj.weight` mantenido en BF16.

La motivacion declarada es tecnica: el backend Qualcomm Hexagon (NPU) de llama.cpp y las pruebas de autoverificacion en GPU requieren pesos por bloques en Q4_0, y los GGUF publicados mezclan otros tipos de cuantizacion. Este repositorio ofrece una alternativa homogenea Q4_0 para despliegue on-device y ejecucion en llama.cpp.

Por su tamano (4,3 GB en disco, 7.463.013.674 parametros en metadatos del Hub) y su licencia Apache-2.0, esta pensado para inferencia local en hardware modesto, incluidos dispositivos con NPU Qualcomm, y no para servidores de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 4 E4B; transformer segun la familia, no detallado en la ficha) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (bloques Q4_0; `per_layer_model_proj.weight` en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico `gemma-4-E4B-it-heretic-QAT-Q4_0.gguf`, 4.255.274.784 bytes) |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID en Hugging Face | zelusmeetai/gemma-4-E4B-buDongQuMing-Q4_0-GGUF |
| Modelo base | coder3101/gemma-4-E4B-it-qat-q4_0-unquantized-heretic |
| Relacion con el base | quantized |
| Libreria | gguf |
| Tamano del repo | 4,3 GB |
| Descargas | 474 |
| Likes | 0 |
| Creado | 2026-12-18 |
| Actualizado | 2026-12-18 |
| SHA-256 del GGUF | `bd8df75e356f7392c2d1dffd5309ab57a4c19706ccda773f65aee096151f8c07` |

## Arquitectura y entrenamiento

No hay informacion en la ficha sobre la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion, si emplea atencion lineal o decodificacion especulativa). La model card solo indica que el modelo procede de la familia Gemma 4 E4B en su variante instruct y con cuantizacion consciente del entrenamiento (QAT), y que el checkpoint intermedio empleado es la variante "heretic" publicada por coder3101, que a su vez parte de un QAT Q4_0 sin cuantizar.

El proceso de generacion de este GGUF esta documentado con precision en la model card:

- Origen: `gemma-4-E4B-it-heretic-QAT-UD-Q4_K_XL.gguf` del repositorio `buDongQuMing/gemma-4-E4B-it-heretic-QAT-GGUF`, en el commit `5b15f41bcbfbd60ba41245d85243efd8976600c5` (SHA-256 `063b60c663f52221172f1b7c1a3d929c423134bef16b3f61fae3c64bc7ff0c30`).
- Herramienta: `llama-quantize` de llama.cpp, release b13368.
- Comando: `llama-quantize --allow-requantize --pure gemma-4-E4B-it-heretic-QAT-UD-Q4_K_XL.gguf gemma-4-E4B-it-heretic-QAT-Q4_0.gguf Q4_0`.
- Excepcion de precision: el tensor `per_layer_model_proj.weight` se mantiene en BF16 porque llama.cpp no cuantiza ese tensor en la serie Gemma 4 E; el resto de bloques de pesos quedan en Q4_0.

No se documentan datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional: los tags del repositorio incluyen `conversational`, y el modelo base es la variante instruct (sufijo `-it`).
- Cuantizacion consciente del entrenamiento (QAT): el modelo base se entreno con QAT a Q4_0, lo que en principio reduce la degradacion frente a una cuantizacion post-entrenamiento.
- Ejecucion on-device: disenado para llama.cpp, con soporte del backend Qualcomm Hexagon (NPU) y pruebas de autoverificacion en GPU, segun la model card.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el repo esta adaptado para su uso en endpoints compatibles.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes, modo thinking, audio o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles y equipos de sobremesa: el fichero GGUF de 4,3 GB cabe en memoria de una GPU consumer de gama media-alta o en RAM de sistema, y se ejecuta con llama.cpp sin necesidad de servidor.
- Despliegue en dispositivos con NPU Qualcomm: el formato Q4_0 puro es el que exige el backend Hexagon de llama.cpp, por lo que este repo es la variante indicada para Snapdragon con aceleracion NPU.
- Pruebas de autoverificacion en GPU: segun la model card, el autor lo genera para sus propias pruebas de GPU que requieren bloques Q4_0 homogeneos.
- Chat conversacional offline: con el tag `conversational` y el origen instruct, puede usarse como asistente de texto local sin conexion, integrado en aplicaciones de escritorio o moviles.
- Integracion en pipelines de llama.cpp: al ser un GGUF estandar de llama.cpp, puede cargarse con `llama-cli`, `llama-server` o librerias que envuelvan llama.cpp (por ejemplo bindings de Python) para pruebas de calidad de cuantizacion.
- Comparativa de cuantizaciones: util como referencia Q4_0 pura frente a los GGUF mixtos (Q4_K_XL, UD) publicados por otros autores, para medir el impacto de la cuantizacion homogenea en calidad y velocidad.
- Prototipado de endpoints compatibles: el tag `endpoints_compatible` permite usar el modelo en infraestructuras de endpoints que acepten GGUF, para evaluar respuestas antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB para los pesos en Q4_0, mas la memoria de contexto y buffers de llama.cpp (no cuantificada en la informacion disponible).
- GPU recomendadas: no disponibles en la informacion. Por tamano, el modelo es apto para GPU consumer con 6-8 GB de VRAM o mas, y para aceleracion NPU Qualcomm Hexagon via llama.cpp.
- Cabe en GPU consumer: si, por el tamano del fichero (4,3 GB) y el rango de VRAM habitual de tarjetas de gama media; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (herramienta de referencia del repo, release b13368), backend Qualcomm Hexagon (NPU), y cualquier runtime que consuma GGUF; no se confirma soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/gemma-4-E4B-buDongQuMing-Q4_0-GGUF (este) | 7.463.013.674 (metadatos) | no disponible | GGUF Q4_0 puro | Apache-2.0 | Cuantizacion homogenea Q4_0 para NPU Hexagon y pruebas GPU |
| buDongQuMing/gemma-4-E4B-it-heretic-QAT-GGUF | no disponible | no disponible | GGUF (Q4_K_XL, UD) | no disponible en la informacion | Fuente directa del GGUF de este repo; cuantizacion mixta |
| coder3101/gemma-4-E4B-it-qat-q4_0-unquantized-heretic | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo base del repo; QAT Q4_0 sin cuantizar |

## Limitaciones y advertencias

- El autor no entrena el modelo: solo recuantiza un GGUF existente con `llama-quantize --allow-requantize --pure Q4_0`. Cualquier sesgo o limitacion del modelo base (Gemma 4 E4B instruct, variante "heretic") se hereda.
- La variante "heretic" del modelo base sugiere que se ha aplicado algun procedimiento de eliminacion o reduccion de rechazos; no se documenta en la informacion disponible que implicaciones de seguridad tiene, por lo que conviene evaluarla antes de uso en produccion.
- La cuantizacion Q4_0 pura es mas agresiva que Q4_K_XL o esquemas mixtos; puede degradar calidad respecto al modelo sin cuantizar, aunque el origen QAT mitiga parcialmente el efecto.
- El tensor `per_layer_model_proj.weight` permanece en BF16, por lo que no todo el fichero es Q4_0 estricto.
- No hay informacion sobre idiomas soportados, longitud de contexto, sesgos conocidos ni riesgo de alucinacion en la ficha.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse que el modelo base y el checkpoint intermedio mantienen la misma licencia; en la informacion disponible solo se confirma Apache-2.0 para este repo y para el modelo base declarado.
- El repositorio tiene 474 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni evaluaciones independientes publicadas.
- No se documentan requisitos de hardware ni rendimiento medido, por lo que las estimaciones de despliegue deben validarse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/gemma-4-E4B-buDongQuMing-Q4_0-GGUF
- Modelo base: https://huggingface.co/coder3101/gemma-4-E4B-it-qat-q4_0-unquantized-heretic
- GGUF fuente: https://huggingface.co/buDongQuMing/gemma-4-E4B-it-heretic-QAT-GGUF
- Commit del GGUF fuente: `5b15f41bcbfbd60ba41245d85243efd8976600c5`
- Texto canonico de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp (herramienta `llama-quantize`, release b13368): no se proporciona URL en la informacion disponible.
