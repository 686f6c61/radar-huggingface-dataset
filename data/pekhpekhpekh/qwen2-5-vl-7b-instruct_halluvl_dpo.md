# PekhPekhPekh/qwen2.5-vl-7b-instruct_halluvl_dpo

## Resumen

qwen2.5-vl-7b-instruct_halluvl_dpo es un ajuste fino de Qwen2.5-VL-7B-Instruct, el modelo de vision-lenguaje de 7 mil millones de parametros desarrollado por el equipo Qwen de Alibaba. Lo publica el usuario PekhPekhPekh como artefacto de investigacion asociado al articulo *When Prompts Override Vision: Prompt-Induced Hallucinations in LVLMs* (NeurIPS 2026), y su proposito concreto es reducir las alucinaciones inducidas por el propio prompt en modelos de vision-lenguaje.

El modelo parte de la arquitectura Qwen2.5-VL (transformer con vision encoder ViT y proyector multimodal) y aplica un ajuste DPO con LoRA sobre el modelo de lenguaje, usando 20.000 pares de preferencia generados por Qwen2-VL-7B-Instruct. Los pesos LoRA se fusionan en el modelo completo, de modo que el resultado es un checkpoint denso de 8.292.166.656 parametros, listo para cargarse con transformers y la clase Qwen2_5_VLForConditionalGeneration.

Es relevante porque aborda un fallo documentado de los LVLM: cuando el texto del usuario contiene informacion erronea o sugestiva, el modelo tiende a ignorar la imagen y confirmar la premisa del prompt. El ajuste busca que el modelo mantenga la fidelidad a la evidencia visual en esos casos, manteniendo licencia Apache 2.0 y compatibilidad con text-generation-inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder ViT + proyector + LLM Qwen2.5), base Qwen2.5-VL-7B-Instruct |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en transformers, admite cuantizacion estandar de la libreria (bitsandbytes, GPTQ/AWQ via herramientas externas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 16,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct: un encoder visual tipo ViT que procesa imagenes y video, un proyector que alinea las representaciones visuales con el espacio del modelo de lenguaje y un LLM decoder-only de la familia Qwen2.5. El pipeline declarado es image-text-to-text, y el checkpoint se carga con Qwen2_5_VLForConditionalGeneration y AutoProcessor, usando qwen_vl_utils para el preprocesado de vision.

El entrenamiento consiste en un ajuste DPO (beta = 0,1) con LoRA aplicado unicamente al modelo de lenguaje, con rango 128, alpha 256, batch size 64, learning rate 2e-6 y una epoca, sobre 20.000 pares de preferencia generados por Qwen2-VL-7B-Instruct. Los pesos LoRA se fusionan posteriormente en el modelo completo, por lo que no hay adaptadores separados en el repo. La innovacion tecnica no esta en la arquitectura sino en el objetivo de alineamiento: penalizar respuestas que aceptan premisas erroneas del prompt frente a respuestas que se apoyan en la evidencia de la imagen.

## Capacidades

- Generacion de texto e image-text-to-text: descripcion de imagenes, respuesta a preguntas visuales y dialogos multi-turno con imagenes.
- Razonamiento visual con mayor resistencia a premisas erroneas del prompt, objetivo principal del ajuste HalluVL-DPO.
- Procesamiento de video, heredado de la base Qwen2.5-VL (el codigo de ejemplo usa process_vision_info con soporte de videos).
- Capacidades de codigo, matematicas y razonamiento general heredadas de Qwen2.5-VL-7B-Instruct.
- Soporte de tool calling y function calling: no confirmado de forma explicita en la informacion proporcionada; se asume el de la base, pero no esta verificado en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este ajuste.
- Capacidades multilingues: no documentadas en la model card; dependen de la base Qwen2.5-VL.
- Modo thinking: no disponible.

## Casos de uso

- Verificacion de imagenes en atencion al cliente: cuando un usuario afirma por texto algo que no coincide con la foto adjunta (por ejemplo, "el producto llego roto" con una imagen de un producto intacto), el modelo esta entrenado para contrastar la premisa con la evidencia visual en lugar de confirmarla.
- Moderacion de contenido multimodal: revision de publicaciones con imagen y texto donde el texto intenta sesgar la interpretacion de la imagen; el ajuste DPO reduce la probabilidad de que el modelo acepte la narrativa del usuario.
- Analisis documental con OCR y texto sugestivo: extraccion de datos de facturas o formularios donde el prompt contiene valores esperados erroneos; el modelo debe priorizar lo que aparece realmente en la imagen.
- Asistentes de accesibilidad: descripcion de escenas para personas con discapacidad visual, donde la fidelidad a la imagen es critica y una alucinacion inducida por el prompt puede tener consecuencias graves.
- Evaluacion de modelos y datos de alineamiento: uso como referencia en experimentos de robustez frente a alucinaciones inducidas por prompt, comparando contra la base Qwen2.5-VL-7B-Instruct.
- Investigacion en vision-lenguaje: reproduccion y extension del articulo de NeurIPS 2026, con licencia Apache 2.0 que facilita su uso en laboratorios y productos comerciales.
- Pipelines de inspeccion industrial: verificacion de imagenes de defectos donde el operario describe por texto un fallo concreto; el modelo debe validar la descripcion contra la imagen antes de confirmarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas con la base Qwen2.5-VL-7B-Instruct ni con otros modelos, y el articulo asociado no aporta cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16,6 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 20 y 24 GB de VRAM para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 9-10 GB de VRAM, viable en GPUs consumer de gama alta.
- Cuantizacion a 4 bits: alrededor de 5-6 GB de VRAM, viable en RTX 3060/4060 Ti de 8-12 GB con contexto limitado.
- GPUs recomendadas: A100 40/80 GB o H100 para produccion en bf16 con lotes grandes; RTX 4090 (24 GB) para bf16 en lote 1; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits.
- Cabe en GPU consumer: si, con cuantizacion. En bf16 requiere al menos 24 GB, por lo que una RTX 4090 es el minimo practico.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag endpoints_compatible), vLLM (soporte de Qwen2.5-VL en versiones recientes), llama.cpp/Ollama solo si se generan pesos GGUF, que no se distribuyen en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-vl-7b-instruct_halluvl_dpo | 8,29 B | no disponible | LVLM con DPO anti-alucinacion inducida por prompt | Apache 2.0 | Hugging Face, 3 descargas |
| Qwen/Qwen2.5-VL-7B-Instruct | 8,29 B | no disponible en la informacion | LVLM generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2-VL-7B-Instruct | ~8,3 B | no disponible en la informacion | LVLM generalista, generador de los pares de preferencia | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria (p. ej. modelos LVLM de 7-8 B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa de rendimiento frente a la base no esta disponible; el unico diferencial documentado es el proceso de DPO sobre 20.000 pares de preferencia orientado a reducir alucinaciones inducidas por prompt.

## Limitaciones y advertencias

- Modelo de investigacion con 3 descargas y 0 likes: no hay evidencia de validacion independiente ni de uso en produccion.
- El ajuste se limita a alucinaciones inducidas por prompt; no se documenta mejora frente a otros tipos de alucinacion visual (objetos inexistentes, errores de conteo, etc.).
- Los pares de preferencia fueron generados por Qwen2-VL-7B-Instruct, por lo que el sesgo del generador puede transferirse al ajuste.
- No se documentan sesgos demograficos, culturales ni linguisticos especificos de este checkpoint.
- Idiomas soportados no declarados; el comportamiento multilingue depende de la base y no esta verificado tras el DPO.
- Riesgo de alucinacion residual: el DPO reduce pero no elimina el problema; en produccion se recomienda validacion adicional y umbrales de confianza.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia y los terminos de la base Qwen2.5-VL-7B-Instruct.
- No se distribuyen pesos GGUF ni cuantizaciones listas; el despliegue en CPU o GPUs de gama baja requiere conversion manual.
- Longitud de contexto no declarada en la model card; hay que consultar la documentacion de la base para planificar el dimensionamiento de la cache KV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PekhPekhPekh/qwen2.5-vl-7b-instruct_halluvl_dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo asociado: *When Prompts Override Vision: Prompt-Induced Hallucinations in LVLMs*, Khayatan et al., NeurIPS 2026 (sin URL directa en la informacion proporcionada)
- Repositorio de la familia Qwen2.5-VL: no disponible en la informacion proporcionada
- Demo o space: no disponible en la informacion proporcionada
