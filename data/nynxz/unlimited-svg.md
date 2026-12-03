# nynxz/Unlimited-SVG

## Resumen

Unlimited-SVG es un modelo de conversión de imagen a SVG (vectorización) desarrollado originalmente por Baidu y publicado en Hugging Face como `baidu/Unlimited-SVG`. La versión aquí descrita, `nynxz/Unlimited-SVG`, es un reempaquetado del checkpoint original en un único fichero safetensors en BF16, pensado para su uso directo en ComfyUI a través del nodo personalizado ComfyUI-UnlimitedSVG. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión bit-exacta de los pesos originales con cambios de formato que facilitan su carga.

El modelo combina un codificador visual (DeepEncoder, que integra SAM-ViT-B y CLIP-L-14) con un backbone de lenguaje basado en la arquitectura MoE de DeepSeek-V2, con 64 expertos por capa. El resultado es un pipeline de tipo image-to-text que genera código SVG a partir de una imagen de entrada, resolviendo el problema de la vectorización automática de imágenes rasterizadas en entornos de creación gráfica y diseño.

Su relevancia actual radica en la integración con ComfyUI: el reempaquetado reduce el número de tensores de 2.710 a 620 (unos 14× más rápido de cargar, aproximadamente 0,36 s) y embebe el tokenizer dentro del propio fichero, eliminando dependencias externas. La licencia MIT facilita su adopción tanto en proyectos personales como comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: DeepEncoder (SAM-ViT-B + CLIP-L-14) + backbone MoE tipo DeepSeek-V2 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (MoE con 64 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (único formato publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, 620 tensores, 6,21 GB) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline multimodal compuesto por dos bloques principales. El primero es DeepEncoder, que combina un SAM-ViT-B para la extracción de mapas de características visuales y un CLIP-L-14 que procesa directamente el mapa de características de SAM-ViT-B (sin patch embedding propio, tensor que se elimina en este reempaquetado). El segundo es un backbone de lenguaje con arquitectura Mixture-of-Experts inspirada en DeepSeek-V2, con 64 matrices de expertos por capa en las proyecciones `gate`, `up` y `down` del MLP.

El reempaquetado de `nynxz/Unlimited-SVG` no altera los valores de los pesos (son bit-exactos respecto al checkpoint original `model-00001-of-000001.safetensors` de Baidu), sino que reorganiza las matrices de expertos en bancos 3D de tipo `MoEExperts` (`gate_up_proj.weight` con forma `[64, 1792, 1280]` y `down_proj.weight` con forma `[64, 1280, 896]`), embebe el `tokenizer.json` comprimido en gzip como tensor `uint8` y elimina el tensor `patch_embedding.weight` no utilizado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Conversión de imágenes rasterizadas a código SVG (vectorización image-to-text).
- Generación de gráficos vectoriales escalables a partir de entradas visuales.
- Integración nativa con ComfyUI mediante el nodo Unlimited-SVG Image to SVG.
- Carga mediante el nodo estándar Load CLIP de ComfyUI (sin dependencias adicionales).
- Tokenizer embebido en el fichero de pesos, lo que simplifica el despliegue.
- No se ha documentado soporte de tool calling, agentes, modo thinking, audio ni capacidades multilingües explícitas.

## Casos de uso

- Vectorización de logotipos en flujos de diseño: el modelo convierte un PNG o JPG de un logotipo en SVG editable, lo que permite a diseñadores retocar el resultado en Illustrator o Inkscape sin redibujar desde cero.
- Automatización de assets gráficos en pipelines de ComfyUI: dentro de un grafo de ComfyUI, se puede encadenar la generación de una imagen con su vectorización inmediata para producir SVG listos para web.
- Conversión de ilustraciones para impresión a gran escala: al generar SVG, el resultado es escalable sin pérdida de calidad, adecuado para cartelería y serigrafía.
- Preparación de iconografía para interfaces: a partir de capturas o bocetos rasterizados se obtienen iconos vectoriales que se integran en sistemas de diseño.
- Digitalización de material escaneado: documentos o dibujos escaneados pueden convertirse en trazados vectoriales para archivo o reedición.
- Prototipado rápido en estudios de animación: la vectorización automática acelera la creación de capas vectoriales para animación 2D a partir de referencias raster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El fichero de pesos ocupa 6,21 GB en BF16; se necesita al menos esa cantidad de VRAM más el espacio para activaciones y el codificador visual.
- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del checkpoint, se requiere una GPU con al menos 8-12 GB de VRAM en BF16 (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3090 o RTX 4090, así como en A100 o H100 para despliegues profesionales.
- Despliegue: principalmente mediante ComfyUI con el nodo ComfyUI-UnlimitedSVG y el cargador Load CLIP estándar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica un tiempo de carga del checkpoint de aproximadamente 0,36 s con Load CLIP.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base es `baidu/Unlimited-SVG`, del cual esta versión es un reempaquetado bit-exacto; la diferencia principal es el formato (un único fichero con tokenizer embebido y bancos de expertos apilados) y la integración directa con ComfyUI.

## Limitaciones y advertencias

- Solo se publica en BF16; no hay versiones cuantizadas (GGUF, INT8, etc.) en este repositorio.
- El modelo está orientado exclusivamente a la tarea image-to-SVG; no es un modelo de propósito general.
- No se documentan los idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación en la generación de trazados SVG: puede producir geometrías imprecisas o simplificaciones excesivas en imágenes complejas.
- La licencia MIT permite uso comercial, pero los pesos y el tokenizer provienen de `baidu/Unlimited-SVG` (Copyright (c) 2026 Baidu) y deben mantenerse bajo los términos de dicha licencia con la atribución correspondiente.
- El uso está ligado al ecosistema ComfyUI; no se documentan otras vías de integración.
- No se dispone de información sobre límites de resolución de entrada ni de longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nynxz/Unlimited-SVG
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio del nodo ComfyUI: https://github.com/Nynxz/ComfyUI-UnlimitedSVG
