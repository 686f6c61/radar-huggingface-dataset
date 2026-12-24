# NekoPatsu/Qwen3.5-9B-TextEncoder

## Resumen

Qwen3.5-9B-TextEncoder es un conjunto de codificadores de texto cuantizados de forma mixta y consciente de la arquitectura, derivados de Qwen3.5-9B (9.000 millones de parámetros, 7.936.684.544 retenidos tras podar `lm_head`, `mtp` y los pesos `visual`). Lo publica el usuario NekoPatsu el 20 de diciembre de 2026 y su propósito es servir como text encoder del modelo de difusión MOSS-Image en Stable Diffusion WebUI Forge - Neo y ComfyUI, consumido de forma nativa por `comfy-kitchen >= 0.2.43` sin plugins adicionales.

La relevancia de la publicación reside en que ofrece tres niveles de compresión (int-compact de 4,66 GiB, int-fast de 6,23 GiB e int-quality de 7,41 GiB) con recetas de bits por peso distintas (5,04 / 6,75 / 8,01 bpw) más un parche de visión independiente (VL, 0,43 GiB), todo verificado con 16 prompts no vistos en chino, inglés, etiquetas Danbooru y tipografía, usando la plantilla de chat real de MOSS con etiquetas think. El archivo int-compact reduce el peso a menos de 0,8 GiB respecto a `Q4_K_M.gguf` manteniendo un coseno medio de 0,98630, lo que permite residencia completa en GPU de 12 GB junto con el modelo base y el VAE de Flux2.

El modelo base pertenece a la familia Qwen3.5, con licencia Apache 2.0, y se distribuye en formato safetensors. El repositorio ocupa 24,5 GB en total y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de Qwen3.5: atención lineal recurrente (`linear_attn.in_proj_a/b`) combinada con atención completa (`full_attn`) y FFN SwiGLU; codificador de texto con torre visual opcional (`visual.*`) |
| Parametros totales | 7.936.684.544 parámetros puros de LLM retenidos (modelo base de 9B con `lm_head`, `mtp` y `visual` eliminados en los tres text encoders) |
| Parametros activos | No disponible (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int-compact: W4A8 g=32, W5A8 g=64, W6A8 g=64 (sin capas W3), embedding INT8, 48 tensores `in_proj_a/b` en BF16; int-fast: W8A8 ConvRot y W4A4 ConvRot (Block-Hessian GPTQ), 55 tensores BF16; int-quality: W8A8 ConvRot-256, 48 tensores BF16; VL: W8A8 ConvRot-256/64/16 con auxiliares BF16 (50,1 % de BF16) |
| Idiomas soportados | No disponible oficialmente; los benchmarks de validación cubren prompts en chino, inglés y etiquetas Danbooru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un codificador de texto de la familia Qwen3.5 en configuración híbrida: combina capas de atención lineal recurrente, con puertas de decaimiento implementadas en `linear_attn.in_proj_a` e `in_proj_b`, y capas de atención completa, junto con bloques FFN de tipo SwiGLU (`mlp.up_proj`, `mlp.gate_proj`, `mlp.down_proj`). El embedding tiene forma 248320 × 4096. Los tres safetensors se obtienen cuantizando `HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q8_0.gguf` (8.873 GiB), al que se le retiran `lm_head`, `mtp` y los pesos `visual` para dejar 7.936.684.544 parámetros de LLM puro.

La cuantización sigue un esquema de sensibilidad jerárquica medido con sondas de coseno sobre estados ocultos, inspirado en `localai-org/apex-quant`. Los resultados publicados sitúan la mayor sensibilidad (`Δcos / GiB`) en las capas finales de `mlp.down_proj` (27..31) con 0,0648, seguidas de `linear_attn.out_proj` (0,0292), las capas finales de `up/gate` (0,0248 / 0,0236), `mid down_proj` (0,0247), `full_attn` (0,0216), `edge in_proj_qkv/z` (0,0189), `mid up_proj` (0,0172), `mid gate_proj` (0,0129), las capas iniciales (0..4) con 0,0065–0,0114 y `mid qkv/z` (0,0052–0,0058). El embedding se cuantiza a INT8 por canal sin ConvRot (0,95 GiB ahorrados, coseno 0,99986) y los 48 tensores de puertas recurrentes (12 MiB) quedan bloqueados en BF16. En las capas SwiGLU, `mlp.up_proj` resulta sistemáticamente más sensible que `mlp.gate_proj` porque alimenta el producto sin atenuación por SiLU. La variante int-fast emplea GPTQ con Hessian por bloques (Block-Hessian) y rotación ConvRot para acelerar TensorCores.

## Capacidades

- Codificación de texto para modelos de difusión: genera condiciones de texto a partir de prompts para MOSS-Image en Forge - Neo y ComfyUI.
- Desactivación de censura: la familia del modelo base es una variante uncensored (HauhauCS), orientada a prompts sin restricciones defensivas típicas.
- Etiquetas Danbooru y tipografía: validado con prompts de etiquetas Danbooru y de renderizado tipográfico.
- Multilingüe limitado: los 16 prompts de verificación incluyen chino e inglés; no se documenta el conjunto completo de idiomas soportados.
- Modo de pensamiento: la plantilla MOSS usa etiquetas think (`<|im_start|>user\n{}<|im_end|>\n<|im_start|>assistant\n`, seguidas de etiquetas think).
- Condicionamiento multimodal opcional: el parche VL añade la torre visual `visual.*` para referencia de imagen en i2i y edición de imagen.
- Tool calling y razonamiento agéntico: no documentados para este uso específico; el modelo se distribuye exclusivamente como text encoder.
- Cuantización nativa en el cargador: compatible con `MixedPrecisionOps` de Forge-Neo y con `comfy-kitchen >= 0.2.43` sin plugins adicionales.

## Casos de uso

- Generación de imágenes txt2img en GPU de 12 GB: usar int-compact (4,66 GiB) junto con `moss_image_base-int-balanced` (4,69 GiB) y el VAE de Flux2 (0,16 GiB) suma 9,51 GiB, lo que permite residencia completa sin offload en una RTX 4070 Ti o RTX 3060 de 12 GB.
- Edición de imagen y transferencia de estilo: añadir el parche VL de 0,43 GiB en el desplegable de VAE / Text Encoder de Forge-Neo activa el condicionamiento multimodal por imagen de referencia (coseno de visión 0,99675 frente al mmproj BF16) sin coste de plugins.
- Batch automatizado de renderizado de texto: int-fast (6,23 GiB) reduce el tiempo por prompt a 0,55 s con TensorCores, adecuado para pipelines que procesan cientos de prompts en serie.
- Producción de máxima fidelidad semántica: int-quality (7,41 GiB) alcanza coseno medio 0,99833 y error relativo L2 0,04526, con 14 de 16 prompts por encima de 0,9987, lo que lo hace apto para validar coherencia entre prompt e imagen en entornos de revisión visual.
- Ahorro de VRAM en Forge-Neo estándar: en el cargador upstream `Qwen35_9B` se asigna siempre un `self.visual` BF16 vacío de ~0,86 GiB; emparejar el parche VL (0,43 GiB INT8) con cualquier fichero 9B libera unos 430 MB de VRAM incluso en txt2img puro.
- Tuberías de prompt engineering con etiquetas Danbooru: los cuatro cuantizados mantienen coseno medio por encima de 0,978 en prompts de etiquetas sin censura, útil para espacios de generación estilizada en estilo anime.
- Integración en ComfyUI sin sobrecarga visual: en ComfyUI el cargador no incurre en los ~0,86 GiB del módulo `self.visual` vacío, de modo que int-compact ocupa los 4,66 GiB reales de peso.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a la validación de fidelidad del cuantizado (16 prompts no vistos en CN / EN / Danbooru / tipografía, recarga real en disco mediante `MixedPrecisionOps` de Forge-Neo):

| Fichero | Tamano | bpw total | bpw backbone | mean_cos ↑ | min_cos ↑ | MAE ↓ | rel_L2 ↓ | s/prompt | NaN |
|---|---|---|---|---|---|---|---|---|---|
| int-compact | 4,66 GiB | 5,04 | 4,61 | 0,98630 | 0,97517 | 0,22890 | 0,16307 | ~0,86 | 0 |
| int-fast | 6,23 GiB | 6,75 | 6,56 | 0,97895 | 0,97403 | 0,28544 | 0,20485 | 0,55 | 0 |
| int-quality | 7,41 GiB | 8,01 | 8,02 | 0,99833 | 0,98923 | 0,05097 | 0,04526 | 0,57 | 0 |
| VL (parche) | 0,43 GiB | 8,06 | 8,06 | 0,99675 | 0,99457 | 0,00872 | 0,09929 | 1,10 (img+txt) | 0 |

No se han publicado resultados de benchmarks generales de LLM (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM en inferencia: int-compact ~4,66 GiB de pesos, int-fast ~6,23 GiB, int-quality ~7,41 GiB, parche VL 0,43 GiB. En el cargador upstream de Forge-Neo se añaden ~0,86 GiB por el módulo `self.visual` BF16 vacío (salvo que se cargue el parche VL, que lo sustituye por 0,43 GiB INT8); en ComfyUI la sobrecarga visual es 0 MB.
- Conjunto completo MOSS-Image: int-compact (4,66 GiB) + `moss_image_base-int-balanced` (4,69 GiB) + VAE de Flux2 (0,16 GiB) = 9,51 GiB, residencia completa en GPU de 12 GB sin offload.
- GPU consumer: RTX 3060 12 GB, RTX 4070 Ti 12 GB y RTX 4090 24 GB admiten las tres variantes; int-quality (7,41 GiB) requiere como mínimo 8 GB de VRAM más el checkpoint de imagen en caso de Forge-Neo.
- GPU de datacenter: A100 40/80 GB y H100 80 GB sin limitaciones; no se documentan cifras específicas para ellas.
- Despliegue: Stable Diffusion WebUI Forge - Neo (rama `neo`) con `MixedPrecisionOps`, ComfyUI con `comfy-kitchen >= 0.2.43`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos safetensors, que son formatos de cuantización propios (AsymW4A8Int8Layout, ConvRot) y no GGUF.
- Latencia: ~0,86 s/prompt en int-compact, 0,55 s/prompt en int-fast, 0,57 s/prompt en int-quality y 1,10 s/img+txt en el parche VL; no se especifica el hardware usado en las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Comparativa con este modelo |
|---|---|---|---|---|---|
| Qwen3.5-9B-TextEncoder (int-compact) | 7,94B retenidos | no disponible | safetensors, W4A8/W5A8/W6A8 | Apache 2.0 | 4,66 GiB, coseno medio 0,98630 |
| Qwen3.5-9B-TextEncoder (int-quality) | 7,94B retenidos | no disponible | safetensors, W8A8 ConvRot-256 | Apache 2.0 | 7,41 GiB, coseno medio 0,99833 |
| `HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q8_0.gguf` | no disponible (base 9B) | no disponible | GGUF Q8_0 (8,873 GiB) | no disponible | Fuente de la cuantización; 8,87 GiB frente a 4,66–7,41 GiB de los safetensors |
| `Q4_K_M.gguf` de la misma base | no disponible | no disponible | GGUF Q4_K_M | no disponible | Referencia citada por el autor: int-compact pesa ~0,8 GiB menos y mantiene 0,98630 de coseno medio |
| Qwen/Qwen3.5-9B (base sin cuantizar) | no disponible | no disponible | original | Apache 2.0 | Modelo base declarado en la card; no se ofrecen cifras propias |

No se dispone de otros modelos comparables de codificador de texto para MOSS-Image en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de uso general: es un text encoder podado, sin `lm_head` ni `mtp`, por lo que no puede generar texto ni servir como LLM autónomo.
- Sin datos de longitud de contexto, idiomas soportados ni cobertura multilingüe completos; solo se validaron chino, inglés, etiquetas Danbooru y tipografía.
- Riesgo de degradación de fidelidad en prompts fuera de distribución: los benchmarks son de coseno sobre 16 prompts; int-fast desciende a 0,97895 de coseno medio y MAE 0,28544.
- Las variantes int-compact, int-fast e int-quality no incluyen la torre visual; las tareas i2i o de edición requieren el parche VL adicional.
- El cargador upstream `Qwen35_9B` de Forge-Neo asigna siempre un módulo `self.visual` BF16 de ~0,86 GiB aunque los pesos estén ausentes, lo que consume VRAM adicional si no se carga el parche VL.
- Las cuantizaciones no son GGUF: `comfy-kitchen >= 0.2.43` y Forge-Neo son requisitos para `MixedPrecisionOps`; no hay soporte documentado en llama.cpp, vLLM ni TGI.
- La variante "Uncensored" del modelo base elimina filtros de seguridad; en producción hay que asumir riesgo de contenido sensible y alucinaciones sin moderación embebida.
- El número de descargas es 0 y el modelo tiene 1 like: no hay evidencia de uso comunitario ni evaluación independiente.
- La licencia Apache 2.0 cubre el repositorio, pero la procedencia del modelo base uncensored (`HauhauCS`) no detalla condiciones adicionales; conviene revisar su card antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Qwen3.5-9B-TextEncoder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Fuente de la cuantización: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q8_0.gguf
- Forge - Neo (rama `neo`): https://github.com/Haoming02/sd-webui-forge-classic/tree/neo
- Referencia de cuantización (apex-quant): https://github.com/localai-org/apex-quant
