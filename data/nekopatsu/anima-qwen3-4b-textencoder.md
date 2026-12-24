# NekoPatsu/Anima-Qwen3-4B-TextEncoder

## Resumen

Anima-Qwen3-4B-TextEncoder es un conjunto de text encoders cuantizados derivados de Qwen/Qwen3-4B-Instruct-2507, publicados por el usuario NekoPatsu, pensados para sustituir a Qwen3-0.6B como codificador de texto en los pipelines de generacion de imagen Anima (2B y 2.9B) dentro de Stable Diffusion WebUI Forge - Neo y ComfyUI. El problema que resuelve es concreto: Anima esta condicionado por un Qwen3-0.6B, y este paquete permite usar un Qwen3-4B sin necesidad de conservar el fichero original de 0.6B, mediante un puente Ridge calibrado que proyecta las embeddings de 2560 dimensiones a las 1024 que espera el adaptador de Anima.

El repositorio incluye tres variantes cuantizadas de un solo fichero (int-compact, int-fast e int-quality) con tamanos de 2,27 GiB, 3,00 GiB y 4,53 GiB respectivamente, ademas de un puente universal de 5 MB y dos extensiones empaquetadas (una para Forge - Neo y otra con nodos personalizados para ComfyUI). Todas las variantes derivan de pesos FP16 de Qwen3-4B-Uncensored y emplean cuantizacion ConvRot-256 con GPTQ Block-Hessian en las capas de mayor precision.

Su relevancia ahora es practica para la comunidad de difusion: permite elevar la calidad del condicionamiento textual en Anima con un coste de VRAM contenido (entre 2,81 GB y 5,70 GB para el text encoder) y sin reentrenar el modelo de imagen. El modelo base Qwen3-4B-Instruct-2507 tiene arquitectura transformer densa, 4B parametros y ventana de contexto de 262.144 tokens segun la documentacion de Qwen3, aunque la model card del repositorio no detalla estos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado con ConvRot-256 y GPTQ Block-Hessian |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A8/W5A8/W6A8 (int-compact), W4A4/W8A8 (int-fast), W8A8 + BF16 (int-quality); layouts TensorWiseINT8Layout, TensorCoreConvRotW4A4Layout y AsymW4A8Int8Layout |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un fichero por variante); el puente universal tambien en safetensors BF16 |

Detalle por variante:

| Fichero | Tamano | bpw totales | VRAM (TE) | Carga | Encodificacion 1k prompts | Puente (val_cos / MSE) |
|---|---|---|---|---|---|---|
| int-compact | 2,27 GiB | 4,84 | ~2,81 GB | 1,49 s | 249,2 s (~0,25 s/prompt) | 0,98815 / 0,35109 |
| int-fast | 3,00 GiB | 6,40 | ~4,13 GB | 1,02 s | 49,8 s (~0,05 s/prompt) | 0,98777 / 0,36241 |
| int-quality | 4,53 GiB | 9,66 | ~5,70 GB | 1,16 s | 58,5 s (~0,06 s/prompt) | 0,98836 / 0,34633 |
| anima_qwen3_4b_bridge.safetensors | 5,00 MB | — | — | — | — | 0,98640 / 0,38880 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con embedding de 2560 dimensiones y un vocabulario de 151.936 tokens identico al de Qwen3-0.6B. Ese solapamiento exacto de vocabulario y arquitectura es lo que permite alinear token a token las representaciones del 4B con el espacio del llm_adapter de Anima mediante una regresion Ridge en float64 en forma cerrada, sin necesidad de sliders de calibracion manuales.

La cuantizacion es el trabajo tecnico principal del repositorio. Las tres variantes se obtienen a partir de pesos FP16 sin perdida de Qwen3-4B-Uncensored aplicando ConvRot-256 y, por capas, diferentes recetas: int-compact usa 179 capas W4A8 con grupo 32, 35 capas W5A8 con grupo 64 y 38 capas W6A8 con grupo 64, sin ninguna capa de 3 bits; int-fast combina 10 capas BF16, 68 capas W8A8 ConvRot y 174 capas W4A4 ConvRot con GPTQ Block-Hessian; int-quality usa 25 capas BF16 y 227 capas W8A8 ConvRot. Ademas, cada fichero lleva un puente Ridge anima_bridge dedicado calibrado tras la cuantizacion sobre 1.000 prompts diversos de anime, Danbooru y lenguaje natural (71.912 tokens), frente a una referencia FP16 sin perdida con val_cos de 0,98837 y val_mse de 0,34620.

El puente universal anima_qwen3_4b_bridge.safetensors (5 MB) esta calibrado sobre el Qwen/Qwen3-4B oficial sin cuantizar y sirve para ficheros GGUF, FP8 o BF16 estandar. El repositorio no proporciona informacion sobre datos de entrenamiento del modelo base, fases de RLHF o DPO, ni innovaciones de decodificacion especulativa.

## Capacidades

- Codificacion de texto para pipelines de difusion: produce embeddings de condicionamiento para Anima 2B y 2.9B.
- Activacion automatica del puente 2560 → 1024 cuando se empareja con Anima o pipelines Qwen3-0.6B, sin necesitar el fichero de 0.6B.
- Salida nativa de embeddings de 2560 dimensiones cuando se usa en pipelines Qwen3-4B estandar, como Z-Image o Flux2-Klein.
- Compatibilidad directa con ficheros GGUF de Qwen3-4B (Q2_K a Q8_0, IQ*, UD-*, FP16) mediante el puente universal.
- Integracion con Stable Diffusion WebUI Forge - Neo mediante la extension SDUI-Forge-Neo-Anima-Qwen3-4B.
- Integracion con ComfyUI mediante nodos personalizados (Anima Qwen3-4B Loader y Anima Qwen3-4B Bridge, en fase beta).
- Requiere comfy-kitchen >= 0.2.43 con soporte CUDA para los layouts de cuantizacion int8 y W4A4.
- No se documentan capacidades de generacion de texto abierto, tool calling, agentes ni vision; el repositorio esta orientado exclusivamente a inferencia como text encoder.

## Casos de uso

- Generacion de imagenes anime en Forge - Neo: sustituir Qwen3-0.6B por la variante int-compact (2,81 GB de VRAM) en el desplegable de VAE / Text Encoder para obtener condicionamiento de mayor calidad sin tocar el checkpoint de Anima.
- Automatizacion de lotes en ComfyUI: usar int-fast (0,05 s por prompt, 49,8 s para 1.000 prompts) en pipelines de generacion masiva donde el cuello de botella es la codificacion de prompts.
- Flujos de trabajo con GGUF existentes: mantener los ficheros GGUF de Qwen3-4B que ya se tengan y anadir el puente universal de 5 MB antes de CLIPTextEncode, sin reconvertir pesos.
- Pipelines Z-Image o Flux2-Klein con Qwen3-4B: usar las variantes como text encoder nativo de 2560 dimensiones sin el puente de Anima.
- Evaluacion de calidad frente a velocidad: comparar int-compact, int-fast e int-quality en el mismo workflow para medir el impacto del puente (val_cos entre 0,98777 y 0,98836) sobre la fidelidad visual.
- Despliegue en GPU de gama media (Turing SM 7.5 o superior): int-compact cabe en tarjetas de 8 GB junto al modelo de difusion de 2B, mientras que int-quality exige mas margen de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas de generacion de texto). Las unicas metricas publicadas son de fidelidad del puente y latencia de codificacion:

| Metrica | int-compact | int-fast | int-quality | Puente universal |
|---|---|---|---|---|
| val_cos | 0,98815 | 0,98777 | 0,98836 | 0,98640 |
| val_mse | 0,35109 | 0,36241 | 0,34633 | 0,38880 |
| Carga | 1,49 s | 1,02 s | 1,16 s | — |
| 1k prompts | 249,2 s | 49,8 s | 58,5 s | — |
| Tiempo por prompt | ~0,25 s | ~0,05 s | ~0,06 s | — |

Referencia FP16 sin perdida: val_cos 0,98837 / val_mse 0,34620.

## Requisitos de hardware

- VRAM para el text encoder: ~2,81 GB (int-compact), ~4,13 GB (int-fast), ~5,70 GB (int-quality), segun la model card.
- GPU compatible: NVIDIA Turing (SM 7.5) o superior; los layouts TensorCore requieren CUDA.
- No cabe en GPUs sin soporte SM 7.5; las variantes int-fast e int-quality estan optimizadas para TensorCore.
- Despliegue via Stable Diffusion WebUI Forge - Neo (extension zip) o ComfyUI (nodos personalizados), ambos con comfy-kitchen >= 0.2.43.
- Compatible con ficheros GGUF de Qwen3-4B en ComfyUI mediante CLIPLoaderGGUF y el nodo puente.
- Latencia y throughput estimados: 0,25 s/prompt (int-compact), 0,05 s/prompt (int-fast), 0,06 s/prompt (int-quality) en la configuracion de referencia del autor; no se especifica la GPU empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Anima-Qwen3-4B-TextEncoder (este) | 4B | No disponible | safetensors cuantizado | Apache-2.0 | Puente 2560 → 1024 para Anima; tres variantes de precision |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la informacion proporcionada | BF16 safetensors | Apache-2.0 | Modelo base; requiere el puente universal para Anima |
| Qwen3-0.6B | ~0,6B | No disponible | GGUF / safetensors | Apache-2.0 | Codificador original de Anima; este repositorio permite eliminarlo |
| Qwen3-4B-Uncensored (FP16) | 4B | No disponible | FP16 | No disponible | Origen de los pesos antes de cuantizar; ~8 GB en FP16 |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 2 likes; no hay evidencia de uso extendido ni de validacion independiente de las metricas del autor.
- El modelo no esta orientado a generacion de texto; usarlo fuera de pipelines de text encoding puede producir resultados sin garantias.
- La fidelidad del puente se mide como similitud coseno (~0,988), no como equivalencia exacta; errores acumulados por prompt pueden degradar el condicionamiento.
- El puente universal tiene peor fidelidad (val_cos 0,98640) que los puentes dedicados de cada variante.
- Los nodos de ComfyUI estan marcados como beta.
- La model card no documenta sesgos, idiomas soportados ni comportamiento ante prompts fuera del dominio anime/Danbooru.
- Requiere comfy-kitchen >= 0.2.43 y una GPU NVIDIA SM 7.5 o superior; no funciona en hardware anterior.
- Los nombres de fichero no han cambiado respecto a versiones previas, por lo que hay que sustituir manualmente el text encoder de 0.6B en el desplegable; no borrarlo puede causar seleccion erronea.
- La licencia Apache-2.0 no impone restricciones comerciales, pero los pesos derivan de Qwen3-4B-Uncensored, cuyas condiciones de origen no se detallan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NekoPatsu/Anima-Qwen3-4B-TextEncoder
- Extension para Forge - Neo: https://github.com/Haoming02/sd-webui-forge-classic/tree/neo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- README en chino citado por la model card: ./README_zh.md (relativo al repositorio)
