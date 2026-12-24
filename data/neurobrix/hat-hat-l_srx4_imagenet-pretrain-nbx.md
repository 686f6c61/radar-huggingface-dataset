# Neurobrix/HAT-HAT-L_SRx4_ImageNet-pretrain-nbx

## Resumen

HAT-HAT-L_SRx4_ImageNet-pretrain-nbx es una versión optimizada para inferencia local del modelo HAT (Hybrid Attention Transformer) en su variante Large, especializada en superresolución de imagen con factor de escala x4. Lo publica Neurobrix bajo el identificador Neurobrix/HAT-HAT-L_SRx4_ImageNet-pretrain-nbx, en el marco de su ecosistema "nbx" orientado a ejecución local con kernels Triton. El problema que resuelve es el aumento de resolución de imágenes manteniendo detalle fino, un caso clásico en restauración de fotografía, vídeo y pipelines de generación visual.

El modelo se distribuye como artefacto de tipo image-to-image, pesa aproximadamente 0,7 GB en el repositorio y está etiquetado con la librería `neurobrix`. La nomenclatura indica una variante Large con superresolución x4 y preentrenamiento sobre ImageNet, aunque la información pública disponible no detalla el número exacto de parámetros ni la arquitectura interna completa. Es relevante ahora porque permite ejecutar un transformer de superresolución de alta calidad en hardware local mediante kernels Triton, sin depender de servicios en la nube.

La licencia es Apache 2.0, lo que facilita el uso comercial, pero el acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Attention Transformer (HAT), variante Large; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefacto nbx para la libreria neurobrix; formatos adicionales no disponibles |

Datos adicionales del repositorio: pipeline `image-to-image`, factor de escala x4, preentrenado sobre ImageNet, tamaño del repositorio 0,7 GB, 700 descargas, acceso gated, creado el 2026-11-13 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo pertenece a la familia HAT (Hybrid Attention Transformer), una arquitectura de transformer para superresolución de imagen que combina mecanismos de atención con procesamiento local para reconstruir detalles de alta frecuencia. La designación "L" corresponde a la variante Large y "SRx4" al factor de ampliación x4. La etiqueta "ImageNet-pretrain" indica que el entrenamiento partió de un preentrenamiento sobre ImageNet, un esquema habitual para mejorar la generalización en tareas de restauración.

La versión "nbx" es una adaptación de Neurobrix orientada a inferencia local con kernels Triton, lo que sugiere una implementación optimizada para GPU que evita dependencias de runtime pesadas. No se dispone de información pública sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, el uso de técnicas de alineación como RLHF o DPO (poco habituales en superresolución) ni innovaciones específicas de decodificación.

## Capacidades

- Superresolución de imagen con factor de escala x4: amplía imágenes de baja resolución reconstruyendo detalle.
- Restauración de detalle fino en fotografías, capturas y material comprimido.
- Procesamiento image-to-image dentro de pipelines de visión por computador.
- Ejecución local en GPU mediante kernels Triton (ecosistema neurobrix).
- Integración con flujos de generación visual como etapa de upscaling posterior.
- No dispone de capacidades de texto, razonamiento, código, tool calling, agentes ni multilingües, al ser un modelo exclusivamente de imagen.

## Casos de uso

- Mejora de fotografías de archivo: ampliar imágenes antiguas o de baja resolución a x4 para impresión o publicación, aprovechando la reconstrucción de detalle del transformer híbrido.
- Upscaling en pipelines de generación de imágenes: aplicar el modelo como etapa final tras un modelo texto-a-imagen para obtener salidas de mayor resolución sin volver a generar.
- Restauración de capturas y material comprimido: recuperar nitidez en imágenes con artefactos de compresión JPEG o vídeo de baja calidad.
- Preprocesado para visión por computador: aumentar la resolución de imágenes de entrada en tareas de detección o segmentación donde el detalle fino mejora la precisión.
- Procesamiento local con privacidad: ejecutar el upscaling en hardware propio mediante kernels Triton, sin enviar imágenes a servicios externos, adecuado para material sensible.
- Automatización de catálogos de producto: ampliar miniaturas o imágenes de inventario a resolución comercial dentro de un pipeline por lotes.
- Investigación en restauración de imagen: usar la variante Large preentrenada en ImageNet como base o referencia en experimentos de superresolución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio ocupa 0,7 GB, lo que sugiere un modelo de tamaño moderado, pero no se confirma el consumo real en inferencia.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el uso de kernels Triton indica soporte para GPU NVIDIA, pero no se especifican modelos concretos.
- Opciones de despliegue: librería `neurobrix` con kernels Triton; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables o no disponibles para este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HAT-HAT-L_SRx4_ImageNet-pretrain-nbx | no disponible | no aplica (imagen) | no disponible | Apache 2.0 | Gated en Hugging Face |
| HAT original (familia Hybrid Attention Transformer) | no disponible en esta ficha | no aplica (imagen) | no disponible | no disponible | Repositorios academicos |
| Alternativas de superresolucion x4 (p. ej. SwinIR, Real-ESRGAN) | no disponible | no aplica (imagen) | no disponible | no disponible | Ampliamente disponibles |

No se dispone de datos verificados en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Sesgos conocidos: no disponibles; al entrenarse con ImageNet y datos de imágenes naturales, puede degradar en dominios muy específicos (imágenes médicas, satelitales, etc.).
- Riesgo de artefactos: como todo upscaler generativo, puede inventar detalle inexistente o producir artefactos en zonas de textura compleja.
- Limitaciones de idioma: no aplica, es un modelo de imagen sin componente de lenguaje.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del acceso gated.
- Caveats para producción: no hay benchmarks públicos ni especificaciones de VRAM; conviene validar calidad y latencia en el hardware objetivo antes de desplegar.
- La documentación pública es escasa (0 likes, sin detalles de arquitectura ni parámetros); el soporte y la evolución del artefacto dependen del autor, Neurobrix.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/HAT-HAT-L_SRx4_ImageNet-pretrain-nbx
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
