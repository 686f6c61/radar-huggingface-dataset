# NekoPatsu/Qwen3.5-9B-TextEncoder

## Resumen

Qwen3.5-9B-TextEncoder es una familia de tres text encoders cuantizados derivados de Qwen/Qwen3.5-9B, publicados por el usuario NekoPatsu para su uso como codificador de texto del modelo de generacion de imagen MOSS-Image en ComfyUI y Stable Diffusion WebUI Forge - Neo. El modelo base procede de una variante sin censura agresiva (HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q8_0.gguf, 8,873 GiB) de la que se han eliminado los pesos de `lm_head`, `mtp` y `visual`, conservando 7.936.684.544 parametros puros de LLM.

La relevancia de esta publicacion es practica: ofrece tres recetas de cuantizacion con sensibilidad por capa (int-compact de 4,13 GiB, int-fast de 6,23 GiB e int-quality de 7,41 GiB) que reducen el peso del encoder entre un 53 % y un 16 % respecto al Q8_0 original, con perdidas de fidelidad de representacion medidas en coseno medio de 0,9665 a 0,9983 sobre 16 prompts no vistos. La arquitectura subyacente de Qwen3.5-9B combina atencion completa con atencion lineal recurrente (los tensores `linear_attn.in_proj_a/b` estan presentes en la receta), aunque el autor no detalla la arquitectura completa en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal recurrente y atencion completa (inferido de los tensores `linear_attn.in_proj_a/b` y `full_attn` citados; no se detalla en la model card) |
| Parametros totales | 7.936.684.544 parametros LLM puros retenidos tras eliminar `lm_head`, `mtp` y `visual` |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 per-channel (embedding), BF16 (48 tensores `in_proj_a/b`), W3A8/W4A8/W6A8 agrupados g=32/g=64 (int-compact), W4A4/W8A8 ConvRot con GPTQ Block-Hessian (int-fast), W8A8 ConvRot-256 (int-quality) |
| Idiomas soportados | No disponibles (los benchmarks cubren prompts en chino, ingles, etiquetas Danbooru y tipografia) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tres ficheros: `int-compact`, `int-fast`, `int-quality`) |

Tabla de variantes publicadas:

| Fichero | Tamano | total bpw | backbone bpw | mean_cos | min_cos | MAE | rel_L2 | s/prompt | NaN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| int-compact | 4,13 GiB | 4,47 | 3,94 | 0,96650 | 0,95846 | 0,36598 | 0,25734 | 0,86 | 0 |
| int-fast | 6,23 GiB | 6,75 | 6,56 | 0,97895 | 0,97403 | 0,28544 | 0,20485 | 0,55 | 0 |
| int-quality | 7,41 GiB | 8,01 | 8,02 | 0,99833 | 0,98923 | 0,05097 | 0,04526 | 0,57 | 0 |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de Qwen/Qwen3.5-9B en su variante sin censura HauhauCS-Aggressive. No se ha reentrenado: las tres variantes se obtienen exclusivamente mediante cuantizacion post-entrenamiento del checkpoint Q8_0 de 8,873 GiB, tras eliminar las cabezas y modulos no necesarios para la funcion de text encoder (`lm_head`, `mtp`, `visual`). La receta de cuantizacion es consciente de la arquitectura y de la sensibilidad por capa, inspirada en localai-org/apex-quant.

Las innovaciones tecnicas destacables son: (1) embedding `248320 x 4096` cuantizado a INT8 per-channel sin ConvRot, que ahorra 0,95 GiB con coseno 0,99986; (2) los 48 tensores de compuertas de decaimiento recurrente (`linear_attn.in_proj_a/b`, 12 MiB en total) se mantienen en BF16; (3) jerarquia de sensibilidad medida (`Δcos/GiB`): `tail mlp.down_proj (27..31)` 0,0648 > `linear_attn.out_proj` 0,0292 > `tail up/gate (27..31)` 0,0248/0,0236 ≈ `mid down_proj` 0,0247 > `full_attn` 0,0216 > `edge in_proj_qkv/z` 0,0189 > `mid up_proj` 0,0172 > `mid gate_proj` 0,0129 > capas iniciales (0..4) 0,0065–0,0114 > `mid qkv/z` 0,0052–0,0058; y (4) en las FFN SwiGLU, `mlp.up_proj` es sistematicamente mas sensible que `mlp.gate_proj` porque alimenta linealmente el producto sin atenuacion SiLU. La variante int-fast usa GPTQ con Hessian por bloques y promociones selectivas de `mlp.up_proj` y `mlp.down_proj`.

## Capacidades

- Codificacion de texto condicionante para generacion de imagen con MOSS-Image (funcion principal del modelo).
- Procesamiento de prompts en chino, ingles, etiquetas Danbooru y tipografia, segun los 16 prompts no vistos usados en la evaluacion.
- Plantilla de chat MOSS (`<|im_start|>user\n{}<|im_end|>\n<|im_start|>assistant\n` seguida de etiquetas think).
- Compatibilidad nativa con ComfyUI y Stable Diffusion WebUI Forge - Neo mediante `comfy-kitchen >= 0.2.43`, sin plugins adicionales.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: el modelo se distribuye como encoder, no como LLM generativo (se elimino `lm_head`).

## Casos de uso

- Generacion de imagen en ComfyUI con MOSS-Image: colocar el `.safetensors` en `models/text_encoders/` y seleccionarlo junto al checkpoint MOSS-Image y el VAE para condicionar la generacion.
- Flujos de trabajo en Forge - Neo con VRAM limitada: la variante int-compact (4,13 GiB) libera memoria suficiente para ejecutar MOSS-Image 5B en GPUs de 12 GB.
- Generacion por lotes automatizada: la variante int-fast (0,55 s por prompt) reduce el tiempo de codificacion en pipelines de produccion de imagenes en serie.
- Replicacion de calidad casi sin perdidas: la variante int-quality (0,99833 de coseno medio, 14 de 16 prompts entre 0,9987 y 0,9996) es adecuada cuando se necesita fidelidad equivalente al Q8_0 con 1,47 GiB menos de disco.
- Prompts con etiquetas Danbooru y tipografia: los benchmarks verifican explicitamente estos dominios, utiles en modelos de estilo anime e ilustracion.
- Despliegue en entornos con GPUs Turing o posteriores: los kernels de `comfy-kitchen` cubren `TensorWiseINT8Layout`, `TensorCoreConvRotW4A4Layout` y `AsymW4A8Int8Layout`.
- Investigacion sobre cuantizacion sensible a la arquitectura: las recetas y la jerarquia de sensibilidad publicadas sirven como referencia reproducible para cuantizar otros modelos hibridos.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de representacion sobre 16 prompts no vistos (chino, ingles, etiquetas Danbooru y tipografia), medidas recargando desde disco con `MixedPrecisionOps` de Forge-Neo:

| Metrica | int-compact | int-fast | int-quality | Referencia Q8_0 |
|---|---:|---:|---:|---:|
| mean_cos | 0,96650 | 0,97895 | 0,99833 | 1,00000 (origen) |
| min_cos | 0,95846 | 0,97403 | 0,98923 | 1,00000 |
| MAE | 0,36598 | 0,28544 | 0,05097 | 0 |
| rel_L2 | 0,25734 | 0,20485 | 0,04526 | 0 |
| s/prompt | 0,86 | 0,55 | 0,57 | no disponible |
| NaN | 0 | 0 | 0 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,13 GiB (int-compact), 6,23 GiB (int-fast) y 7,41 GiB (int-quality) solo para los pesos del encoder; hay que sumar la memoria del checkpoint MOSS-Image 5B y del VAE.
- GPU recomendadas: NVIDIA Turing (SM 7.5) o superior, requisito explicito de `comfy-kitchen >= 0.2.43` para los layouts INT8 y ConvRot W4A4.
- Cabe en GPU de consumo: si, en GPUs de 12 GB con la variante int-compact combinada con MOSS-Image 5B (segun el autor).
- Opciones de despliegue: ComfyUI y Stable Diffusion WebUI Forge - Neo con `comfy-kitchen >= 0.2.43`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,86 s/prompt (int-compact), 0,55 s/prompt (int-fast) y 0,57 s/prompt (int-quality) en el entorno de prueba del autor; no se especifica la GPU usada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| Qwen3.5-9B-TextEncoder int-compact | 7,94 B (4,13 GiB) | no disponible | safetensors | Apache 2.0 | Text encoder MOSS-Image |
| Qwen3.5-9B-TextEncoder int-fast | 7,94 B (6,23 GiB) | no disponible | safetensors | Apache 2.0 | Text encoder MOSS-Image |
| Qwen3.5-9B-TextEncoder int-quality | 7,94 B (7,41 GiB) | no disponible | safetensors | Apache 2.0 | Text encoder MOSS-Image |
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive Q8_0 | 7,94 B (8,87 GiB) | no disponible | GGUF | no disponible | LLM completo de origen |
| Qwen/Qwen3.5-9B | 9 B (nominal) | no disponible | no disponible | no disponible | LLM base |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un LLM generativo: se han eliminado `lm_head`, `mtp` y `visual`, por lo que no puede usarse para generacion de texto ni vision.
- La variante int-compact presenta una fidelidad notablemente inferior (mean_cos 0,96650, MAE 0,36598) frente a int-quality (0,99833, MAE 0,05097); puede degradar la adherencia al prompt en generacion de imagen.
- El checkpoint base es una variante "Uncensored" agresiva, lo que implica sesgos y menor alineacion de seguridad que el Qwen3.5-9B original.
- Requiere `comfy-kitchen >= 0.2.43` y GPU NVIDIA Turing o superior; no funciona en hardware sin esos kernels.
- La evaluacion se limita a 16 prompts no vistos y a metricas de coseno/MAE sobre hidden states; no hay evaluacion end-to-end de calidad de imagen ni benchmarks estandar.
- La longitud de contexto y los idiomas soportados no estan documentados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin validacion externa de la comunidad.
- Aunque la licencia declarada es Apache 2.0, la procedencia del checkpoint sin censura y sus terminos no se detallan en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Qwen3.5-9B-TextEncoder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint sin censura de origen: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Modelo objetivo MOSS-Image: https://huggingface.co/OpenMOSS-Team/MOSS-Image
- Forge - Neo: https://github.com/Haoming02/sd-webui-forge-classic/tree/neo
- apex-quant: https://github.com/localai-org/apex-quant
