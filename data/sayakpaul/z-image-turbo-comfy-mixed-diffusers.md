# sayakpaul/Z-Image-Turbo-Comfy-Mixed-Diffusers

## Resumen

Z-Image-Turbo-Comfy-Mixed-Diffusers es una versión cuantizada de forma mixta del modelo de generación de imágenes Z-Image-Turbo de Tongyi-MAI, publicada por sayakpaul. No es un modelo nuevo, sino un checkpoint derivado (finetune) que conserva los nombres de parámetros de Diffusers y aplica cuantización heterogénea por capas usando la herramienta Comfy Kitchen: FP8 (E4M3) en 120 proyecciones de atención, NVFP4 en 87 proyecciones feed-forward y INT8 en 63 capas de refinadores, modulación y proyecciones de entrada/salida.

El archivo safetensors ocupa 4,79 GB y el repositorio completo 4,8 GB. El objetivo es reducir el consumo de memoria GPU en inferencia manteniendo la calidad visual del modelo original. Según los datos del autor, en una NVIDIA B200 el checkpoint mixto reduce el pico de memoria GPU en 7,11 GiB (-32,8 %) con una variación de tiempo por imagen de -2,3 % (0,801 s frente a 0,820 s), a 1024 × 1024 con 8 pasos y batch 1.

Es relevante para desarrolladores que quieran desplegar Z-Image-Turbo en entornos con VRAM limitada, ya que permite ejecutar el pipeline con un presupuesto de memoria notablemente menor sin degradar apreciablemente la latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (ZImageTransformer2DModel) con cuantización mixta por capas |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantización | FP8 (E4M3) en 120 capas lineales; NVFP4 en 87 capas; INT8 en 63 capas (62 con ConvRot); bloque 0 feed-forward en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4,79 GB, archivo único `z-image-turbo-mixed.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Z-Image-Turbo de Tongyi-MAI, un transformer de difusión para generación de imágenes a partir de texto (pipeline `text-to-image`). El checkpoint aquí descrito no ha sido reentrenado: es una conversión cuantizada del transformer original que mantiene los nombres de parámetros de Diffusers y almacena el formato de cada capa en la cabecera del archivo safetensors.

La cuantización es mixta y se distribuye así: FP8 (E4M3) para las 120 proyecciones de atención de los bloques principales del transformer; NVFP4 para las 87 proyecciones feed-forward de los bloques 1 a 29; INT8 para 63 capas correspondientes a refinadores, modulación y proyecciones de entrada y salida (62 de ellas con ConvRot). Las capas feed-forward del bloque 0 permanecen en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con el pipeline `ZImagePipeline` de Diffusers.
- Inferencia rápida: la configuración de referencia usa 8 pasos de inferencia con `guidance_scale=0.0`.
- Resolución de salida configurable; el ejemplo de referencia genera a 1024 × 1024.
- Carga desde archivo único mediante `from_single_file` con configuración de cuantización (`ComfyQuantizationConfig`).
- Reproducibilidad mediante semilla (`torch.Generator`).
- Compatibilidad con el ecosistema Diffusers y con la librería Comfy Kitchen (>= 0.2.41) para la carga cuantizada.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües ni otras modalidades.

## Casos de uso

- Generación de imágenes en producción con VRAM limitada: el checkpoint mixto reduce el pico de memoria GPU en 7,11 GiB frente a BF16 en una B200, lo que permite desplegar el pipeline en GPUs con menos memoria manteniendo una latencia prácticamente idéntica.
- Prototipado rápido de conceptos visuales: con 8 pasos de inferencia y 0,8 s por imagen a 1024 × 1024 en B200, es adecuado para iterar sobre prompts y semillas en sesiones de diseño.
- Generación de ilustraciones para blogs y documentación: el pipeline text-to-image con resolución configurable permite producir imágenes bajo demanda integradas en flujos editoriales.
- Servicios de API de generación de imágenes: al cargarse con Diffusers y `ComfyQuantizationConfig`, puede envolverse en un servicio HTTP que atienda peticiones concurrentes con menor huella de memoria.
- Evaluación comparativa de cuantizaciones: el repositorio incluye comparaciones con la misma semilla y prompt frente al modelo BF16, útil para validar si la cuantización mixta es aceptable en un caso concreto.
- Integración en pipelines de ComfyUI/Comfy Kitchen: al usar el formato de cuantización de Comfy Kitchen, encaja en flujos de trabajo que ya emplean esa herramienta.
- Investigación sobre cuantización mixta: sirve como referencia reproducible de una estrategia que combina FP8, NVFP4 e INT8 por tipo de capa en un transformer de difusión.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en una NVIDIA B200 (prompt de ejemplo, 1024 × 1024, 8 pasos, batch 1, atención nativa; 2 calentamientos y 10 generaciones medidas alternando semillas 0 y 42; el tiempo excluye la carga del modelo):

| Métrica | Original (BF16) | Mixto | Cambio |
|---|---:|---:|---:|
| Tiempo mediano por imagen | 0,820 s | 0,801 s | -2,3 % |
| Pico de memoria GPU asignada | 21,69 GiB | 14,59 GiB | -32,8 % |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible. El autor incluye comparaciones visuales cualitativas con las semillas 0 y 42 frente al modelo BF16.

## Requisitos de hardware

- VRAM estimada: el pico medido con el pipeline completo en B200 es de 14,59 GiB para el checkpoint mixto, frente a 21,69 GiB del BF16. El archivo de pesos ocupa 4,79 GB.
- GPU recomendadas: el autor ha medido en NVIDIA B200; no se especifican otras GPU en la información disponible.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; el pico de 14,59 GiB medido sugiere que no cabe en GPUs de 12 GB o menos, pero no hay datos confirmados.
- Opciones de despliegue: Diffusers (con `from_single_file` y `ComfyQuantizationConfig`), Comfy Kitchen >= 0.2.41, `transformers` y `accelerate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,801 s por imagen a 1024 × 1024 con 8 pasos y batch 1 en B200 (mediana, sin contar carga del modelo).
- Entorno probado: PyTorch 2.12.0.dev20260315+cu130, Diffusers 0.44.0.dev0 y Comfy Kitchen 0.2.45.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-Comfy-Mixed-Diffusers | No disponible | No aplica | 0,801 s/imagen y 14,59 GiB pico en B200 | Apache 2.0 | Hugging Face (sayakpaul) |
| Z-Image-Turbo (BF16, base) | No disponible | No aplica | 0,820 s/imagen y 21,69 GiB pico en B200 | Apache 2.0 | Hugging Face (Tongyi-MAI) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Es un checkpoint derivado y cuantizado, no un modelo entrenado desde cero; su calidad depende del modelo base Z-Image-Turbo.
- La cuantización mixta introduce aproximaciones numéricas (FP8, NVFP4, INT8); el autor solo aporta comparaciones visuales cualitativas con dos semillas, sin métricas objetivas de calidad.
- Los datos de rendimiento proceden de una única GPU (NVIDIA B200) y de un único prompt; no hay garantía de que las cifras se trasladen a otras GPU o configuraciones.
- Requiere versiones específicas y recientes: Diffusers desde el repositorio git, `transformers`, `accelerate` y `comfy-kitchen>=0.2.41`; entornos con versiones estables antiguas pueden no cargar el checkpoint.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni restricciones adicionales más allá de la licencia Apache 2.0.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Tongyi-MAI/Z-Image-Turbo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sayakpaul/Z-Image-Turbo-Comfy-Mixed-Diffusers
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Diffusers (repositorio git): https://github.com/huggingface/diffusers
