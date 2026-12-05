# RationallyPrime/Minimax-h3-Singularity-ref2va-v2-NVFP4

## Resumen

Minimax-h3 Singularity V2 Ref2VA NVFP4 es una conversión cuantizada del transformer de difusión Singularity V2 Ref2VA, un modelo de generación de vídeo a partir de imágenes de referencia para la familia MiniMax H3. Lo publica el usuario RationallyPrime en Hugging Face y deriva del modelo base WarmBloodAban/Minimax-h3_Singularity, que a su vez se apoya en MiniMaxAI/MiniMax-H3. No se trata de un modelo entrenado desde cero: es exclusivamente una conversión de pesos a formatos de baja precisión (NVFP4 y FP8) para reducir el espacio en disco y acelerar la inferencia en ComfyUI.

El resultado es un único archivo safetensors de 34,4 GB (985 tensores) que empaqueta el transformer de difusión con 180 capas cuantizadas de forma mixta: las capas MLP en NVFP4 y las proyecciones de atención y AdaLN en FP8. El objetivo es hacer viable el despliegue del modelo en GPUs de nueva generación con soporte nativo de FP4, en particular arquitecturas Blackwell (compute capability 10.0 o superior) con builds de torch compilados para CUDA 13.

Su relevancia es práctica: los modelos de vídeo de gran tamaño son costosos de almacenar y servir, y esta conversión rebaja el peso del transformer a poco más de la mitad respecto al original en bf16 (66,3 GB), manteniendo intactas las capas sensibles (embeddings temporales, proyecciones de parche, capa final y token refiner). La ficha del autor no aporta métricas de calidad ni de velocidad, por lo que cualquier evaluación de rendimiento queda pendiente de validación por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) para generación de vídeo, con proyecciones de atención y AdaLN; derivado de MiniMax H3 |
| Parametros totales | no disponible (el repo pesa 34,4 GB en NVFP4/FP8 mixto; el bf16 de origen, 66,28 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en capas MLP (bloques 2-46); FP8 `float8_e4m3fn` con escala tensor-wise en `attn.qkv_proj` y `adaln_proj.linear` (bloques 2-46); resto sin cuantizar |
| Idiomas soportados | no disponible (modelo de vídeo; no se declaran idiomas) |
| Licencia | apache-2.0 (declarada en el repo de origen y replicada); el modelo base MiniMax-H3 tiene su propia licencia que debe consultarse |
| Formato de pesos | safetensors de archivo único (`Minimax-h3_Singularity_ref2va_v2_nvfp4_mixed.safetensors`), compatible con ComfyUI (`comfy_quant`) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión (DiT) orientado a la generación de vídeo condicionada por imágenes de referencia (reference-to-video). La conversión no altera la arquitectura: se limita a eliminar el prefijo `model.diffusion_model.` de los 535 tensores de origen y a aplicar cuantización con redondeo aprendido mediante la herramienta convert_to_quant 1.4.1 (`ctq`), ejecutada en una NVIDIA B300 con torch 2.10.0+cu130. El perfil de capas proviene sin cambios de rockerBOO/minimax-h3-nvfp4-convrot (`minimax_h3_layer_config.json`).

La asignación de precisión es selectiva. Las capas `mlp.fc1` y `mlp.fc2` de los bloques 2 a 46 (90 capas) se guardan en NVFP4; `attn.qkv_proj` y `adaln_proj.linear` de esos mismos bloques (otras 90 capas) se guardan en FP8 `float8_e4m3fn` con escala tensor-wise. Los bloques 0, 1, 47, 48 y 49, así como `attn.out_proj`, `condition_proj`, `time_embedder`, las proyecciones de parche, `final_layer` y `token_refiner`, permanecen sin cuantizar. El paso de poda de AdaLN se omitió de forma deliberada para conservar los pesos de `time_embedder` y de `adaln_proj.linear` a tamaño completo, evitando sustituir componentes específicos de Singularity por tablas del modelo base; por eso el archivo es mayor que otras cuantizaciones de H3 podadas.

No se describe ningún entrenamiento, ajuste fino, RLHF ni DPO en esta conversión. El autor no incluye bloque `config` en la cabecera del safetensors, pero sí metadatos `comfy_quant` por tensor y un encabezado `_quantization_metadata` que lista las 180 capas cuantizadas con su formato.

## Capacidades

- Generación de vídeo a partir de imágenes de referencia (reference-to-video), el caso de uso principal declarado por el pipeline `image-to-video`.
- Generación de vídeo condicionada por imagen (image-to-video) mediante el pipeline de ComfyUI.
- Ejecución dentro de ComfyUI con el nodo estándar `UNETLoader` (Load Diffusion Model) y `weight_dtype` en `default`.
- Inferencia con operaciones nativas NVFP4 en GPUs Blackwell (compute capability 10.0 o superior) y torch con CUDA 13.
- Compatibilidad con metadatos `comfy_quant` para que ComfyUI reconozca automáticamente los formatos por capa.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, texto, audio ni multilingüismo; es un modelo generativo de vídeo.

## Casos de uso

- Prototipado de vídeo generativo en ComfyUI: cargar el safetensors con `UNETLoader` y encadenarlo a los nodos de muestreo y decodificación de vídeo para generar clips a partir de una imagen de referencia, aprovechando que el archivo único simplifica la gestión de pesos.
- Producción de vídeo publicitario a partir de una imagen de producto: usar la imagen como referencia y generar variaciones animadas del producto para campañas, reduciendo el coste de almacenamiento del transformer gracias al formato NVFP4.
- Iteración creativa en estaciones con GPU Blackwell: al necesitar compute capability 10.0, encaja en flujos de trabajo de estudio con GPUs de nueva generación donde la inferencia FP4 nativa ofrece ventaja frente a bf16.
- Investigación en cuantización de modelos de difusión: sirve como caso de estudio de un esquema mixto NVFP4/FP8 con capas sensibles preservadas en precisión completa, útil para comparar calidad frente al bf16 de origen.
- Despliegue en entornos con restricciones de VRAM: el archivo de 34,4 GB frente a los 66,3 GB del bf16 permite cargar el transformer en GPUs con menos memoria, siempre que se cumpla el requisito de FP4 nativo.
- Integración en pipelines de postproducción: generar tomas de referencia animadas para previsualización (previs) antes del rodaje, usando imágenes fijas como condicionamiento.
- Evaluación comparativa de cuantizaciones: al existir variantes podadas y no podadas de H3, este modelo permite medir el impacto de conservar `time_embedder` y `adaln_proj.linear` a tamaño completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las mediciones de velocidad y calidad de imagen están pendientes y que no reclama ninguna.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el archivo pesa 34,4 GB, por lo que la carga de pesos requiere al menos esa cantidad de memoria, más el espacio para activaciones y el resto del pipeline de vídeo.
- GPU recomendadas: NVIDIA B300 (plataforma usada por el autor para la conversión y la prueba de carga); en general, GPUs con compute capability 10.0 o superior para FP4 nativo.
- Compatibilidad con GPU de consumo: no confirmada; las RTX 40xx (Ada, compute capability 8.9) no cumplen el requisito de FP4 nativo, por lo que no se garantiza su funcionamiento sin una ruta de fallback no documentada.
- Software: ComfyUI 0.46.4 con comfy-kitchen 0.2.41, torch 2.10.0+cu130 y build de CUDA 13 (`cu130`).
- Opciones de despliegue: ComfyUI con `UNETLoader`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo en este formato).
- Latencia y throughput: no disponibles; el autor no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros / peso | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| RationallyPrime/Minimax-h3-Singularity-ref2va-v2-NVFP4 | 34,4 GB (NVFP4/FP8 mixto) | no disponible | safetensors único para ComfyUI | apache-2.0 | Conversión sin poda AdaLN; requiere FP4 nativo |
| WarmBloodAban/Minimax-h3_Singularity (origen) | 66,28 GB (bf16) | no disponible | safetensors bf16 | apache-2.0 | Modelo de referencia sin cuantizar |
| rockerBOO/minimax-h3-nvfp4-convrot | no disponible | no disponible | NVFP4 con perfil de capas | no disponible | Aporta el `minimax_h3_layer_config.json` usado aquí |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | no disponible | licencia propia de MiniMax | Modelo fundacional de la familia H3 |

## Limitaciones y advertencias

- No hay métricas de calidad ni de velocidad: el autor declara que las mediciones están pendientes, por lo que no se puede afirmar que la cuantización preserve la calidad del bf16 original.
- Requisito de hardware restrictivo: FP4 nativo exige compute capability 10.0 o superior y torch con CUDA 13; en GPUs anteriores el modelo puede no cargar o no ejecutarse correctamente.
- Licencia doble: el repo replica apache-2.0, pero el modelo base MiniMax-H3 tiene su propia licencia que debe revisarse antes de cualquier uso comercial.
- Sin bloque `config` en la cabecera: la integración depende de los metadatos `comfy_quant` y del pipeline de ComfyUI; otros entornos pueden requerir configuración manual.
- Conversión sin poda AdaLN: el archivo es más grande que otras cuantizaciones podadas de H3, lo que puede afectar al consumo de VRAM frente a alternativas.
- Riesgo de artefactos y alucinación visual: al ser un modelo generativo de vídeo, puede producir inconsistencias temporales o contenido no fiel a la imagen de referencia; no se documenta ningún filtro de seguridad.
- Idiomas no declarados: no se especifica soporte multilingüe ni de texto; no debe asumirse ninguna capacidad lingüística.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un modelo fundacional de vídeo puede heredar los del dataset original, no descrito en esta ficha.
- Repo con 0 descargas y 1 like en el momento de la consulta: sin validación comunitaria ni reportes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RationallyPrime/Minimax-h3-Singularity-ref2va-v2-NVFP4
- Modelo de origen: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Perfil de capas NVFP4: https://huggingface.co/rockerBOO/minimax-h3-nvfp4-convrot
- Herramienta de conversión: https://github.com/silveroxides/convert_to_quant
