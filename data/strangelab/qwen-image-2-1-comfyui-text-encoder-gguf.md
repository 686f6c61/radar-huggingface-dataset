# strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF

## Resumen

Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF es una cuantización GGUF del encoder multimodal Qwen3-VL-8B-Instruct, publicada por el usuario strangelab para su uso como codificador de texto y visión en flujos de edición de imagen de Qwen-Image 2.1 dentro de ComfyUI. No es un modelo generativo de imágenes en sí: sustituye únicamente al fichero `qwen3vl_8b_int8_convrot.safetensors` que ComfyUI emplea por defecto para condicionar el modelo de difusión, manteniendo el modelo de difusión, el VAE y cualquier potenciador de prompt aparte.

El interés práctico está en el ahorro de memoria: el fichero ocupa 6,01 GB frente a los 9,35 GB del encoder INT8 de referencia, con una cuantización mixta Q4_K_M en los pesos y Q8 en las capas de atención. Según las mediciones del autor, la similitud coseno media de la condicionamiento positivo frente al INT8 original es de 0,967 en ocho fotografías reservadas y de 0,972 en cinco prompts de texto, muy por encima del W4A8 oficial de ComfyUI (0,861).

El modelo base tiene 8.144.793.840 parámetros, licencia Apache 2.0 y soporte de inglés y chino. Se distribuye como un único GGUF que carga con el plugin estándar ComfyUI-GGUF sin necesidad de un mmproj separado ni de otro plugin de encoder de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), cuantizado en GGUF; pesos Q4_K_M con capas de atención en Q8 |
| Parametros totales | 8.144.793.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con atención Q8 (fichero único); el autor menciona además variantes W4A8 e INT8 de referencia de ComfyUI |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un solo fichero, sin mmproj separado) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen3-VL-8B-Instruct de Qwen (Alibaba), un transformer multimodal de 8B parámetros que procesa texto e imagen de forma conjunta. La cuantización aplicada por strangelab combina pesos Q4_K_M para el grueso de la red con precisión Q8 en las capas de atención, una decisión orientada a preservar la fidelidad de las representaciones de condicionamiento que alimentan al modelo de difusión de Qwen-Image 2.1.

No se dispone de información sobre el entrenamiento original del modelo base en la documentación proporcionada (número de tokens, composición del dataset, RLHF/DPO). La model card del autor se centra exclusivamente en el proceso de cuantización y en la validación de la fidelidad de las condicionamiento frente al encoder INT8 de referencia, medida mediante similitud coseno sobre la salida positiva enviada al modelo de imagen, sin muestreo de difusión.

## Capacidades

- Codificación de texto e imagen para condicionamiento de Qwen-Image 2.1 en tareas de edición de imagen (image-to-image).
- Procesamiento conjunto de prompts de texto y fotografías de referencia en un único encoder.
- Compatibilidad con el nodo CLIPLoader (GGUF) de ComfyUI-GGUF seleccionando el tipo `qwen_image`.
- Soporte de inglés y chino.
- Funciona sin mmproj separado ni plugin adicional de encoder de texto.
- No incluye generación de imágenes: el modelo de difusión, el VAE y el potenciador de prompt Qwen3.5 9B deben permanecer en el flujo de trabajo.

## Casos de uso

- Edición de imagen con referencia en ComfyUI: sustituir el encoder INT8 de 9,35 GB por este GGUF de 6,01 GB en la plantilla oficial de edición de Qwen-Image 2.1, liberando 3,35 GB de almacenamiento y reduciendo la carga del encoder en equipos con memoria limitada.
- Flujos de trabajo en Apple Silicon: el autor validó el modelo en un Apple M4 de 24 GB con ComfyUI 0.49.0, un escenario donde el encoder INT8 de referencia resulta pesado y el GGUF Q4/Q8 ofrece una alternativa viable.
- Prototipado rápido de pipelines de image-to-image: permite iterar sobre prompts y fotografías de referencia con un encoder más ligero antes de fijar la configuración definitiva con el INT8 original.
- Despliegue en máquinas con GPU de gama media: al reducir el peso del encoder a 6,01 GB, deja más VRAM disponible para el modelo de difusión y el VAE en tarjetas de 12-16 GB.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantización Q4/Q8 frente a W4A8 e INT8 en la fidelidad del condicionamiento, con métricas de coseno publicadas por el autor.
- Integración en entornos con almacenamiento restringido: el fichero único sin mmproj simplifica la distribución de flujos de trabajo de edición de imagen en equipos con espacio de disco ajustado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre condicionamiento frente al encoder INT8 de plantilla, en ComfyUI 0.49.0 sobre CPU de Apple M4, resolución 256, ocho fotos Kodak reservadas, cinco prompts de texto y tres casos con VAE, sin muestreo de difusión:

| Metrica | Q4 con atencion Q8 | ComfyUI W4A8 | Template INT8 |
|---|---|---|---|
| Tamano del encoder (bytes) | 6.005.080.064 | 6.312.105.364 | 9.350.798.360 |
| Coseno medio, 8 fotos | 0,96705 | 0,861278 | referencia |
| Coseno minimo, 8 fotos | 0,954965 | 0,829585 | referencia |
| Casos >= 0,95 (de 8) | 8 | 0 | referencia |
| Coseno medio, 5 prompts de texto | 0,972493 | 0,897486 | referencia |
| Coseno medio, 3 ediciones con VAE | 0,965209 | 0,878307 | referencia |
| Coseno medio vision, 8 fotos | 0,940405 | no disponible | referencia |
| Coseno minimo vision, 8 fotos | 0,921787 | no disponible | referencia |
| Casos vision >= 0,95 (de 8) | 1 | no disponible | referencia |

Prueba de edicion de imagen (teapot, 512 px, seed 42, Apple M4 de 24 GB):

| Metrica | Template INT8 | W4A8 nativo | Compact GGUF |
|---|---|---|---|
| Carga del encoder (MB) | 8917,48 | 6019,5 | 8948,35 |
| Pixeles azules en el recorte de la tetera (%) | 100,0 | 100,0 | 100,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 6,01 GB en disco; el autor advierte de que el tamano del encoder no predice el pico de memoria, que incluye el modelo de difusión y el VAE.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor valido el flujo en un Apple M4 de 24 GB.
- Cabe en GPU de consumo: no hay datos especificos, pero con 6,01 GB de encoder mas el modelo de difusion y el VAE, tarjetas de 12-16 GB son el rango razonable segun el propio ahorro de 3,35 GB frente al INT8.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-GGUF (nodo CLIPLoaderGGUF, tipo `qwen_image`). El autor menciona que GGUF Next 0.2.0 usa el mismo nombre de nodo pero exige un proyector separado y falla con `MissingMmprojError` al procesar fotos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano del encoder | Coseno medio (8 fotos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este GGUF (Q4 + atencion Q8) | 8,14B | 6,01 GB | 0,9670 | Apache 2.0 | Hugging Face, strangelab |
| ComfyUI W4A8 | 8,14B | 6,31 GB | 0,8613 | Apache 2.0 | Hugging Face, Comfy-Org |
| Template INT8 | 8,14B | 9,35 GB | referencia | Apache 2.0 | Hugging Face, Comfy-Org |

## Limitaciones y advertencias

- Las metricas de fidelidad son declaradas por el autor y no estan verificadas; miden similitud coseno del condicionamiento, no la calidad de las imagenes generadas.
- No sustituye al modelo de difusion, al VAE ni al potenciador de prompt Qwen3.5 9B: solo reemplaza `qwen3vl_8b_int8_convrot.safetensors`.
- Para reproducir exactamente las caracteristicas del INT8 original hay que usar el fichero INT8 de plantilla.
- Con GGUF Next 0.2.0 el modelo falla al procesar imagenes (`MissingMmprojError`); las instrucciones del autor estan pensadas para city96/ComfyUI-GGUF.
- El tipo de carga debe fijarse manualmente en `qwen_image`; el valor por defecto `stable_diffusion` no es correcto.
- Idiomas limitados a ingles y chino.
- No se dispone de datos sobre sesgos, riesgo de alucinacion ni longitud de contexto del modelo base en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-8B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF
- Plugin ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- Encoders oficiales de Qwen-Image-2.1 (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/tree/main/text_encoders
- Plantilla de edicion de imagen Qwen Image 2.1: https://github.com/Comfy-Org/workflow_templates/blob/b6cb76fd3a58c9ef8d7e8884cb8b32e3507623b9/templates/image_qwen_image_2_1_image_edit.json
- Documentacion de subgrafos en ComfyUI: https://docs.comfy.org/interface/features/subgraph
- GGUF Next 0.2.0: https://github.com/Zrn59/ComfyUI-GGUF-Next/releases/tag/v0.2.0
