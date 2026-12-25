# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix es un artefacto de cuantización publicado por el usuario wallawalla47 que empaqueta el checkpoint NVIDIA Qwen3.8-Flash-Next-NVFP4-QAD (una destilación con cuantización consciente, QAD, de Qwen3.8-Flash-Next) en el formato nativo del motor Infernix, un runtime C++/CUDA que permite ejecutar el modelo completo en una única RTX 5090 de 32 GB. El modelo es multimodal (pipeline image-text-to-text), conversacional, y emplea arquitectura Mixture-of-Experts con expertos enrutados en NVFP4, proyecciones en MXFP8, un drafter MTP para decodificación especulativa y torre de visión.

La relevancia del artefacto no está en las capacidades del modelo base, sino en la ingeniería de despliegue: reparte 24.576 expertos enrutados (63,3 GiB) entre una caché en VRAM y memoria de host fijada, con el CPU calculando parte de los fallos de caché de cada capa, y delega una tabla n-gram PLE de 52 GB (no incluida en el repositorio) a una unidad NVMe. Según la model card, la variante Dense8 alcanza 254,0 y 269,4 tokens/s frente a los 249,4 y 250,8 tokens/s de la conversión bit-exacta, con una perplejidad de 3,4385 frente a 3,4422.

El autor advierte explícitamente de que se trata de trabajo amateur generado en gran parte con ayuda de IA y que puede ser incompleto o inexacto. Requiere una versión concreta del motor Infernix (commit `eac2b3d8` o posterior en `main`, o una release de Windows posterior a `windows-2026.11.07`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con 48 capas, 512 expertos enrutados por capa (top 10), un experto compartido NVFP4 por capa, drafter MTP y torre de vision |
| Parametros totales | no disponible (el repositorio ocupa 76,8 GB; los 24.576 expertos enrutados suman 63,3 GiB) |
| Parametros activos | no disponible (top 10 de 512 expertos enrutados por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y compartidos), MXFP8 (proyecciones GDN, atencion e indexer), 8 bits para las clases que NVIDIA conserva en BF16 (hiper-conexiones, proyecciones PLE, mixer final y `lm_head`); tabla n-gram PLE en FP8 |
| Idiomas soportados | no disponible (la model card indica que los idiomas no estan listados) |
| Licencia | NVIDIA Open Model License (con aviso de atribucion; el modelo base incluye Qwen Community License 1.0) |
| Formato de pesos | `.infernix` propietario del motor Infernix, en 3 particiones (32.000.000.000 + 32.000.000.000 + 12.536.650.752 bytes) mas un `.conversion.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next-NVFP4-QAD de NVIDIA, descrito en su model card como una cuantización de destilación consciente de cuantización (QAD) obtenida mediante 100 actualizaciones de optimizador a partir de un profesor congelado en BF16. Respecto a la release NVFP4 convencional de NVIDIA, la versión QAD cuantiza de forma adicional los expertos compartidos a NVFP4 (entrenados con QAD) y las proyecciones GDN, de atención e indexer a MXFP8 (indexer congelado), mientras que la tabla n-gram PLE, el drafter MTP, la torre de visión, los routers y `lm_head` se conservan congelados de la release NVFP4. La arquitectura tiene 48 capas con 512 expertos enrutados por capa y top 10, lo que da un total de 24.576 expertos enrutados.

Esta conversión concreta (Dense8) conserva bit-exactos los expertos NVFP4, las proyecciones MXFP8 y la tabla n-gram FP8 de NVIDIA, y almacena en 8 bits las clases que el checkpoint mantiene en BF16: mixers de hiper-conexión, proyecciones PLE, mixer final y `lm_head`. El motor Infernix ejecuta el experto compartido NVFP4 como un registro de experto adicional por capa, residente en VRAM, al final de la llamada de los expertos enrutados, usando la aritmética de 4 bits y las escalas de activación de estos. El reparto entre VRAM (expertos calientes), RAM de host fijada (el resto) y CPU (cálculo de parte de los fallos) permite sostener el modelo en 32 GB de VRAM. La model card indica que NVIDIA validó el checkpoint en GB300 con vLLM con MTP desactivado y no reportó una mejora estadísticamente establecida de precisión frente a la misma receta sin QAD.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprensión de imagen y texto combinados mediante la torre de visión incluida en el checkpoint.
- Razónamiento y matemáticas: no se detalla en la información disponible.
- Generación de código: no se detalla en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no enumera idiomas.
- Decodificación especulativa mediante drafter MTP integrado (en Infernix, el model completo verifica cada borrador, por lo que el borrador solo afecta a la velocidad).
- Posible bucle iterativo mediante el `loop-adapter` incluido (Looped Qwen3.8-Flash-Next, de Jason Titus, posterior a alesha-pro, licencia MIT, cuatro archivos).

## Casos de uso

- Asistente multimodal conversacional en estación de trabajo local: ejecutar un modelo MoE de 48 capas con visión sobre una única RTX 5090 de 32 GB, usando el reparto VRAM/RAM/NVMe descrito, es adecuado para prototipado e investigación que no puede depender de API externas.
- Experimentación con decodificación especulativa MTP: el artefacto incluye el drafter MTP y el motor lo usa para acelerar la generación mientras el modelo completo verifica cada borrador, lo que permite medir el efecto del borrador sobre throughput sin comprometer la exactitud de la salida.
- Investigación en cuantización y destilación consciente de cuantización: al conservar bit-exactas las capas NVFP4, MXFP8 y la tabla FP8, sirve como referencia reproducible para comparar recetas de cuantización frente a la variante bit-exacta Infernix.
- Evaluación de arquitecturas MoE de gran número de expertos en hardware de consumo: 24.576 expertos enrutados con top 10 y gestión de caché VRAM/RAM/CPU es un banco de pruebas para estudiar el equilibrio entre memoria y latencia en inferencia de MoE.
- Despliegue de inferencia local en entornos con GPU Blackwell (sm_120 / RTX 5090) y NVMe rápido: útil cuando se requiere privacidad de datos o ausencia de conectividad y el presupuesto de hardware es una sola GPU de consumo.
- Prototipado de aplicaciones image-text-to-text con adaptación por bucle (`loop-adapter`): permite experimentar con refinamiento iterativo de respuestas sobre un modelo multimodal sin reentrenar.
- Benchmarking de motores de inferencia: comparar Infernix frente a vLLM (que NVIDIA usó en GB300 con MTP desactivado) en cuanto a throughput y perplejidad sobre las mismas pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento reportados por el autor son:

| Metrica | Dense8 (este artefacto) | Variante bit-exacta Infernix |
|---|---|---|
| Perplejidad | 3,4385 | 3,4422 |
| Tokens/s (dos ejecuciones) | 254,0 y 269,4 | 249,4 y 250,8 |
| Diferencia de velocidad | referencia | entre 1,8 % y 7,4 % más lenta |

La model card de NVIDIA tampoco reporta una ganancia de precisión en tareas estadísticamente establecida para la receta QAD frente a la misma receta sin QAD, y no evaluó MTP sobre estos pesos.

## Requisitos de hardware

- VRAM: 32 GB en una única RTX 5090. Los 24.576 expertos enrutados (63,3 GiB) se reparten entre caché en VRAM y RAM de host fijada; parte de los fallos de cada capa se calcula en CPU.
- Modelo encaminado a GPU Blackwell (sm_120); la model card cita explícitamente RTX 5090 (32 GB) y GB300 para la validación de NVIDIA con vLLM.
- No cabe en GPU de consumo anteriores en su totalidad; la configuración documentada asume RTX 5090 más RAM de host fijada, almacenamiento NVMe y CPU.
- Almacenamiento: los pesos ocupan 76,8 GB en tres particiones `.infernix`, más una tabla n-gram PLE de 52 GB en FP8 que debe residir en una unidad NVMe y no está incluida en este repositorio.
- Motor de despliegue: Infernix (C++/CUDA), compilado desde `main` en el commit `eac2b3d8` o posterior, o una release de Windows posterior a `windows-2026.11.07`. Las builds anteriores fallan al arrancar con el error "missing logical parameter text/layers/0/moe/shared/gate".
- Opción de despliegue alternativa: NVIDIA validó el checkpoint base en GB300 con vLLM con MTP desactivado; esta conversión `.infernix` está pensada para Infernix, no para vLLM, llama.cpp ni Ollama.
- Latencia y throughput medidos: 254,0 y 269,4 tokens/s en dos ejecuciones sobre la configuración descrita; la variante bit-exacta rinde 249,4 y 250,8 tokens/s.
- El dueño del repo hace constar `inference: false` como metadato de la model card, es decir, no hay un camino de inferencia estandarizado en Hugging Face para este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix (este) | MoE, 48 capas, 24.576 expertos enrutados (top 10); perplejidad 3,4385 | no disponible | 254,0 / 269,4 tok/s en RTX 5090 | NVIDIA Open Model License | Hugging Face, 76,8 GB, requiere Infernix y n-gram PLE de 52 GB |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix (bit-exacta) | Los mismos pesos, sin recuantizar a 8 bits las clases BF16; perplejidad 3,4422 | no disponible | 249,4 / 250,8 tok/s (entre 1,8 % y 7,4 % más lenta) | NVIDIA Open Model License | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4-QAD (checkpoint base, rev. a874339c) | MoE, 48 capas, mismos expertos; proyecciones MXFP8 | no disponible | Validado en GB300 con vLLM y MTP desactivado; sin mejora de precisión reportada frente a la receta sin QAD | NVIDIA Open Model License | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 (release anterior) | Expertos enrutados NVFP4, expertos compartidos en BF16, proyecciones en BF16 | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |

## Limitaciones y advertencias

- Trabajo amateur: la model card advierte de que el artefacto, la receta de conversión, el motor y gran parte de la documentación se hicieron con ayuda de IA (mayoritariamente Claude Opus 5.5) y pueden ser incompletos o inexactos.
- Dependencia crítica de un volumen externo: sin la tabla n-gram PLE FP8 de 52 GB (no incluida en este repositorio), el modelo no funciona según la configuración descrita.
- Compatibilidad frágil: solo arranca con Infernix compilado en `eac2b3d8` o posterior; las builds previas abortan por el parámetro lógico ausente `text/layers/0/moe/shared/gate`.
- Cuantización agresiva: las clases que NVIDIA conserva en BF16 (hiper-conexiones, proyecciones PLE, mixer final, `lm_head`) se almacenan en 8 bits en esta variante Dense8, lo que puede afectar ligeramente a la precisión frente a la variante bit-exacta, aunque la perplejidad medida es ligeramente inferior (3,4385 frente a 3,4422).
- Riesgo de alucinación: no se aporta evaluación de tasas de alucinación; al ser un modelo cuantizado y destilado sin ganancia de precisión reportada, se recomienda validación humana en producción.
- Sesgos: no disponible; la model card no incluye análisis de sesgos.
- Idiomas: no disponibles; la ficha de Hugging Face no enumera idiomas soportados.
- Ventana de contexto: no disponible.
- Licencia: NVIDIA Open Model License con aviso de atribución; el modelo base incluye además Qwen Community License 1.0. Deben revisarse sus términos antes de uso comercial, en especial las cláusulas de redistribución y aviso.
- Rendimiento: el checkpoint QAD no muestra una mejora de precisión estadísticamente establecida frente a la receta sin QAD según NVIDIA, y MTP no fue evaluado sobre estos pesos; en Infernix el drafter solo afecta a velocidad, no a la corrección de la salida.
- Requisitos de infraestructura elevados para ser un modelo de 32 GB de VRAM: RAM de host fijada, NVMe de al menos 52 GB libres, GPU Blackwell y compilación de un motor concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4-QAD
- Release NVFP4 convencional de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Variante bit-exacta Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix
- Repositorio del volumen n-gram: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Volumen n-gram FP8 de 52 GB: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
