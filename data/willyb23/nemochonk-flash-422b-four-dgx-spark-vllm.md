# willyb23/NemoChonk-Flash-422B-four-DGX-Spark-vLLM

## Resumen

NemoChonk-Flash-422B-four-DGX-Spark-vLLM es una receta de despliegue, no un modelo con pesos propios: contiene un Dockerfile basado en vLLM nightly con parches, scripts de arranque, configuración de clúster y pruebas para servir el modelo Mistral NemoChonk Flash 422B-A24B Preview (un MoE de 422B parámetros totales y 24B activos) como un único motor distribuido sobre cuatro DGX Spark (GB10, `sm_121`). El autor, willyb23, publica la receta bajo Apache-2.0; el modelo base es de Mistral y se rige por la Mistral 5 Ecosystem Open-Weight License.

El problema que resuelve es de rendimiento en hardware concreto: con la configuración por defecto (sin conversiones de precisión, sin ruta RDMA y sin copia de borrador para decodificación especulativa) el motor rinde unos 26 tok/s en una petición de código; con la receta alcanza 43-44 tok/s, y 179 tok/s agregados con 16 peticiones simultáneas. La ventana de contexto se configura en 1.048.576 tokens, con prompts probados de hasta 163.000 tokens.

Es relevante ahora porque demuestra una ruta práctica para servir modelos MoE de varios cientos de miles de millones de parámetros en clústeres pequeños de hardware de escritorio con red RoCE, usando conversión a MXFP8, all-reduce por RDMA directo y decodificación especulativa con una copia NVFP4 de la capa de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Mistral NemoChonk Flash 422B-A24B); la receta incluye parches de vLLM y atención lineal en MXFP8 |
| Parametros totales | 422B (modelo base) |
| Parametros activos | 24B (modelo base) |
| Longitud de contexto | 1.048.576 tokens configurados; prompts probados hasta 163.000 tokens |
| Tipos de cuantizacion | MXFP8 (capas BF16 convertidas al cargar), MXFP4/NVFP4 (copia de la capa de salida solo para drafting), BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para la receta (parches y scripts); Mistral 5 Ecosystem Open-Weight License para el modelo base |
| Formato de pesos | Pesos del modelo base en safetensors (descarga de 258 GB); la receta no incluye pesos |

## Arquitectura y entrenamiento

La receta no entrena ni modifica los pesos: sirve el checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview` (revisión `418b84aa0a1f4c912fe220f544f515a44b259389`) como un solo motor vLLM repartido en cuatro DGX Spark. Cada máquina ejecuta su rango del motor y los cuatro nodos suman resultados tras cada capa; los parches aplicados son los pull requests 75326, 75384, 75378 y 63161 de vLLM, más ajustes propios del autor.

Las innovaciones técnicas documentadas son tres. Primero, la conversión de capas BF16 a MXFP8 al cargar el modelo, usando la regla de escalas de 8 bits deducida del checkpoint de Nano (reproduce 40,8 millones de escalas), más una copia NVFP4 de la capa de salida empleada únicamente para drafting en decodificación especulativa. Segundo, el envío de las sumas entre nodos como escrituras RDMA directas: 22 µs frente a 65 µs de una llamada NCCL para las sumas pequeñas de una petición, con prueba de exactitud en `tests/roce_all_reduce_test.py`. Tercero, atención lineal también en MXFP8. Los parches permiten además a los agentes de código solicitar niveles de razonamiento `medium`, `xhigh`, `minimal` y `none`.

## Capacidades

- Generación de texto y razonamiento, con niveles de razonamiento configurables por petición (`medium`, `xhigh`, `minimal`, `none`).
- Generación de código, evaluada en las pruebas de velocidad con peticiones de código.
- Entrada de imágenes y texto (pipeline `image-text-to-text`).
- Tool calling y salida con esquema JSON, verificados en las pruebas del autor.
- Streaming de respuestas.
- Decodificación especulativa con borrador NVFP4 para acelerar la generación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido: no disponible como capacidad separada; los niveles de razonamiento sí están documentados.

## Casos de uso

- Servicio de asistente de código en equipo pequeño: el motor atiende peticiones de código a 43-44 tok/s en una sola petición y 179 tok/s agregados con 16 peticiones, suficiente para un equipo de desarrollo interno sobre cuatro DGX Spark.
- Agente de código con tool calling: los parches habilitan niveles de razonamiento y el autor verifica tool calls, JSON schema y streaming, por lo que puede integrarse en flujos de agente multi-paso.
- Análisis de documentos largos con imágenes: la ventana de 1.048.576 tokens y el pipeline image-text-to-text permiten procesar prompts de hasta 163.000 tokens (24 de 24 búsquedas correctas en las pruebas) con entrada multimodal.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo gracias a la ventana de un millón de tokens, con streaming para respuestas en tiempo real.
- Evaluación de modelos y benchmarking interno: la receta incluye los scripts de velocidad, precisión y red, y reproduce GSM8K (97,42%) y MMLU-Pro (87,67%), útil para validar despliegues antes de producción.
- Inferencia por lotes en clúster de escritorio: con 16 peticiones simultáneas el rendimiento agregado sube a 179 tok/s en código y 93-98 tok/s en prosa con 4 peticiones, adecuado para cargas por lotes de generación de texto.
- Despliegue de modelos MoE de gran tamaño sin GPUs de centro de datos: la receta demuestra que un MoE de 422B puede servirse en cuatro DGX Spark con 26-30 GB de memoria libre por nodo.

## Benchmarks y rendimiento

Datos medidos por el autor el 2026-12-18 en sus cuatro DGX Spark. "Antes" es el mismo checkpoint e imagen con las conversiones, la ruta RDMA y la copia de borrador desactivadas.

| Metrica | Antes | Esta receta |
|---|---|---|
| Una petición de código | 26 tok/s | 43-44 tok/s |
| Una petición de prosa | 24 tok/s | 39-42 tok/s |
| 4 peticiones de código, total | 72 tok/s | 87-88 tok/s |
| 4 peticiones de prosa, total | 64 tok/s | 93-98 tok/s |
| 16 peticiones de código, total | no disponible | 179 tok/s |
| GSM8K (1.319) | 97,65% (precisión de Mistral) | 97,42% |
| MMLU-Pro (600) | 87,17% (precisión de Mistral) | 87,67% |

Desglose del origen de la mejora en una petición de código:

| Version | tok/s |
|---|---|
| Antes | 26 |
| Capas BF16 en MXFP8 convertidas al cargar y copia NVFP4 de la capa de salida para drafting | 32 |
| Sumas entre Sparks por RDMA directo y atención lineal en MXFP8 | 44 |

## Requisitos de hardware

- Cuatro DGX Spark (GB10, `sm_121`) en una red RoCE, con un puerto ConnectX-7 por máquina.
- Almacenamiento: 258 GB para el checkpoint del modelo base, accesible por disco local o montaje NFS de solo lectura.
- Memoria libre tras el arranque: 26-30 GB por Spark.
- No cabe en GPU de consumo; el modelo base requiere 258 GB de pesos y el despliegue documentado usa cuatro nodos.
- Despliegue: vLLM nightly fijado por digest dentro de un Dockerfile con parches; arranque por rangos con `start-rank.sh` (rangos 3, 2 y 1 primero, rango 0 al final), listo tras unos 9 minutos.
- Guarda de memoria (`start-rank.sh`) para evitar que una máquina sin memoria deje de responder, ya que CPU y GPU comparten memoria en un Spark.
- `cool.sh` mueve hilos auxiliares en espera a los núcleos eficientes: con él, el chip del nodo 0 alcanzó 74 °C con 16 peticiones; sin él, 89 °C con cuatro.
- Latencia de red: all-reduce RDMA de 22 µs frente a 65 µs con NCCL para sumas pequeñas.
- Muestreo recomendado por Mistral: `temperature 1.0`, `top_p 1.0`, `min_p 0.005`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Flash 422B-A24B (esta receta, 4 DGX Spark) | 422B totales / 24B activos | 1.048.576 | 43-44 tok/s en código; GSM8K 97,42%; MMLU-Pro 87,67% | Apache-2.0 (receta) / Mistral 5 Ecosystem Open-Weight (modelo) | Hugging Face, receta completa |
| NemoChonk Nano 95B (receta para RTX PRO 6000) | no disponible | no disponible | no disponible | Apache-2.0 (receta) | Hugging Face, receta para 1-2 RTX PRO 6000 |
| Mistral5-NemoChonk-Flash 4x DGX Spark (tonyd2wild) | 422B / 24B | no disponible | no disponible | no disponible | Repositorio GitHub; primera ejecución del modelo en cuatro Sparks |

## Limitaciones y advertencias

- La receta no incluye los pesos: hay que descargar el checkpoint de Mistral por separado (258 GB) y aceptar su licencia.
- La licencia del modelo base es la Mistral 5 Ecosystem Open-Weight License, no Apache-2.0; las restricciones de uso comercial son las de esa licencia, no las de la receta.
- La conversión a MXFP8 reduce ligeramente la precisión en GSM8K (97,42% frente a 97,65%); para conservar la precisión de Mistral hay que quitar `VLLM_ML5_TRUNK` y `VLLM_ML5_GDP` de `start-rank.sh`.
- Los prompts muy largos mantienen las cuatro máquinas a plena carga durante minutos; hay que vigilar la temperatura.
- Sin `cool.sh`, el nodo 0 alcanzó 89 °C con cuatro peticiones; con él, 74 °C con 16.
- CPU y GPU comparten memoria en un Spark; una máquina sin memoria deja de responder, por lo que la guarda de memoria es necesaria.
- Requiere red RoCE con ConnectX-7; no está documentado el funcionamiento en otras configuraciones de red.
- No se han documentado sesgos del modelo ni idiomas soportados en la información disponible.
- Los benchmarks de velocidad y precisión provienen de mediciones del propio autor en su hardware, no de una evaluación independiente.

## Enlaces

- Receta en Hugging Face: https://huggingface.co/willyb23/NemoChonk-Flash-422B-four-DGX-Spark-vLLM
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Receta para RTX PRO 6000: https://huggingface.co/willyb23/NemoChonk-Nano-95B-RTX-PRO-6000-vLLM
- Explicación paso a paso: https://willboyden.github.io/portfolio/ai-engineering/local-recipes/nemochonk-flash-422b-four-gb10/
- Repositorio de tonyd2wild: https://github.com/tonyd2wild/Mistral5-NemoChonk-Flash-4x-DGX-Spark
- Pull requests de vLLM: https://github.com/vllm-project/vllm/pull/75326 , https://github.com/vllm-project/vllm/pull/75384 , https://github.com/vllm-project/vllm/pull/75378 , https://github.com/vllm-project/vllm/pull/63161
