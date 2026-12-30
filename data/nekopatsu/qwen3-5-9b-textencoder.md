# NekoPatsu/Qwen3.5-9B-TextEncoder

## Resumen

Qwen3.5-9B-TextEncoder de NekoPatsu es un conjunto de codificadores de texto cuantizados derivados de Qwen/Qwen3.5-9B, optimizados específicamente para actuar como text encoder del modelo de generación de imagen MOSS-Image en Stable Diffusion WebUI Forge-Neo y ComfyUI. El autor parte de una versión sin censura del modelo base (HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q8_0.gguf, 8.873 GiB), elimina los pesos no necesarios para la tarea (lm_head, mtp y visual) y conserva 7.936.684.544 parámetros del LLM.

El repositorio ofrece tres variantes de precisión (int-compact, int-fast e int-quality) más un parche de visión independiente (VL) y una edición EXL3 Trellis. Las cuantizaciones son de precisión mixta y conscientes de la arquitectura, con capas en W4A8, W5A8, W6A8 y W8A8 ConvRot, además de un modo EXL3 de 3,09 bpw. La variante más pequeña, int-compact, ocupa 4,66 GiB y el conjunto completo del repositorio suma 28,1 GB.

Su relevancia actual radica en que permite ejecutar un text encoder de 9B parámetros en GPUs de consumo de 12 GB junto con el modelo de difusión y el VAE, manteniendo una fidelidad coseno media de 0,98630 (int-compact) hasta 0,99833 (int-quality) frente a la referencia BF16, y con la variante EXL3 reduciendo el uso de VRAM a 2,55 GiB con una velocidad de codificación de prompt entre 8 y más veces superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B), con torre visual opcional tipo visión-lenguaje (mmproj) |
| Parámetros totales | 7.936.684.544 parámetros del LLM retenidos (lm_head, mtp y visual eliminados en las variantes de texto) |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Precisión mixta: INT8 (embed), BF16 (in_proj_a/b), W4A8 g=32, W5A8 g=64, W6A8 g=64, W8A8 ConvRot-256/64/16, W4A4 ConvRot (Block-Hessian GPTQ) y EXL3 Trellis 3,09 bpw |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se cuantiza a partir de una versión Q8_0 GGUF sin censura (HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q8_0.gguf, 8,873 GiB). El autor elimina los módulos lm_head, mtp y visual, conservando únicamente el backbone del LLM (7.936.684.544 parámetros), que actúa como codificador de texto para MOSS-Image usando la plantilla de chat real de MOSS con etiquetas think.

La cuantización es de precisión mixta y consciente de la arquitectura: int-compact combina 1 embedding INT8, 48 capas in_proj_a/b en BF16, 123 capas W4A8 con grupo 32, 48 W5A8 y 29 W6A8 con grupo 64 (sin capas de 3 bits); int-fast aplica W8A8 ConvRot y W4A4 ConvRot con GPTQ Block-Hessian y promociones de sensibilidad en mlp.up_proj y mlp.down_proj; int-quality usa W8A8 ConvRot-256; y la edición EXL3 emplea cuantización Trellis con 3,09 bpw mul1 y embedding residente en CPU. El parche VL independiente (0,43 GiB) cuantiza la torre visual con W8A8 ConvRot-256/64/16 y mantiene el 50,1% de las capas auxiliares en BF16. No se especifica si hubo RLHF o DPO posteriores.

## Capacidades

- Codificación de prompts de texto para modelos de generación de imagen (MOSS-Image) en Forge-Neo y ComfyUI.
- Generación de embeddings de texto de alta fidelidad, con fidelidad coseno media frente a BF16 entre 0,97895 y 0,99833 según variante.
- Condicionamiento multimodal con imágenes mediante el parche VL opcional (edición de imagen i2i y referencia de imagen), con fidelidad coseno de visión de 0,99675.
- Procesamiento de prompts en chino, inglés y etiquetas Danbooru según el conjunto de pruebas (16 prompts no vistos).
- Integración nativa con comfy-kitchen >= 0.2.43 sin plugins adicionales; soporte de EXL3 mediante el plugin NekoPatsu/sd-forge-neo-EXL-Loader.
- Compatibilidad con cargadores Qwen35_9B de Forge-Neo con peso visual opcional.
- No consume el modus de generación de texto libre porque lm_head se ha eliminado.

## Casos de uso

- Generación de imagen texto-imagen en Forge-Neo: cargar int-compact (4,66 GiB) junto al modelo de difusión y el VAE (total aproximado de 9,51 GiB) para mantener toda la inferencia en una GPU de 12 GB sin offload.
- Edición de imagen y condicionamiento con referencia visual: añadir el parche VL de 0,43 GiB a cualquiera de las variantes de texto para disponer de codificación visual i2i en Forge-Neo.
- Flujos de trabajo ComfyUI con requisitos bajos de VRAM: usar la variante EXL3 de 2,99 GiB (2,55 GiB de VRAM en GPU) para reducir el uso en memoria y acelerar la codificación de prompts.
- Tuberías de generación de alto rendimiento por lotes: emplear int-fast (0,55 s por prompt) en entornos con Automatización de generación, donde el mejor rendimiento en TensorCore y la fidelidad de 0,97895 resultan suficientes.
- Codificación de prompts con fidelidad casi sin pérdidas: usar int-quality (7,41 GiB) en flujos que requieran máxima fidelidad (coseno media 0,99833), como evaluación de investigaciones o comparaciones controladas de cuantización.
- Investigación sobre cuantización de text encoders de imagen: reutilizar los 16 prompts no vistos, las métricas coseno y las recetas de precisión mixta para reproducir y extender experimentos.
- Alojamiento de servicios de generación de imagen en servidores con GPUs de gama media: distribuir int-compact o EXL3 para maximizar el número de instancias concurrentes con un coste de VRAM reducido.

## Benchmarks y rendimiento

| Archivo | Tamaño | bpw total | bpw backbone | Coseno medio | Coseno mínimo | MAE | rel_L2 | Tiempo/prompt | NaN |
|---|---|---|---|---|---|---|---|---|---|
| int-compact.safetensors | 4,66 GiB | 5,04 | 4,61 | 0,98630 | 0,97517 | 0,22890 | 0,16307 | ~0,86 s | 0 |
| int-fast.safetensors | 6,23 GiB | 6,75 | 6,56 | 0,97895 | 0,97403 | 0,28544 | 0,20485 | 0,55 s | 0 |
| int-quality.safetensors | 7,41 GiB | 8,01 | 8,02 | 0,99833 | 0,98923 | 0,05097 | 0,04526 | 0,57 s | 0 |
| Qwen3.5-9B-Uncensored-MOSS-TE-VL.safetensors (visión) | 0,43 GiB | 8,06 | 8,06 | 0,99675 | 0,99457 | 0,00872 | 0,09929 | 1,10 s (img+txt) | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores miden fidelidad de reconstrucción de embeddings frente a la referencia BF16 en 16 prompts no vistos.

## Requisitos de hardware

- VRAM de inferencia: int-compact 4,66 GiB (aproximadamente 5,5 GiB en Forge-Neo por la torre visual BF16 por defecto; 5,07 GiB con el parche VL); int-fast 6,23 GiB; int-quality 7,41 GiB; parche VL 0,43 GiB; EXL3 2,55 GiB en GPU con pico de 2,67 GiB.
- Combinación completa en 12 GB: int-compact (4,66 GiB) + modelo de difusión int-balanced (4,69 GiB) + VAE Flux2 (0,16 GiB) = 9,51 GiB, permitiendo residencia total en GPU sin offload.
- GPU recomendadas: GPUs de consumo de 12 GB y superiores (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) para todas las variantes; EXL3 es la opción más adecuada para GPUs de 8 GB.
- Opciones de despliegue: Stable Diffusion WebUI Forge-Neo, ComfyUI y comfy-kitchen >= 0.2.43; EXL3 requiere el plugin NekoPatsu/sd-forge-neo-EXL-Loader.
- Latencia y throughput: 0,55–0,86 s por prompt en las variantes int; 107–124 ms en EXL3 (8,0 veces más rápido), según la información del autor; el número de GPU concreto no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño | Fidelidad/salida | Licencia | Tarea |
|---|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 9B (7,9B retenidos) | BF16 | ~18 GB (estimado no disponible) | Referencia | Apache 2.0 | Text encoder |
| Qwen3.5-9B-Uncensored Q8_0 GGUF (origen) | 9B | Q8_0 | 8,873 GiB | Referencia Q8 | Apache 2.0 | LLM completo |
| Qwen3.5-9B-TextEncoder int-compact | 7,9B retenidos | Precisión mixta W4A8/W5A8/W6A8 | 4,66 GiB | 0,98630 cos | Apache 2.0 | Text encoder MOSS-Image |
| Qwen3.5-9B-TextEncoder EXL3 Compact | 7,9B retenidos | EXL3 3,09 bpw | 2,99 GiB | 0,99002 cos | Apache 2.0 | Text encoder MOSS-Image |

No se dispone de datos de benchmarks de otros modelos en la información disponible para una comparación de rendimiento neutra.

## Limitaciones y advertencias

- Los modelos de texto tienen eliminados lm_head, mtp y visual, por lo que no pueden usarse para generación de texto libre ni para visión sin el parche VL adicional.
- La ruta de código en Forge-Neo estándar siempre asigna un módulo visual BF16 de aproximadamente 0,86 GiB aunque el archivo no contenga pesos visuales, aumentando el uso de VRAM hasta aproximadamente 5,5 GiB para int-compact; con el parche VL se reduce a 0,43 GiB.
- La variante EXL3 requiere un plugin externo (sd-forge-neo-EXL-Loader) no incluido en ComfyUI ni en Forge-Neo estándar.
- Se trata de un modelo sin censura, lo que implica que puede producir contenido inapropiado; no se especifican sesgos conocidos ni limitaciones de idioma en la información disponible.
- Risk de alucinación no evaluado de forma específica; los datos permitidos son de fidelidad de embeddings, no de calidad generada.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, aunque el autor no detalla condiciones específicas para el modelo sin censura del que deriva.
- El repositorio tiene 28,1 GB totales con descargas registradas bajas (0 en el momento de la consulta), lo que implica un ecosistema de usuarios pequeño y menos validación comunitaria.
- No se especifica la longitud de contexto disponible ni los idiomas soportados, por lo que el comportamiento fuera de los prompts de prueba es desconocido.
- El parche VL se validó únicamente frente a la referencia BF16 mmproj; no se proporcionan resultados en tareas de edición de imagen finales.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Qwen3.5-9B-TextEncoder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Plugin EXL3: https://huggingface.co/NekoPatsu/sd-forge-neo-EXL-Loader
- Stable Diffusion WebUI Forge-Neo: https://github.com/Haoming02/sd-webui-forge-classic/tree/neo
