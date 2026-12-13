# toxicdog/Ming-Image-0.2-Design-INT4-ConvRot

## Resumen

Ming-Image-0.2-Design-INT4-ConvRot es una cuantización de un solo archivo del transformer de difusión Ming-Image-0.2-Design, un modelo de generación de imágenes orientado a diseño gráfico desarrollado por inclusionAI (Ant Group). El trabajo de cuantización lo firma el usuario toxicdog y su objetivo declarado es probar la inferencia rápida en macOS mediante el motor C++/MLX de su aplicación Radiant Canvas, sin depender de Python, PyTorch ni ComfyUI. El archivo resultante pesa 3,10 GB y emplea el formato nativo `convrot_w4a4` de ComfyUI, por lo que también es cargable en dicho entorno.

El modelo base es un DiT de 6B parámetros especializado en composición compleja, iluminación y renderizado de texto, pensado para generar imágenes hero de comercio electrónico, borradores de interfaz y renderizados espaciales. La cuantización reduce los pesos a INT4 con rotación Hadamard por grupos de 256 y cuantiza activaciones en tiempo de ejecución con grupos de 64, manteniendo en BF16 los embedders, la capa final y todas las normalizaciones.

La relevancia de esta ficha radica en que permite ejecutar un modelo de diseño de 6B en hardware Apple Silicon con un consumo de memoria muy inferior al BF16 original, a costa de una pérdida de fidelidad de pesos medible (error relativo del 12-19% en las capas muestreadas). Es una conversión experimental, no una versión oficial, y el propio autor recomienda validar la calidad de salida antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con bloques main, context refiner y noise refiner |
| Parametros totales | 6B (modelo base DiT) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no se especifica longitud de prompt) |
| Tipos de cuantizacion | INT4 ConvRot W4A4 (pesos INT4 con signo, ±7; activaciones cuantizadas en runtime) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (single file, formato `convrot_w4a4` de ComfyUI) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión de 6B parámetros con 30 bloques principales, 2 bloques context refiner y 2 bloques noise refiner. La cuantización afecta a 202 capas: `attention.qkv` (Q, K y V fusionadas en un solo peso por bloque, en ese orden), `attention.out`, `feed_forward.w1`/`w2`/`w3` y `adaLN_modulation` en los bloques principales y en los noise refiner. Se mantienen en BF16 y sin cambios los embedders de caption, imagen y timestep, la capa final y todos los pesos de normalización, verificados idénticos al origen BF16.

El método de cuantización es `quantize_convrot_w4a4_weight` de comfy-kitchen: los pesos se rotan con una transformada de Hadamard regular por grupos de 256, se cuantizan a INT4 con signo (±7) con una escala FP32 por fila de salida y se empaquetan dos códigos por byte. Las activaciones se rotan y cuantizan en tiempo de ejecución con `quant_group_size` 64. Cada capa cuantizada lleva un descriptor `comfy_quant` con formato `convrot_w4a4`, grupos de 256 y grupo de cuantización de 64, replicado en `_quantization_metadata` de la cabecera. El error de reconstrucción de pesos frente a BF16 en capas muestreadas da coseno de 0,983 a 0,992 y error relativo del 12% al 19%. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO.

## Capacidades

- Generación de texto a imagen orientada a diseño gráfico: composición compleja, iluminación y renderizado de texto en la imagen.
- Creación de imágenes hero de comercio electrónico, borradores de UI y renderizados espaciales.
- Renderizado de texto dentro de la imagen, una de las mejoras declaradas de la versión 0.2 frente a la 0.1.
- Descomposición de imágenes de diseño en capas transparentes (capacidad heredada de la línea Ming-Image-0.1-Design-Layer, refinada hasta partes de personajes en esta versión).
- Integración con Ling-3.2-flash para convertir conceptos de diseño web en páginas interactivas (según la model card original).
- Compatibilidad con flujos de ComfyUI mediante el loader estándar de diffusion models y soporte nativo de ConvRot W4A4.
- Inferencia en macOS a través de Radiant Canvas con motor C++/MLX, sin Python, PyTorch ni ComfyUI.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento multi-paso; es un modelo puramente generativo de imagen.

## Casos de uso

- Generación de imágenes hero para e-commerce: el modelo está entrenado específicamente para este tipo de composición, con iluminación y jerarquía visual cuidadas; la versión INT4 permite iterar localmente en un Mac sin coste de API.
- Borradores de interfaz de usuario: útil para producir mockups con texto legible renderizado en la imagen, que luego se refinan en herramientas de diseño o se convierten en páginas con Ling-3.2-flash.
- Renderizado espacial y arquitectónico: la mejora en composición compleja e iluminación de la versión 0.2 lo hace adecuado para visualizaciones de interiores y escenas con múltiples objetos.
- Descomposición en capas para animación: a partir de una imagen de diseño se generan capas transparentes (incluidas partes de personajes) que alimentan pipelines de edición y animación posteriores.
- Prototipado rápido en macOS: con 3,10 GB de pesos y el motor C++/MLX de Radiant Canvas, se puede generar a 1024×1024 o 2048×2048 en un portátil Apple Silicon sin infraestructura cloud.
- Pruebas de concepto en ComfyUI: al usar el formato nativo `convrot_w4a4`, se integra en flujos existentes con el text encoder Ling-mini 2.0 INT8 o W4A8 y el VAE BF16 de Comfy-Org, útil para evaluar la calidad de la cuantización antes de adoptarla.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de un DiT de 6B al pasar de BF16 a INT4 en tareas de texto renderizado, donde los artefactos son más visibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de reconstrucción de pesos frente a BF16 (coseno 0,983-0,992 y error relativo 12-19% en capas muestreadas), no métricas de calidad de imagen como FID, CLIP score o precisión de texto renderizado.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 3,10 GB; con activaciones y buffers de inferencia se puede estimar un consumo en torno a 4-6 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican; el autor lo orienta a Apple Silicon (motor MLX) y a ComfyUI con GPUs compatibles con el formato `convrot_w4a4`.
- Cabe en GPU de consumo: sí, por tamaño de pesos; se requiere una build reciente de ComfyUI con soporte nativo de Ming-Image y ConvRot W4A4.
- Opciones de despliegue: ComfyUI (loader estándar de diffusion models), Radiant Canvas en macOS (motor C++/MLX). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de imagen.
- Latencia y throughput: no disponibles. La model card original recomienda 12 pasos, CFG 1 y resolución 2048×2048 (o 1024×1024 para imágenes cuadradas más rápidas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design INT4 ConvRot (esta ficha) | 6B DiT | no disponible | INT4 W4A4 | MIT | Hugging Face, 3,10 GB |
| Ming-Image-0.2-Design (BF16 original) | 6B DiT | no disponible | BF16 | MIT | Hugging Face, Comfy-Org |
| Ming-Image-0.1-Design | 6B DiT | no disponible | BF16 | MIT | Hugging Face, ModelScope |
| Ming-Image-0.1-Design INT4 ConvRot | 6B DiT | no disponible | INT4 W4A4 (solo feed-forward) | MIT | Hugging Face |

La comparativa se limita a la propia familia Ming-Image porque la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos competidores de la misma categoría. La diferencia clave entre esta versión y la 0.1 INT4 ConvRot del mismo autor es que aquí se cuantizan también las capas de atención y `adaLN_modulation`, no solo las feed-forward, lo que debería reducir más el tamaño pero también la fidelidad.

## Limitaciones y advertencias

- Es una conversión experimental: el propio autor pide verificar la calidad de salida con los prompts y flujos propios antes de confiar en ella.
- Pérdida de fidelidad de pesos medible: error relativo del 12-19% y coseno de 0,983-0,992 frente a BF16 en capas muestreadas; el impacto en texto renderizado y detalles finos no está cuantificado.
- No incluye el text encoder ni el VAE: hay que descargar `ming_image_0.2_ling_mini_2.0_int8_convrot.safetensors` (o el W4A8) y `ming_image_vae_bf16.safetensors` de Comfy-Org/Ming-Image.
- Requiere una build reciente de ComfyUI con soporte nativo de Ming-Image y ConvRot W4A4; versiones antiguas no cargarán el archivo.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos del modelo base en la información disponible.
- Licencia MIT heredada del modelo original, que permite uso comercial; el archivo cuantizado es una versión modificada de los pesos originales según lo descrito.
- Al ser un modelo de generación de imagen, no aplican las advertencias típicas de modelos de lenguaje (contexto, tool calling), pero sí las de calidad visual y posibles artefactos por la cuantización agresiva.

## Enlaces

- Repositorio del modelo cuantizado: https://huggingface.co/toxicdog/Ming-Image-0.2-Design-INT4-ConvRot
- Modelo base original: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Modelo base en ModelScope: https://www.modelscope.cn/models/inclusionAI/Ming-Image-0.2-Design
- Pesos oficiales Comfy-Org (text encoder, VAE y workflows): https://huggingface.co/Comfy-Org/Ming-Image
- Modelo anterior Ming-Image-0.1-Design: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design
- Cuantización previa del mismo autor (0.1 INT4 ConvRot): https://huggingface.co/toxicdog/Ming-Image-0.1-Design-INT4-ConvRot
- Blog de Ming-Image-0.1-Design: https://mp.weixin.qq.com/s/VGdtxfM8kbHIQJw50VD_Sw
- Skills de diseño recomendados: https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/ling-ui-design
- Skill de imagen a PPT editable: https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/image-to-editable-ppt
- Radiant Canvas en la Mac App Store: https://apps.apple.com/us/app/radiant-canvas-ai-image-gen/id6802973075
