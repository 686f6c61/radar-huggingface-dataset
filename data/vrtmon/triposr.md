# vrtmon/TripoSR

## Resumen
vrtmon/TripoSR es un paquete de pesos canónicos en safetensors del modelo TripoSR, una red de reconstrucción 3D a partir de una sola imagen desarrollada originalmente por Stability AI y autores académicos (arXiv:2403.02151). El repositorio no entrena un modelo nuevo: publica una reexportación normalizada del checkpoint original pensada para el runtime Lux3D, escrito en Rust y basado en el framework Candle, con el objetivo de ofrecer inferencia reproducible y validable desde línea de comandos.

El modelo convierte una imagen de entrada en una malla 3D exportable a formato `.obj`, alcanzando resoluciones de extracción tipo marching cubes de 256. La cadena de pesos contiene 549 tensores y un total de 419.275.628 parámetros, con un repositorio de 1,7 GB. Todo el paquete se distribuye bajo licencia MIT y hereda el linaje del modelo base stabilityai/TripoSR.

Por su tamaño y su enfoque (inferencia desde imagen única a malla), este modelo resulta relevante para investigadores y desarrolladores que necesitan pipelines ligeros de generación 3D en producción, validación de infraestructura de modelos y evaluación de runtimes Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (documentado solo como familia triposr, base_model stabilityai/TripoSR) |
| Parametros totales | 419.275.628 |
| Parametros activos | no disponible (no MoE según los metadatos) |
| Longitud de contexto | no disponible (modelo de imagen a malla, no basado en texto) |
| Tipos de cuantizacion | no disponible (solo se distribuye safetensors en precisión de referencia) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 549 tensores) |

Otros datos del paquete: pipeline `image-to-3d`, runtime objetivo Lux3D (Rust + Candle), archivos incluidos `model.safetensors`, `resolved_config.json`, `manifest.json` y `checksums.json`; salida típica en `.obj`.

## Arquitectura y entrenamiento
La información disponible en este repositorio no documenta la arquitectura interna ni el proceso de entrenamiento del modelo: el paquete es una exportación canónica de pesos más metadatos de integridad. La model card indica que el modelo original es stabilityai/TripoSR y remite al artículo arXiv:2403.02151 ("TripoSR: Fast 3D Object Reconstruction from a Single Image", Tochilkin et al., 2024), que es la fuente de referencia para la arquitectura y el corpus de entrenamiento.

La única innovación técnica documentada en este repositorio es el flujo de canonicalización de pesos (`tools/python_baseline/normalize_weights.py`) y la generación de artefactos de verificación (`manifest.json`, `checksums.json`) para garantizar reproducibilidad en Lux3D. El pipeline de inferencia expone parámetros de extracción de malla como resolución de marching cubes (por ejemplo `--mc-resolution 256`) y umbral (`--mc-threshold 25.0`).

## Capacidades
- Reconstrucción 3D a partir de una única imagen de entrada (image-to-3d).
- Generación de mallas exportables a `.obj`.
- Extracción de malla configurable mediante marching cubes con resolución y umbral ajustables por línea de comandos.
- Validación e inspección del paquete de pesos (`inspect` y `run`) desde la CLI de Lux3D.
- Inferencia enfocada a reproducibilidad: pesos canónicos con checksums verificables.
- No incluye capacidades de texto, conversación, tool calling, agentes ni multilingüismo: es un modelo puramente de imagen a geometría 3D.
- No incluye horneado de texturas (`texture baking`) ni utilidades extendidas del upstream.

## Casos de uso
- Generación rápida de prototipos 3D: a partir de una foto de un objeto se obtiene una malla `.obj` usable en visores o en un DCC, útil para previsualización de diseño de producto antes de modelado manual.
- Reproducción de pipelines de investigación: el paquete con checksums y manifiesto permite a laboratorios verificar que la inferencia se ejecuta exactamente sobre los mismos pesos, algo habitual en publicación de resultados en visión 3D.
- Validación de runtimes alternativos: desarrolladores que quieren probar la cadena Rust + Candle de Lux3D pueden usar este modelo como benchmark de integración: inspección de tensores, carga en GPU CUDA e inferencia extremo a extremo.
- Catalogación de activos en 3D: a partir de fotografías de producto se generan mallas para inventario visual, sin necesidad de escáner o fotogrametría multi-imagen.
- Educación y demos interactivas: la barrera de entrada de una imagen → malla es baja, por lo que sirve para talleres de reconstrucción 3D y demostraciones de IA generativa geométrica.
- Automatización en pipelines de assets: en procesos de CI de un equipo de gráficos, se puede lanzar `lux3d-cli run` sobre un conjunto de imágenes de prueba para validar que el modelo y el runtime producen mallas dentro de tolerancias.
- Evaluación comparativa de métodos image-to-3d: como implementación de referencia del método TripoSR para contrastar tiempos, resolución de extracción y calidad con otros enfoques publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio no incluye métricas de calidad geométrica (Chamfer, IoU 3D, PSNR de render), ni tiempos medidos de inferencia. Para cifras de referencia es necesario consultar el artículo arXiv:2403.02151 y el repositorio upstream stabilityai/TripoSR.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 419 M de parámetros y pesos en precisión de referencia el peso en memoria de los parámetros ronda el orden de 1,6 GB, pero el runtime Lux3D puede requerir memoria adicional para activaciones y extracción de malla; no hay cifras verificadas en el repositorio.
- GPU recomendadas: no disponibles en la documentación. La model card indica que la inferencia verificada en Lux3D asume CUDA, sin especificar modelos concretos.
- Encaje en GPU de consumo: probable en GPUs NVIDIA modernas con CUDA por tamaño de parámetros, aunque no hay confirmación explícita del autor; no se garantiza en iGPU ni en GPUs sin CUDA.
- Opciones de despliegue: CLI de Lux3D (`cargo run -p lux3d-cli -- inspect|run ...`). No se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI (no aplica al ser un modelo de imagen a 3D).
- Latencia y throughput estimados: no disponibles. La única referencia operativa son los parámetros de extracción (`--mc-resolution 256 --mc-threshold 25.0`).

## Comparativa con modelos similares

| Modelo | Categoría | Parametros (aprox.) | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vrtmon/TripoSR (este) | image-to-3d (paquete canónico) | 419 M | 1 imagen | MIT | Hugging Face |
| stabilityai/TripoSR | image-to-3d (upstream) | 419 M | 1 imagen | MIT | Hugging Face |
| Otros modelos image-to-3d | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificados sobre alternativas (métricas, parámetros o licencias) para establecer una comparativa cuantitativa. La única comparación razonable y verificada es frente al modelo base `stabilityai/TripoSR`: el paquete aquí publicado reempaqueta esos pesos en safetensors con manifiesto y checksums para el runtime Lux3D, sin cambios arquitectónicos documentados.

## Limitaciones y advertencias
- El paquete es una exportación canónica; no incorpora entrenamiento nuevo ni mejoras de calidad respecto al upstream.
- La inferencia verificada en Lux3D asume CUDA; no hay soporte documentado para CPU, Metal ni ROCm en la model card.
- No incluye horneado de texturas ni las utilidades extendidas del repositorio original; si la aplicación requiere texturas, debe resolverse fuera de este paquete.
- Riesgo de alucinación geométrica: al ser un modelo de imagen única a malla, no está documentado en el repositorio cómo trata partes no visibles del objeto; conviene verificar geometría antes de uso industrial.
- Licencia MIT: permite uso comercial y modificación, pero exige conservar el aviso de copyright. Verificar la licencia del modelo base upstream antes de redistribuir.
- Idiomas y contexto: no aplicables (modelo de visión 3D), pero por tanto no hay componentes de texto, chat, agentes o tool calling.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa extensa.
- El modelo original puede arrastrar sesgos del dataset de entrenamiento (objetos, categorías y texturas predominantes); no hay análisis de sesgo específico en este paquete.
- No hay garantías de rendimiento numérico verificadas por terceros; los datos de benchmarks no están disponibles en el repositorio.

## Enlaces
- Hugging Face (este paquete): https://huggingface.co/vrtmon/TripoSR
- Modelo base upstream: https://huggingface.co/stabilityai/TripoSR
- Artículo arXiv: https://arxiv.org/abs/2403.02151
- Repositorio de referencia Lux3D / Candle: no disponible en la información proporcionada
- Demos o leaderboards: no disponible en la información proporcionada
