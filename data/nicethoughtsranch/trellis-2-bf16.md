# NiceThoughtsRanch/TRELLIS.2-bf16

## Resumen
TRELLIS.2 bf16 es un modelo de difusión de imagen a 3D (image-to-3D) distribuido en formato single-file bf16 para ComfyUI. Se trata de un espejo de preservación subido por el usuario NiceThoughtsRanch el 20 de diciembre de 2026, byte-idéntico al artefacto original, según la model card. El modelo procede del proyecto upstream microsoft/TRELLIS.2-4B y se publica bajo licencia MIT.

El repositorio contiene únicamente el archivo `trellis_2_bf16.safetensors` (10.338.297.616 bytes, sha256 `bf8ebe29f2d73722ca8a17b7aa65ef07650eb26d04799ae600482058f96921b5`), que corresponde al VAE de forma y textura del pipeline. Los VAE de forma y textura complementarios se alojan en repositorios hermanos de la misma organización. No se trata de un modelo de lenguaje, sino de un componente de un pipeline generativo 3D.

La relevancia de esta ficha es limitada: el repositorio no incluye model card técnica detallada, benchmarks, datos de entrenamiento ni información de arquitectura más allá de la referencia al modelo upstream. Toda la información cuantitativa disponible se limita al tamaño del archivo, el hash y la licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión imagen-a-3D (componente VAE de forma/textura del pipeline TRELLIS.2); detalles internos no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (no aplica, no es un modelo de lenguaje) |
| Tipos de cuantización | bf16 (single-file); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | safetensors (`trellis_2_bf16.safetensors`, 10,3 GB) |

## Arquitectura y entrenamiento
La model card describe el artefacto como "TRELLIS.2 image-to-3D diffusion model, single-file bf16 ComfyUI form", con VAE de forma y textura del mismo conjunto en repositorios hermanos. No se proporciona información sobre el número de parámetros, la arquitectura interna (tipo de backbone, mecanismo de atención, representación 3D utilizada), el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá de la integración con ComfyUI en formato single-file.

El único dato verificable de entrenamiento o procedencia es que el archivo es un espejo byte-idéntico de un artefacto bancarizado en un sistema de preservación ComfyUI del autor de la subida, con hash sha256 documentado. No hay evidencia en la información proporcionada sobre el proceso de entrenamiento del modelo upstream.

## Capacidades
- Generación de mallas 3D a partir de imágenes (image-to-3D) mediante difusión, según la descripción del repositorio.
- Generación de textura asociada al modelo 3D, a través del VAE de textura complementario (repositorio hermano).
- Integración con ComfyUI en formato single-file bf16.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos especiales como thinking o audio.

## Casos de uso
- Reconstrucción 3D a partir de una sola imagen en flujos de trabajo ComfyUI: el modelo se cargaría como nodo de difusión dentro de un grafo que recibe una imagen de entrada y produce una malla 3D, aprovechando el formato single-file bf16 para carga directa.
- Prototipado rápido de assets 3D para videojuegos o realidad aumentada: a partir de fotografías de producto o conceptos 2D se obtendrían mallas texturizadas preliminares que después se refinarían en herramientas de modelado.
- Generación de catálogos 3D para comercio electrónico: convertir imágenes de producto en representaciones 3D navegables para vistas interactivas, usando el pipeline TRELLIS.2 completo (este VAE más los VAE hermanos).
- Preservación y reproducción de pipelines generativos: al ser un espejo con hash verificado, el repositorio sirve para restaurar un grafo ComfyUI concreto en entornos de investigación que requieran reproducibilidad byte a byte.
- Investigación en difusión 3D: como componente bf16 de referencia para experimentos que comparen variantes de VAE de forma y textura dentro de TRELLIS.2.
- Integración en pipelines de diseño asistido: generar borradores 3D de piezas o esculturas a partir de bocetos 2D antes de un modelado manual más preciso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; el archivo de pesos ocupa 10,3 GB en bf16, por lo que se requiere al menos esa cantidad de memoria más el overhead del pipeline de difusión (no cuantificado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del checkpoint (10,3 GB) sugiere que no cabe en GPUs con menos de 12 GB de VRAM sin técnicas de offload, pero no hay confirmación en la documentación.
- Opciones de despliegue: ComfyUI (formato nativo del artefacto). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión 3D).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de modelos comparables ni métricas que permitan establecer una comparación cuantitativa con alternativas de image-to-3D como Trellis original, TripoSR, InstantMesh u otros.

## Limitaciones y advertencias
- La model card no documenta sesgos, tasas de alucinación ni limitaciones conocidas del modelo.
- No hay información sobre el rendimiento real del modelo ni sobre su calidad de reconstrucción 3D.
- El repositorio es un espejo de preservación subido por un tercero (NiceThoughtsRanch), no el repositorio oficial; la procedencia upstream se cita como microsoft/TRELLIS.2-4B, pero no se verifica en la información disponible.
- El artefacto es solo un componente (VAE de forma/textura) del pipeline; requiere los repositorios hermanos para funcionar de extremo a extremo.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda verificar la licencia del modelo upstream microsoft/TRELLIS.2-4B antes de producción.
- No se especifican idiomas ni contexto porque no aplica a un modelo de difusión 3D.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/NiceThoughtsRanch/TRELLIS.2-bf16
- Modelo upstream citado en la model card: microsoft/TRELLIS.2-4B (no se proporciona URL directa en la información disponible)
- Repositorios hermanos con los VAE de forma y textura: no se proporcionan URLs en la información disponible
