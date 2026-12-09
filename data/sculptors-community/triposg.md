# sculptors-community/TripoSG

## Resumen

TripoSG es un modelo de generación de formas 3D a partir de una única imagen, desarrollado originalmente por VAST-AI. El repositorio `sculptors-community/TripoSG` no es un modelo nuevo, sino una conversión del layout de los pesos originales a la estructura de pipeline de la librería `sculptors`, con un subdirectorio por componente y un `sculptors_index.json` que los referencia. La autoría intelectual del modelo corresponde a VAST-AI.

El modelo emplea un transformer de flujo rectificado (rectified flow) que opera sobre un conjunto de tokens latentes para sintetizar la geometría 3D. Se apoya en un codificador de imagen DINOv2 (licencia Apache-2.0) para extraer las características visuales de la imagen de entrada, y en un VAE para el espacio latente de la forma. El resultado es una malla cerrada y sin texturizar, con el eje Y hacia arriba, contenida en el cubo `[-1, 1]^3`.

Es relevante para desarrolladores que trabajan en pipelines de image-to-3D dentro del ecosistema `sculptors`, ya que permite cargar los pesos originales con una API unificada (`sc.Pipeline.from_pretrained`) y exportar directamente a GLB. El repositorio ocupa 7,9 GB y se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de flujo rectificado sobre tokens latentes, con codificador de imagen DINOv2 y VAE |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16 (por defecto) y float32 |
| Idiomas soportados | no disponible (modelo imagen-a-3D, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TripoSG se basa en un transformer de flujo rectificado que genera formas 3D modelando una distribución de tokens latentes. La imagen de entrada se procesa con un codificador DINOv2 (incluido en el repositorio original, Apache-2.0), cuyas características condicionan el proceso de generación. Un VAE define el espacio latente sobre el que opera el transformer. El pipeline incluye además un `image_processor` y un `scheduler`, cuyos ficheros de configuración se han reescrito a partir de los originales.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión no los detalla. La conversión no modifica los pesos: los ficheros de `transformer`, `vae` e `image_encoder` son los originales sin cambios. El modelo se ejecuta en float16 por defecto, la precisión empleada por los autores.

## Capacidades

- Generación de mallas 3D a partir de una única imagen RGBA recortada.
- Producción de geometría cerrada y sin texturizar, con orientación Y arriba en `[-1, 1]^3`.
- Exportación directa a formato GLB mediante `sc.export_to_glb`.
- Carga unificada a través de la librería `sculptors` con `sc.Pipeline.from_pretrained`.
- Control de reproducibilidad mediante semilla en el generador de PyTorch.
- Selección de precisión (float16 o float32) en tiempo de carga.

## Casos de uso

- Prototipado rápido de assets 3D: a partir de un recorte de imagen de un objeto se obtiene una malla cerrada lista para revisión en un visor o motor de juego, gracias a la exportación directa a GLB.
- Generación de geometría base para modelado posterior: la malla sin texturizar sirve como punto de partida en Blender u otro DCC, donde el artista añade materiales y detalles.
- Poblar escenas y entornos virtuales: la generación automatizada de formas permite crear variaciones de objetos a partir de fotos de referencia sin modelado manual.
- Integración en pipelines de la librería `sculptors`: al estar empaquetado como pipeline folder con `sculptors_index.json`, encaja en flujos que ya usan esa API para otros modelos.
- Investigación en image-to-3D: la conversión facilita reproducir los resultados de TripoSG con una interfaz estandarizada y comparar contra otros pipelines.
- Generación condicionada por semilla para experimentación: el control de `torch.Generator` permite explorar variaciones reproducibles de una misma imagen de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 7,9 GB y los modelos se cargan en float16 por defecto, lo que da una referencia del orden de magnitud de memoria de pesos.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: librería `sculptors` con PyTorch (`sc.Pipeline.from_pretrained(...).to("cuda")`); no se documentan otros backends como vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de image-to-3D que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El resultado es una malla sin texturizar; no genera color ni materiales.
- Requiere como entrada una imagen RGBA recortada; no se documenta el comportamiento con fondos complejos.
- No es un modelo de lenguaje: no procesa texto ni soporta tool calling, agentes ni razonamiento multi-paso.
- No se dispone de información sobre sesgos, tasa de alucinación geométrica ni robustez ante imágenes fuera de distribución.
- La licencia MIT permite uso comercial, pero debe citarse el trabajo original de VAST-AI.
- El repositorio es una conversión de layout, no un modelo nuevo; los problemas del modelo original se heredan sin cambios.
- La fecha de creación del repositorio (2026) y el contador de descargas a cero indican que se trata de una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sculptors-community/TripoSG
- Modelo original: https://huggingface.co/VAST-AI/TripoSG
- Paper (TripoSG: High-Fidelity 3D Shape Synthesis using Large-Scale Rectified Flow Models): https://huggingface.co/papers/2502.06608
