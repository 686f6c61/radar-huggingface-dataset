# thomasdekerf/u-frame-hemit

## Resumen

u-frame-hemit es un modelo de image-to-image especializado en tinción virtual (virtual staining) de imágenes de histopatología. Desarrollado por el usuario thomasdekerf, transforma imágenes de tejido teñido con DAPI en representaciones numéricas de fluorescencia para los marcadores DAPI, CD3 y panCK. Se trata de un checkpoint de inferencia seleccionado por benchmark, no de un modelo de lenguaje: no procesa texto ni tiene capacidades conversacionales.

El modelo implementa la arquitectura U-Frame descrita en la publicación de PNAS Nexus (doi:10.1093/pnasnexus/pgae133), una red generadora de imagen a imagen. Con 25.117.446 parámetros totales y un repositorio de apenas 0,1 GB, está pensado para ejecutarse en CPU por defecto o en GPU CUDA compatible. Los pesos se distribuyen en safetensors y la integración incluye un CLI de predicción.

Es relevante para el ámbito de la patología computacional porque ofrece un estado de inferencia reproducible y verificado, con métricas completas de validación (n=630) y comprobaciones de portabilidad bit a bit entre checkpoint original, safetensors y CLI. No obstante, requiere obtener por separado el código de arquitectura del autor original, que no se redistribuye en este repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Frame (red generadora de imagen a imagen, dos generadores completos) |
| Parámetros totales | 25.117.446 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada fija de 256×256 tras recorte central) |
| Tipos de cuantización | no disponible (se distribuye en FP32) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades de texto) |
| Licencia | BSD-3-Clause (términos de pesos en LICENSE y WEIGHTS_LICENSE.txt; el código de integración en LOADER_LICENSE.txt) |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo se basa en U-Frame, una arquitectura de generación de imagen a imagen que, según la model card, retiene dos generadores completos junto con el forward nativo y el muestreo de ruido CPU no utilizado en la inferencia nativa. La integración elimina los clasificadores de región usados solo en entrenamiento. El estado publicado corresponde a un checkpoint seleccionado por benchmark sobre la frontera de Pareto LPIPS/SSIM/PSNR en el conjunto de validación completo.

Los datos de entrenamiento provienen del conjunto HEMIT (Bian et al., 2024, doi:10.17632/3gx53zm49d.1, CC BY 4.0). La entrada debe ser RGB uint8 normalizada por 255, con un mínimo de 256×256 tras cualquier remuestreo físico, y se aplica un recorte central fijo de 256×256 sin redimensionado. Las salidas son tensores HWC float32 en el orden de canales declarado, recortados a [0,1], con los canales DAPI/CD3/panCK como fluorescencia numérica independiente. No se documenta el número de tokens ni la composición detallada del dataset más allá de la fuente HEMIT.

## Capacidades

- Tinción virtual de imágenes de histopatología: transforma entradas DAPI en salidas numéricas de fluorescencia para DAPI, CD3 y panCK.
- Generación de imagen a imagen con salida en formato HWC float32.
- Inferencia en CPU por defecto y en GPU CUDA compatible mediante `--device cuda`.
- Exportación de predicción en `.npy` y generación de vista previa con tres paneles en escala de grises.
- Preservación del forward nativo sin modificar en `prediction.raw.npy`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera del dominio histopatológico.

## Casos de uso

- Investigación en patología computacional: el modelo permite generar representaciones virtuales de marcadores CD3 y panCK a partir de imágenes DAPI, útil para estudiar la distribución de poblaciones inmunes en tejido sin necesidad de tinción física adicional.
- Validación de pipelines de tinción virtual: al ofrecer métricas completas de validación (LPIPS, SSIM, PSNR) y comprobaciones de reproducibilidad bit a bit, sirve como referencia para comparar implementaciones propias.
- Reproducción de experimentos académicos: el estado de inferencia fijado y los hashes documentados en config.json permiten reproducir resultados publicados sobre el conjunto HEMIT.
- Prototipado en entornos sin GPU: al ejecutarse en CPU por defecto con un peso de 0,1 GB, es viable en estaciones de trabajo modestas para pruebas de concepto.
- Evaluación de modelos de tinción virtual: sus métricas sobre n=630 y su posición en la frontera de Pareto lo hacen adecuado como baseline en estudios comparativos.
- Docencia y formación técnica: el CLI sencillo y la documentación de requisitos facilitan demostraciones de image-to-image en histopatología.
- Integración en flujos de análisis de imágenes médicas: la salida en `.npy` float32 permite encadenar el modelo con herramientas de análisis cuantitativo de fluorescencia.

## Benchmarks y rendimiento

| Métrica | Valor (validación completa, n=630) |
|---|---|
| LPIPS | 0,363154 |
| SSIM | 0,690936 |
| PSNR | 25,465368 |

No se han publicado resultados comparativos con otros modelos en la información disponible. El modelo se retuvo en la frontera de Pareto LPIPS/SSIM/PSNR del conjunto de validación completo bajo el mismo protocolo; el conjunto TEST no participó en la selección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 25,1 M de parámetros en FP32 el peso ronda los 100 MB, por lo que la VRAM necesaria es mínima (por debajo de 1 GB en la mayoría de configuraciones).
- GPU recomendadas: se verificó ejecución en NVIDIA RTX 4080 SUPER con PyTorch 2.7.1+cu128; cualquier GPU CUDA compatible con esa versión debería funcionar.
- Cabe en GPU de consumo: sí, con amplio margen, dado el reducido tamaño del modelo.
- Opciones de despliegue: CLI propio (`predict.py`) con `--device cuda` o CPU por defecto; requiere PyTorch 2.7.1 desde el índice oficial cu128 antes de instalar `requirements.txt`.
- Latencia y throughput: no disponibles.
- Requisito adicional: es necesario obtener el código de arquitectura del autor original desde el repositorio de GitHub y pasarlo con `--author-source`; no se redistribuye.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmark ni especificaciones de modelos alternativos de tinción virtual con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Requiere obtener por separado el código de arquitectura del autor original (repositorio de GitHub, commit fijado); no se incluye en el repositorio y no se estableció una licencia explícita para ese código fuente.
- La salida es fluorescencia numérica sin calibración física; no debe interpretarse como medición clínica ni diagnóstica.
- La entrada debe cumplir estrictamente el formato: RGB uint8, normalizada por 255, mínimo 256×256, recorte central fijo de 256×256 sin redimensionado.
- El modelo está entrenado sobre el conjunto HEMIT; su generalización a otros tejidos, marcadores o protocolos de tinción no está documentada.
- No se garantiza que las salidas sean idénticas bit a bit entre distintas CPUs o GPUs; las comprobaciones de reproducibilidad son de portabilidad de software, no estudios de rendimiento en heldout.
- La licencia BSD-3-Clause aplica a los pesos según los términos del editor; el código de integración tiene su propia licencia (LOADER_LICENSE.txt) y las dependencias externas conservan sus propios términos.
- No es un modelo de lenguaje: no admite texto, tool calling ni razonamiento multi-paso.
- Riesgo de alucinación en el sentido de generar estructuras de fluorescencia no presentes en el tejido original; debe validarse contra tinciones reales antes de cualquier uso en investigación traslacional.

## Enlaces

- Hugging Face: https://huggingface.co/thomasdekerf/u-frame-hemit
- Repositorio del autor original (U-Frame): https://github.com/ckchanbq-2027/U-Frame (commit 7505da53d96837a7cd3432d9b0e4d9a5fde45fbf)
- Publicación U-Frame (PNAS Nexus): https://doi.org/10.1093/pnasnexus/pgae133
- Dataset HEMIT (Bian et al., 2024): https://doi.org/10.17632/3gx53zm49d.1
- Índice de PyTorch cu128: https://download.pytorch.org/whl/cu128
