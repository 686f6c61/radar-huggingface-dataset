# willyb23/NemoChonk-Flash-422B-four-DGX-Spark-vLLM

## Resumen

NemoChonk-Flash-422B-four-DGX-Spark-vLLM es una receta de despliegue publicada por el usuario willyb23 para servir el modelo Mistral 5 Flash 422B-A24B Preview (repositorio de Mistral bajo el nombre NemoChonk Flash, 422.000 millones de parametros totales y 24.000 millones activos, arquitectura Mixture of Experts) sobre un cluster de cuatro DGX Spark con interconexion RoCE. No contiene pesos propios: el repositorio incluye un Dockerfile sobre vLLM nightly, parches, scripts de arranque, configuracion y tests que permiten levantar una instancia distribuida de ese modelo con cuantizacion MXFP8/MXFP4 y decodificacion especulativa.

La relevancia practica esta en el rendimiento medido: el autor reporta 43-44 tok/s en una peticion de codigo frente a los 26 tok/s del mismo checkpoint sin las conversiones y el camino RDMA, y un total agregado de 179 tok/s con 16 peticiones concurrentes de codigo, manteniendo precision comparable a la de Mistral (GSM8K 97,42 % frente a 97,65 %; MMLU-Pro 87,67 % frente a 87,17 %). La receta esta bajo Apache-2.0, mientras que los pesos del modelo base se rigen por la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (modelo base Mistral 5 Flash 422B-A24B Preview), con atencion lineal en MXFP8 y decodificacion especulativa |
| Parametros totales | 422B |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | 1.048.576 tokens (ventana configurada en la receta) |
| Tipos de cuantizacion | MXFP8 (capas BF16 convertidas en carga) y NVFP4 (copia del output layer solo para drafting) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para la receta; Mistral 5 Ecosystem Open-Weight License para los pesos |
| Formato de pesos | Safetensors del base model (258 GB, revision 418b84aa0a1f4c912fe220f544f515a44b259389); imagen Docker para vLLM |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 422B parametros totales con 24B activos por token, multimodal (pipeline image-text-to-text) y con soporte de razonamiento en niveles. La receta no reentrena ni hace fine-tuning: convierte en carga capas BF16 a MXFP8 aplicando la regla de escalas de 8 bits deducida del checkpoint de la variante Nano (el autor afirma reproducir los 40,8 millones de escalas), crea una copia NVFP4 del output layer para el borrador de decodificacion especulativa y parchea vLLM (PRs 75326, 75384, 75378, 63161 y propios) para enviar las sumas entre nodos como escrituras RDMA directas y para habilitar niveles de razonamiento `medium`, `xhigh`, `minimal` y `none` en agentes de codigo.

No se informa del numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO del modelo base. La innovacion destacable de la receta es el all-reduce RDMA: 22 µs frente a 65 µs de una llamada NCCL para las sumas pequenas de una peticion, con un test de exactitud incluido (`tests/roce_all_reduce_test.py`). Sampling recomendado por Mistral: `temperature 1.0`, `top_p 1.0`, `min_p 0.005`.

## Capacidades

- Generacion de texto y codigo con niveles de esfuerzo de razonamiento configurables (`minimal`, `medium`, `xhigh`, `none`).
- Razonamiento matematico (GSM8K 97,42 % en la receta) y conocimiento general (MMLU-Pro 87,67 %).
- Tool calling y salida estructurada: el autor confirma que las llamadas a herramientas y el JSON schema funcionan.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), con streaming de respuestas.
- Contexto muy largo: ventana configurada de 1.048.576 tokens; el autor probo prompts de hasta 163.000 tokens con 24 de 24 recuperaciones correctas.
- Despliegue multi-nodo con decodificacion especulativa sobre cuatro DGX Spark (`sm_121`, GB10) comunicados por RoCE.

## Casos de uso

- Agentes de codigo a nivel de repositorio: con 1.048.576 tokens de contexto y niveles de razonamiento seleccionables, el modelo puede recibir diffs, ficheros y trazas completas de un proyecto en una sola peticion, y la receta mantiene 43-44 tok/s en peticiones de codigo individuales.
- Generacion de codigo en produccion con salida estructurada: al funcionar tool calls y JSON schema, puede integrarse en pipelines que devuelvan parches o acciones validables por maquina, con throughput agregado de hasta 179 tok/s a 16 peticiones concurrentes.
- Analisis de documentos extensos o libros tecnicos: los 1M tokens de ventana permiten resumir o consultar volumenes de cientos de miles de tokens; el autor valido busquedas exactas en prompts de 163.000 tokens.
- Asistentes multimodales sobre capturas y diagramas: el pipeline image-text-to-text permite describir figuras, cribar documentos escaneados o extraer informacion de esquemas en flujos de ingenieria.
- Investigacion y evaluacion de cuantizacion: la receta incluye scripts de exactitud y velocidad para comparar MXFP8 frente a la precision original de Mistral (GSM8K 97,42 % vs 97,65 %; MMLU-Pro 87,67 % vs 87,17 %) sobre el mismo checkpoint.
- Atendimiento interno de cluster propio (on-premise): al ejecutarse integramente sobre cuatro DGX Spark sin servicio en la nube, encaja en entornos con requisitos de privacidad, siempre que la red RoCE dedicada se aísle del resto de la infraestructura.
- Servicio de chat con streaming y peticiones concurrentes mixtas: la receta reporta 87-98 tok/s agregados con cuatro peticiones simultaneas de codigo o prosa, adecuado para pequenos equipos internos.

## Benchmarks y rendimiento

| Metrica | Precision de Mistral | Esta receta |
|---|---|---|
| GSM8K (1.319) | 97,65 % | 97,42 % |
| MMLU-Pro (600) | 87,17 % | 87,67 % |
| Una peticion de codigo | 26 tok/s | 43-44 tok/s |
| Una peticion de prosa | 24 tok/s | 39-42 tok/s |
| 4 peticiones de codigo (total) | 72 tok/s | 87-88 tok/s |
| 4 peticiones de prosa (total) | 64 tok/s | 93-98 tok/s |
| 16 peticiones de codigo (total) | no disponible | 179 tok/s |

Desglose de la mejora en una peticion de codigo: 26 tok/s de partida; 32 tok/s al convertir capas BF16 a MXFP8 y usar la copia NVFP4 del output layer para drafting; 44 tok/s al sumar el camino RDMA y la atencion lineal en MXFP8. Tiempo de arranque del motor: aproximadamente 9 minutos. Memoria libre tras el arranque: 26-30 GB por Spark (16 peticiones concurrentes medidas con 74 °C de pico en el chip de nodo 0 tras aplicar `cool.sh`; sin el script alcanzo 89 °C con cuatro peticiones).

## Requisitos de hardware

- Cuatro DGX Spark (GB10, `sm_121`) dedicados, cada uno con un puerto ConnectX-7 sobre una red RoCE propia; no es un despliegue de GPU individual.
- Los pesos del checkpoint ocupan 258 GB (safetensors); se puede servir desde disco local o desde un montaje NFS en solo lectura.
- No cabe en GPU de consumo (RTX 4090, etc.); el autor remite a una receta separada para una o dos RTX PRO 6000 con la variante Nano.
- Despliegue gestionado con vLLM nightly pinneado por digest, `start-rank.sh` y `config.yaml` identico en los cuatro nodos; arranque de ranks 3, 2 y 1, y por ultimo el rank 0.
- Latencia de red: 22 µs por all-reduce RDMA frente a 65 µs con NCCL.
- Throughput estimado: 43-44 tok/s individuales en codigo, 179 tok/s agregados a 16 peticiones; los prompts muy largos mantienen los cuatro equipos a plena carga durante minutos, por lo que hay que vigilar la temperatura.
- Incluye un guardia de memoria (`start-rank.sh`) que detiene el motor antes de que el sistema se bloquee, y `cool.sh` para mover hilos auxiliares a nucleos eficientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash 422B-A24B Preview (base) | 422B totales / 24B activos | 1.048.576 en esta receta | GSM8K 97,65 %, MMLU-Pro 87,17 %; 26 tok/s en cuatro Spark sin optimizar | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| Esta receta (NemoChonk-Flash-422B-four-DGX-Spark-vLLM) | mismos pesos | 1.048.576 | GSM8K 97,42 %, MMLU-Pro 87,67 %; 43-44 tok/s individual, 179 tok/s a 16 peticiones | Apache-2.0 para scripts y parches | Hugging Face (willyb23) |
| Mistral-5-Nano-95B (receta del mismo autor) | 95B (no se detalla activacion) | no disponible | no disponible | no disponible | Hugging Face (willyb23) |

No hay en la informacion disponible benchmarks frente a modelos de terceros; las cifras comparadas son del propio base model y de la receta.

## Limitaciones y advertencias

- Los pesos NO son Apache-2.0: se rigen por la Mistral 5 Ecosystem Open-Weight License, con las restricciones de uso comercial que fije ese contrato; solo los scripts y parches lo son.
- La red entre nodos no tiene autenticacion ni cifrado: cualquiera con acceso a la RoCE podria leer prompts o interferir en el motor; el autor recomienda red aislada y proxy TLS si se expone a otras redes.
- La API es HTTP plano y la clave solo cubre las rutas bajo `/v1`.
- El script de conversion MXFP8 modifica las capas BF16 de Mistral; para replicar su precision exacta hay que retirar `VLLM_ML5_TRUNK` y `VLLM_ML5_GDP` de `start-rank.sh`.
- Requiere hardware muy especifico (cuatro DGX Spark con ConnectX-7 en RoCE); no es trasladable a configuraciones estandar.
- Riesgo termico con prompts muy largos: sin `cool.sh` se midieron 89 °C con cuatro peticiones; con prompts de cientos de miles de tokens la carga es sostenida durante minutos.
- CPU y GPU comparten memoria en el Spark, por lo que hay riesgo de bloqueo del sistema sin el guardia de memoria.
- La conversacion no informa de sesgos del modelo, cobertura de idiomas ni tasas de alucinacion: no disponible.
- Repositorio minoritario (16 descargas, 1 like) y actualizado el 2026-12-24; las dependencias vienen de vLLM nightly, lo que puede romper la receta con futuros cambios.

## Enlaces

- Repositorio de la receta: https://huggingface.co/willyb23/NemoChonk-Flash-422B-four-DGX-Spark-vLLM
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Declaracion tecnica del autor: https://willboyden.github.io/portfolio/ai-engineering/local-recipes/nemochonk-flash-422b-four-gb10/
- Receta Nano para RTX PRO 6000: https://huggingface.co/willyb23/Mistral-5-Nano-95B
- Pull requests parcheados de vLLM: https://github.com/vllm-project/vllm/pull/75326, https://github.com/vllm-project/vllm/pull/75384, https://github.com/vllm-project/vllm/pull/75378, https://github.com/vllm-project/vllm/pull/63161
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A2 (URL truncada en la model card)
