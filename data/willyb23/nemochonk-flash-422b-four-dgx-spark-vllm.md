# willyb23/NemoChonk-Flash-422B-four-DGX-Spark-vLLM

## Resumen

NemoChonk-Flash-422B-four-DGX-Spark-vLLM es una receta de despliegue publicada por el usuario willyb23 que permite servir el modelo multimodal Mistral 5 Flash 422B-A24B Preview (denominado internamente por Mistral como NemoChonk Flash) sobre un clúster de cuatro DGX Spark (arquitectura GB10, `sm_121`) conectados mediante red RoCE. No contiene pesos: incluye un Dockerfile con vLLM nightly parcheado, scripts de arranque por rango, parches a cinco pull requests de vLLM y un conjunto de pruebas de rendimiento, precisión y red.

El problema que resuelve es el rendimiento en inferencia distribuida sobre hardware de consumo/estación: con la conversión a MXFP8 de las capas que Mistral entrega en BF16, una copia NVFP4 de la capa de salida para decodificación especulativa y un all-reduce directo por RDMA en lugar de NCCL, la receta eleva el throughput de 26 a 43–44 tok/s en una petición de código y de 72 a 87–88 tok/s en cuatro peticiones concurrentes, manteniendo precisión casi idéntica en GSM8K (97,42 % frente a 97,65 %) y MMLU-Pro (87,67 % frente a 87,17 %). La ventana de contexto se configura en 1.048.576 tokens.

Es relevante ahora porque demuestra que un modelo mixto de 422B parámetros totales con 24B activos y modalidad imagen-texto puede servirse a velocidad útil sobre cuatro nodos GB10 con 26–30 GB de memoria libre por nodo, algo que hasta hace poco requería GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixto con mezcla de expertos (MoE) y capas de atención lineal; inferencia multimodal imagen-texto |
| Parametros totales | 422B (A24B según el nombre del modelo base) |
| Parametros activos | 24B |
| Longitud de contexto | 1.048.576 tokens (configurada en la receta) |
| Tipos de cuantizacion | MXFP8 para capas BF16 convertidas en carga; NVFP4 para la copia de la capa de salida usada en decodificación especulativa; MXFP4 citado en las etiquetas |
| Idiomas soportados | No disponible |
| Licencia | Receta y parches: Apache-2.0. Modelo base: Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Safetensors descargados desde el repositorio `mistralai/NemoChonk-Flash-422B-A24B-Preview` (258 GB), servidos con vLLM |
| Libreria de inferencia | vLLM nightly (fijado por digest) con parches |
| Hardware objetivo | Cuatro nodos DGX Spark (GB10, `sm_121`) con un puerto ConnectX-7 cada uno en red RoCE |
| Modo de paralelismo | Reparto por rangos (rank 0–3), all-reduce por RDMA directo |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-18 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 422B parámetros totales y 24B activos, con capas de atención lineal que en esta receta también se convierten a MXFP8. Mistral publica las capas equivalentes del modelo Nano en MXFP8, pero las de Flash en BF16; la receta deriva la regla de escalas de 8 bits a partir del checkpoint de Nano, reproduciendo los 40,8 millones de escalas, y aplica esa regla a las capas BF16 de Flash en el momento de la carga. Para preservar la precisión original basta con eliminar las variables `VLLM_ML5_TRUNK` y `VLLM_ML5_GDP` del script `start-rank.sh`.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La innovación destacable de la receta es de infraestructura, no de entrenamiento: en cada capa los cuatro nodos suman sus resultados, y para las sumas pequeñas de una petición el camino RDMA tarda 22 µs frente a los 65 µs de una llamada NCCL; además se habilita decodificación especulativa con una copia NVFP4 de la capa de salida como modelo borrador y se exponen los niveles de razonamiento `medium`, `xhigh`, `minimal` y `none` para agentes de código.

## Capacidades

- Generación de texto y de código, con un rendimiento medido de 43–44 tok/s en una petición de código y 179 tok/s agregados con 16 peticiones concurrentes.
- Razonamiento y matemáticas: GSM8K al 97,42 % y MMLU-Pro al 87,67 % en la configuración de la receta.
- Modalidad imagen-texto (pipeline `image-text-to-text`), con soporte de imágenes en las peticiones comprobado en las pruebas.
- Tool calling y salida conforme a JSON schema, verificados como funcionales en la receta.
- Streaming de respuestas.
- Niveles de razonamiento configurables por petición: `minimal`, `none`, `medium` y `xhigh`.
- Recuperación en contexto largo: ventana de 1.048.576 tokens, con 24 de 24 aciertos en pruebas de búsqueda sobre prompts de hasta 163.000 tokens.
- Decodificación especulativa activada mediante una copia NVFP4 de la capa de salida.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código para agentes autónomos: la receta expone `medium`, `xhigh`, `minimal` y `none` como niveles de razonamiento y soporta tool calling, de modo que un agente puede lanzar peticiones con esfuerzo de razonamiento variable según la tarea y mantener 43–44 tok/s por petición.
- Atención al cliente con contexto largo: la ventana de más de un millón de tokens permite incluir historiales extensos, documentación de producto y bases de conocimiento sin trocear, con streaming activado para respuestas percibidas como inmediatas.
- Procesamiento de documentos con imágenes: al ser un modelo `image-text-to-text`, puede recibir capturas, formularios o páginas escaneadas junto con la pregunta en texto, integrándose en pipelines de extracción de datos.
- Generación de código en producción con salida estructurada: el soporte de JSON schema y tool calling permite que el modelo rellene contratos de API o invoque herramientas internas desde un servicio vLLM expuesto por HTTP con health check en el puerto 8000.
- Análisis de repositorios completos: con prompts que pueden superar los 160.000 tokens (probados con 24/24 aciertos en recuperación), es viable resumir o auditar árboles de código extensos en una sola pasada.
- Batch offline de alta concurrencia: con 16 peticiones concurrentes se alcanzan 179 tok/s agregados en código y 93–98 tok/s con cuatro peticiones de prosa, útil para tareas de generación masiva en cola.
- Laboratorio de investigación en cuantización: la receta incluye scripts de pruebas de velocidad, precisión y red, y permite comparar precisiones entre BF16, MXFP8 y NVFP4 con el mismo checkpoint.

## Benchmarks y rendimiento

Datos medidos el 2026-12-18 por el autor sobre cuatro DGX Spark. "Antes" es el mismo checkpoint e imagen con las conversiones, el camino RDMA y la copia del borrador desactivados.

| Metrica | Antes | Receta |
|---|---|---|
| Una petición de código | 26 tok/s | 43–44 tok/s |
| Una petición de prosa | 24 tok/s | 39–42 tok/s |
| 4 peticiones de código (total) | 72 tok/s | 87–88 tok/s |
| 4 peticiones de prosa (total) | 64 tok/s | 93–98 tok/s |
| 16 peticiones de código (total) | No disponible | 179 tok/s |
| GSM8K (1.319) | 97,65 % (precisión de Mistral) | 97,42 % |
| MMLU-Pro (600) | 87,17 % (precisión de Mistral) | 87,67 % |
| Búsquedas en contexto largo (prompt de 163.000 tokens) | No disponible | 24/24 correctas |

Desglose del origen de la mejora en velocidad (una petición de código):

| Version | tok/s |
|---|---|
| Antes | 26 |
| Capas BF16 en MXFP8 convertidas en carga + copia NVFP4 de la capa de salida para drafting | 32 |
| Sumas entre nodos por RDMA directo + atención lineal también en MXFP8 | 44 |

## Requisitos de hardware

- Cuatro nodos DGX Spark (GB10, `sm_121`) con un puerto ConnectX-7 por nodo en la misma red RoCE. El autor indica que un puerto por nodo es suficiente.
- Los pesos del modelo base ocupan 258 GB, descargados desde `mistralai/NemoChonk-Flash-422B-A24B-Preview` en la revisión `418b84aa0a1f4c912fe220f544f515a44b259389`; se puede servir desde un montaje NFS de solo lectura.
- Tras el arranque quedan 26–30 GB de memoria libre en cada Spark para el modelo en ejecución.
- No cabe en una GPU consumer aislada ni en dos RTX PRO 6000: para esa categoría el autor remite a su receta de Nano.
- Despliegue: vLLM nightly fijado por digest dentro de la imagen Docker de la receta, con cuatro rangos (`rank 0` a `rank 3`), arrancando el 3, el 2 y el 1 antes que el 0.
- Ventana de contexto configurada en 1.048.576 tokens; los prompts muy largos mantienen los cuatro equipos a plena carga durante minutos y conviene vigilar la temperatura.
- Tiempo de disponibilidad: aproximadamente 9 minutos hasta que el health check en `http://<NODE0_IP>:8000/health` responde listo.
- `start-rank.sh` lanza un guardián de memoria que detiene el motor antes de que el nodo se quede sin memoria, ya que en un Spark CPU y GPU comparten memoria.
- Ejecutar `./cool.sh` una vez por nodo tras el arranque mueve los hilos auxiliares en espera a los núcleos eficientes: con él, el chip del nodo 0 alcanzó un pico de 74 °C con 16 peticiones; sin él, llegó a 89 °C con cuatro.
- Latencia del all-reduce por RDMA: 22 µs por suma frente a 65 µs con NCCL.
- Parámetros de muestreo recomendados por Mistral: `temperature 1.0`, `top_p 1.0`, `min_p 0.005`.

## Comparativa con modelos similares

| Modelo / receta | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-four-DGX-Spark-vLLM (esta receta) | 422B totales, 24B activos | 1.048.576 tokens | 43–44 tok/s en código con 4 DGX Spark; GSM8K 97,42 %; MMLU-Pro 87,67 % | Apache-2.0 (receta); licencia Mistral 5 Open-Weight (modelo) | Hugging Face, 0 descargas, 1 like |
| NemoChonk Flash 422B-A24B Preview (modelo base de Mistral) | 422B totales, 24B activos | No disponible | GSM8K 97,65 % y MMLU-Pro 87,17 % en precisión de Mistral; 26 tok/s en la misma configuración sin optimizaciones | Mistral 5 Ecosystem Open-Weight License | Hugging Face, publicado por Mistral |
| Receta Nano de willyb23 (Mistral 5 Nano 95B) | No disponible en esta información | No disponible | No disponible | Apache-2.0 (receta) | Hugging Face; orientada a una o dos RTX PRO 6000 |
| Receta de tonyd2wild para 4x DGX Spark | No disponible | No disponible | Precedente del uso de capas de 8 bits y all-reduce RDMA que inspira esta receta; cifras no detalladas | No disponible | GitHub |

## Limitaciones y advertencias

- La receta no contiene pesos: es un Dockerfile, parches, scripts y tests que hay que compilar y configurar con las direcciones IP, la interfaz de red y los dispositivos RDMA del clúster en `cluster.env`.
- La licencia del software de la receta es Apache-2.0, pero el modelo está bajo la Mistral 5 Ecosystem Open-Weight License: las condiciones de uso comercial vienen determinadas por esa licencia, no por la de la receta. No se detallan sus restricciones en la información disponible.
- El repositorio tiene 0 descargas y 1 like, está creado el 2026-12-18 y no está afiliado a Mistral ni a NVIDIA. Es una receta de terceros, no una publicación oficial.
- La conversión a MXFP8 de las capas BF16 es una aproximación derivada de las escalas de 8 bits del modelo Nano (40,8 millones de escalas reproducidas) y no una conversión publicada por Mistral; la precisión se degrada ligeramente en GSM8K (de 97,65 % a 97,42 %) y mejora ligeramente en MMLU-Pro (de 87,17 % a 87,67 %) en la muestra evaluada.
- Las mediciones son de un único operador sobre su propio clúster, con 600 preguntas de MMLU-Pro y 1.319 de GSM8K; no hay evaluación independiente ni datos de otros conjuntos.
- Los prompts muy largos, cerca del límite de un millón de tokens, mantienen los cuatro equipos a plena carga durante minutos y pueden provocar problemas térmicos; el autor recomienda vigilar la temperatura.
- Riesgo de alucinación, sesgos lingüísticos y culturales: no hay información proporcionada sobre evaluaciones de seguridad, sesgo o idiomas soportados.
- Sin el guardián de memoria del motor, un nodo que agote la memoria compartida entre CPU y GPU deja de responder.
- La imagen se apoya en vLLM nightly fijado por digest y en cinco parches, varios de ellos pull requests aún no fusionados; las actualizaciones de vLLM pueden romper la compatibilidad.
- La compatibilidad de hardware está limitada a `sm_121` (DGX Spark / GB10) con red RoCE y RDMA; no se documenta su funcionamiento en otras GPUs.

## Enlaces

- Repositorio de la receta en Hugging Face: https://huggingface.co/willyb23/NemoChonk-Flash-422B-four-DGX-Spark-vLLM
- Modelo base (Mistral 5 Flash 422B-A24B Preview / NemoChonk Flash): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia del modelo: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Receta de willyb23 para Mistral 5 Nano 95B: https://huggingface.co/willyb23/Mistral-5-Nano-95B
- Análisis del autor con la metodología paso a paso: https://willboyden.github.io/portfolio/ai-engineering/local-recipes/nemochonk-flash-422b-four-gb10/
- Repositorio de tonyd2wild: https://github.com/tonyd2wild/Mistral5-NemoChonk-Flash-4x-DGX-Spark
- vLLM PR 75326: https://github.com/vllm-project/vllm/pull/75326
- vLLM PR 75384: https://github.com/vllm-project/vllm/pull/75384
- vLLM PR 75378: https://github.com/vllm-project/vllm/pull/75378
- vLLM PR 63161: https://github.com/vllm-project/vllm/pull/63161
