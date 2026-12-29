# ZolMik2004/Lune-58M-Base

## Resumen

Lune-58M-Base es un modelo base experimental bilingue (ruso e ingles) desarrollado por ZolMik2004, disenado como un modelo de lenguaje hibrido de 57,8 M de parametros con arquitectura estilo Qwen3.5 (Gated DeltaNet combinado con atencion con compuerta en proporcion 3:1) y un codificador de vision ViT opcional de 25,9 M de parametros, para un total de 83,7 M. Puede funcionar como modelo puramente textual o como modelo vision-lenguaje si se carga el codificador visual.

El modelo se entrena desde cero sobre un corpus que incluye FineWeb-Edu, FineWeb2-HQ, FineMath, Wikipedia en ruso e ingles, FineVision y CC3M, con una ventana de contexto de 16.384 tokens y un vocabulario BPE de 32.768 tokens. La relevancia actual reside en su caracter experimental: demuestra que es posible entrenar un modelo hibrido multimodal de este tamano en hardware de consumo (un Apple M2 Max para el modelo de lenguaje y una GTX 1060 para las caracteristicas del profesor de vision), con licencia Apache 2.0 y pesos compatibles con transformers sin codigo personalizado.

Al ser un modelo base, su funcion principal es la continuacion de texto y la descripcion o transcripcion de imagenes; para chat, razonamiento y uso de herramientas el autor remite a la variante afinada Lune-58M-V2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3_5ForConditionalGeneration: Gated DeltaNet + atencion con compuerta (3:1) |
| Parametros totales | 83.695.688 (57,8 M de lenguaje + 25,9 M de vision) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; soporte de cuantizacion no documentado) |
| Idiomas soportados | Ruso, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo de lenguaje consta de 12 capas dispuestas como `[GDN, GDN, GDN, Attention] x 3`, con dimension oculta de 512 y FFN SwiGLU de 1408. La atencion usa 4 cabezas de consulta y 2 de clave/valor de 128 dimensiones, QK-norm, MRoPE parcial (25 %) y compuerta de salida sigmoide. La atencion lineal es Gated DeltaNet con 4 cabezas de 128 y convolucion causal de tamano 4. El codificador de vision es un ViT de 12 capas y 384 dimensiones, 6 cabezas, patch de 16 con fusion 2x2 a 512, RoPE 2D y soporte para imagenes y video; fue destilado del vision tower de Qwen3.8-27B.

El entrenamiento se realizo en un Apple M2 Max (modelo de lenguaje) y una GTX 1060 (caracteristicas del profesor de vision). Los datos provienen de FineWeb-Edu, FineWeb2-HQ, FineMath, dos volcados de Wikipedia (ruso e ingles) y los conjuntos multimodales FineVision y CC3M. Cada documento de preentrenamiento comienza con el token de fin de texto, que debe incluirse en el prompt. No se documenta el numero total de tokens de entrenamiento ni si hubo RLHF o DPO; al ser un modelo base, no se espera un ajuste por preferencias. La fecha de corte de conocimiento es marzo de 2026 para ingles y septiembre de 2026 para ruso. El autor reporta una divergencia KL media de 0,00005 entre transformers y las implementaciones de MLX (mlx-lm 0.32.2 y mlx-vlm 0.7.11) en float32.

## Capacidades

- Continuacion de texto en ruso e ingles como modelo base.
- Descripcion de imagenes y transcripcion de texto presente en imagenes (por ejemplo, recibos) cuando se carga el codificador de vision.
- Procesamiento de video (el codificador ViT declara soporte para imagenes y video).
- Razonamiento multimodal basico en modo continuacion, no en modo conversacional.
- Capacidad de operar como modelo solo texto (57,8 M) o multimodal (83,7 M) segun se cargue o no el codificador visual.
- No soporta tool calling, function calling ni agentes multi-paso de forma nativa; esas capacidades corresponden a la variante de chat Lune-58M-V2.
- No dispone de modo de razonamiento explicito ni etiquetas think; es un modelo base sin ajuste instructivo.

## Casos de uso

- Transcripcion de recibos y documentos escaneados: el modelo puede continuar una imagen con el texto impreso en ella, util para extraccion basica de texto en entornos de bajo recurso donde no se requiere OCR dedicado.
- Descripcion automatica de imagenes en catalogo: genera leyendas cortas para imagenes en rusos o ingles, adecuado para prototipos de etiquetado masivo con presupuesto minimo de computo.
- Experimentacion academica en arquitecturas hibridas: sirve como banco de pruebas reproducible para estudiar el comportamiento de Gated DeltaNet frente a atencion estandar a escala de 58 M de parametros.
- Generacion de texto en dispositivos de borde: con 57,8 M de parametros en bfloat16 (unos 116 MB), puede ejecutarse en telefonos o Raspberry Pi para tareas de autocompletado o continuacion de texto.
- Base para fine-tuning ligero: al ser un modelo base con licencia Apache 2.0, es punto de partida para ajustes especificos en dominios rusos o ingleses con pocos recursos de GPU.
- Investigacion de destilacion de vision: el codificador ViT destilado de un modelo de 27 B permite estudiar tecnicas de compresion de torres visuales en modelos pequenos.
- Demostracion de entrenamiento multimodal en hardware de consumo: caso de referencia para quienes quieren replicar un pipeline de entrenamiento en M2 Max y GTX 1060.

## Benchmarks y rendimiento

La model card incluye una seccion de evaluacion con lm-evaluation-harness 0.4.13 (zero-shot, precision normalizada para HellaSwag, ARC y PIQA; exactitud para el resto) y una tabla comparativa en ingles con modelos ejecutados en F16 con llama.cpp sobre un Snapdragon 8 Elite Gen 5. Sin embargo, los valores numericos de la tabla de resultados no estan disponibles en la informacion proporcionada: la model card se corta en la cabecera de la tabla sin mostrar las filas de Lune-58M-Base ni de los modelos comparados.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 167 MB para el modelo completo (83,7 M de parametros) y unos 116 MB para el modelo solo texto (57,8 M).
- En cuantizacion de 8 bits: aproximadamente 84 MB para el modelo completo; en 4 bits, unos 42 MB (estimacion teorica, no documentada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor lo ejecuta en Apple M2 Max, GTX 1060 y Snapdragon 8 Elite Gen 5.
- Cabe holgadamente en GPUs consumer como RTX 3060, RTX 4090, GTX 1060 o incluso en CPU y telefonos moviles.
- Opciones de despliegue: transformers (AutoModelForCausalLM para texto, AutoModelForImageTextToText para multimodal), MLX (mlx-lm 0.32.2 y mlx-vlm 0.7.11) en Apple Silicon, y llama.cpp en F16 para texto (el autor indica que llama.cpp funciona para el modelo de lenguaje; nanowhale se evalua con transformers porque llama.cpp no lo ejecuta).
- Latencia y throughput estimados: no disponibles. El autor solo reporta que las ejecuciones en telefono con llama.cpp mantienen las log-probabilidades dentro de 0,001 por token respecto a transformers en FP32.

## Comparativa con modelos similares

La model card menciona una tabla comparativa con modelos ejecutados en F16 con llama.cpp en un Snapdragon 8 Elite Gen 5, pero los valores concretos no aparecen en la informacion proporcionada. Como alternativas de la misma categoria (modelos base pequenos bilingues o multimodales), se pueden considerar:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Lune-58M-Base | 83,7 M (57,8 M LM + 25,9 M vision) | 16.384 | Apache 2.0 | Hibrido GDN + atencion, multimodal, ru/en |
| SmolLM2-135M | 135 M | 8.192 | Apache 2.0 | Solo texto, ingles principalmente |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Solo texto, multilingue amplio |
| Moondream2 | ~1.9 B | 2.048 | Apache 2.0 | Vision-lenguaje, solo ingles |

La comparativa detallada con resultados numericos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo: no sigue instrucciones ni mantiene conversaciones; para chat hay que usar Lune-58M-V2.
- Riesgo alto de alucinacion y repeticion: el autor advierte que la decodificacion greedy simple puede repetir lineas en tareas de imagen, y recomienda usar repetition_penalty de 1.2.
- Sesgos conocidos: no documentados, pero al entrenarse sobre FineWeb-Edu, FineWeb2-HQ, FineMath y Wikipedia en ruso e ingles, hereda los sesgos de esas fuentes.
- Limitaciones de idioma: solo ruso e ingles; no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Limitacion de contexto: 16.384 tokens, insuficiente para documentos largos o conversaciones extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base no esta preparado para produccion sin ajuste previo.
- Caveat de produccion: la calidad de la generacion multimodal depende de la carga correcta del codificador de vision; si se usa solo el modelo de lenguaje, las imagenes no se procesan.
- El modelo se entrena con hardware de consumo y un volumen de datos no documentado; su rendimiento en tareas complejas sera limitado frente a modelos de mayor escala.
- Fecha de corte de conocimiento: marzo de 2026 en ingles y septiembre de 2026 en ruso; no conoce eventos posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZolMik2004/Lune-58M-Base
- Variante de chat: https://huggingface.co/ZolMik2004/Lune-58M-V2
- Dataset Wikipedia en ruso: https://huggingface.co/datasets/ZolMik2004/wikipedia-ru-20261001
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- FineVision: https://huggingface.co/datasets/HuggingFaceM4/FineVision
- CC3M (pixparse): https://huggingface.co/datasets/pixparse/cc3m-wds
- Wikipedia en ingles (NeuML): https://huggingface.co/datasets/NeuML/wikipedia-20260401
