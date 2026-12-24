# sensein/allineate

## Resumen

Allineate es un conjunto de pesos ONNX publicados por Sensein para el proyecto del mismo nombre, un banco de trabajo que se ejecuta en el navegador y que permite anotar y segmentar volúmenes de microscopía *light-sheet* de cerebro humano procedentes del conjunto de datos DANDI 000108. El repositorio no contiene un único modelo, sino varias carpetas con exportaciones de diferentes ejecuciones de entrenamiento: dos recetas de una U-Net 3D de línea base (`unet3d-inlog`, `unet3d-a100pre`) y dos generaciones de detectores de núcleos entrenados exclusivamente con datos sintéticos (`synth-detect`, `synth-detect-v2`).

La relevancia del modelo radica en su formato y su destino de ejecución: los pesos se exportan a ONNX en precisión fp32 y fp16 con un grafo compatible con WebGPU (sin `ConvTranspose` 3D), de modo que el navegador los descarga, verifica su SHA-256 contra un registro y los ejecuta con ONNX Runtime Web sin necesidad de servidor. El repositorio ocupa aproximadamente 0,1 GB y el detector 3D de núcleos más pequeño documentado tiene 1,37 M de parámetros, mientras que el detector 2D tiene 0,48 M.

Se trata de un modelo de nicho, orientado a neurociencia y a segmentación de imágenes 3D, con métricas publicadas frente a etiquetas generadas por reglas (no frente a anotaciones humanas validadas), lo que conviene tener presente antes de reutilizarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (cabezas de tejido y de núcleos); variante de detectores de núcleos 3D con kernel 3D y 2D con kernel en el plano |
| Parametros totales | 1,37 M (`synth-det3d`); 0,48 M (`synth-det2d`); no disponible para `unet3d-inlog` y `unet3d-a100pre` |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen/volumen); entrada de referencia 16 x 128 x 128 vóxeles, con z, y, x múltiplos de 4, 8 y 8 en `synth-det3d` y múltiplos de 1, 8 y 8 en `synth-det2d` |
| Tipos de cuantizacion | fp32 y fp16 (exportaciones ONNX separadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 para los pesos (confirmada por los mantenedores, coincide con DANDI 000108); código del repositorio bajo Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` y `.fp16.onnx`) con fichero `SHA256SUMS` por carpeta y metadatos `.onnx.json` por modelo |

## Arquitectura y entrenamiento

Los modelos de segmentación son U-Net 3D con cabezas independientes para tejido y para núcleos. El detector de núcleos `synth-det3d` produce dos salidas, `nuclei_prob` (probabilidad de primer plano) y `nuclei_dist` (distancia al borde), que se decodifican con una watershed con semilla (umbral de primer plano 0,6 y de semilla 0,4). La variante `synth-det2d` aplica la misma red con kernels en el plano, procesa cada plano por separado (umbrales 0,6 y 0,7) y enlaza los planos mediante IoU. La entrada se normaliza con `log(I + 1)` y después con los percentiles de la propia vista, `(x - p01) / max(p99 - p01, 0.5)`.

Las dos recetas de línea base se entrenaron el 20 de diciembre de 2026 desde el commit `97c49d6` sobre una H100, con semilla 12 y 3000 pasos, una con intensidades en unidades logarítmicas (`unet3d-inlog`, hash de configuración `e11b00df5e04`) y otra con unidades normalizadas por adquisición (`unet3d-a100pre`, hash `bc6ab0a1ea05`). Los detectores sintéticos se entrenaron con 6000 pasos por modelo sobre volúmenes generados con un generador estilo AnyStar y priors de tinción y nivel medidos en el split de entrenamiento; `synth-detect` parte del commit `2a1b0dc` y `synth-detect-v2` del commit `2e9fd9f` (issue 157), con 6000 pasos de 16 volúmenes cada uno en una GPU. La paridad entre PyTorch y ONNX se verificó con tolerancia 1e-2 en fp32 y 3e-2 en fp16, y los ficheros exportados se limpiaron de cadenas de documentación y rutas absolutas sin alterar las salidas.

## Capacidades

- Segmentación semántica de tejido en volúmenes de microscopía *light-sheet* de cerebro humano (métrica Dice de tejido de 0,893 a 0,936 según ejecución y partición).
- Detección y segmentación de instancias de núcleos, con salida de probabilidad de primer plano y mapa de distancia al borde para watershed con semilla.
- Procesamiento 3D completo o plano a plano con enlace por IoU entre planos.
- Ejecución íntegra en el navegador mediante ONNX Runtime Web y WebGPU, con verificación de integridad SHA-256 contra un registro de modelos.
- Exportación en fp32 y fp16 para reducir el tamaño de descarga y el consumo de memoria.
- Reutilización como soporte de un flujo de anotación asistida en el banco de trabajo allineate sobre el conjunto DANDI 000108.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni procesamiento de lenguaje.

## Casos de uso

- Anotación asistida de grandes volúmenes de cerebro en el navegador: el banco de trabajo descarga el ONNX, comprueba el SHA-256 y segmenta tejido y núcleos localmente, de modo que el investigador puede revisar y corregir máscaras sin enviar los datos a un servidor.
- Cribado exploratorio de cortes de microscopía *light-sheet*: la U-Net 3D clasifica tejido frente a fondo en volúmenes de 16 x 128 x 128 vóxeles, lo que permite priorizar regiones de interés antes de un análisis más costoso.
- Recuento y localización de núcleos en pilas 3D: `synth-det3d` con watershed con semilla proporciona instancias de núcleos, útil para métricas de densidad celular por región en estudios de atlas.
- Pipeline de extracción en cliente para visores web científicos: al estar exportado con grafo compatible con WebGPU y sin `ConvTranspose` 3D, el modelo se integra en aplicaciones que ya usan ONNX Runtime Web para inferencia interactiva.
- Validación de generadores de datos sintéticos: el generador estilo AnyStar con priors de tinción se calibra frente a los volúmenes reales comparando el rendimiento de los detectores entrenados solo con sintético sobre datos reales (F1 de instancia de 0,45 a 0,54 en volúmenes sintéticos retenidos).
- Control de calidad y reproducibilidad de pipelines: la fijación por commit (`/resolve/<commit>/...`) y los ficheros `SHA256SUMS` permiten auditar exactamente qué pesos se ejecutaron en cada análisis de neurociencia.
- Prototipado de segmentación 2D más ligera: `synth-det2d` con 0,48 M de parámetros sirve para entornos con menos memoria o para previsualización rápida plano a plano.

## Benchmarks y rendimiento

Métricas sobre datos retenidos (sujeto retenido / losa retenida) publicadas por el autor para las dos recetas de línea base:

| Ejecucion | Tissue Dice | Nuclei Dice | Instance F1 | `cls` balanced accuracy |
|---|---|---|---|---|
| `unet3d-inlog` (card) | 0,897 / 0,931 | 0,550 / 0,515 | 0,352 / 0,255 | 0,252 / 0,361 |
| `unet3d-inlog` (ficheros publicados) | 0,893 / 0,931 | 0,550 / 0,519 | 0,340 / 0,254 | 0,286 / 0,340 |
| `unet3d-a100pre` (card) | 0,917 / 0,936 | 0,519 / 0,477 | 0,276 / 0,189 | 0,306 / 0,327 |
| `unet3d-a100pre` (ficheros publicados) | 0,914 / 0,936 | 0,519 / 0,479 | 0,268 / 0,185 | 0,306 / 0,442 |

Para `synth-detect`, el F1 de instancia a IoU 0,5 en volúmenes sintéticos retenidos es de aproximadamente 0,45 a 0,54 para el mejor detector por caso. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K y similares) porque el modelo no es de lenguaje; las métricas anteriores miden la concordancia con etiquetas generadas por reglas, no una exactitud validada contra anotación humana.

## Requisitos de hardware

- Inferencia en cliente: el modelo está pensado para ejecutarse en navegador con ONNX Runtime Web y WebGPU; no se han publicado estimaciones de VRAM para las exportaciones fp32 y fp16.
- El tamaño del repositorio completo es de aproximadamente 0,1 GB, por lo que el peso de descarga es reducido para cualquiera de las exportaciones individuales.
- Los modelos más pequeños (`synth-det2d`, 0,48 M de parámetros; `synth-det3d`, 1,37 M) son aptos para GPU de gama de consumo y, en el caso del 2D, potencialmente para ejecución en CPU.
- No hay datos publicados de GPUs recomendadas (A100, H100, RTX 4090) ni de latencia o throughput para las exportaciones ONNX.
- El entrenamiento documentado se realizó en una H100 (3000 pasos para las recetas base y 6000 pasos para los detectores sintéticos).
- Opciones de despliegue previstas: ONNX Runtime Web en navegador; para otros entornos las exportaciones ONNX permiten usar ONNX Runtime en servidor, aunque el autor no documenta integraciones con vLLM, TGI, llama.cpp ni Ollama (no aplican a un modelo de imagen).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Metricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| allineate (`synth-det3d`) | 1,37 M | Volumen 16 x 128 x 128, múltiplos de 4, 8, 8 | Instance F1 ~0,45-0,54 en volúmenes sintéticos retenidos | CC-BY-4.0 (pesos), Apache 2.0 (código) | Hugging Face, 0 descargas |
| allineate (`synth-det2d`) | 0,48 M | Plano con múltiplos de 1, 8, 8 | Instance F1 ~0,45-0,54 (mejor detector por caso) | CC-BY-4.0 (pesos), Apache 2.0 (código) | Hugging Face, 0 descargas |
| allineate `unet3d-inlog` / `a100pre` | no disponible | Volumen 16 x 128 x 128 | Tissue Dice hasta 0,936; Nuclei Dice 0,519-0,550; Instance F1 0,185-0,340 | CC-BY-4.0 (pesos) | Hugging Face |
| Baseline de `unet3d_baseline.md` (mismo proyecto) | no disponible | idem | Tissue Dice 0,897/0,931 y 0,917/0,936 según receta | CC-BY-4.0 | Documentación en GitHub |
| Alternativas de segmentación 3D de núcleos (Cellpose 3D, StarDist 3D, AnyStar) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se han incluido valores de modelos externos porque la información disponible no proporciona datos verificables de sus especificaciones o métricas en este contexto.

## Limitaciones y advertencias

- Los modelos se entrenaron con etiquetas débiles generadas por programa; la concordancia con esas etiquetas mide consistencia, no exactitud frente a anotación humana.
- Las métricas de `cls` (balanced accuracy entre 0,252 y 0,442) son sensibles a la semilla y bajas en términos absolutos; no deben interpretarse como fiabilidad de clasificación.
- El detector de núcleos entrenado solo con datos sintéticos no se ha validado contra verdad de referencia humana; su rendimiento real sobre DANDI 000108 está sin cuantificar con etiquetas manuales.
- La documentación de `synth-detect-v2` está marcada como experimental en el registro del navegador, y `synth-detect` está declarado como superado por `synth-detect-v2`.
- Los metadatos internos de los ficheros ONNX siguen indicando licencia "proposed"; el README del repositorio prevalece y fija CC-BY-4.0, pero conviene comprobarlo antes de redistribuir.
- La normalización de entrada depende de los percentiles p01 y p99 calculados por vista o por tesela, por lo que un preprocesado distinto degradará los resultados.
- Se exige fijar enlaces a un commit concreto (`/resolve/<commit>/...`) y verificar el SHA-256; enlazar a `main` puede romper la reproducibilidad.
- El entrenamiento en GPU no es reproducible bit a bit: las exportaciones publicadas sustituyen a las originales de la model card con nuevos hashes.
- No hay restricciones de uso comercial indicadas en la licencia CC-BY-4.0, pero sí obligación de atribución y de indicar cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sensein/allineate
- Repositorio del proyecto: https://github.com/sensein/allineate
- Model card de la línea base U-Net 3D: https://github.com/sensein/allineate/blob/main/docs/models/cards/unet3d_baseline.md
- Model card de los detectores sintéticos v2: https://github.com/sensein/allineate/blob/main/docs/models/cards/synth_detect.md
- Nota de diseño de `synth-detect`: https://github.com/sensein/allineate/blob/main/docs/models/SYNTH-DETECT.md
- Conjunto de datos DANDI 000108: https://dandiarchive.org/dandiset/000108
- Commit de entrenamiento de la línea base: https://github.com/sensein/allineate/commit/97c49d6
- Commit de `synth-detect`: https://github.com/sensein/allineate/commit/2a1b0dc
- Commit de `synth-detect-v2`: https://github.com/sensein/allineate/commit/2e9fd9f
- Issue 157 del repositorio: https://github.com/sensein/allineate/issues/157
