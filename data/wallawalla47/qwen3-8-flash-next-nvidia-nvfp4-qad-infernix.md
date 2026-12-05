# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix

## Resumen
Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix es un empaquetado del checkpoint de destilación con conciencia de cuantización (QAD) publicado por NVIDIA, `nvidia/Qwen3.8-Flash-Next-NVFP4-QAD`, convertido al formato propietario del motor Infernix por el usuario wallawalla47. El modelo subyacente es una variante de Qwen3.8-Flash-Next, un transformer multimodal de tipo mezcla de expertos (MoE) con 48 capas, 512 expertos enrutados por capa (top-10), un experto compartido por capa, un drafter MTP y torre de visión. Esta conversión no entrena nada nuevo: reproduce bit a bit los pesos de NVIDIA y los reorganiza para que Infernix pueda ejecutarlos en una única GPU de consumo.

La relevancia de este artefacto no está en el modelo en sí, sino en el objetivo de despliegue: ejecutar un MoE multimodal de gran tamaño en una RTX 5090 de 32 GB mediante una división entre caché de VRAM, RAM del sistema fijada (pinned) y una tabla PLE de n-gramas de 52 GB leída desde NVMe. Los 24.576 expertos enrutados (63,3 GiB) se reparten entre esos tres niveles de memoria, y la CPU calcula parte de los fallos de caché de cada capa.

Se trata de trabajo de aficionado, según declara el propio autor, con una receta de conversión y una model card generadas en gran parte con asistencia de IA. No es un artefacto oficial de NVIDIA ni de Qwen, y requiere una versión muy concreta del motor Infernix (commit `eac2b3d8` o posterior) para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (48 capas, 512 expertos enrutados por capa, top-10, experto compartido por capa, drafter MTP, torre de vision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-10 de 512 expertos enrutados por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y compartidos), MXFP8 (proyecciones GDN, atencion e indexer), BF16 (mezcladores de hiperconexion, proyecciones PLE, mezclador final y `lm_head`), FP8 (tabla PLE de n-gramas) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (con aviso de atribucion y Qwen Community License 1.0 incluidos) |
| Formato de pesos | `.infernix` propietario, en tres partes (32 GB + 32 GB + 13,7 GB) |

## Arquitectura y entrenamiento
El checkpoint base procede de 100 actualizaciones de optimizador de destilación con conciencia de cuantización (QAD) desde un profesor BF16 congelado, según la model card de NVIDIA citada por el autor. Respecto a la release NVFP4 previa de NVIDIA, la variante QAD cuantiza más componentes: los expertos compartidos pasan de BF16 a NVFP4 (entrenados por QAD) y las proyecciones GDN, de atención e indexer pasan de BF16 a MXFP8, con el indexer congelado. La tabla PLE de n-gramas, el drafter MTP, la torre de visión, los routers y el `lm_head` se mantienen congelados desde la release NVFP4. NVIDIA validó el checkpoint en GB300 con vLLM y MTP desactivado, y no reporta ganancia estadísticamente establecida de precisión frente a la misma receta sin QAD.

La conversión a Infernix es bit-exacta: los expertos NVFP4, las proyecciones MXFP8, los pesos BF16 y la tabla FP8 se conservan tal cual los almacena el checkpoint, y los expertos se ejecutan con la aritmética de 4 bits de NVIDIA. La innovación del empaquetado es de despliegue, no de modelado: Infernix trata el experto compartido NVFP4 como un registro de experto adicional por capa, residente en VRAM, ejecutado al final de la llamada de los expertos enrutados y con la misma aritmética de 4 bits y escalas de activación propias. El drafter MTP solo aporta velocidad, ya que el modelo completo verifica cada borrador. Existe una variante Dense8 que almacena en 8 bits los componentes que este checkpoint guarda en BF16, con perplejidad 3,4385 frente a 3,4422 y entre un 1,8 % y un 7,4 % más de velocidad de decodificación en dos ejecuciones.

## Capacidades
- Generación de texto conversacional multi-turno, según el pipeline declarado `image-text-to-text`.
- Procesamiento de imagen y texto combinados (torre de visión incluida en el checkpoint).
- Razonamiento de múltiples pasos y ejecución de agentes, por la naturaleza MoE del modelo base.
- Decodificación especulativa mediante el drafter MTP integrado, con verificación completa por el modelo principal.
- Tabla PLE de n-gramas para predicción de tokens, leída desde volumen externo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso
- Inferencia local de un MoE multimodal grande en hardware de consumo: el artefacto está diseñado explícitamente para ejecutarse en una sola RTX 5090 de 32 GB, repartiendo los 63,3 GiB de expertos enrutados entre caché de VRAM, RAM fijada y NVMe, lo que permite experimentar con un modelo de esta escala sin clúster.
- Investigación sobre decodificación especulativa: el drafter MTP integrado y la verificación completa por el modelo principal permiten medir la relación entre velocidad de borrador y tasa de aceptación en un entorno controlado.
- Evaluación de cuantización QAD frente a NVFP4 estándar: al conservar los pesos bit a bit, sirve para comparar la calidad de la receta QAD de NVIDIA contra su release NVFP4 original con el mismo motor.
- Procesamiento de documentos con imagen y texto: la torre de visión y el pipeline image-text-to-text permiten tareas de descripción, extracción o pregunta-respuesta sobre capturas y figuras.
- Prototipado de asistentes conversacionales con contexto largo: el modelo base Qwen3.8-Flash-Next está orientado a conversación multi-turno, y el empaquetado permite probarlo en estaciones de trabajo con una sola GPU.
- Estudio de sistemas de memoria jerárquica para MoE: la división entre VRAM, RAM fijada y volumen NVMe de 52 GB es un caso práctico para medir latencia y throughput según la tasa de aciertos de caché de expertos.
- Referencia para desarrolladores de motores de inferencia: la receta de conversión y el informe `conversion.json` documentan formatos y métodos por objeto, útiles para replicar el pipeline en otros motores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas internas de la variante Dense8: perplejidad 3,4385 frente a 3,4422 de este artefacto, y velocidades de decodificación de 254,0 y 269,4 tok/s frente a 249,4 y 250,8 tok/s en dos ejecuciones.

## Requisitos de hardware
- VRAM: 32 GB en una RTX 5090, según el diseño declarado; los expertos enrutados se reparten entre caché de VRAM y RAM fijada del sistema.
- RAM del sistema: debe alojar en pinned memory la parte de los 63,3 GiB de expertos enrutados que no cabe en VRAM; el tamaño exacto depende de la caché configurada.
- Almacenamiento: volumen PLE de n-gramas de 52 GB en FP8 sobre NVMe, descargado aparte del repositorio; el repositorio del modelo ocupa 77,7 GB.
- GPU recomendadas: RTX 5090 (Blackwell) es el objetivo declarado; no se documenta soporte para A100, H100 ni otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB, con el esquema de memoria jerárquica descrito.
- Despliegue: exclusivamente mediante el motor Infernix (C++/CUDA), compilado desde `main` en el commit `eac2b3d8` o posterior, o una release de Windows posterior a `windows-2026.11.07`. Las compilaciones anteriores fallan al arrancar con el error "missing logical parameter text/layers/0/moe/shared/gate". No hay soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: alrededor de 249-251 tok/s de decodificación en las dos ejecuciones citadas para este artefacto, medidas por el autor; no se detalla el hardware exacto ni la longitud de contexto de la prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Este artefacto (QAD-Infernix) | no disponible (48 capas, 512 expertos top-10) | no disponible | NVFP4 + MXFP8 + BF16 + FP8 | NVIDIA Open Model License | `.infernix` / Infernix |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix | mismos que este | no disponible | NVFP4 + MXFP8 + 8 bits en componentes BF16 | NVIDIA Open Model License | `.infernix` / Infernix |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | mismos que este | no disponible | NVFP4 en expertos enrutados, BF16 en compartidos y proyecciones | NVIDIA Open Model License | safetensors / vLLM en GB300 |

## Limitaciones y advertencias
- Artefacto de aficionado: el autor declara que la conversión, el motor y buena parte de la model card se generaron con IA y que el trabajo probablemente no sea completo ni exacto.
- Dependencia estricta del motor: solo funciona con Infernix en versiones concretas; no es portable a vLLM, llama.cpp u otros motores sin reconversión.
- Dependencia de un volumen externo: sin la tabla PLE de n-gramas de 52 GB en NVMe el modelo no es funcional; el repositorio no la incluye.
- Requisitos de memoria no triviales: además de los 32 GB de VRAM, necesita RAM del sistema suficiente para los expertos no cacheados y almacenamiento NVMe rápido, lo que limita su uso a estaciones de trabajo preparadas.
- Sin benchmarks públicos: no hay datos de MMLU, HumanEval, GSM8K ni similares en la información disponible, y NVIDIA no reporta ganancia de precisión estadísticamente establecida de QAD frente a su receta sin QAD.
- MTP no evaluado por NVIDIA en estos pesos: el drafter solo afecta a la velocidad en Infernix, pero no hay validación oficial de su comportamiento.
- Idiomas y contexto no documentados: no se puede confirmar cobertura multilingüe ni longitud de ventana a partir de la información disponible.
- Licencia restrictiva: NVIDIA Open Model License con obligaciones de atribución y convivencia con la Qwen Community License 1.0; conviene revisar ambas antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al ser un modelo conversacional multimodal, persisten los riesgos habituales de generación no verificada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4-QAD
- Release NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Variante Dense8: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-QAD-Dense8-Infernix
- Volumen PLE n-gramas (52 GB FP8): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix/blob/main/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix.ngram
- Repositorio del motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
