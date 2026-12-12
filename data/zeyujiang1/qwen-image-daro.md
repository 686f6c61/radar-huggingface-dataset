# ZeyuJiang1/Qwen-Image-DaRo

## Resumen

Qwen-Image-DaRo es un modelo de generación de imágenes texto-a-imagen derivado de Qwen-Image, el modelo de difusión de 20B parámetros de Alibaba (arquitectura MMDiT). Lo publica ZeyuJiang1 y aplica una técnica de post-entrenamiento llamada DaRo (Data-aligned Rollout Distribution Matching), descrita en el paper "The True Teacher Is Data: Matching Diffusion Rollouts to Data Distributions" (arXiv:2612.05783). El punto de partida es Qwen-Image-Lightning, un checkpoint destilado que permite generar imágenes en 8 pasos, y DaRo lo afina para mejorar la fidelidad de las muestras respecto a la distribución de datos real.

El modelo no es un LoRA ni un adaptador: son pesos completos en bf16 del transformer `QwenImageTransformer2DModel`, con 20.430.401.088 parámetros, que se cargan directamente sobre el pipeline oficial de Qwen-Image. Esto significa que se puede sustituir el transformer base sin descargar los 40 GB del checkpoint original, manteniendo el codificador de texto, el tokenizer y el VAE de Qwen/Qwen-Image.

Su relevancia radica en que combina dos ideas: la eficiencia de un modelo destilado de 8 pasos (frente a los ~50 pasos típicos de un modelo de difusión estándar) y una alineación con la distribución de datos que, según el autor, mejora la calidad de las muestras. La licencia Apache 2.0 facilita su uso comercial, aunque las capacidades reales dependen del backbone Qwen-Image subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MMDiT (Multimodal Diffusion Transformer), difusión texto-a-imagen |
| Parámetros totales | 20.430.401.088 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por prompt de texto, sin ventana de tokens documentada) |
| Tipos de cuantización | bf16 (pesos publicados); fp32 en CPU; cuantizaciones de la comunidad no documentadas |
| Idiomas soportados | no disponible (el prompt se procesa con el text encoder de Qwen-Image) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo del transformer, no LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MMDiT de Qwen-Image, un transformer de difusión multimodal de 20B parámetros que procesa conjuntamente las representaciones del texto y del latent de imagen. Sobre esa base, DaRo parte de Qwen-Image-Lightning, un checkpoint destilado para generación en 8 pasos con `CFG = 1.0`, y aplica un post-entrenamiento de alineación con la distribución de datos (Data-aligned Rollout Distribution Matching). La idea central del método, según el título del paper, es que el "verdadero profesor" es la propia distribución de datos: en lugar de destilar únicamente de un modelo profesor, se ajustan los rollouts del modelo para que coincidan con la distribución de las imágenes reales del dataset.

El entrenamiento se realizó sobre el dataset DaRo-MD, publicado por el mismo autor. El modelo mantiene el scheduler `FlowMatchEulerDiscreteScheduler` con `base_shift = max_shift = log(3)` y `shift_terminal = None`, y está pensado para inferencia en 8 pasos con `true_cfg_scale = 1.0`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (en difusión no aplican directamente esos términos).

## Capacidades

- Generación de imágenes texto-a-imagen de alta resolución con el pipeline de Qwen-Image.
- Generación eficiente en 8 pasos de inferencia (modelo destilado), con `CFG = 1.0`.
- Soporte de las relaciones de aspecto oficiales de Qwen-Image: 1328x1328, 1664x928, 928x1664, 1472x1104, 1104x1472, 1584x1056 y 1056x1584.
- Renderizado de prompts detallados, incluyendo estilos ilustrados, iluminación y composición compleja (según el ejemplo de la model card).
- Control de semilla mediante `torch.Generator` para reproducibilidad.
- Integración nativa con `diffusers` mediante `QwenImageTransformer2DModel.from_pretrained`.
- No se documentan capacidades de edición de imagen, inpainting, control por pose o imagen-a-imagen en la información disponible.

## Casos de uso

- Generación de ilustraciones para blogs y medios: el modelo produce imágenes verticales y horizontales en las relaciones de aspecto oficiales, útil para cabeceras y contenido editorial con prompts descriptivos.
- Prototipado rápido de concept art: con solo 8 pasos de inferencia, permite iterar sobre ideas visuales en minutos en lugar de horas, adecuado para equipos de diseño que necesitan explorar variantes.
- Creación de assets para videojuegos y narrativa visual: las resoluciones 1056x1584 y 1584x1056 encajan con retratos de personajes y escenarios, y el control por semilla facilita reproducir resultados aprobados.
- Generación de material de marketing: la licencia Apache 2.0 permite usar las imágenes en campañas comerciales sin las restricciones de licencias no comerciales.
- Investigación en destilación de modelos de difusión: al ser un checkpoint completo derivado de Lightning, sirve como referencia para estudiar el efecto de DaRo frente al modelo base en experimentos controlados.
- Evaluación comparativa de calidad: el autor publica una arena ciega (daro-arena) que permite comparar muestras del modelo con otras variantes, útil para seleccionar el checkpoint en un pipeline de producción.
- Fine-tuning posterior: al ser pesos completos en bf16 y no un LoRA, se puede partir de ellos para ajustes específicos de dominio con herramientas estándar de `diffusers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 ocupan aproximadamente 40,9 GB (tamaño del repo), por lo que se necesita una GPU de clase 80 GB (A100 80GB, H100 80GB) para cargar el transformer completo en memoria.
- GPU recomendadas: 1 × A100 80GB o H100 80GB en bf16, igual que el pipeline oficial de Qwen/Qwen-Image.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) sin offload; es posible con `diffusers` CPU offload, a costa de latencia mucho mayor.
- Opciones de despliegue: `diffusers` (recomendado por el autor), con posibilidad de offload a CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 8 pasos, la latencia debería ser sustancialmente menor que la de un modelo de difusión de ~50 pasos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos de inferencia | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-DaRo | 20,43B | 8 | hasta 1664x928 / 1328x1328 | Apache 2.0 | Hugging Face (este repo) |
| Qwen/Qwen-Image | 20B (MMDiT) | ~50 (estándar) | relaciones oficiales Qwen-Image | Apache 2.0 | Hugging Face |
| lightx2v/Qwen-Image-Lightning | 20B (MMDiT) | 8 | relaciones oficiales Qwen-Image | no disponible en la información | Hugging Face |

La comparativa se limita a la familia Qwen-Image porque la información proporcionada no incluye datos de rendimiento frente a otros modelos de difusión (FLUX, SD3.5, etc.). No se dispone de métricas cuantitativas (FID, CLIP score) para comparar calidad entre DaRo, Qwen-Image y Lightning.

## Limitaciones y advertencias

- No se han publicado benchmarks objetivos en la información disponible; las afirmaciones de mejora de calidad provienen del paper del autor y no están verificadas de forma independiente en esta ficha.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusión entrenados con datos web: pueden reproducir estereotipos de género, etnia o profesión, y generar detalles incoherentes en prompts complejos.
- El modelo está pensado para 8 pasos y `CFG = 1.0`; usar otros valores de pasos o de escala CFG puede degradar la calidad, ya que los pesos están destilados para esa configuración.
- Requiere el pipeline completo de Qwen-Image (text encoder, tokenizer y VAE) además del transformer; el repo solo contiene el transformer, no el pipeline completo.
- Los requisitos de hardware son elevados (80 GB en bf16); el offload a CPU es posible pero con latencia alta.
- No se documentan los idiomas soportados por el text encoder en esta ficha; el comportamiento multilingüe depende de Qwen-Image y no está verificado aquí.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen-Image y del checkpoint Lightning para confirmar la compatibilidad en uso comercial.
- El repositorio tiene muy pocas descargas (959) y likes (1) en el momento de la consulta, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ZeyuJiang1/Qwen-Image-DaRo
- Paper (arXiv): https://arxiv.org/abs/2612.05783
- Project page: https://baojudezeze.github.io/DaRo/
- GitHub: https://github.com/baojudezeze/DaRo
- Script de inferencia: https://github.com/baojudezeze/DaRo/blob/main/inference/infer_qwen_image_daro.py
- Live Blind Arena: https://huggingface.co/spaces/ZeyuJiang1/daro-arena
- Dataset: https://huggingface.co/datasets/ZeyuJiang1/DaRo-MD
- Modelo base: https://huggingface.co/Qwen/Qwen-Image
- Checkpoint de partida: https://huggingface.co/lightx2v/Qwen-Image-Lightning
