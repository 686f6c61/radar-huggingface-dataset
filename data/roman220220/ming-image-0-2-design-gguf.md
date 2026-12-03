# roman220220/Ming-Image-0.2-Design-GGUF

## Resumen

Ming-Image-0.2-Design-GGUF es una conversión a formato GGUF del modelo de generación de imágenes Ming-Image-0.2-Design, desarrollado originalmente por inclusionAI. El modelo base es un transformer de difusión de aproximadamente 6.150 millones de parámetros que utiliza un codificador de texto Ling-mini-2.0 de 16.000 millones de parámetros con arquitectura MoE. Esta conversión, publicada por el usuario roman220220, está pensada específicamente para su uso con stable-diffusion.cpp, lo que permite ejecutar el modelo en GPUs de consumo mediante cuantización.

La relevancia de esta ficha radica en que el modelo original en bf16 requiere aproximadamente 46,2 GiB de memoria GPU en su pico, lo que lo excluye de la mayoría de hardware de consumo. Las versiones cuantizadas reducen ese requisito hasta 15,5 GiB en el mejor de los casos, permitiendo su ejecución en tarjetas de 16 GB. El repositorio incluye tanto el transformer de difusión como el codificador de texto en formato GGUF, además del tokenizer necesario.

El modelo está orientado a la generación de imágenes fotorrealistas de alta resolución (hasta 2560×1440 de forma nativa) a partir de descripciones textuales, con una licencia MIT que facilita su uso comercial. La conversión mantiene los pesos de normalización en f32 para preservar la fidelidad respecto al original, un detalle técnico relevante que diferencia esta versión de otras conversiones preliminares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (modelo de imagen) + codificador de texto Ling-mini-2.0 MoE |
| Parametros totales | 6.154.901.056 (transformer de difusión); codificador de texto de 16B MoE |
| Parametros activos | No disponible (el codificador MoE no detalla parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K (transformer); Q8_0, Q4_K (codificador de texto) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors para el VAE, no incluido en el repo) |

## Arquitectura y entrenamiento

El modelo base Ming-Image-0.2-Design combina un transformer de difusión de 6B parámetros con un codificador de texto Ling-mini-2.0 de 16B parámetros basado en mezcla de expertos (MoE). La versión 0.2 del codificador de texto difiere de la 0.1 únicamente en el conector y las cabezas de proyección (345 tensores), manteniendo los pesos del modelo multimodal idénticos. Esta conversión a GGUF se realizó con el conversor propio de stable-diffusion.cpp, manteniendo todos los tensores unidimensionales (pesos de normalización, `cap_embedder.0` y el `expert_bias` del router MoE) en f32 para evitar la degradación observada en la primera subida del repositorio.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO en el modelo original. La model card de esta conversión se centra en el proceso de cuantización y evaluación, no en los detalles de entrenamiento del modelo base. La innovación técnica destacable de esta versión es la preservación de los tensores 1-D en f32, que mejora significativamente las métricas de fidelidad respecto a conversiones que cuantizan indiscriminadamente.

## Capacidades

- Generación de imágenes fotorrealistas a partir de descripciones textuales, con resolución nativa de 2560×1440.
- Generación de escenas fotográficas históricas y documentales (la evaluación se realizó con prompts de escenas de época entre 1954 y 1976).
- Codificación de texto multilingüe a través del codificador Ling-mini-2.0 (idiomas concretos no especificados).
- Integración con stable-diffusion.cpp en backends Vulkan, CUDA y Metal.
- Soporte de offload a CPU y tiling de VAE para reducir requisitos de memoria.
- Ejecución determinista: una repetición en bf16 produce imágenes idénticas byte a byte.
- No se menciona soporte de tool calling, agentes ni modos de razonamiento (no aplicable a un modelo de difusión).

## Casos de uso

- Generación de imágenes de archivo y documentales: el modelo está evaluado específicamente con escenas de época (1954–1976), lo que lo hace adecuado para proyectos de reconstrucción histórica o ilustración editorial que requieran fotorrealismo contextualizado.
- Producción de contenido visual en hardware de consumo: con la cuantización Q4_K y el codificador Q4_K, el modelo cabe en GPUs de 16 GB con un pico de 14,8 GiB, permitiendo generar imágenes de alta resolución en estaciones de trabajo modestas.
- Integración en pipelines de stable-diffusion.cpp: al ser un GGUF nativo de este runtime, se puede incorporar en flujos de trabajo existentes basados en `sd-cli` con soporte para CUDA, Vulkan y Metal.
- Despliegue en Apple Silicon mediante Metal: aunque el autor no ofrece una build MLX, stable-diffusion.cpp soporta Metal, lo que permite ejecutar el modelo en Macs con GPU unificada.
- Prototipado rápido de conceptos visuales: la versión Q4_K de 3,47 GB permite iterar rápidamente con 12 pasos de muestreo y CFG 1, reduciendo el coste computacional en fases exploratorias.
- Investigación sobre cuantización de modelos de difusión: el repositorio incluye métricas LPIPS, SSIM y PSNR frente al bf16 original, lo que lo convierte en un caso de estudio útil para evaluar el impacto de la cuantización en modelos de imagen.
- Generación de imágenes en entornos con presupuesto de VRAM limitado: con `--max-vram 15` y `--offload-to-cpu`, el modelo puede ejecutarse en tarjetas de 16 GB con un pico de 15,5 GiB usando Q8_0.

## Benchmarks y rendimiento

| Modelo | Tamano | Pico GPU | LPIPS a bf16 (↓) | SSIM (↑) | PSNR |
|---|---|---|---|---|---|
| bf16 original (referencia) | 12,3 GB + 36,7 GB encoder | 46,2 GiB | — | — | — |
| Q8_0 transformer | 6,54 GB | 26,4 GiB | 0,184 | 0,850 | 21,3 |
| Q6_K transformer | 5,05 GB | 25,0 GiB | 0,205 | 0,831 | 20,3 |
| Q4_K transformer | 3,47 GB | 23,5 GiB | 0,336 | 0,731 | 17,1 |
| Q4_K transformer + Q4_K encoder | 3,47 GB + 10,5 GB | 15,5 GiB | 0,382 | 0,696 | 16,2 |

Las métricas se obtuvieron con 6 prompts fotográficos (escenas de época, 1954–1976), semilla 1, 12 pasos, sampler euler, CFG 1, resolución 2560×1440, ejecutando `sd-cli` en una NVIDIA GB10. La comparación se realizó contra las imágenes generadas por la build bf16 con el mismo prompt. LPIPS se calculó con AlexNet; SSIM y PSNR sobre RGB de 8 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: 26,4 GiB con Q8_0, 25,0 GiB con Q6_K, 23,5 GiB con Q4_K (solo transformer, con codificador Q8_0). Con Q4_K en transformer y codificador, el pico baja a 15,5 GiB.
- GPU recomendadas: NVIDIA GB10 (usada en la evaluación), GPUs CUDA de gama alta con 24 GB o más para Q8_0 sin offload. Para 16 GB, usar Q4_K + Q4_K con `--max-vram 15`.
- Cabe en GPU de consumo: sí, con cuantización Q4_K y offload a CPU. El autor verificó 15,5 GiB de pico en una tarjeta de 16 GB con Q8_0 + Q8_0 encoder y 14,8 GiB con Q4_K + Q4_K encoder.
- Opciones de despliegue: stable-diffusion.cpp (`sd-cli`) en backends CUDA, Vulkan y Metal. No hay build MLX disponible según el autor. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión).
- Latencia y throughput: no disponibles. El autor no proporciona tiempos de generación, solo métricas de calidad y picos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion nativa | Licencia | Formato |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design (bf16) | 6B + encoder 16B | No disponible | 2560×1440 | MIT | safetensors |
| Ming-Image-0.2-Design-GGUF (Q8_0) | 6B + encoder 16B | No disponible | 2560×1440 | MIT | GGUF |
| Ming-Image-0.2-Design-GGUF (Q4_K) | 6B + encoder 16B | No disponible | 2560×1440 | MIT | GGUF |

No se dispone de información sobre otros modelos de difusión comparables en la documentación proporcionada. La comparativa se limita a las distintas cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- La cuantización Q4_K introduce diferencias notables respecto al bf16 original (LPIPS 0,336, SSIM 0,731), especialmente en letras y objetos pequeños. El autor recomienda Q8_0 o Q6_K para preservar la fidelidad.
- La primera subida del repositorio tenía los tensores 1-D cuantizados, con métricas mucho peores (LPIPS 0,566 en Q4_K). Los archivos actuales corrigen esto, pero conviene verificar la fecha de descarga (actualización del 30 de noviembre de 2026).
- El VAE no está incluido en el repositorio; debe descargarse por separado desde Comfy-Org/Ming-Image (`vae/ming_image_vae_bf16.safetensors`).
- No se dispone de información sobre sesgos del modelo base, riesgo de alucinación visual ni limitaciones idiomáticas del codificador de texto.
- La licencia MIT permite uso comercial, pero el modelo base es de inclusionAI y se recomienda verificar los términos originales.
- El soporte de Vulkan (Intel Arc, AMD) no fue probado por el autor; solo se verificó en CUDA.
- No hay build MLX disponible, lo que limita el rendimiento en Apple Silicon a la ruta Metal de stable-diffusion.cpp.
- El repositorio tiene 0 likes y 5.410 descargas, lo que sugiere una adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Ming-Image-0.2-Design-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- VAE (Comfy-Org/Ming-Image): https://huggingface.co/Comfy-Org/Ming-Image
- Scripts y resultados: https://github.com/rromenskyi/quant-ternary
- LLMTray (IPSupport): https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- Descarga LLMTray: https://github.com/ipsupport-llc/llmtray/releases/latest/download/LLMTray-Full.dmg
- GitHub LLMTray: https://github.com/ipsupport-llc/llmtray
