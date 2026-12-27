# tencent/Hunyuan3D-2

## Resumen

Hunyuan3D 2.0 es un sistema de síntesis 3D a gran escala desarrollado por Tencent que genera activos 3D texturizados de alta resolución a partir de una imagen condicionante o de texto. Se compone de dos modelos: Hunyuan3D-DiT, un transformer de difusión basado en flow matching que genera la geometría (malla sin textura), y Hunyuan3D-Paint, un modelo de síntesis de texturas que produce mapas de textura de alta resolución para mallas generadas o creadas manualmente. El repositorio incluye además Hunyuan3D-Delight-v2-0 para eliminación de iluminación horneada en texturas.

La relevancia del modelo radica en que desacopla la generación de forma y de textura, lo que facilita aplicaciones de texturizado sobre mallas ya existentes y permite alcanzar mejor calidad geométrica y de alineación con la imagen de entrada. Con 631.482 descargas y 1.900 likes en Hugging Face, es uno de los modelos open source de image-to-3D más utilizados, y su pipeline se integra en la librería `hunyuan3d-2` y en `diffusers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: Hunyuan3D-DiT (diffusion transformer basado en flow matching) para geometría + Hunyuan3D-Paint para síntesis de texturas |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | tencent-hunyuan-community (licencia comunitaria con acceso restringido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Hunyuan3D 2.0 sigue un pipeline de generación en dos etapas. La primera, Hunyuan3D-DiT, es un transformer de difusión escalable basado en flow matching que genera una malla sin textura ("bare mesh") condicionada por la imagen de entrada, con el objetivo de producir una geometría fiel y bien alineada. La segunda, Hunyuan3D-Paint, utiliza priors geométricos y de difusión para sintetizar mapas de textura de alta resolución, y puede aplicarse tanto a mallas generadas por el propio sistema como a mallas modeladas a mano. Esta separación permite decouplar las dificultades de generación de forma y textura.

El repositorio distribuye tres checkpoints: Hunyuan3D-DiT-v2-0, Hunyuan3D-Paint-v2-0 y Hunyuan3D-Delight-v2-0 (publicados el 21 de enero de 2025). La model card no detalla el número de tokens ni la composición del dataset de entrenamiento, ni si se emplearon técnicas de alineamiento como RLHF o DPO. El sistema se complementa con Hunyuan3D-Studio, una plataforma de producción para manipular y animar mallas.

## Capacidades

- Generación de mallas 3D sin textura a partir de una imagen condicionante (image-to-3D).
- Generación de texturas de alta resolución para mallas generadas o creadas manualmente.
- Generación de activos 3D texturizados de extremo a extremo (imagen a malla texturizada).
- Eliminación de iluminación horneada en texturas mediante Hunyuan3D-Delight-v2-0.
- Pipeline de dos etapas desacoplado que permite retexturizar mallas existentes sin regenerar la geometría.
- Integración con las librerías `hunyuan3d-2` y `diffusers`.
- Soporte de prompts en inglés y chino.
- No se trata de un modelo de lenguaje: no dispone de tool calling, razonamiento multi-paso ni capacidades conversacionales.

## Casos de uso

- **Game assets y prototipado rápido**: convertir concept art 2D en mallas texturizadas listas para revisión en motor de juego, reduciendo el ciclo de iteración de artistas 3D.
- **Texturizado de mallas existentes**: aplicar Hunyuan3D-Paint sobre modelos CAD o mallas modeladas a mano para generar mapas de textura sin volver a modelar la geometría.
- **E-commerce y visualización de producto**: generar representaciones 3D de productos a partir de una fotografía para configuradores web o visores AR.
- **Realidad aumentada y VR**: producir activos 3D ligeros orientados a escenas AR/VR a partir de imágenes de referencia.
- **Imprenta 3D y fabricación**: generar mallas base a partir de fotos para previsualización antes de imprimir, con la geometrical alineada a la imagen de entrada.
- **Pipelines de contenido generativo**: integrar el modelo en flujos automatizados de creación de activos 3D dentro de un pipeline de diseño, aprovechando la separación forma/textura para iterar sólo la etapa necesaria.
- **Retoque de texturas con eliminación de iluminación**: usar Hunyuan3D-Delight para obtener texturas albedo limpias reutilizables en diferentes condiciones de iluminación.

## Benchmarks y rendimiento

Resultados comparativos publicados en la model card (evaluación de activos 3D texturizados):

| Modelo | CMMD (↓) | FID_CLIP (↓) | FID (↓) | CLIP-score (↑) |
|---|---|---|---|---|
| Top open source 1 | 3,591 | 54,639 | 289,287 | 0,787 |
| Top closed source 1 | 3,600 | 55,866 | 305,922 | 0,779 |
| Top closed source 2 | 3,368 | 49,744 | 294,628 | 0,806 |
| Top closed source 3 | 3,218 | 51,574 | 295,691 | 0,799 |
| Hunyuan3D 2.0 | **3,193** | **49,165** | **282,429** | **0,809** |

Hunyuan3D 2.0 obtiene el mejor resultado en las cuatro métricas frente a los baselines open source y closed source comparados en el informe. No se han publicado en la información disponible resultados de benchmarks individuales por componente (DiT y Paint por separado).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. El repositorio ocupa 62,1 GB, lo que incluye los tres checkpoints (DiT, Paint y Delight) y assets.
- GPU recomendadas: no especificadas en la información proporcionada. Por el tamaño del repositorio y la naturaleza de los modelos de difusión 3D, se requiere una GPU con VRAM dedicada considerable; no se detallan modelos concretos (A100, H100, RTX 4090, etc.).
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: scripts de Python del repositorio `Tencent/Hunyuan3D-2` con la librería `hunyuan3d-2`; el propio repo incluye una Gradio App y una demo en Hugging Face Spaces. Las texturas requieren compilar `custom_rasterizer` y `differentiable_renderer` (script `compile_mesh_painter.sh` o `setup.py` en Windows).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Rendimiento (CMMD) |
|---|---|---|---|---|
| Hunyuan3D 2.0 (Tencent) | Image-to-3D texturizado, diffusion transformer + paint | tencent-hunyuan-community (acceso restringido) | Hugging Face, GitHub, demo en Spaces | 3,193 |
| Top open source 1 (referenciado en model card) | Image-to-3D | no disponible | no disponible | 3,591 |
| Top closed source 1 (referenciado en model card) | Image-to-3D | propietaria | no disponible | 3,600 |
| Top closed source 2 (referenciado en model card) | Image-to-3D | propietaria | no disponible | 3,368 |
| Top closed source 3 (referenciado en model card) | Image-to-3D | propietaria | no disponible | 3,218 |

La model card no identifica por nombre los baselines open source y closed source utilizados en la comparativa, por lo que no se dispone de detalles adicionales de parámetros, contextos o licencias de esos modelos.

## Limitaciones y advertencias

- La licencia `tencent-hunyuan-community` no es una licencia open source estándar: debe revisarse su texto en el repositorio antes de cualquier uso comercial, y el uso puede estar restringido según jurisdicción y finalidad.
- La model card declara `extra_gated_eu_disallowed: true`, lo que indica que el acceso está restringido para la Unión Europea en el mecanismo de gated access de Hugging Face. Es imprescindible verificar la legalidad y disponibilidad en el Espacio Económico Europeo antes de usarlo.
- Los benchmarks solo cubren calidad global del activo texturizado (CMMD, FID, CLIP-score); no se publican evaluaciones de robustez, sesgos, ni fiabilidad en geometrías complejas.
- El rendimiento depende fuertemente de la imagen condicionante: no hay datos publicados en esta información sobre tasas de fallo, artefactos geométricos ni casos límite.
- Soporte de idiomas limitado a inglés y chino para prompts de texto; no se indica soporte multilingüe adicional.
- El modelo no es de propósito general ni de texto: no soporta tool calling, agentes ni razonamiento multi-paso.
- Requiere compilación de componentes de renderizado (`custom_rasterizer`, `differentiable_renderer`) para la etapa de texturizado, con dependencias de sistema que pueden complicar el despliegue en Windows y entornos sin GPU.
- El tamaño del repositorio (62,1 GB) implica requisitos de almacenamiento y ancho de banda significativos.
- No hay información publicada sobre latencias o requisitos de VRAM en la model card, lo que dificulta el dimensionamiento de infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hunyuan3D-2
- Licencia: https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE.txt
- Repositorio GitHub: https://github.com/Tencent/Hunyuan3D-2
- Informe técnico (PDF): https://github.com/Tencent/Hunyuan3D-2/blob/main/assets/report/Tencent_Hunyuan3D_2_0.pdf
- Paper (Hunyuan3D 2.0): https://huggingface.co/papers/2501.12202
- Paper (arXiv 2411.02293): https://arxiv.org/abs/2411.02293
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/tencent/Hunyuan3D-2
- Página del producto: https://3d.hunyuan.tencent.com
- Página de modelos 3D: https://3d-models.hunyuan.tencent.com/
- Discord: https://discord.gg/GuaWYwzKbX
- Checkpoints: Hunyuan3D-DiT-v2-0, Hunyuan3D-Paint-v2-0 y Hunyuan3D-Delight-v2-0 en https://huggingface.co/tencent/Hunyuan3D-2/tree/main
