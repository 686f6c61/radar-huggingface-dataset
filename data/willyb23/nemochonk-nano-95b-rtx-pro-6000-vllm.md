# willyb23/NemoChonk-Nano-95B-RTX-PRO-6000-vLLM

## Resumen

Receta de despliegue en vLLM para Mistral 5 Nano 95B-A7B Preview (repositorio `mistralai/NemoChonk-Nano-95B-A7B-Preview`), publicada por el usuario willyb23. No contiene pesos propios: solo incluye un Dockerfile, un fichero `config.yaml` y un conjunto de parches sobre vLLM nightly para acelerar la inferencia del modelo en tarjetas Blackwell de estación de trabajo (`sm_120`), en concreto la RTX PRO 6000 en sus variantes Workstation Edition y Max-Q.

El problema que resuelve es de rendimiento en un solo equipo: con la receta base de vLLM el modelo rinde 107-109 tok/s con una petición de código en la Workstation Edition; con esta receta alcanza 208-210 tok/s, aproximadamente el doble. Todas las mejoras son de kernel, cuantización en tiempo de carga y ajustes de decodificación especulativa, más un parche que permite niveles de razonamiento adicionales a los agentes de código.

Arquitectura de mezcla de expertos (MoE) con 95B de parámetros totales y 7B activos, ventana de contexto de 262.144 tokens, pipeline `image-text-to-text`, licencia Apache 2.0. Relevante porque demuestra que un modelo de ese tamaño puede ejecutarse a velocidad interactiva en una única GPU profesional de 600 W, con precisión prácticamente idéntica a la versión de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con proyecciones de atención lineal; según la receta, atención lineal y capas MXFP8/capas de enrutador de baja latencia |
| Parametros totales | 95B (según el nombre del modelo base: 95B-A7B) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 262.144 tokens (ventana de 262.144; KV cache de 3,4 millones de tokens en una sola tarjeta) |
| Tipos de cuantizacion | MXFP8 (capas y proyecciones de atención lineal), MXFP4 de 4 bits con activaciones de 8 bits para expertos, NVFP4 para la capa de salida usada solo en el borrador; BF16 si se omite `VLLM_ML5_GDP=mxfp8` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del modelo base en su repositorio (no incluidos en la receta); empaquetado para vLLM con imagen Docker y `config.yaml` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95B de parámetros totales y 7B activos por token, con ventana de contexto de 262.144 tokens y capacidad multimodal (pipeline `image-text-to-text`). La receta no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles.

Las innovaciones de la receta se centran en el cálculo, no en el entrenamiento: kernels b12x para las capas MXFP8 y para los expertos (4 bits con activaciones de 8 bits, tal como Mistral los sirve), una copia NVFP4 de la capa de salida usada solo para decodificación especulativa (la capa completa sigue verificando cada token), un kernel de baja latencia para el enrutador y dos capas pequeñas, y proyecciones de atención lineal convertidas a MXFP8 en tiempo de carga. Este último paso es el único que altera la aritmética respecto a lo que publica Mistral y se valida con los tests de precisión incluidos. Se reduce el número de borradores de tres a dos en bucles de agente y se prepara el parser de respuesta una sola vez por petición en lugar de en cada solicitud.

## Capacidades

- Generación de texto y código; el modelo está orientado a agentes de codificación.
- Llamada a herramientas y salida estructurada con esquema JSON (`tool calls`, JSON schema).
- Razonamiento multi-paso y agentes: los parches permiten niveles de razonamiento `medium`, `xhigh`, `minimal` y `none` además de los de serie.
- Aritmética y resolución de problemas matemáticos (GSM8K al 97,12%).
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`).
- Streaming de respuestas.
- Procesamiento de indicaciones largas: ventana de 262.144 tokens, con pruebas hasta 163.000 tokens.
- Multilingüe: no disponible en la información del modelo.
- Soporte de decodificación especulativa mediante borradores.

## Casos de uso

- Agentes de codificación en local sobre una sola GPU: con 38.000 tokens de repositorio en el contexto, la receta baja la espera antes de cada paso de 0,32 s a 0,12 s con un agente y de 0,52 s a 0,16 s con seis agentes, lo que permite bucles de edición iterativos con latencia interactiva.
- Servidor de inferencia multiusuario en una estación de trabajo: 32 peticiones simultáneas de 2.000 tokens pasan de 906-935 tok/s a 1.278-1.287 tok/s en la Max-Q, adecuado para un equipo de desarrollo compartiendo un modelo grande.
- Despliegue con dos tarjetas como un único motor: con `--tensor-parallel-size 2` y 400 W + 300 W se alcanzan 233 tok/s con un agente y 518 tok/s con seis, útil cuando se quiere maximizar el rendimiento por equipo.
- Análisis de documentos largos: la ventana de 262.144 tokens y la lectura de indicaciones nuevas a 16.800-19.200 tok/s permiten pasar informes, expedientes o código extenso sin trocear.
- Asistentes con salida estructurada: el soporte de JSON schema y tool calling habilita automatizaciones que devuelven objetos validados a un sistema posterior.
- Evaluación y benchmarking reproducible: los scripts de `tests/` reproducen las tablas de velocidad y precisión (GSM8K, MMLU-Pro, 188 pruebas de prompt largo), útiles para validar cambios de configuración antes de producción.
- Pipelines multimodales de imagen y texto: el pipeline declarado `image-text-to-text` permite descripción de imágenes y preguntas sobre contenido visual en el mismo motor vLLM.

## Benchmarks y rendimiento

Rendimiento con una petición de código (medido el 2026-12-18):

| Equipo y escenario | Antes | Esta receta |
|---|---|---|
| RTX PRO 6000 Workstation Edition (limitada a 400 de 600 W), una petición | 107-109 tok/s | 208-210 tok/s |
| RTX PRO 6000 Max-Q (300 de 325 W), una petición | 93-94 tok/s | 180-183 tok/s |
| Max-Q, 8 peticiones, total | 427-471 tok/s | 659-666 tok/s |
| Max-Q, 32 peticiones, total | 906-935 tok/s | 1.278-1.287 tok/s |
| Ambas tarjetas como un motor, una petición | — | 231-242 tok/s |

Precisión:

| Prueba | Antes | Esta receta |
|---|---|---|
| GSM8K (1.319) | 97,27 / 97,12 % | 97,12 % |
| MMLU-Pro (3.000) | 85,00 / 84,70 % | 85,03 % |
| Indicaciones largas hasta 163K tokens, aritmética, salida de programas (188) | 179 correctas | 177 correctas |

Agentes de código (contexto de 38K tokens, tool calls, esfuerzo de razonamiento máximo), frente a la primera versión de la receta:

| Workstation Edition | Primera versión | Ahora |
|---|---|---|
| Espera antes de cada paso, un agente | 0,32 s | 0,12 s |
| Espera antes de cada paso, seis agentes | 0,52 s | 0,16 s |
| Salida de un agente, esperas incluidas | 170 tok/s | 204 tok/s |
| Salida de seis agentes, esperas incluidas | 372 tok/s | 414 tok/s |

| Escenario | Workstation 400 W | Workstation 500 W | Ambas tarjetas (400 W + 300 W) |
|---|---|---|---|
| Un agente, esperas incluidas | 204 tok/s | 204-205 tok/s | 233 tok/s |
| Seis agentes, esperas incluidas | 414 tok/s | 440-450 tok/s | 518 tok/s |
| Lectura de un prompt nuevo de 10K tokens | 16.800 tok/s | 18.800-19.200 tok/s | 18.900 tok/s |
| 8 / 32 peticiones de 2K tokens, total | — | 782 / 1.613 tok/s | — |

No se publican comparativas frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no se indica cifra exacta, pero el modelo de 95B con pesos MXFP8/MXFP4 y KV cache de 3,4 millones de tokens cabe en una RTX PRO 6000 (600 W en Workstation Edition, 325 W en Max-Q), tarjeta Blackwell de 96 GB.
- GPU recomendadas: RTX PRO 6000 Workstation Edition y RTX PRO 6000 Max-Q; el requisito de arquitectura es Blackwell (`sm_120`). El despliegue usa kernels b12x y FlashInfer compilados para esa arquitectura.
- Dos GPU: funciona con `--gpus all --ipc host`, `VLLM_ALLREDUCE_USE_FLASHINFER_PCIE_IPC=1` y `--tensor-parallel-size 2`.
- No hay datos de ejecución en GPU de consumo (RTX 4090 y similares); el modelo de 95B y el requisito de `sm_120` hacen improbable su uso en ellas.
- Despliegue: vLLM nightly fijado por digest dentro de una imagen Docker de unos 10 GB construida en aproximadamente un minuto; requiere `hf download` del modelo base en una revisión concreta (`734979ee6f2e51b194a223139ce58b00f7a6dde2`). No se mencionan llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver la sección de benchmarks (208-210 tok/s con una petición en Workstation Edition; 1.278-1.287 tok/s totales con 32 peticiones en Max-Q).
- Parámetros de muestreo recomendados por Mistral: `temperature 1.0`, `top_p 1.0`, `min_p 0.005`.

## Comparativa con modelos similares

No se han publicado datos de comparación con modelos alternativos en la información disponible. La única referencia disponible es el propio modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` con la configuración estándar de vLLM:

| Variante | Parámetros | Contexto | Rendimiento (una petición, Workstation 400 W) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta receta | 95B totales / 7B activos | 262.144 | 208-210 tok/s | Apache 2.0 | Receta en HF, pesos del modelo base |
| Modelo base con vLLM estándar | 95B totales / 7B activos | 262.144 | 107-109 tok/s | Apache 2.0 | Pesos en HF (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) |
| Otros modelos similares | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La receta no contiene pesos: depende de descargar el modelo base de `mistralai/NemoChonk-Nano-95B-A7B-Preview` en la revisión exacta indicada; un cambio de revisión puede invalidar los parches y la calibración de escalas de 8 bits.
- Requiere GPU Blackwell (`sm_120`) y vLLM nightly fijado por digest; no está probada en Ampere, Ada ni en GPU de consumo.
- La conversión de las proyecciones de atención lineal a MXFP8 cambia la aritmética respecto a la versión publicada por Mistral; las pruebas reportan una pérdida de dos respuestas correctas sobre 188 en la batería de indicaciones largas y de 0,15 puntos en GSM8K. Se puede desactivar omitiendo `VLLM_ML5_GDP=mxfp8`, con menor rendimiento.
- La cuantización de la capa de salida a NVFP4 se usa solo para el borrador; aun así, cualquier diferencia entre borrador y verificación completa puede afectar al comportamiento en casos límite.
- Sesgos conocidos: no disponibles. Riesgo de alucinación: no se documenta en la información proporcionada.
- Idiomas soportados: no disponible; no se garantiza el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Los datos de rendimiento proceden de las tarjetas del autor y de unas condiciones concretas (límites de potencia, pruebas de 2026-12-18); no hay mediciones independientes.
- La guía de uso ejecuta el servidor escuchando en `127.0.0.1:8000`; exponerlo fuera del equipo exige revisar la seguridad y la autenticación.
- Licencia Apache 2.0 en el repositorio de la receta; conviene comprobar la licencia del modelo base y de los parches de terceros (vLLM, fork de FlashInfer) antes de uso comercial.

## Enlaces

- Receta en Hugging Face: https://huggingface.co/willyb23/NemoChonk-Nano-95B-RTX-PRO-6000-vLLM
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pull request de vLLM 75326: https://github.com/vllm-project/vllm/pull/75326
- Pull request de vLLM 75384: https://github.com/vllm-project/vllm/pull/75384
- Pull request de vLLM 75378: https://github.com/vllm-project/vllm/pull/75378
- Pull request de vLLM 63161: https://github.com/vllm-project/vllm/pull/63161
- Fork de FlashInfer, pull request 591: https://github.com/local-inference-lab/flashinfer/pull/591
- Fork de FlashInfer, pull request 592: https://github.com/local-inference-lab/flashinfer/pull/592
- Fork de FlashInfer, pull request 593: https://github.com/local-inference-lab/flashinfer/pull/593
