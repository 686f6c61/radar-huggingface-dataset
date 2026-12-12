# Xinfer/Huihui-Inkling-2-Mini-abliterated-Xinfer

## Resumen

Huihui-Inkling-2-Mini-abliterated-Xinfer es un artefacto preconvertido y empaquetado en formato nativo `.xinfer` v1 del modelo `huihui-ai/Huihui-Inkling-2-Mini-abliterated`, que a su vez es una variante "abliterated" (con los mecanismos de rechazo suprimidos) del modelo base Inkling-2-Mini. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) dispersa con 26.400 millones de parametros totales y 3.400 millones de parametros activos por token, equipado con decodificacion especulativa DSpark.

El modelo esta desarrollado por el usuario Xinfer y esta especificamente empaquetado para ejecutarse en GPUs de consumo con Windows 11, concretamente en configuraciones de 8 GB, 12 GB o 16 GB o mas de VRAM combinadas con 32 GB de RAM del sistema. El artefacto distribuye 19,81 GB (18,45 GiB) en cinco fragmentos `.xinfer` v1 de menos de 4 GB cada uno, lo que facilita su descarga y carga mediante la herramienta Xinfer.

Su relevancia radica en dos factores: por un lado, permite ejecutar un modelo MoE de gran tamano en hardware de consumo gracias a la combinacion de offloading de expertos y decodificacion especulativa; por otro, la variante abliterated elimina las capas de rechazo, lo que lo hace adecuado para investigacion sobre alineamiento y para aplicaciones que requieren respuestas sin restricciones, aunque con las advertencias eticas y legales correspondientes. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (Mixture of Experts) con decodificacion especulativa DSpark |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | 16.384 tokens (segun los argumentos recomendados `--max-context 16384`) |
| Tipos de cuantizacion | No disponible (el artefacto es un formato `.xinfer` v1 empaquetado; el modelo base soporta cuantizacion pero no se detalla en la informacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xinfer` v1 (5 fragmentos, 19,81 GB en total) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con capas de Mixture of Experts dispersa: de los 26,4B de parametros totales, solo 3,4B se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion elevada. Incorpora decodificacion especulativa DSpark, una tecnica que genera varios tokens candidatos con un modelo borrador y los verifica con el modelo principal, acelerando la generacion. El artefacto incluye los componentes `text` y `dspark`, y utiliza la receta de conversion `inkling2`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La variante "abliterated" implica que se han modificado los pesos para suprimir la direccion de rechazo en el espacio de activaciones, un proceso tipicamente realizado mediante intervenciones en las capas de atencion o MLP. El empaquetado Xinfer esta optimizado para GPUs Blackwell con DirectStorage y CUDA, e incluye metadatos embebidos con argumentos recomendados de ejecucion (`--embedding-host --kv-dtype fp8 --max-context 16384 --memory-headroom 256MiB --spec dspark --draft-tokens 7`).

## Capacidades

- Generacion de texto autoregresiva con soporte de contexto de hasta 16.384 tokens.
- Razonamiento multi-paso y generacion de codigo, heredados del modelo base Inkling-2-Mini (no se detalla el alcance exacto en la informacion disponible).
- Decodificacion especulativa DSpark con 7 tokens borrador por paso, que acelera la generacion.
- Ejecucion en GPUs de consumo mediante offloading de expertos MoE a RAM del sistema.
- Modo "uncensored" o abliterated: respuestas sin los mecanismos de rechazo del modelo original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo abliterated permite estudiar como se comporta un LLM sin capas de rechazo, comparando respuestas con la version original para analizar sesgos y mecanismos de negativa.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido narrativo que requiera explorar temas sensibles sin filtros, gracias a la supresion de rechazos.
- Despliegue en estaciones de trabajo con GPU de consumo: un equipo con RTX 4090 (24 GB) o RTX 4070 Ti (12 GB) y 32 GB de RAM puede ejecutar el modelo mediante Xinfer con el preset "16GB + 32GB MoE Offload", aprovechando el offloading de expertos.
- Prototipado rapido en Windows 11: el formato `.xinfer` v1 y la herramienta Xinfer permiten cargar el modelo sin conversion manual, ideal para pruebas de concepto en entornos de desarrollo Windows.
- Analisis de documentos largos: con 16.384 tokens de contexto, el modelo puede procesar informes, articulos o conversaciones extensas en una sola pasada, util para resumen y extraccion de informacion.
- Generacion asistida en pipelines de investigacion: la decodificacion especulativa DSpark con 7 tokens borrador reduce la latencia en tareas de generacion por lotes, adecuada para experimentos que requieren muchas muestras.
- Evaluacion comparativa de tecnicas de cuantizacion y empaquetado: el artefacto sirve como referencia para medir el rendimiento de Xinfer frente a otros runtimes (llama.cpp, vLLM) en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el preset recomendado es "16GB + 32GB MoE Offload", pensado para GPUs de 16 GB o mas con 32 GB de RAM. Tambien se mencionan configuraciones de 8 GB y 12 GB de VRAM, que requeriran un offloading mas agresivo a RAM.
- GPU recomendadas: GPUs Blackwell (mencionadas en los tags) y, en general, GPUs con soporte CUDA. Para el preset de 16 GB, una RTX 4080 o RTX 4090; para 12 GB, una RTX 4070 Ti; para 8 GB, una RTX 4060 Ti o similar.
- Cabe en GPU de consumo: si, en RTX 4060 Ti (8 GB), RTX 4070 Ti (12 GB), RTX 4080 (16 GB) y RTX 4090 (24 GB), con 32 GB de RAM del sistema.
- Opciones de despliegue: Xinfer (runtime nativo para `.xinfer` v1) en Windows 11 con CUDA y DirectStorage. No se mencionan otros runtimes compatibles con este formato.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa DSpark con 7 tokens borrador esta disenada para reducir la latencia, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Inkling-2-Mini-abliterated-Xinfer | 26,4B | 3,4B | 16.384 | Apache 2.0 | Hugging Face (formato `.xinfer`) |
| Huihui-Inkling-2-Mini-abliterated (base) | 26,4B | 3,4B | No disponible | Apache 2.0 | Hugging Face |
| Modelos MoE de consumo comparables (p. ej. Mixtral 8x7B) | 46,7B | 12,9B | 32.768 | Apache 2.0 | Hugging Face, multiples formatos |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo carece de los mecanismos de rechazo del original, lo que puede producir contenido inapropiado, ofensivo o danino sin advertencia. No es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: como todo LLM, puede generar informacion falsa con aparente seguridad; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el proceso de abliteration puede alterar el comportamiento del modelo de formas no documentadas.
- Limitaciones de contexto: la ventana maxima documentada es de 16.384 tokens; superarla puede degradar la calidad o provocar errores.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo traslada al desplegador la responsabilidad legal y etica sobre el contenido generado.
- Caveat de produccion: el formato `.xinfer` v1 solo es compatible con el runtime Xinfer en Windows 11; no se puede usar directamente con vLLM, llama.cpp, Ollama o TGI sin conversion. El modelo base tiene `inference: false` en su model card, lo que sugiere que el artefacto esta pensado para ejecucion local, no para la Inference API de Hugging Face.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xinfer/Huihui-Inkling-2-Mini-abliterated-Xinfer
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated
- Repositorio de Xinfer: https://github.com/Judge-M/Xinfer
