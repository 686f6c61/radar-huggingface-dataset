# WeiHuang95/HS-OVSeg

## Resumen

HS-OVSeg es un adaptador de segmentación de imágenes de vocabulario abierto (open-vocabulary segmentation) especializado en teledetección (remote sensing), desarrollado por WeiHuang95 sobre el modelo fundacional facebook/sam3. El repositorio publica los pesos LoRA y del router de píxeles entrenados, no un modelo completo: el checkpoint `best-inference.pt` ocupa 36,7 MiB y contiene 762 tensores LoRA/Router correspondientes a la época 21 (paso 131250) del entrenamiento. Para utilizarlo es necesario descargar por separado el checkpoint original de SAM3 del proveedor oficial.

El modelo resuelve la segmentación guiada por texto en imágenes de teledetección sin necesidad de reentrenamiento ni de descargar conjuntos de datos adicionales: se le pasan una imagen y una o varias etiquetas textuales (por ejemplo, "building" o "tree") y devuelve máscaras de segmentación, superposiciones y metadatos de predicción. Su relevancia radica en que aplica el paradigma de vocabulario abierto de SAM3 al dominio de la observación de la Tierra mediante una adaptación ligera con LoRA, lo que reduce el coste de adaptación frente a un ajuste completo.

La información disponible es limitada: el repositorio no publica licencia, idiomas soportados ni resultados de benchmarks, y el tamaño del repositorio es de 0,0 GB porque solo aloja el adaptador. La arquitectura subyacente es la de SAM3 (modelo de segmentación de imágenes), con un router de píxeles añadido para la segmentación multinivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA + router de píxeles sobre facebook/sam3 (modelo de segmentación de imágenes) |
| Parametros totales | No disponible (el adaptador contiene 762 tensores LoRA/Router; los pesos de SAM3 se distribuyen aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la inferencia de referencia usa precisión bf16 |
| Idiomas soportados | No disponibles (la entrada textual son prompts en inglés en los ejemplos, como "building" o "tree") |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`), con metadatos en `best-inference.json` |

## Arquitectura y entrenamiento

HS-OVSeg no entrena un modelo desde cero: parte del modelo fundacional SAM3 de Facebook y aprende una adaptación de bajo rango (LoRA) junto con pesos de un router de píxeles, lo que da lugar a 762 tensores LoRA/Router. El checkpoint publicado `best-inference.pt` (36,7 MiB) corresponde a la época 21, paso 131250, y excluye explícitamente los pesos fundacionales de SAM3, el optimizador, el scheduler y las rutas de máquina; por tanto, no es un modelo SAM3 autónomo ni un checkpoint reanudable de entrenamiento. El SHA-256 del archivo es `1b6ed45b2d985ec7d42597285db9b245328f7f4361b4839952d8b4bc1ffeb8d6`.

El entrenamiento se orienta a segmentación de vocabulario abierto en teledetección, con prompts textuales que actúan como consultas sobre la imagen. No se dispone de datos sobre el número de tokens, la composición del conjunto de datos, ni sobre el uso de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia combinación LoRA + router de píxeles sobre SAM3 y el pipeline multinivel de inferencia (`sam3_multilevel`).

## Capacidades

- Segmentación de imágenes guiada por texto (text-prompted segmentation) en modo zero-shot, sin reentrenamiento ni descarga de datos de entrenamiento.
- Segmentación de vocabulario abierto: acepta etiquetas textuales arbitrarias como prompts, por ejemplo "building" o "tree".
- Soporte de múltiples prompts en una misma inferencia (`--prompt building --prompt tree`).
- Salida de máscaras de segmentación, superposiciones (overlays) y metadatos de predicción.
- Inferencia en precisión bf16 sobre GPU CUDA.
- Especialización en el dominio de teledetección (imágenes remotas, con ejemplo de entrada en formato `.tif`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multimodalidad más allá de la segmentación visual.

## Casos de uso

- Cartografía de edificios a partir de ortoimágenes: pasar una imagen aérea o satelital y el prompt "building" para obtener máscaras de edificios, aprovechando el adaptador especializado en teledetección sin necesidad de anotar datos propios.
- Inventario de cubierta vegetal: usar prompts como "tree" o "vegetation" sobre imágenes `.tif` para generar máscaras de arbolado y superposiciones revisables, con metadatos de predicción para trazabilidad.
- Análisis de cambios en uso del suelo: ejecutar el modelo sobre imágenes de distintas fechas con los mismos prompts y comparar las máscaras resultantes para detectar nuevas construcciones o pérdida de vegetación.
- Etiquetado asistido para crear datasets: generar máscaras preliminares zero-shot que luego se revisan y corrigen manualmente, reduciendo el coste de anotación en proyectos de segmentación remota.
- Monitorización ambiental y agrícola: segmentar parcelas, cultivos o masas forestales con prompts textuales para alimentar informes periódicos de cobertura.
- Integración en pipelines de teledetección: el comando de inferencia (`python -m ovrs_segmentation.inference.sam3_multilevel`) puede invocarse desde scripts o flujos automatizados que procesen lotes de imágenes y guarden máscaras y overlays en un directorio de salida.
- Prototipado rápido de consultas geoespaciales: probar nuevas clases de interés solo cambiando el prompt, sin reentrenar el adaptador, para validar si la clase es detectable antes de invertir en anotación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del checkpoint fundacional SAM3 (que debe descargarse aparte) más el adaptador de 36,7 MiB. El adaptador en sí es muy ligero.
- GPU recomendadas: no disponibles; el ejemplo oficial usa `--device cuda` con precisión bf16, lo que requiere una GPU con soporte de bf16 (por ejemplo, arquitecturas Ampere o superiores).
- Cabe en GPU de consumo: no disponible; no se especifica el consumo de memoria del modelo base SAM3.
- Opciones de despliegue: inferencia mediante el repositorio de código oficial (`ovrs_segmentation.inference.sam3_multilevel`) con Python 3.12+, PyTorch 2.7+ con CUDA y una revisión fijada de SAM3. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de HS-OVSeg (parámetros, contexto, benchmarks) que permitan una comparación cuantitativa rigurosa. Como referencia cualitativa:

| Modelo | Tipo | Base | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HS-OVSeg | Adaptador LoRA + router sobre SAM3 | facebook/sam3 | Segmentación de vocabulario abierto en teledetección | No disponible | Hugging Face (adaptador) + repo de código |
| facebook/sam3 | Modelo fundacional de segmentación | — | Segmentación de imágenes genérica | No disponible en la información proporcionada | Hugging Face (checkpoint oficial) |
| Otros modelos de segmentación open-vocabulary | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El checkpoint publicado no es un modelo autónomo: requiere descargar el checkpoint fundacional de SAM3 del proveedor oficial y guardarlo como `checkpoints/sam3.pt`.
- `best-inference.pt` no sirve para reanudar entrenamiento (excluye optimizador, scheduler y pesos base).
- La licencia no está disponible, por lo que no puede confirmarse la viabilidad de uso comercial; conviene verificar la licencia de SAM3 y la del repositorio de código antes de usarlo en producción.
- No se publican benchmarks ni métricas de calidad, por lo que el rendimiento real en distintos dominios de teledetección es desconocido.
- Los idiomas soportados no están documentados; los ejemplos de prompts están en inglés.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; como todo modelo de segmentación guiado por texto, puede producir máscaras espurias ante prompts no representados en el dominio de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no hay validación comunitaria publicada.
- La fecha de creación del repositorio (2026-11-24) y el identificador de arXiv (2611.32518) deben contrastarse con la fuente original antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/WeiHuang95/HS-OVSeg
- Paper: https://arxiv.org/abs/2611.32518
- Repositorio de código: https://github.com/hw2hwei/HS-OVSeg
- Modelo base SAM3: https://huggingface.co/facebook/sam3
