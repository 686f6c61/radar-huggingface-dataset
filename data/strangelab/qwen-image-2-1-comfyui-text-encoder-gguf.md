# strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF

## Resumen

`strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF` es una cuantizacion GGUF del codificador de texto y vision de Qwen Image 2.1, derivada de `Qwen/Qwen3-VL-8B-Instruct` (8.144 millones de parametros). Su proposito no es generar texto, sino producir las condiciones (embeddings de prompt e imagen de referencia) que consume el modelo de difusion Qwen Image 2.1 en flujos de edicion de imagen con ComfyUI.

El autor publica un unico archivo de 6,01 GB (`Qwen-Image-2.1-Qwen3-VL-8B-CLIP-Q4_K_M-Q8-attn.gguf`) que sustituye al encoder INT8 por defecto de 9,35 GB, con un ahorro de 3,35 GB, y que se carga con el plugin estandar ComfyUI-GGUF sin necesidad de un `mmproj` separado ni de otro plugin de text encoder. La mezcla de cuantizacion es Q4_K_M para los pesos del transformer y Q8 para las capas de atencion, lo que segun el autor mantiene una similitud coseno media de 0,967 frente al encoder INT8 de referencia en ocho fotos reservadas.

Es relevante porque permite ejecutar el pipeline de edicion de imagen de Qwen Image 2.1 en equipos con menos VRAM y sin GPU dedicada de gama alta (las pruebas se hicieron en CPU Apple M4), manteniendo una fidelidad de condicionamiento claramente superior a la variante W4A8 oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3-VL (vision-lenguaje); encoder de condicionamiento para difusion |
| Parametros totales | 8.144.793.840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M en pesos con atencion en Q8 (Q4_K_M-Q8-attn); el repo base ofrece tambien W4A8 e INT8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo, con pesos de vision embebidos; sin `lm_head.weight`) |
| Tamano del repo | 6,0 GB |
| Tamano del archivo principal | 6,01 GB (decimal) |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Libreria | gguf |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del encoder Qwen3-VL-8B-Instruct, un transformer multimodal que procesa conjuntamente texto e imagenes para generar representaciones de condicionamiento. En este paquete los pesos de vision estan embebidos en el propio GGUF, de modo que el plugin ComfyUI-GGUF los carga sin un archivo `mmproj` adicional; el autor advierte que un plugin sin modificar ignoraba el proyector separado al cargar el par oficial de Qwen, y que la ausencia de `lm_head.weight` es esperada porque la cabeza de salida de lenguaje se omite (el modelo no genera texto libre, solo codifica).

La cuantizacion aplica Q4_K_M a los pesos del transformer y Q8 a las capas de atencion, una eleccion deliberada para preservar la fidelidad de las representaciones de atencion que alimentan al modelo de difusion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; esa informacion corresponde al modelo Qwen3-VL-8B-Instruct original y no se detalla en la informacion proporcionada.

## Capacidades

- Codificacion de texto e imagen para condicionamiento de Qwen Image 2.1 en tareas de edicion de imagen (image-to-image) y generacion guiada por prompt.
- Procesamiento conjunto de prompt textual e imagen de referencia (vision embebida en el GGUF).
- Compatible con los nodos `CLIPLoader (GGUF)` / `CLIPLoaderGGUF` de ComfyUI-GGUF, con tipo de loader `qwen_image`.
- Integracion con las plantillas de edicion de imagen, texto y eliminacion de fondo de Qwen Image 2.1.
- Soporte multilingue limitado a ingles y chino.
- No genera texto: la cabeza de lenguaje (`lm_head.weight`) se omite intencionadamente.
- No es un modelo de tool calling ni de agentes; su funcion es exclusivamente de encoder.

## Casos de uso

- Edicion de imagen con imagen de referencia en ComfyUI: el encoder convierte el prompt y la foto de referencia en condicionamiento para el modelo de difusion; encaja en el nodo `Text Encode Qwen Image 2.1` sustituyendo al encoder INT8 por defecto.
- Flujos de edicion en equipos con VRAM limitada: al ocupar 6,01 GB frente a 9,35 GB del INT8, permite cargar el pipeline completo en GPUs consumer o incluso en CPU (el autor lo probo en Apple M4).
- Transferencia de estilo y textura: casos como "Use this reference for the texture of a blue coffee mug" aprovechan la codificacion de la imagen de referencia para trasladar materiales y texturas a un objeto descrito en el prompt.
- Eliminacion de fondo y retoque guiado por prompt: compatible con la plantilla de background removal de Qwen Image 2.1, donde el encoder aporta la condicion textual e imagen de entrada.
- Experimentacion e investigacion en cuantizacion de encoders multimodales: el paquete incluye mediciones de similitud coseno frente a INT8 y W4A8, util como referencia reproducible para estudiar el impacto de Q4_K_M + Q8 attention en encoders de difusion.
- Despliegue en pipelines de generacion de imagenes autoalojados: al ser un unico archivo GGUF con licencia Apache 2.0, facilita distribuir el encoder junto al modelo de difusion y el VAE en entornos sin acceso a los repositorios oficiales de Comfy-Org.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por el Hub). Evaluacion en ComfyUI 0.49.0 sobre CPU Apple M4, a resolucion 256, con ocho fotos Kodak reservadas, cinco prompts de texto y tres casos con VAE; se mide la similitud coseno del condicionamiento positivo frente al encoder INT8 de plantilla. No se muestrearon imagenes finales.

| Metrica | Q4 + Q8 attention (este archivo) | ComfyUI W4A8 | Template INT8 |
|---|---:|---:|---:|
| Tamano del encoder (bytes) | 6.005.080.064 | 6.312.105.364 | 9.350.798.360 |
| Similitud coseno media, 8 fotos | 0,96705 | 0,861278 | Referencia |
| Similitud coseno minima, 8 fotos | 0,954965 | 0,829585 | Referencia |
| Casos con coseno >= 0,95 (de 8) | 8 | 0 | Referencia |
| Media en 5 prompts de texto | 0,972493 | 0,897486 | Referencia |
| Media en 3 ediciones con VAE | 0,965209 | 0,878307 | Referencia |
| Media con vision compacta, 8 fotos | 0,940405 | No disponible | Referencia |
| Minima con vision compacta, 8 fotos | 0,921787 | No disponible | Referencia |
| Casos >= 0,95 con vision compacta (de 8) | 1 | No disponible | Referencia |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar (MMLU, HumanEval, GSM8K u otras); el modelo es un encoder de condicionamiento y no un modelo generativo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 6,01 GB, por lo que se necesita al menos ese espacio para los pesos del encoder, mas la memoria del modelo de difusion, el VAE y el prompt enhancer (Qwen3.5 9B opcional) que permanecen en el flujo. El autor indica que el tamano del encoder no predice el pico de memoria total.
- GPU recomendadas: no hay datos especificos del autor; por tamano, encaja en GPUs con 8-12 GB o mas, y se ha verificado funcionamiento en CPU Apple M4.
- Cabe en GPU consumer: si, siempre que se sume la memoria del resto del pipeline de Qwen Image 2.1.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-GGUF (probado con city96 en el commit 6ea2651); para uso solo texto en stable-diffusion.cpp existe un encoder separado del mismo autor.
- Latencia y throughput: no disponibles; las pruebas se hicieron en CPU M4 sin muestreo de difusion, por lo que no hay cifras de rendimiento de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Fidelidad vs INT8 (coseno medio, 8 fotos) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este archivo (Q4_K_M + Q8 attention) | 8,14 B | GGUF, 6,01 GB | 0,96705 | Apache 2.0 | Hugging Face (strangelab) |
| ComfyUI W4A8 | 8,14 B | Safetensors, 6,31 GB | 0,861278 | Apache 2.0 | Hugging Face (Comfy-Org) |
| Template INT8 | 8,14 B | Safetensors, 9,35 GB | Referencia | Apache 2.0 | Hugging Face (Comfy-Org) |
| Qwen-Image-Edit-Text-Encoder (Qwen2.5-VL) | No disponible | GGUF | No disponible | Apache 2.0 | Hugging Face (strangelab), para modelos 2509 y 2511 |

La comparativa se limita a las variantes del mismo encoder Qwen3-VL 8B para Qwen Image 2.1; no se dispone de datos de otros encoders alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No genera texto: omite `lm_head.weight` y la advertencia correspondiente al cargarlo es esperada.
- Solo sirve para Qwen Image 2.1; para los modelos anteriores 2509 y 2511 hay que usar el paquete basado en Qwen2.5-VL.
- Requiere seleccionar manualmente el tipo de loader `qwen_image` en `CLIPLoader (GGUF)`; el autor indica que el plugin sin modificar no eligio el tipo automaticamente en su prueba.
- Si aparecen 12.288 features donde el modelo espera 4.096, el problema es el archivo o el tipo de loader (los pesos de vision estan embebidos y no debe usarse un proyector separado).
- Los benchmarks son mediciones de similitud coseno del condicionamiento, no de calidad de imagen final; no se muestrearon imagenes.
- Los resultados estan marcados como no verificados en el Hub y proceden de una unica configuracion (ComfyUI 0.49.0, CPU M4, resolucion 256).
- Idiomas limitados a ingles y chino; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct y el resto del pipeline de Qwen Image 2.1 tienen sus propias condiciones que deben revisarse.
- Riesgo de sesgos y alucinacion del modelo base no evaluado en esta cuantizacion; al ser un encoder, el riesgo se traslada a la fidelidad del condicionamiento y, por tanto, a la imagen generada.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Plugin ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- Commit probado del plugin: https://github.com/city96/ComfyUI-GGUF/tree/6ea2651e7df66d7585f6ffee804b20e92fb38b8a
- Encoders oficiales de Qwen Image 2.1 (W4A8 e INT8): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/tree/main/text_encoders
- Plantilla de edicion de imagen Qwen Image 2.1: https://github.com/Comfy-Org/workflow_templates/blob/b6cb76fd3a58c9ef8d7e8884cb8b32e3507623b9/templates/image_qwen_image_2_1_image_edit.json
- Documentacion de subgrafos en ComfyUI: https://docs.comfy.org/interface/features/subgraph
- Paquete para modelos 2509 y 2511 (Qwen2.5-VL): https://huggingface.co/strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF
- Encoder solo texto para stable-diffusion.cpp: https://huggingface.co/strangelab/Qwen-Image-2.1-Text-Encoder-sd.cpp-GGUF
