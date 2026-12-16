# rickybrent/Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb202

## Resumen

Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb202 es un paquete de ejecución firmado de Hyperflare v0.7.5 publicado por el usuario rickybrent, que empaqueta y valida el checkpoint cuantizado en NVFP4 de Gemma 4 31B IT de NVIDIA (a su vez derivado de google/gemma-4-31B-it) para servirlo en una única tarjeta RTX PRO 6000 Blackwell (GB202, SM120, 96 GB) con tensor-parallel TP1. No se trata de un modelo nuevo, sino de una distribución lista para servir con el binario oficial flare, con caché KV en BF16 sin cuantizar y soporte multimodal de imagen y texto.

El paquete resuelve un problema operativo concreto: desplegar un modelo de 31B con ventana de contexto de 262.144 tokens y visión sobre una sola GPU Blackwell, manteniendo la caché KV en BF16 para no degradar la recuperación de información en contextos largos. Incluye grafos CUDA capturados, decodificación especulativa MTP con el draft google/gemma-4-31B-it-assistant y un pool de KV de 763.904 tokens BF16 (73 slots de snapshot compartidos, 61,50 GiB de presupuesto de caché).

Es relevante ahora porque las mejoras de Gemma 4 necesarias para Hyperflare ya están fusionadas en la versión upstream v0.7.5, de modo que el paquete funciona con el binario oficial sin ejecutable de vista previa propio, y porque ofrece simultáneamente 4 solicitudes de texto y 4 de imagen concurrentes con un arranque en frío de 11,5 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen) con capas de atención deslizante circular y capas globales paginadas; MLP cuantizado en NVFP4, atención y torre de visión en BF16 |
| Parametros totales | 31B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens por solicitud |
| Tipos de cuantizacion | NVFP4 en las capas MLP; caché KV en BF16 sin cuantizar; atención y torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (license: other con license_name apache-license-2.0, enlace a ai.google.dev/gemma/apache_2) |
| Formato de pesos | safetensors (model.safetensors) con publisher.json para verificación de firma; revisión gb202 con el payload |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un transformer multimodal de 31B parámetros para entrada de imagen y texto. La versión servida aquí es la cuantización NVFP4 de NVIDIA (nvidia/Gemma-4-31B-IT-NVFP4, commit 4135a98a), generada con ModelOpt, en la que las capas MLP usan FP4 de 4 bits mientras que la atención y la torre de visión permanecen en BF16. La caché KV se mantiene en BF16 sin cuantizar en las 50 capas deslizantes circulares y en las 10 capas globales paginadas, lo que preserva la precisión de recuperación en contextos largos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación destacable del paquete es de despliegue: decodificación especulativa MTP con el draft google/gemma-4-31B-it-assistant (5 tokens de borrador por defecto, anchuras 1/2/4/6), grafos CUDA capturados (61 grafos, 2.519 kernels en 1.646 módulos; 35 grafos y 1.723 kernels en modo MTP por defecto), chunk de prefill de 4.096 tokens y la posibilidad de cambiar en tiempo de ejecución entre decodificación especulativa y decodificación base con --mtp-draft-tokens 0 gracias a que el paquete incluye ambos grafos.

## Capacidades

- Generación de texto y razonamiento en un modelo instruct (IT) de 31B parámetros.
- Comprensión de imágenes: pipeline image-text-to-text, con torre de visión en BF16 y preparación para 4 solicitudes de imagen concurrentes.
- Contexto largo de hasta 262.144 tokens por solicitud, con recuperación de agujas verificada entre 43K y 171K tokens.
- Soporte de tool calling y function calling, con manejo de unión de herramientas GemmaCall incluido en flare v0.7.5.
- Decodificación especulativa MTP con modelo borrador de Google para reducir latencia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar informes, contratos o expedientes de hasta 262.144 tokens junto con capturas, diagramas o escaneos, y responder preguntas sobre ellos gracias a la ventana de contexto y a la torre de visión en BF16.
- Atención al cliente multimodal: gestión de conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o fotos de productos, con 4 solicitudes de texto y 4 de imagen concurrentes en una sola GPU.
- Generación y revisión de código en pipelines de CI/CD: el soporte de tool calling y la unión de herramientas GemmaCall permiten integrar el modelo como agente que invoca herramientas de compilación, tests o consulta de repositorio.
- Recuperación de información en corpus largos (RAG de gran escala): el pool de 763.904 tokens BF16 y los 73 slots de snapshot compartidos permiten mantener múltiples contextos precargados y reutilizarlos entre solicitudes.
- Asistente de análisis de imágenes técnicas: inspección de planos, gráficas o fotografías de campo con preguntas en lenguaje natural, aprovechando la concurrencia de imagen preparada para 4 peticiones.
- Despliegue en estación de trabajo con una sola GPU: investigadores que necesitan un modelo de 31B con visión y contexto largo en una RTX PRO 6000 Blackwell sin infraestructura multi-GPU, con arranque en frío de 11,5 segundos.
- Evaluación comparativa de cuantización NVFP4: el paquete incluye artefactos de benchmark y permite alternar entre decodificación especulativa y base para medir el impacto en latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son de sistema, medidos en SM120 con flare v0.7.5:

| Metrica | Valor |
|---|---|
| Prefill (longitudes medidas) | 4 %–16 % más rápido que v0.4.1 |
| Recuperación de agujas 43K–171K | 13 %–15 % más rápido que v0.4.1 |
| Decodificación base (--mtp-draft-tokens 0) | 2 %–13 % más rápido que v0.4.1 |
| Carga en frío | 8,2 s pesos · 11,5 s arranque total |
| Memoria cargada por GPU | 32,30 GiB (32,26 GiB fijos · 31,3 GiB pesos) |
| Pool KV al cargar | 763.904 tokens BF16 · 73 slots · 61,50 GiB |
| Concurrencia | 4 solicitudes de texto · 4 de imagen preparadas |

## Requisitos de hardware

- GPU: 1× NVIDIA RTX PRO 6000 Blackwell (GB202, SM120) con 96 GB de VRAM, tensor-parallel TP1. Es el único hardware validado en la información disponible.
- VRAM: 32,30 GiB de pesos y estructuras fijas más hasta 61,50 GiB de presupuesto de caché KV, lo que justifica la tarjeta de 96 GB para explotar el contexto completo de 262.144 tokens y los 73 slots.
- GPU de consumo: no disponible; el paquete está orientado a SM120 (Blackwell) y no se documenta compatibilidad con RTX 4090 u otras arquitecturas.
- Despliegue: binario oficial flare v0.7.5 de NVIDIA/hyperflare-inference (flare-linux-amd64.tgz), con descarga vía flare download o hf download de la revisión gb202; también existe documentación de contenedor de serving en el repositorio upstream.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo las mejoras relativas frente a v0.4.1 indicadas en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rickybrent/Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb202 | 31B | 262.144 | NVFP4 (MLP), KV BF16 | Apache 2.0 | Paquete Hyperflare v0.7.5, revisión gb202, 33,9 GB de repo |
| nvidia/Gemma-4-31B-IT-NVFP4 | 31B | no disponible | NVFP4 | no disponible | Checkpoint base en Hugging Face |
| google/gemma-4-31B-it | 31B | no disponible | BF16 (original) | Apache 2.0 (según enlace de licencia) | Checkpoint original en Hugging Face |
| google/gemma-4-31B-it-assistant | no disponible | no disponible | no disponible | no disponible | Modelo borrador para decodificación especulativa |

La comparativa de rendimiento frente a estos modelos no está disponible en la información proporcionada; el paquete de rickybrent se diferencia por el empaquetado de serving, la caché KV en BF16 y los grafos MTP, no por cambios en los pesos.

## Limitaciones y advertencias

- Es un paquete de terceros (proyecto personal de rickybrent, no un producto de Google ni de NVIDIA); el autor declara explícitamente que no reclama autoría sobre el modelo, la cuantización, el runtime ni los kernels.
- La rama main solo contiene metadatos y artefactos de benchmark; el payload real está en la revisión gb202, por lo que es necesario descargar esa revisión concreta.
- Solo está validado en una RTX PRO 6000 Blackwell (GB202, SM120, 96 GB); no hay datos de funcionamiento en otras GPU ni en configuraciones multi-GPU.
- La cuantización NVFP4 en las capas MLP puede introducir degradación de calidad frente al modelo BF16 original; no se publican evaluaciones de calidad que lo cuantifiquen.
- La caché KV en BF16 consume hasta 61,50 GiB, lo que limita el número de slots y la concurrencia efectiva según la longitud de las solicitudes.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; son riesgos generales de los modelos de lenguaje instruct.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar el rendimiento en castellano u otros idiomas.
- La licencia figura como "other" con nombre apache-license-2.0 y enlace a ai.google.dev/gemma/apache_2; conviene revisar los términos de uso de Gemma antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las fechas de creación y actualización son de finales de 2026, lo que indica un paquete muy reciente y poco contrastado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rickybrent/Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb202
- Revisión gb202 con el payload y README ampliado: https://huggingface.co/rickybrent/Gemma-4-31B-IT-NVFP4-HYPERFLARE-TP1-gb202/blob/gb202/README.md
- Checkpoint base cuantizado de NVIDIA: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Modelo borrador para especulación: https://huggingface.co/google/gemma-4-31B-it-assistant
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Release v0.7.5: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.5
- Documentación de contenedor de serving: https://github.com/NVIDIA/hyperflare-inference/blob/main/docs/packaging-and-release.md#serving-container
- Recetas de Hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
- Licencia: https://ai.google.dev/gemma/apache_2
