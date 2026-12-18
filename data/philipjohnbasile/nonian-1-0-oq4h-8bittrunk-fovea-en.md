# philipjohnbasile/Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN

## Resumen

Nonian 1.0 oQ4h-8BitTrunk-Fovea-EN es una build cuantizada para MLX (Apple Silicon) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por philipjohnbasile (Wisp Science Lab) bajo licencia Apache-2.0. No es un modelo entrenado desde cero: los pesos base no se reentrenan y el trabajo consiste en una re-cuantizacion selectiva orientada a maximizar la calidad por gigabyte en Mac con memoria unificada.

La build combina un tronco compartido en 8 bits G64 affine derivado de BF16 sin cuantizar, routers MoE mantenidos en BF16 completo, expertos enrutados en trellis Hadamard de 4 bits (`t4`/`t5`) y una cabeza de salida `lm_head` reducida a 129.664 filas (Fovea-EN) que recorta el vocabulario a ingles y codigo. El repositorio ocupa 35,5 GB en 8 shards safetensors y se presenta como el "daily driver" recomendado para Mac dentro de la familia Nonian 1.0.

Su relevancia actual es practica: permite ejecutar un modelo MoE de ~35B parametros totales con decodificacion especulativa (DFlash2) en un Apple M5 Max de 128 GB de memoria unificada, con velocidades reportadas de ~182-200 tok/s, algo inusual para un modelo de este tamano en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con QSA (`self_attn`) y GDN (`linear_attn`), segun los modulos descritos en la model card; base Qwen4-35B-A3B |
| Parametros totales | No disponible de forma verificada; el identificador del modelo base indica 35B-A3B (35B totales, 3B activos), dato no verificado en esta ficha |
| Parametros activos | No disponible de forma verificada (el nombre del base sugiere ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit G64 affine en tronco y expertos compartidos; routers MoE en BF16; expertos enrutados en trellis Hadamard 4-bit (`t4`/`t5`); etiqueta general "4-bit" |
| Idiomas soportados | Ingles (vocabulario recortado Fovea-EN de 129.664 filas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, 33,09 GiB / 35.528.518.276 bytes en 28 archivos |

## Arquitectura y entrenamiento

El modelo base es un MoE con dos tipos de atencion: QSA en `self_attn` (50 modulos) y GDN en `linear_attn` (90 modulos), mas expertos compartidos divididos (`gate_proj`/`up_proj`/`down_proj`, 120 modulos) y 40 capas con router MoE. La build re-cuantiza 262 modulos de tronco y expertos compartidos a 8-bit G64 affine partiendo directamente del BF16 sin cuantizar de Qwen/Qwen4-35B-A3B, con SQNR verificado en CPU entre 36,68 dB y 41,52 dB segun el grupo de modulos. Los 40 routers (`mlp.gate.weight`) se conservan en BF16 completo, y los 80 modulos de expertos enrutados (`switch_mlp`) se copian byte a byte desde `Qwen4-35B-A3B-oQ4h-mtp` en trellis Hadamard `t4`/`t5`.

La innovacion principal es la cabeza de salida Fovea-EN: un `lm_head` de 129.664 filas (129.657 filas validas mas 7 de relleno con `token_id=248046`) derivado de BF16 con SQNR de 41,18 dB y `max_abs_logit_diff = 0.0` frente a la mascara completa de logits. Esto habilita `fused_argmax_eligible: true` y compatibilidad con el borrador especulativo DFlash2 de 4 bits G32. El `embed_tokens` de 248.320 filas no se recorta, preservando el hashing 3-gram de PLE. No se menciona RLHF, DPO ni datos de entrenamiento adicionales: los pesos base no se reentrenan.

## Capacidades

- Generacion de texto en ingles con enfasis declarado en codigo y tareas de programacion.
- Razonamiento multi-paso y soporte de agentes segun la arquitectura MoE del modelo base (no se detallan capacidades especificas en la informacion disponible).
- Decodificacion especulativa mediante el borrador DFlash2-4bit (0,44 GB), con ~2,5x de aceleracion reportada al emparejarse con esta build.
- Compatibilidad con el runtime unificado Nonian 1.0 (`omlx >= 0.8.6rc2`) y con `TrellisExperts` para cargar los expertos en trellis.
- Capacidades multilingues: no disponibles en esta build; el vocabulario Fovea-EN esta recortado a ingles. Para multilingue existe la build hermana `Nonian-1.0-Studio-MLX` con 248.320 filas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de programacion local en Mac: la build esta optimizada para codigo en ingles y alcanza ~182-200 tok/s con DFlash2 en M5 Max, lo que permite usar el modelo como copiloto interactivo sin depender de la nube.
- Generacion de codigo en pipelines de desarrollo: con 35B parametros totales y ~3B activos (segun nomenclatura del base), el coste por token es bajo para su tamano y encaja en flujos de autocompletado y refactorizacion por lotes en estaciones Apple Silicon.
- Prototipado de agentes en local: el runtime Nonian 1.0 coordina la decodificacion especulativa y permite ejecutar bucles multi-paso en un unico equipo con 128 GB de memoria unificada, sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: la model card documenta SQNR por grupo de modulos y verificaciones de biyeccion en CPU, lo que convierte al repositorio en una referencia reproducible para estudiar el impacto de 8-bit affine frente a trellis 4-bit.
- Investigacion sobre decodificacion especulativa: el par `oQ4h` + `DFlash2-4bit` permite medir tasas de aceptacion (se cita 12/16 frente a 11/16 de Turbo) y throughput en Metal 4.
- Servir cargas de trabajo solo en ingles en macOS: al recortar el vocabulario a 129.664 filas, reduce el coste de la proyeccion final y es adecuado para aplicaciones de texto y codigo en ingles con requisitos de latencia bajos.
- Despliegue en flotas de Mac Studio/MacBook con MLX: al no requerir CUDA, se puede distribuir como alternativa local a APIs en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput con DFlash2-4bit (M5 Max, 128 GB) | ~182-200 tok/s |
| Throughput de la build Turbo-MLX (referencia) | 228-257 tok/s en codigo |
| Aceptacion especulativa | 12/16 frente a 11/16 de Turbo |
| SQNR minimo del tronco 8-bit | 36,68 dB (QSA `self_attn`) |
| SQNR medio del tronco 8-bit | 38,86-39,73 dB segun grupo |
| SQNR de `lm_head` Fovea-EN | 41,18 dB |
| `max_abs_logit_diff` del `lm_head` | 0.0 frente a mascara completa |
| Swap delta durante la medicion | 0,0 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio pesa 35,5 GB (33,09 GiB de pesos en 8 shards); se recomienda al menos 64 GB de memoria unificada y la model card cita verificacion en un M5 Max de 128 GB.
- GPU recomendadas: Apple Silicon con Metal 4; el modelo es MLX y no esta pensado para CUDA. La verificacion publicada usa un Apple M5 Max (128 GB).
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente (64 GB o mas); no es ejecutable en GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: runtime unificado Nonian 1.0 con `omlx >= 0.8.6rc2`; requiere el cargador `TrellisExperts` para los expertos en trellis. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~182-200 tok/s con el borrador DFlash2-4bit en M5 Max; sin borrador, el rendimiento no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN | Base 35B-A3B (no verificado); repo 35,5 GB | No disponible | ~182-200 tok/s en M5 Max con DFlash2 | Apache-2.0 | MLX, safetensors |
| Nonian-1.0-Turbo-MLX | Base 35B-A3B (no verificado); repo 34,6 GB | No disponible | 228-257 tok/s en codigo | Apache-2.0 | MLX, safetensors |
| Nonian-1.0-Studio-MLX | Base 35B-A3B (no verificado); repo 34,9 GB | No disponible | No disponible | Apache-2.0 | MLX, safetensors |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (segun nomenclatura) | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Solo ingles: el vocabulario Fovea-EN de 129.664 filas recorta el soporte multilingue; para otros idiomas debe usarse la build Studio-MLX.
- Dependencia de runtime propio: los expertos en trellis requieren `TrellisExperts` y `omlx >= 0.8.6rc2`; no es un checkpoint MLX estandar y no funciona con cargadores genericos.
- No es un modelo nuevo: los pesos base no se reentrenan, por lo que hereda los sesgos y limitaciones de Qwen/Qwen4-35B-A3B.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de seguridad en la informacion disponible.
- Recuento de parametros sin verificar: Hugging Face advierte que el conteo de parametros no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- Licencia Apache-2.0: permite uso comercial, pero las builds derivadas deben conservar avisos de atribucion; los expertos enrutados provienen de otro repositorio Apache-2.0 (`Qwen4-35B-A3B-oQ4h-mtp`) y se copian byte a byte.
- Sin benchmarks estandar publicados: no hay MMLU, HumanEval ni GSM8K en la informacion disponible, por lo que la comparacion de calidad con otras builds se limita a SQNR y tasas de aceptacion especulativa.
- Comunidad reducida: 101 descargas y 0 likes en el momento de la consulta; el soporte y la validacion externa son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0-oQ4h-8BitTrunk-Fovea-EN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de expertos en trellis citado: https://huggingface.co/Qwen/Qwen4-35B-A3B-oQ4h-mtp (referencia de nombre, no verificado como enlace)
- Hub de la familia: https://huggingface.co/philipjohnbasile/Nonian-1.0
- Coleccion Nonian 1.0: https://huggingface.co/collections/philipjohnbasile/nonian-10-6b1ea8660a6b14db7ff8f91f
- Build Turbo-MLX: https://huggingface.co/philipjohnbasile/Nonian-1.0-Turbo-MLX
- Build Studio-MLX: https://huggingface.co/philipjohnbasile/Nonian-1.0-Studio-MLX
- Borrador DFlash2-4bit: https://huggingface.co/philipjohnbasile/Nonian-1.0-DFlash2-4bit
- Laboratorio: https://wisp.science/
