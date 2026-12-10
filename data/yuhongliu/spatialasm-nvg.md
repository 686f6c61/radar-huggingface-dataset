# YuhongLiu/SpatialASM-NVG

## Resumen

SpatialASM-NVG es un generador de vistas novedosas (novel-view generator, NVG) alocéntrico desarrollado por Yuhong Liu y colaboradores en el marco del proyecto SpatialASM, cuyo objetivo es dotar a los modelos de lenguaje y visión (LVLM) de capacidades de razonamiento espacial activo. El modelo parte de FLUX.2-klein-9B de Black Forest Labs y se ha ajustado fino para renderizar una escena desde un punto de vista objetivo especificado mediante una imagen de anclaje, una coordenada de píxel y una dirección de visión, evitando secuencias largas de movimientos de cámara centrados en el observador.

El modelo resuelve un problema concreto: la escasez de supervisión espacial de alta calidad para entrenar LVLM. SpatialASM-NVG actúa como andamiaje de entrenamiento que sintetiza observaciones desde perspectivas arbitrarias, que luego se filtran geométricamente y se convierten en trayectorias de planificación-imaginación-razonamiento para el ajuste supervisado de los LVLM. En inferencia final, el LVLM no depende del NVG, pero el generador es la pieza que hace posible la síntesis de datos a escala.

Técnicamente es un modelo de difusión de 9.078.581.248 parámetros (aproximadamente 9,08 mil millones), distribuido en formato safetensors de un solo archivo para la librería diffusers, con un repositorio de 34,7 GB. Su relevancia actual radica en que aborda la generación de vistas novedosas condicionada geométricamente, una tarea puente entre la generación de imágenes y el razonamiento espacial de los modelos multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (diffusion transformer) derivado de FLUX.2-klein-9B; ajuste fino para generación de vistas novedosas condicionada por punto de anclaje y dirección de visión |
| Parametros totales | 9.078.581.248 (aproximadamente 9,08 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (según la model card; el modelo genera imágenes, no texto) |
| Licencia | FLUX Non-Commercial License (licencia no comercial) |
| Formato de pesos | safetensors (diffusion-single-file) |
| Libreria | diffusers (Flux2KleinPipeline) |
| Modelo base | black-forest-labs/FLUX.2-klein-9B |
| Dataset de ajuste | YuhongLiu/SpatialASM-edit140k |
| Tamano del repositorio | 34,7 GB |

## Arquitectura y entrenamiento

SpatialASM-NVG se construye sobre FLUX.2-klein-9B, un modelo de difusión de aproximadamente 9,08 mil millones de parámetros, y se ajusta fino para la tarea de generación de vistas novedosas alocéntrica. La interfaz de condicionamiento es clave: dada una imagen de anclaje, una coordenada de píxel y una dirección de visión, el modelo renderiza la escena desde esa perspectiva objetivo en una sola consulta, lo que evita las secuencias largas de movimientos de cámara centrados en el observador que caracterizan a los enfoques alternativos.

El ajuste se realiza sobre el dataset SpatialASM-edit140k, un conjunto de datos imagen-texto-a-imagen diseñado específicamente para afinar generadores de vistas novedosas. En el pipeline de SpatialASM, el NVG se emplea como andamiaje temporal de entrenamiento: dado un ejemplo de QA espacial, un LVLM planifica puntos de vista informativos y el NVG renderiza las observaciones correspondientes. Tras el filtrado mediante la métrica Geometry Perturbation (GeoP) y comprobaciones de consistencia de respuesta, las vistas renderizadas se sustituyen por descripciones textuales para formar trayectorias explícitas de planificación-imaginación-razonamiento usadas en el ajuste supervisado. Además, se emplean vistas candidatas filtradas geométricamente para construir tareas de toma de perspectiva verificables automáticamente, que se usan con GRPO para reforzar la asociación entre una descripción de punto de vista y su observación esperada.

La innovación destacable es el uso de un generador de vistas novedoso como andamiaje de simulación espacial en tiempo de entrenamiento, del cual el modelo final no depende en inferencia. La formulación alocéntrica permite alcanzar una perspectiva objetivo en una sola consulta, y el filtrado con GeoP y consistencia de respuesta garantiza una supervisión fiable.

## Capacidades

- Generación de vistas novedosas: renderiza una escena desde un punto de vista objetivo especificado por una imagen de anclaje, una coordenada de píxel y una dirección de visión.
- Generación de imágenes condicionada por texto e imagen (pipeline image-text-to-image).
- Edición de imágenes orientada a la síntesis de observaciones desde perspectivas arbitrarias.
- Formulación alocéntrica: alcanza la perspectiva objetivo en una sola consulta, sin secuencias de movimientos de cámara.
- Integración en pipelines de síntesis de datos para entrenamiento de LVLM en razonamiento espacial.
- Soporte de la librería diffusers mediante Flux2KleinPipeline.
- No se ha documentado soporte de tool calling, function calling ni capacidades de agente; es un modelo generativo de imágenes, no un modelo de lenguaje.

## Casos de uso

- Síntesis de datos de entrenamiento para LVLM: el modelo genera observaciones desde puntos de vista arbitrarios que, tras filtrado geométrico, se convierten en trayectorias de planificación-imaginación-razonamiento para ajuste supervisado de modelos de razonamiento espacial.
- Aumento de datasets de QA espacial: a partir de ejemplos de QA existentes, se planifican puntos de vista informativos y el NVG renderiza las vistas correspondientes, ampliando la supervisión disponible sin anotación manual.
- Construcción de tareas de toma de perspectiva verificables: las vistas candidatas filtradas geométricamente permiten crear tareas con verificación automática para RL con GRPO.
- Investigación en razonamiento espacial multimodal: proporciona un simulador visual de perspectivas para estudiar cómo los LVLM internalizan la planificación e imaginación de vistas.
- Evaluación de coherencia geométrica: la métrica GeoP y las comprobaciones de consistencia de respuesta permiten evaluar la fiabilidad de las vistas sintetizadas.
- Prototipado de edición de imágenes con control de perspectiva: útil en entornos de investigación donde se necesita renderizar una escena desde un ángulo concreto a partir de una imagen de referencia.
- Docencia y experimentación académica: al ser un modelo de licencia no comercial, encaja en laboratorios y proyectos de investigación que estudian generación condicionada geométricamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 9,08 mil millones de parámetros en safetensors, el peso en precisión nativa (probablemente bf16/fp16) ronda los 18 GB, por lo que se requiere al menos esa cantidad de VRAM más el overhead del pipeline de difusión.
- GPU recomendadas: no disponible de forma explícita; por tamaño, se necesitan GPU con 24 GB o más de VRAM (por ejemplo, RTX 4090, A100, H100) para inferencia en precisión nativa.
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 (24 GB) en precisión reducida; no confirmado en la información disponible.
- Opciones de despliegue: diffusers con Flux2KleinPipeline (soporte oficial declarado). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpatialASM-NVG | 9,08 mil millones | No aplica | Generación de vistas novedosas alocéntrica / image-text-to-image | FLUX Non-Commercial | Hugging Face (diffusers) |
| FLUX.2-klein-9B (modelo base) | 9 mil millones (aproximado) | No aplica | Generación de imágenes texto-a-imagen | FLUX Non-Commercial | Hugging Face |
| Alternativas de generación de vistas novedosas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no comercial: la FLUX Non-Commercial License restringe el uso comercial del modelo y de sus derivados; es imprescindible revisar los términos antes de cualquier despliegue productivo.
- Riesgo de alucinación visual: al ser un modelo generativo de difusión, puede producir vistas geométricamente inconsistentes o detalles inventados; por ello el pipeline incorpora filtrado con GeoP y consistencia de respuesta.
- Dependencia del condicionamiento: la calidad de la vista generada depende de la precisión de la imagen de anclaje, la coordenada de píxel y la dirección de visión proporcionadas.
- Idioma: la model card declara únicamente inglés; no se documenta soporte multilingüe.
- Uso previsto acotado: está diseñado como andamiaje de entrenamiento para LVLM, no como generador de imágenes de propósito general; su rendimiento fuera de ese dominio no está documentado.
- Sin datos de benchmarks: no hay resultados publicados que permitan evaluar su rendimiento frente a alternativas.
- Escasez de adopción: 15 descargas y 1 like en el momento de la consulta, lo que limita la validación comunitaria.
- Fechas inconsistentes en la model card: las notas de versión mezclan 2025 y 2026, lo que conviene verificar antes de citar el trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuhongLiu/SpatialASM-NVG
- Paper: http://arxiv.org/abs/2610.13832
- Repositorio: https://github.com/InternLM/SpatialASM
- Colección SpatialASM: https://huggingface.co/collections/YuhongLiu/spatialasm
- Dataset SpatialASM-edit140k: https://huggingface.co/datasets/YuhongLiu/SpatialASM-edit140k
- Dataset SpatialASM-128k: https://huggingface.co/datasets/YuhongLiu/SpatialASM-128k
- Modelo base FLUX.2-klein-9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Licencia FLUX Non-Commercial: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B/blob/main/LICENSE.md
