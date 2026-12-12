# Winnougan/MiniMax-H3-INT4_Convrot_ComfyUI

## Resumen

MiniMax H3 INT4 ConvRot para ComfyUI es un conjunto de checkpoints cuantizados del modelo de generación de vídeo MiniMax H3, publicados por el usuario Winnougan en Hugging Face. El paquete incluye los transformadores de difusión para las variantes ref2va (referencia a vídeo y audio) y fl2va (primer y último fotograma a vídeo y audio), además de un codificador de texto cuantizado de estilo Qwen3.5-VL, todo ello en formato W4A8 con rotación ConvRot y poda aplicada. El objetivo es reducir de forma drástica la huella de memoria respecto a los pesos originales en BF16/FP16 para poder ejecutar MiniMax H3 en GPU de consumo.

La relevancia de esta publicación es doble. Por un lado, demuestra que el esquema de cuantización `asym_w4a8_int8` ya está integrado en la rama principal de ComfyUI (desde el 7 de agosto de 2026), lo que elimina la necesidad de compilar ramas personalizadas. Por otro, incluye variantes "FastV2 Unlocked" sin censura en tres niveles de cuantización (W4A8, W4A4 e INT8), lo que permite ajustar el equilibrio entre VRAM y calidad.

No obstante, se trata de un repositorio de cuantización, no de un modelo original: la model card deja el campo `base_model` sin completar (`TODO-add-base-model-repo-link`), no documenta el número de parámetros, la longitud de contexto ni los idiomas soportados, y no aporta resultados de benchmarks. Toda la información sobre el modelo base MiniMax H3 debe consultarse en su repositorio oficial, que no se enlaza en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (transformador de difusión para vídeo/audio) con codificador de texto tipo Qwen3.5-VL; cuantización W4A8 ConvRot con poda |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (asym_w4a8_int8: pesos INT4 rotados ConvRot con codebook Lloyd-Max y escalas de grupo FP8, GEMM en INT8), INT8 ConvRot y W4A4 en las variantes FastV2 Unlocked |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivos `*.safetensors` con metadatos `comfy_quant`) |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: son conversiones de pesos de MiniMax H3. La arquitectura subyacente es un transformador de difusión para generación conjunta de vídeo y audio, acompañado de un codificador de texto de estilo Qwen3.5-VL cuyo torre de visión (`visual.*`) se mantiene sin cuantizar, mientras que solo la parte de modelo de lenguaje se convierte a W4A8. Se ofrecen dos variantes funcionales del difusor: ref2va, para generación de vídeo y audio a partir de imágenes de referencia, y fl2va, para generación a partir del primer y último fotograma.

La innovación técnica está en el esquema de cuantización `asym_w4a8_int8` con rotación ConvRot: pesos de 4 bits empaquetados con codebook Lloyd-Max, escalas de grupo en FP8 (`weight_s_rel`), escala opcional por canal en FP32 (`weight_s_channel`) y ejecución sobre GEMM en INT8. El tamaño de grupo por defecto es 16 y el grupo de rotación ConvRot es 256. Los difusores incorporan además poda para reducir aún más el tamaño. El formato no requiere datos de calibración en inferencia y está soportado en la rama principal de ComfyUI desde el 7 de agosto de 2026, con detección automática de los campos W4A8 por parte del cargador. No se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de imágenes de referencia (ref2va), con audio asociado.
- Generación de vídeo a partir del primer y último fotograma (fl2va), con audio asociado.
- Generación de audio conjunta con el vídeo en ambas variantes.
- Codificación de texto e imagen mediante el codificador Qwen3.5-VL, con la torre de visión preservada en precisión original.
- Integración nativa con flujos de trabajo estándar de MiniMax H3 en ComfyUI.
- Variantes "FastV2 Unlocked" sin censura, en tres niveles de cuantización (W4A8, W4A4 e INT8).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de image-to-video en GPU de consumo: los checkpoints W4A8 reducen la huella frente a BF16/FP16, lo que permite iterar sobre flujos de ComfyUI en equipos de gama alta para consumidor sin acceso a clústeres de GPU.
- Generación de vídeo con audio a partir de una imagen de referencia: la variante ref2va permite crear clips con pista de audio sincronizada partiendo de una sola imagen, útil para previsualizaciones de producto o contenido para redes.
- Interpolación entre primer y último fotograma: la variante fl2va sirve para generar transiciones coherentes entre dos imágenes dadas, aplicable a animáticas, storyboards y efectos de montaje.
- Evaluación de cuantización en pipelines de investigación: el repositorio ofrece el mismo difusor en W4A8, W4A4 e INT8, lo que permite medir la degradación de calidad frente al coste de VRAM en un entorno controlado con ComfyUI.
- Despliegue de demostraciones interactivas: al requerir solo ComfyUI mainline posterior al 7 de agosto de 2026, se puede montar una demo local o en una instancia cloud con GPU única sin compilar ramas personalizadas.
- Experimentación con contenido sin restricciones: las variantes FastV2 Unlocked están pensadas para investigación sobre generación sin filtros, con la advertencia de que la responsabilidad de uso recae en el desplegador.
- Flujos de posproducción asistida: generación de clips de relleno o B-roll a partir de fotogramas clave, integrable en un pipeline de edición que consuma los vídeos exportados por ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad (FVD, CLIP score, métricas de audio) ni comparaciones cuantitativas frente a los pesos BF16 o INT8, y solo advierte de una "degradación menor" esperada por la poda y la cuantización W4A8.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 112,4 GB en total, pero ese tamaño agrega todos los checkpoints (ref2va, fl2va, codificador de texto y variantes FastV2 en W4A8, W4A4 e INT8); la VRAM necesaria para cargar un único difusor cuantizado no se documenta.
- GPU recomendadas: no disponible. El objetivo declarado es ejecutar MiniMax H3 en GPU de consumo, pero no se enumeran modelos concretos (RTX 4090, A100, H100, etc.).
- Compatibilidad con GPU de consumo: es el propósito del proyecto, pero sin cifras de VRAM publicadas no puede confirmarse qué tarjetas concretas son suficientes.
- Opciones de despliegue: ComfyUI en rama principal con soporte de `asym_w4a8_int8` en `comfy/ops.py` y `comfy/quant_ops.py` (fusionado el 7 de agosto de 2026). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para un difusor de vídeo.
- Latencia y throughput: no disponibles. La model card señala que el rendimiento de los kernels de cuantización en algunas rutas de GEMM INT8 y desquantización aún se está ajustando en comfy-kitchen, por lo que la ganancia de velocidad frente a BF16 puede variar según la GPU y la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax H3 INT4 ConvRot (este repo) | no disponible | no disponible | W4A8, INT8, W4A4 | Apache 2.0 | Hugging Face, requiere ComfyUI mainline post 2026-08-07 |
| MiniMax H3 original (BF16/FP16) | no disponible | no disponible | ninguna | no disponible en esta ficha | Repositorio oficial no enlazado en la model card |
| Alternativas de image-to-video de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoría: la model card no identifica el repositorio base ni aporta parámetros, contexto o métricas de calidad.

## Limitaciones y advertencias

- La poda y la cuantización W4A8 implican una degradación de calidad respecto al modelo en BF16/INT8; el autor la califica de "menor" pero no la cuantifica.
- El campo `base_model` está sin completar, lo que dificulta la trazabilidad y la verificación de los pesos originales.
- El repositorio tiene 0 descargas y 45 likes, con creación en agosto de 2026 y última actualización en septiembre de 2026: es un artefacto reciente y poco validado por la comunidad.
- Las variantes FastV2 Unlocked están explícitamente sin censura; su uso en producción conlleva riesgos de contenido no filtrado y responsabilidad legal para el desplegador.
- Dependencia estricta de una versión de ComfyUI posterior al 7 de agosto de 2026; versiones anteriores no cargarán los campos W4A8.
- El rendimiento de los kernels INT8 aún está en ajuste, por lo que la ventaja de velocidad frente a BF16 no está garantizada.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe del codificador de texto.
- La licencia Apache 2.0 permite uso comercial, pero al no estar identificado el modelo base no puede confirmarse que sus términos se hereden sin restricciones adicionales.
- Riesgo de alucinación y artefactos visuales o de audio inherente a los modelos generativos de vídeo, no evaluado en la documentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Winnougan/MiniMax-H3-INT4_Convrot_ComfyUI
- Póster del modelo: https://huggingface.co/Winnougan/MiniMax-H3-INT4_Convrot_ComfyUI/resolve/main/Misc/Winnougan_MMH3_Poster.png
- Repositorio del modelo base: no disponible (la model card indica `TODO-add-base-model-repo-link`)
- Paper, blog o demo oficiales de MiniMax H3: no disponibles en la información proporcionada
