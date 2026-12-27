# Xylolabs/medgemma-2-26B-A4B-it-NVFP4

## Resumen

`Xylolabs/medgemma-2-26B-A4B-it-NVFP4` es una cuantización en formato NVFP4 (FP4 de 4 bits con escalado por bloques) del modelo multimodal `google/medgemma-2-26B-A4B-it`, orientado a tareas de imagen-texto a texto en el ámbito sanitario. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Google ni a Tenstorrent, y se apoya en el modelo base propiedad de Google bajo los términos Health AI Developer Foundations.

El modelo base combina el nombre de MedGemma 2 con una arquitectura Gemma 4 de tipo Mixture of Experts (el sufijo A4B indica parámetros activos en esa nomenclatura, aunque el dato exacto no se documenta en la model card). El resultado pesa 18,788 GB en disco, lo que reduce de forma notable los requisitos de VRAM frente a un checkpoint en BF16 y permite servir el modelo con vLLM y TensorRT-LLM manteniendo el codificador de visión en BF16.

Su relevancia práctica radica en que es una de las primeras distribuciones cuantizadas a FP4 nativo de un modelo médico multimodal grande, con métricas de fidelidad respecto al BF16 publicadas y una receta de despliegue de una sola línea para vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4 de Google, variante A4B) |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado y no se debe inferir del tamaño de los pesos) |
| Parámetros activos | No disponible (el sufijo A4B sugiere Mixture of Experts, pero no se detalla) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (W4A16 y W4A4); codificador de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations Terms of Use (`license: other`, `health-ai-developer-foundations`) |
| Formato de pesos | safetensors (cuantizados con NVIDIA ModelOpt, biblioteca `modelopt`) |

## Arquitectura y entrenamiento

El checkpoint es una versión cuantizada de `google/medgemma-2-26B-A4B-it` (revisión `7b3cfd24a901`). El proceso de cuantización se realiza con NVIDIA ModelOpt para generar pesos NVFP4 compatibles con vLLM y TensorRT-LLM. El codificador de visión se mantiene explícitamente en BF16, lo que permite conservar la precisión de la torre visual mientras el decodificador opera en 4 bits.

Se documentan dos modos de cuantización del decodificador: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). No se detallan en la model card la composición del dataset de entrenamiento del modelo base, ni si hubo RLHF, DPO u otras etapas de alineamiento, ni el número de tokens de preentrenamiento.

## Capacidades

- Generación de texto conversacional con entrada de imagen y texto (pipeline `image-text-to-text`).
- Interpretación de imágenes médicas y textos clínicos, orientada al dominio sanitario.
- Razonamiento multimodal multi-turno (etiquetas de conversación tipo chat).
- Cuantización a 4 bits sin pérdida severa de calidad respecto al BF16 (según métricas de divergencia KL y acuerdo top-1 publicadas por el autor).
- Compatible con tooling de NVIDIA (ModelOpt, TensorRT-LLM) y con vLLM.
- Capacidades multilingües: no disponibles (no se documentan).

## Casos de uso

- Atención clínica asistida: interpretar informes, notas y descripciones de caso junto a imágenes (radiografías, fotografías clínicas) para generar resúmenes estructurados en un entorno de apoyo a la decisión.
- Análisis de imagen médica en entornos con GPUs de memoria limitada: el formato NVFP4 (~18,8 GB en disco) reduce el pie de memoria frente a BF16, permitiendo desplegar el modelo en GPUs de gama de centro de datos inferior a H100.
- Agentes de soporte clínico con tool calling: el modelo puede invocarse desde orquestadores de agentes que consultan APIs de historial, terminología o guías clínicas, manteniendo el codificador visual en BF16 para entradas de imagen.
- Investigación en IA médica: evaluación de modelos cuantizados frente a BF16 en tareas de razonamiento clínico, comparando divergencia KL y acuerdo top-1 publicados.
- Despliegue en producción con vLLM: `vllm serve Xylolabs/medgemma-2-26B-A4B-it-NVFP4 --dtype bfloat16` como punto de partida para servir un endpoint multimodal en entornos con requisitos de latencia contenidos.
- Educación y formación clínica: casos de práctica con imágenes médicas anotadas, usando el modelo como asistente conversacional con contexto multi-turno.
- Integración en pipelines de TensorRT-LLM: optimización de inferencia en centros de datos NVIDIA con requisitos de throughput alto.

## Benchmarks y rendimiento

Métricas de fidelidad respecto al modelo `google/medgemma-2-26B-A4B-it` en BF16, medidas en NVIDIA H200 sobre WikiText-2, chat y datos de texto retenidos:

| Modo | Tamaño | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans (33+7) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,788 GB | 0,409437 | 0,045684 | 0,198071 | 0,217731 | 87,49 % | 33/33 + 7/7 |
| Xylolabs NVFP4 (W4A4) | 18,788 GB | 0,537658 | 0,070901 | 0,264804 | 0,291121 | 84,59 % | 33/33 + 7/7 |

Las métricas son de fidelidad a BF16, no de rendimiento absoluto en tareas médicas estándar (MMLU, MedQA, etc.), por lo que no se dispone de comparativas con otros modelos en benchmarks públicos.

## Requisitos de hardware

- VRAM estimada en inferencia: el checkpoint ocupa 18,788 GB, por lo que se necesita al menos ese espacio más overhead de KV cache y activaciones (estimación orientativa de 22-26 GB según longitud de contexto y batch).
- GPU recomendadas: NVIDIA H200 (usada en las mediciones del autor) y H100; cualquier GPU Blackwell/Hopper que soporte NVFP4. Las GPUs Ada (por ejemplo RTX 4090) no soportan FP4 nativo en el mismo grado, aunque pueden servir con conversión o con modos mixtos. No es una especificación oficial de Xylolabs.
- ¿Cabe en consumer GPU? No de forma directa: supera los 18 GB de pesos y las 24 GB de una RTX 4090 son insuficientes con overhead; se requiere multi-GPU o variantes GGUF (publicadas por el propio autor en `medgemma-2-26B-A4B-it-GGUF`) para hardware de consumo.
- Despliegue: vLLM (recomendado, `vllm serve ... --dtype bfloat16`) y TensorRT-LLM. Existen variantes GGUF y MLX (8, 6, 4 y 3 bits) para otros entornos, y una versión para Tenstorrent Tensix.
- Latencia y throughput: no disponibles más allá de las cifras de precisión medidas en H200.

## Comparativa con modelos similares

No se dispone de información en la model card sobre modelos comparables en la misma categoría (medgemma multimodal cuantizado a 4 bits). Datos no disponibles.

## Limitaciones y advertencias

- Uso restringido: la licencia Health AI Developer Foundations Terms of Use incluye restricciones de uso (sección 3.2) y una Prohibited Use Policy; el uso comercial debe revisarse contra los términos de Google.
- El modelo no está validado oficialmente por Google: Xylolabs es un proyecto comunitario independiente y la cuantización NVFP4 es responsabilidad del autor (Jiyong Youn / Xylolabs Inc.; ver NOTICE).
- Al ser una cuantización a 4 bits, existe pérdida de calidad respecto a BF16 (Mean KL 0,22 en W4A16 y 0,29 en W4A4), que puede amplificarse en tareas médicas sensibles.
- Riesgo de alucinación inherente a modelos de lenguaje de gran tamaño, especialmente en generación de texto clínico; no debe usarse sin supervisión humana en contextos clínicos.
- No se documentan idiomas soportados ni longitud de contexto, lo que limita la previsión de comportamiento en entornos multilingües.
- Las métricas de fidelidad son agregadas y no cubren sesgos demográficos ni poblaciones clínicas específicas.
- Las marcas Tenstorrent/Tensix no implican afiliación; se mencionan únicamente por referencia a la versión para Tensix.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Variante GGUF: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- Variante tt-model: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-tt-model
- Términos Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
