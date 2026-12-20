# QuantFunc/Qwen-Image-2.1-4bit

## Resumen

Qwen-Image-2.1-4bit es una versión cuantizada a 4 bits (INT4) del modelo de generación de imágenes Qwen-Image-2.1, desarrollado por QuantFunc a partir de los pesos originales publicados por el equipo Qwen. El modelo resuelve el problema del alto coste de memoria y ancho de banda de los modelos de difusión de gran tamaño, comprimiendo los pesos a aproximadamente una cuarta parte de su tamaño en 16 bits (unos 4,0-4,3 GB frente a los 16 bits originales) con el objetivo declarado de mantener la calidad visual.

Según la model card, la cuantización preserva composición, renderizado de texto, detalle y estilo cercanos al modelo base de 16 bits, y está pensada para ejecutarse en GPUs NVIDIA de consumo de las series RTX 20/30/40/50, además de T4, A10/A40, L4/L40 y RTX 6000 Ada / PRO 6000 Blackwell. El modelo se distribuye en dos variantes (r128, orientada a calidad, y r32, orientada a tamaño/VRAM) y requiere el motor de inferencia propio de QuantFunc o la extensión ComfyUI-QuantFunc, no siendo un checkpoint cargable directamente con el paquete `diffusers`.

Por su relevancia práctica, se trata de una alternativa de despliegue local para generación texto-a-imagen en hardware consumer, con licencia heredada Qwen Research License que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión texto-a-imagen; se desconoce el detalle interno) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo texto-a-imagen en el sentido de ventana de tokens) |
| Tipos de cuantizacion | INT4 (4 bits), variantes r128 y r32 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (etiquetada como "other" / qwen-research) |
| Formato de pesos | safetensors (formato propio de QuantFunc, archivos planos) |
| Pipeline | text-to-image |
| Libreria declarada | diffusers (solo para contabilizar descargas; no cargable con el paquete diffusers) |
| Tamano del repo | 9.0 GB |
| Tamano de pesos por variante | r128: ~4.3 GB; r32: ~4.0 GB |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Descargas / likes | 1861 descargas, 7 likes |
| Fecha de creacion / actualizacion | 2026-09-28 / 2026-12-19 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Qwen-Image-2.1 ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas). La model card de esta versión cuantizada no describe la arquitectura del modelo original.

Lo que sí se documenta es el proceso de cuantización: QuantFunc aplica cuantización INT4 a los pesos de Qwen-Image-2.1, logrando una compresión de aproximadamente 4x respecto a los pesos en 16 bits. Se ofrecen dos configuraciones de cuantización, r128 (prioridad a calidad, recomendada) y r32 (prioridad a tamaño y VRAM). No se detallan el esquema exacto de cuantización (por ejemplo, granularidad de grupo, calibración o método de escalado) ni las métricas objetivas de degradación frente al modelo de 16 bits; la afirmación de que la calidad se mantiene se basa en comparaciones visuales del autor.

Los pesos se empaquetan en un formato safetensors propio de QuantFunc y requieren su motor de inferencia o la extensión ComfyUI-QuantFunc. La model card aclara explícitamente que la etiqueta `library_name: diffusers` se declara únicamente para que Hugging Face contabilice las descargas reales de los archivos `.safetensors`, no porque los archivos se puedan cargar con el paquete `diffusers`.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image), pipeline principal del modelo.
- Renderizado de texto en imagen, destacado por el autor en sus comparativas visuales.
- Generación de composiciones complejas y detalle fino, según las comparativas del autor.
- Reproducción de estilos variados (fotografía de retrato, diseño publicitario, escenas ilustradas).
- Ejecución en GPUs NVIDIA de consumo y profesionales con soporte SM75, SM86, SM89 y SM120.
- Integración en flujos de trabajo de ComfyUI mediante el nodo cargador de QuantFunc.
- No se documentan capacidades de edición de imagen, image-to-image, inpainting, control de estructura ni otras tareas más allá de text-to-image.
- No se documenta soporte multilingüe de prompts ni idiomas concretos.

## Casos de uso

- Generación de imágenes en local en GPUs de consumo: el modelo ocupa ~4,0-4,3 GB de pesos, por lo que puede cargarse en tarjetas RTX 20/30/40/50 con VRAM limitada, algo inviable con el modelo base en 16 bits en muchos de esos equipos.
- Prototipado rápido de creatividades publicitarias: la capacidad de renderizado de texto y composición permite generar borradores de carteles y anuncios (la model card muestra ejemplos de diseño floral y cartel gastronómico) sin depender de servicios en la nube.
- Flujos de trabajo en ComfyUI: al sustituir únicamente el nodo cargador por el de QuantFunc, se puede integrar en pipelines existentes de generación de imágenes sin rediseñar el grafo.
- Generación de retratos y fotografía sintética: útil para pruebas de concepto de retrato y escenas ilustradas en entornos con presupuesto de VRAM ajustado.
- Evaluación de cuantización en investigación: permite comparar visualmente las variantes r128 y r32 frente al modelo base de 16 bits para estudiar el impacto de la cuantización INT4 en calidad de imagen.
- Despliegue en estaciones de trabajo con GPUs profesionales (T4, A10/A40, L4/L40, RTX 6000 Ada, PRO 6000 Blackwell): el soporte SM75/SM86/SM89/SM120 cubre estas tarjetas para inferencia en servidor o escritorio.
- Generación de imágenes sin conexión en entornos con requisitos de privacidad, siempre que se cumpla la licencia Qwen Research.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente incluye comparativas visuales cualitativas frente al modelo base de 16 bits, sin métricas objetivas (FID, CLIP score, etc.) ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Los pesos ocupan ~4,3 GB (r128) y ~4,0 GB (r32); la VRAM total dependerá de la resolución, el tamaño de lote y el resto del flujo de trabajo, según indica la model card.
- GPUs soportadas oficialmente: NVIDIA SM75, SM86, SM89 y SM120; es decir, RTX 20/30/40/50-series, T4, A10/A40, L4/L40 y RTX 6000 Ada / PRO 6000 Blackwell.
- Cabe en GPU de consumo: sí, en tarjetas RTX 20/30/40/50-series; el autor destaca que la cuantización a 4 bits reduce significativamente el coste de ancho de banda de carga e inferencia.
- Opciones de despliegue: motor de inferencia de QuantFunc y la extensión ComfyUI-QuantFunc. No es cargable directamente con el paquete `diffusers`, ni se mencionan vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-4bit (este) | no disponible (pesos ~4,0-4,3 GB en INT4) | no aplica | comparativas visuales cualitativas; sin benchmarks | Qwen Research License | Hugging Face, requiere ComfyUI-QuantFunc o motor QuantFunc |
| Qwen/Qwen-Image-2.1 (base) | no disponible (16 bits) | no aplica | referencia de calidad del autor | Qwen Research License | Hugging Face |
| Otras cuantizaciones INT4/INT8 de modelos de difusión | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada; la única comparación explícita es frente al modelo base Qwen-Image-2.1 en 16 bits, del que esta versión es una derivada cuantizada.

## Limitaciones y advertencias

- Licencia Qwen Research License: restringe el uso comercial; es imprescindible revisar los términos antes de cualquier despliegue en producción.
- La cuantización INT4 puede introducir degradaciones en calidad de imagen no cuantificadas objetivamente; las afirmaciones de calidad se basan en comparativas visuales del autor.
- Formato propietario: los pesos no se cargan con `diffusers` pese a la etiqueta `library_name: diffusers`; requieren ComfyUI-QuantFunc o el motor QuantFunc.
- Posibles problemas de carga si la extensión ComfyUI-QuantFunc no está actualizada; la model card recomienda actualizarla y reiniciar ComfyUI.
- No se documentan idiomas soportados para los prompts ni sesgos conocidos del modelo base.
- No se documentan capacidades más allá de text-to-image (sin edición, inpainting ni control estructural).
- Al ser un modelo derivado, los sesgos y riesgos del modelo base Qwen-Image-2.1 se heredan, pero no se detallan en la información disponible.
- La VRAM real necesaria no está cuantificada y depende de la resolución, el lote y el flujo de trabajo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/QuantFunc/Qwen-Image-2.1-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- GitHub de ComfyUI-QuantFunc: https://github.com/QuantFunc/ComfyUI-QuantFunc
- Web de QuantFunc: https://www.quantfunc.com/
- Perfil de QuantFunc en Hugging Face: https://huggingface.co/QuantFunc
- Perfil de QuantFunc en ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Perfil de QuantFunc en Civitai: https://civitai.com/user/quantfunc
- Discord de QuantFunc: https://discord.gg/jCp9TpFWcn
- Documentación de Hugging Face sobre estadísticas de descargas: https://huggingface.co/docs/hub/models-download-stats
