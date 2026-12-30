# RayElg/svgvideo

## Resumen
svgvideo es un conjunto de pesos publicado por RayElg (repositorio de GitHub `RayElg/svgvideo`) que convierte un vídeo en un SVG por fotograma. El proceso combina un pintor inicial (`svgpainter`, no incluido en este repo) que dibuja el primer fotograma con unos 2.800 trazos vectoriales, y tres redes neuronales (`flowlite.pt`, `shapestep.pt` y `createhead.pt`) que estiman el flujo óptico entre fotogramas, actualizan posición, forma y color de cada trazo, añaden trazos nuevos donde la cobertura es insuficiente y eliminan los que dejan de aportar.

El modelo es relevante para tareas de vectorización de vídeo, grafismo generativo y seguimiento de objetos representados como primitivas geométricas, un nicho poco cubierto por los modelos generativos de imagen convencionales. Se publica bajo licencia MIT, con pesos en PyTorch y versiones ONNX de precisión completa y media pensadas para ejecución en navegador (`model32/` y `model16/`).

No se dispone de datos sobre arquitectura interna, número de parámetros ni longitud de contexto; la model card solo documenta el pipeline funcional y los datasets de entrenamiento. El tamaño total del repositorio es de 0,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tres redes neuronales independientes encadenadas (flujo óptico, actualización de trazos y creación de trazos); familia de arquitectura no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible (entrada por fotograma de vídeo, no modelo de lenguaje) |
| Tipos de cuantización | Precisión completa (PyTorch y ONNX `model32/`) y media precisión (ONNX `model16/`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`flowlite.pt`, `shapestep.pt`, `createhead.pt`) y ONNX (`model32/`, `model16/`) |

## Arquitectura y entrenamiento
El sistema se organiza en tres componentes: `flowlite` estima el flujo óptico entre fotogramas consecutivos; `shapestep` actualiza la geometría y el color de cada trazo existente a partir de ese flujo; y `createhead` añade trazos nuevos en las zonas del fotograma que los trazos actuales no cubren. Adicionalmente, el pipeline elimina trazos que dejan de contribuir al resultado. El pintor del primer fotograma pertenece al proyecto `svgpainter` y se distribuye aparte (release `web-model.tar.gz`, convertida con `tools/painter_from_onnx.py`).

Los pesos se entrenaron sobre los vídeos de YouTube-VOS 2019 y DAVIS 2017, cuyos datasets mantienen sus propias licencias y no se redistribuyen en este repositorio. No se documenta en la información disponible el número de tokens, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de este tipo en cualquier caso). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades
- Conversión de vídeo a secuencia de SVG, generando un fichero vectorial por fotograma.
- Seguimiento de trazos a lo largo del tiempo: actualización de posición, forma y color de cada primitiva.
- Creación dinámica de trazos nuevos en regiones no cubiertas por los existentes.
- Eliminación de trazos redundantes para mantener la representación compacta.
- Estimación de flujo óptico entre fotogramas (`flowlite.pt`).
- Ejecución en navegador mediante las versiones ONNX de precisión completa y media (`model32/`, `model16/`).
- Generación opcional de contornos (`--outlines 1` en el script de seguimiento) y salida de vídeo de demostración (`--video 1`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplicable).

## Casos de uso
- Vectorización de vídeo para grafismo web: convertir clips cortos en SVGs por fotograma permite incrustar animaciones ligeras en páginas sin depender de códecs de vídeo, ya que la salida es geometría pura escalable.
- Generación de animaciones SVG editables: al disponer de un trazo por forma con posición y color, un diseñador puede retocar el resultado en Illustrator o Inkscape fotograma a fotograma.
- Seguimiento de objetos en vídeo: la combinación de flujo óptico y actualización de trazos sirve para monitorizar la evolución de regiones de interés en clips de YouTube-VOS o DAVIS, un caso típico de evaluación en segmentación de vídeo.
- Compresión vectorial de clip cortos: para material con formas planas, la representación en trazos puede reducir el peso respecto al vídeo original (la model card no ofrece cifras de compresión).
- Demos interactivas en navegador: las versiones ONNX `model32/` y `model16/` están pensadas para ejecutar el pipeline íntegramente en el cliente, sin backend.
- Investigación en grafismo generativo: los tres módulos separados (flujo, actualización y creación) permiten experimentar con cada etapa de forma independiente, por ejemplo sustituyendo `createhead` por un modelo propio.
- Arte generativo y visualización de movimiento: la salida de trazos por fotograma puede usarse como materia prima para piezas audiovisuales basadas en vectores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 0,1 GB, por lo que el conjunto de pesos completo cabe holgadamente en cualquier GPU con más de 1 GB de VRAM (estimación orientativa, no publicada).
- GPU recomendadas: no disponibles. El código de ejemplo usa `Tracker.from_weights("weights", "cuda")`, lo que implica soporte CUDA; el autor no detalla modelos de GPU.
- GPU de consumo: por el tamaño de los pesos, es plausible ejecutarlo en GPUs de consumo (RTX 3060, RTX 4090), pero es una inferencia no confirmada por el autor.
- Despliegue: PyTorch (script `scripts/track.py` y clase `Tracker` del paquete `svgvideo`); ONNX para navegador con `model32/` y `model16/`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. El cálculo del flujo óptico y la actualización de unos 2.800 trazos por fotograma son las operaciones dominantes, pero el autor no publica tiempos.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svgvideo (RayElg) | Vídeo a SVG por fotograma con tres redes | no disponible | no aplicable | MIT | Hugging Face + GitHub |
| svgpainter (RayElg) | Pintura del primer fotograma con trazos SVG | no disponible | no aplicable | no disponible en la información | GitHub (release `web-model.tar.gz`) |
| Alternativas generales de vectorización | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información disponible otros modelos comparables publicados con la misma tarea (vídeo a secuencia SVG). El único referente explícito es `svgpainter`, del mismo autor, que resuelve la etapa inicial y no el seguimiento.

## Limitaciones y advertencias
- La model card no documenta sesgos del modelo; los pesos se entrenaron sobre YouTube-VOS 2019 y DAVIS 2017, por lo que el sesgo de estos datasets (contenido de YouTube y escenas de vídeo natural) puede trasladarse al resultado.
- El pintor del primer fotograma no está incluido: es necesario descargar la release de `svgpainter` y convertirla, lo que añade un paso manual al despliegue.
- El número de trazos del primer fotograma es fijo (unos 2.800), lo que puede resultar excesivo o insuficiente según la complejidad visual del contenido.
- No se publican métricas objetivas (PSNR, SSIM, tasa de compresión o tiempos de ejecución), por lo que no hay forma de comparar la calidad del resultado con alternativas.
- La ejecución con `cuda` en los ejemplos sugiere que la ruta CPU no está optimizada ni garantizada.
- La licencia MIT permite uso comercial, pero los datasets de entrenamiento (YouTube-VOS 2019 y DAVIS 2017) tienen sus propias licencias y no se redistribuyen; conviene revisar sus condiciones antes de un uso comercial derivado.
- No hay información sobre robustez ante fotogramas con oclusiones prolongadas, cambios bruscos de escena o vídeos de alta resolución.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face, sin uso comunitario validado.

## Enlaces
- Hugging Face: https://huggingface.co/RayElg/svgvideo
- Repositorio GitHub svgvideo: https://github.com/RayElg/svgvideo
- Repositorio GitHub svgpainter: https://github.com/RayElg/svgpainter
- Vídeo de demostración: https://huggingface.co/RayElg/svgvideo/resolve/main/demo.mp4
