# thomasdekerf/nafnet-hemit

## Resumen

NAFNet-HEMIT es una adaptación de la arquitectura NAFNet (Nonlinear Activation Free Network) para la tarea de tinción virtual en histopatología. El modelo transforma imágenes RGB de hematoxilina-eosina (H&E) en tres canales numéricos de intensidad de fluorescencia multiplexada (mIF) correspondientes a los marcadores DAPI, CD3 y panCK. Lo desarrolla thomasdekerf como parte de un benchmark público de tinción virtual, y se publica con licencia MIT.

La relevancia de este modelo radica en su utilidad como referencia reproducible para evaluar técnicas de traducción de imagen a imagen en el dominio biomédico, no como herramienta clínica. Se trata de una adaptación declarada del benchmark, no de un checkpoint del autor original ni de una reproducción de los resultados del paper. Con 17,1 millones de parámetros y un peso de repositorio de 0,1 GB, es un modelo compacto que puede ejecutarse en CPU.

La arquitectura emplea NAFNet con anchura 32, profundidades de encoder [1, 1, 1, 28], profundidad media 1 y decoder [1, 1, 1, 1]. La adaptación entre modalidades omite la suma residual a nivel de imagen y desactiva el gating de marcadores y la salida sigmoide. El modelo opera sobre recortes fijos de 256×256 píxeles nativos y produce una pila numérica de tres canales, no una imagen RGB de tejido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (Nonlinear Activation Free Network), encoder-decoder con bloques NAF |
| Parametros totales | 17.111.907 (17,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, recorte fijo de 256×256 píxeles) |
| Tipos de cuantizacion | no disponible (se publican pesos FP32) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (inferencia FP32), librería PyTorch |

## Arquitectura y entrenamiento

NAFNet es una red de restauración de imagen basada en transformer convolucional que elimina funciones de activación no lineales (como GELU o ReLU) en favor de una activación simple (SimpleGate) y una unidad de atención por canal simplificada. La configuración concreta de esta adaptación usa anchura 32, encoder con profundidades [1, 1, 1, 28], profundidad media 1 y decoder [1, 1, 1, 1]. Para la traducción entre modalidades (H&E a fluorescencia) se omite la suma residual a nivel de imagen, y se desactivan el gating de marcadores y la salida sigmoide, de modo que el modelo emite intensidades numéricas directas por canal.

El entrenamiento se realizó con semilla 42 sobre el dataset HEMIT, con 3.717 campos de entrenamiento, 630 de validación y 945 de test, con splits disjuntos por identidad de campo de autor. Se usaron recortes aleatorios nativos de 256 píxeles para entrenamiento y recortes centrales fijos de 256 para validación y test, sin reescalado. El entrenamiento alcanzó 96.000 actualizaciones del optimizador, protegiendo el horizonte de referencia de 80.000 actualizaciones del benchmark, y se observaron 8 comprobaciones completas de validación sin mejora. El checkpoint seleccionado corresponde a la actualización 28.000, elegido por mínimo LPIPS en validación completa; el conjunto de test no participó en la selección de pesos. Se verificó una compuerta nativa de actualización/reanudación en cuatro GPU.

## Capacidades

- Traducción de imagen a imagen: convierte una entrada RGB H&E en tres canales numéricos de intensidad de fluorescencia en orden DAPI, CD3 y panCK.
- Salida numérica calibrada: produce una pila HWC float32 con valores recortados a [0, 1] según la evaluación del benchmark, además de la salida cruda sin recortar.
- Inferencia autocontenida: no requiere una red fundacional preentrenada ni un modelo auxiliar para predecir.
- Ejecución en CPU y GPU: el cargador por defecto usa CPU y admite `--device cuda`.
- Generación de artefactos auxiliares: produce `prediction.npy`, `prediction.raw.npy`, `prediction.json` (orden de canales y coordenadas del recorte) y una vista previa opcional en tres paneles de intensidad en escala de grises.
- Procesamiento por recorte central fijo: toma un recorte central de 256×256 píxeles nativos, normaliza dividiendo por 255 y no reescala ni ajusta normalización de tinción.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de traducción de imagen.

## Casos de uso

- Evaluación reproducible de tinción virtual: sirve como referencia pública para comparar métodos de traducción H&E a mIF en el benchmark HEMIT, con métricas PSNR, SSIM, LPIPS y MAE documentadas y pesos FP32 listos para inferencia.
- Investigación en histopatología computacional: permite a grupos de investigación generar pilas numéricas de fluorescencia virtual a partir de imágenes H&E para estudiar la relación entre morfología y expresión de marcadores (DAPI, CD3, panCK) sin disponer de microscopía mIF real.
- Desarrollo de pipelines de imagen médica: el modelo puede integrarse como etapa de traducción en flujos de preprocesamiento que alimenten modelos posteriores de segmentación o clasificación, dado su bajo coste computacional (17,1 M de parámetros) y su ejecución en CPU.
- Validación de infraestructura de inferencia: por su tamaño reducido y su cargador autocontenido, es útil para probar despliegues de modelos de imagen en entornos con recursos limitados o para verificar pipelines de CI/CD de modelos.
- Docencia y formación: su licencia MIT y su documentación detallada de procedencia, splits y métricas lo hacen adecuado para enseñar buenas prácticas de reproducibilidad en benchmarks de imagen biomédica.
- Comparación de arquitecturas de restauración: al ser una adaptación declarada de NAFNet, permite estudiar el efecto de variantes arquitectónicas (omisión de residual, desactivación de gating) sobre la calidad de traducción entre modalidades.
- Análisis de dominio fuera de distribución: con la advertencia de que las predicciones fuera del dataset liberado o con muestreo nativo distinto requieren validación separada, puede usarse para explorar la generalización del modelo a nuevas muestras.

## Benchmarks y rendimiento

Resultados sobre el split de test completo (945 campos), de la evaluación original del checkpoint seleccionado:

| Metrica | Valor |
|---|---:|
| PSNR numérico mIF | 29,548254 |
| SSIM numérico mIF (caja 11×11) | 0,854607 |
| LPIPS sobre pila de intensidad normalizada | 0,201648 |
| MAE numérico mIF | 0,018421 |

Los valores completos de validación, test y por canal están en `evaluation.json`. El LPIPS es una distancia operativa de características de imagen sobre la pila normalizada de tres canales, no una puntuación biológica o clínica validada de tinción. Las intensidades usan el códec uint8/255 liberado, sin calibración física de fluorescencia. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 17,1 M de parámetros en FP32, el modelo ocupa aproximadamente 68 MB en memoria, más el espacio para activaciones de un recorte de 256×256.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100 ni H100. Una RTX 4090 o similar está sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU con memoria compartida suficiente.
- Ejecución en CPU: sí, es el modo por defecto del cargador (`device="cpu"`).
- Opciones de despliegue: el repositorio incluye un cargador propio (`inference.py`, `predict.py`) y un `requirements.txt`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo de imagen.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de tinción virtual en la información proporcionada para establecer una comparativa cuantitativa. Como referencia arquitectónica, la comparación cualitativa sería:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NAFNet-HEMIT (este) | 17,1 M | recorte 256×256 px | MIT | Hugging Face |
| NAFNet original (paper) | no disponible | no aplica | no disponible | no disponible |
| Otros modelos de tinción virtual | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No tiene uso diagnóstico ni de gradación clínica establecido; está destinado exclusivamente a investigación en traducción de imagen.
- Es una adaptación declarada del benchmark, no un checkpoint del autor original ni una reproducción de los resultados del paper; los scores no deben compararse directamente con los del paper.
- Los splits son disjuntos por identidad de campo de autor, pero los mapeos paciente/lámina completa no están disponibles, por lo que no se certifica disjunción independiente a nivel de paciente.
- El modelo solo opera sobre recortes centrales fijos de 256×256 píxeles nativos; no reescala ni ajusta normalización de tinción, y el tamaño físico del píxel no está asegurado.
- Las predicciones fuera del dataset liberado o con muestreo nativo distinto requieren validación separada.
- La salida es una pila numérica de intensidades, no una imagen RGB de tejido; el orden de canales es DAPI/CD3/panCK y no debe permutarse.
- Las intensidades usan el códec uint8/255 sin calibración física de fluorescencia; el LPIPS no es una puntuación biológica validada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un modelo de imagen, el riesgo relevante es la generación de intensidades no fieles a la biología real.
- Licencia MIT para el código, con términos de terceros en `THIRD_PARTY_NOTICES.md`, `LICENSE` y `UPSTREAM_NOTICE.md`; el dataset HEMIT es CC BY 4.0 y requiere atribución.
- El repositorio no incluye imágenes de tejido fuente.

## Enlaces

- Hugging Face: https://huggingface.co/thomasdekerf/nafnet-hemit
- Benchmark de tinción virtual: https://thomasdekerf.github.io/virtual-staining-benchmark/
- Paper de la arquitectura original (Simple Baselines for Image Restoration): https://arxiv.org/abs/2204.04676
- Dataset HEMIT (Mendeley Data, DOI 10.17632/3gx53zm49d.1): https://data.mendeley.com/datasets/3gx53zm49d/1
