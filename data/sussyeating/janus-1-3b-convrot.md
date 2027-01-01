# SUSSYEATING/Janus-1.3B-ConvRot

## Resumen

Janus-1.3B-ConvRot es una colección de checkpoints cuantizados del modelo multimodal any-to-any **deepseek-ai/Janus-1.3B**, publicados por el usuario SUSSYEATING en formato de archivo único para ComfyUI y para uso en Python. El modelo base combina un transformer de lenguaje Llama de 1.3B parámetros con un codificador visual SigLIP-Large-384 y un decodificador de imágenes basado en tokens discretos VQ-16, lo que le permite generar texto, entender imágenes y generar imágenes 384×384 de forma autorregresiva con un único conjunto de pesos.

La aportación de esta versión es la cuantización con el método ConvRot en tres niveles estrictamente uniformes de ancho de bit: INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`), aplicados a las 264 capas lineales del transformer (168 del Llama-1.3B y 96 del SigLIP-Large-384), sin capas mixtas. Los pesos pasan de 4.18 GB en BF16 a entre 1.97 GB y 2.65 GB, manteniendo métricas de fidelidad muy cercanas al baseline.

Es relevante porque reduce los requisitos de VRAM de un modelo multimodal completo hasta niveles de GPU de consumo (2.62 GB de pico en MMU con INT4, según los datos del autor) y porque el formato de archivo único simplifica su integración en pipelines de generación e inferencia basados en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (Llama-1.3B + SigLIP-Large-384 + decodificador visual VQ-16) |
| Parametros totales | 1.3B (Llama-1.3B) mas el codificador SigLIP-Large-384 |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`), todas ellas con método ConvRot y sin capas mixtas |
| Idiomas soportados | Ingles (en) y chines (zh) |
| Licencia | other / deepseek-license |
| Formato de pesos | safetensors de archivo unico (library_name: diffusion-single-file), compatibles con ComfyUI y con Python |
| Tamano de archivo | INT8: 2.65 GB; INT6: 2.36 GB; INT4: 1.97 GB (frente a 4.18 GB en BF16) |
| Pipeline | any-to-any (text-to-image, image-text-to-text, text-generation) |
| Tamano del repo | 7.0 GB |

## Arquitectura y entrenamiento

Janus-1.3B es un modelo autoregresivo multimodal con una arquitectura de dos cabezas de decodificación: comparte un transformer de lenguaje Llama de 1.3B parámetros para procesar tanto tokens de texto como tokens discretos de imagen (576 tokens VQ-16 para una imagen de 384×384), y un cabezal separado para generar imágenes. El codificador visual es SigLIP-Large-384, que transforma imágenes de entrada en representaciones multimodales. Según la model card, el modelo mantiene en BF16 las embeddings, las capas de normalización, los aligners multimodales, el decodificador visual VQ-16 y las cabezas `lm_head`/`gen_head`, mientras que las 264 capas lineales del transformer están cuantizadas de manera uniforme.

No se proporciona información en la documentación disponible sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO del modelo base. El método ConvRot, aplicado por el autor de esta versión, no se describe en detalle más allá de las etiquetas de cuantización y los resultados comparativos frente a BF16.

## Capacidades

- Generación de texto autoregresiva en inglés y chino.
- Generación de imagen de texto a imagen (T2I) a 384×384 mediante 576 tokens VQ-16 generados autoregresivamente, configurable con CFG y temperatura.
- Comprensión de imágenes y respuesta visual a preguntas (VQA / image-text-to-text) con el codificador SigLIP-Large-384.
- Capacidad any-to-any: entrada y salida en combinaciones de texto e imagen.
- Integración con ComfyUI mediante nodos dedicados (Janus Model Loader, Janus Text to Image, Janus Image Understanding, Janus Text Chat) y uso en Python con kernels CUDA de `comfy-kitchen`.
- No se documenta soporte de tool calling, function calling, modo de razonamiento, audio ni otras modalidades en la información disponible.

## Casos de uso

- **Generación de imágenes 384×384 en local**: el checkpoint INT4 (1.97 GB) cabe en GPUs de consumo y permite generar imágenes de forma autoregresiva con controles de CFG y temperatura desde ComfyUI, lo que es adecuado para explorar prototipos de generación visual sin servidores externos.
- **Comprensión de imágenes y VQA en flujos de trabajo locales**: el mismo archivo procesa preguntas sobre imágenes con SigLIP-Large-384, útil para catalogación automática de productos, etiquetado de imágenes o asistentes visuales que operen en hardware limitado.
- **Prototipos de aplicaciones any-to-any**: al soportar entradas y salidas en texto e imagen en un solo modelo, permite construir demos de agentes que describen una imagen, responden preguntas y generan una imagen de respuesta sin gestionar dos modelos separados.
- **Integración en pipelines de ComfyUI**: el formato de archivo único y los nodos de ComfyUI-Janus-ConvRot permiten añadir generación y comprensión de imágenes a flujos de trabajo de edición visual existentes sin descargar los pesos BF16 completos (solo los config y tokenizer de ~5 MB).
- **Generación de texto bilingüe (en/zh)**: el modelo puede utilizarse como LLM de 1.3B cuantizado para escribir, resumir o responder en inglés y chino con una huella de memoria reducida thanks to los niveles INT6/INT8.
- **Evaluación de cuantización en investigación**: los tres niveles uniformes con métricas frente a BF16 (coseno de logits, coseno de imagen, KL, top-1) permiten estudiar el impacto de la cuantización de la atención y las capas lineales en modelos multimodales.
- **Despliegue en estaciones con RTX 5070 / GPUs de 12 GB**: la model card reporta 2.62–3.37 GB de VRAM pico, lo que hace viable ejecutar T2I y MMU en equipos de consumo con ComfyUI.

## Benchmarks y rendimiento

La model card incluye métricas de evaluación comparativa frente al baseline BF16 (8 prompts T2I no vistos a 384×384, 8 tareas MMU, 4 prompts de texto EN/ZH) ejecutadas en una RTX 5070 de 12 GB:

| Tier | Tamano | VRAM pico (T2I / MMU) | Tiempo medio (T2I / MMU) | Cos logits T2I | Cos imagen T2I | Cos ViT | KL / Top-1 MMU | KL / Top-1 EN/ZH |
|---|---|---|---|---|---|---|---|---|
| BF16 baseline | 4.18 GB | 4.75 / 4.56 GB | 7.08 s / 0.94 s | 1.00000 | 1.000 | 1.00000 | 0.00000 / 100.0% | 0.00000 / 100.0% |
| INT8 ConvRot | 2.65 GB | 3.37 / 3.36 GB | 11.37 s / 1.24 s | 0.99989 | 0.816 | 0.99285 | 0.00174 / 98.97% | 0.00241 / 96.43% |
| INT6 ConvRot (`w6a8`) | 2.36 GB | 3.01 / 3.00 GB | 10.66 s / 1.37 s | 0.99987 | 0.798 | 0.99090 | 0.00268 / 97.73% | 0.00471 / 95.42% |
| INT4 ConvRot (`w4a8`) | 1.97 GB | 2.64 / 2.62 GB | 9.42 s / 1.27 s | 0.99976 | 0.795 | 0.96257 | 0.01636 / 95.60% | 0.04201 / 85.44% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada (según datos del autor en RTX 5070 de 12 GB)**: pico de 2.64–3.37 GB según tier, entre 2.62 y 3.36 GB para MMU y 2.64 y 3.37 GB para T2I.
- **GPU recomendadas**: RTX 5070 de 12 GB como mínimo validado por el autor; cualquier GPU con 4 GB o más de VRAM libre debería poder cargar los tiers cuantizados (INT4 requiere ~2 GB, INT8 ~2.7 GB).
- **Compatibilidad con GPU de consumo**: sí, todos los tiers caben en RTX 4090, RTX 4060, RTX 3060 y similares; los kernels ConvRot requieren CUDA.
- **Opciones de despliegue**: ComfyUI (vía ComfyUI-Janus-ConvRot, distribuidor de nodos), Python con `janus_convrot.py` y `comfy-kitchen>=0.2.41`, `transformers`, `timm`, `safetensors`, `einops`, `attrdict`, `huggingface_hub`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 7.08 s (BF16), 11.37 s (INT8), 10.66 s (INT6) y 9.42 s (INT4) por imagen 384×384 en T2I; 0.94 s (BF16) frente a 1.24–1.37 s (cuantizado) por tarea MMU. Los tiers cuantizados son más lentos que BF16 en T2I por la sobrecarga de los kernels de dequantización en tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Janus-1.3B-ConvRot (este) | 1.3B Llama + SigLIP-Large-384 | no disponible | deepseek-license | Hugging Face + ComfyUI | Cuantizado INT8/INT6/INT4 con archivo único, multimodal any-to-any, 384×384 T2I |
| deepseek-ai/Janus-1.3B (base) | 1.3B + SigLIP-Large-384 | no disponible | deepseek-license | Hugging Face | Pesos BF16 (4.18 GB), sin cuantizar; referencia de calidad y licencia |
| Otros LLM de 1.3B cuantizados (no multimodal) | ~1.3B | variable | variable | múltiples | No comparables en T2I/MMU; solo generación de texto |

No se dispone de datos de otros modelos comparables (mismo tamaño y tarea) en la información proporcionada.

## Limitaciones y advertencias

- **Licencia**: la licencia `deepseek-license` (campo `license: other` con nombre `deepseek-license`) impone restricciones adicionales; el usuario debe revisar el enlace LICENSE del repositorio antes de un uso comercial.
- **Rendimiento T2I**: los tiers cuantizados son entre un 33% (INT4) y un 60% (INT8) más lentos que BF16 en generación de imágenes según las métricas del autor, aunque consumen menos VRAM.
- **Degradación INT4**: el tier INT4 muestra una caída notable en KL de EN/ZH (0.04201 / Top-1 85.44%) y en coseno ViT (0.96257) frente a INT8 (0.00241 / 96.43% y 0.99285), lo que sugiere menor fidelidad en texto y comprensión visual.
- **Idiomas limitados**: solo inglés y chino; no se garantiza calidad en castellano ni en otros idiomas.
- **Varianza en T2I**: la generación a 384×384 por muestreo de 576 tokens VQ-16 a temperatura 1.0 produce composiciones distintas entre ejecuciones, lo que complica la reproducibilidad exacta entre prompts idénticos.
- **Alucinación**: al ser un modelo de 1.3B parámetros, el riesgo de alucinaciones y de respuestas incorrectas en VQA es relevante; no se proporcionan métricas estándar de verdad fundamental (MMLU, VQA accuracy estándar) para calibrarlo.
- **Sin datos de entrenamiento**: la model card no detalla dataset, número de tokens ni alineación del modelo base, lo que limita evaluar sesgos y posibles contaminaciones.
- **Dependencia de kernels CUDA de terceros**: el despliegue requiere `comfy-kitchen` y comfy-kitchen CUDA kernels, lo que puede limitar la portabilidad a plataformas no NVIDIA.
- **Contexto**: no se publica la longitud de contexto, un dato crítico para casos de uso con diálogos o documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/Janus-1.3B-ConvRot
- Modelo base: https://huggingface.co/deepseek-ai/Janus-1.3B
- Repositorio del plugin ComfyUI: https://github.com/SUSSYEATING/ComfyUI-Janus-ConvRot
- ComfyUI Registry: https://registry.comfy.org/nodes/comfyui-janus-convrot
- Archivo de licencia: LICENSE (en el repositorio de Hugging Face; la model card enlaza a `LICENSE` sin URL completa)
- Informe de métricas citado por el autor: `metrics/final_eval_report.json` (ruta relativa dentro del repositorio, sin URL directa)
