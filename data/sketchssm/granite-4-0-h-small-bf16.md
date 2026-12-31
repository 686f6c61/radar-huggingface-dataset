# SketchSSM/granite-4.0-h-small-BF16

## Resumen

SketchSSM/granite-4.0-h-small-BF16 no es un modelo de lenguaje en sentido estricto, sino un fichero de calibración portable (`calibration.pt`) para el modelo `ibm-granite/granite-4.0-h-small` de IBM, publicado por el usuario SketchSSM. Contiene la base de sketches compartida por grupo y las puntuaciones de asignación Full-Gram necesarias para derivar, en tiempo de carga, las tablas de rango por cabeza y los frames ordenados de las capas recurrentes Mamba-2 del modelo base.

El artefacto se genera con el pipeline público del repositorio SketchSSM (release 0.1.15) y está pensado para usarse junto con el soporte `--sketchssm` de vLLM, que asigna los rangos al cargar el modelo. Su relevancia radica en que permite aplicar compresión por sketches a las capas SSM del Granite 4.0 H Small sin recalibrar, siempre que se utilicen exactamente los pesos BF16 de la revisión indicada.

El fichero pesa 3.524.037 bytes, no contiene pesos del modelo y se distribuye bajo licencia Apache 2.0, heredando además las obligaciones de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fichero de calibracion para modelo hibrido con capas recurrentes Mamba-2 (state-space model) |
| Parametros totales | No aplica (el fichero no contiene pesos; 3.524.037 bytes de calibracion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Calibrado especificamente con pesos BF16 del modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (mas la licencia del modelo base) |
| Formato de pesos | `calibration.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`) y `manifest.json` con SHA-256 |

## Arquitectura y entrenamiento

El fichero de calibración describe las 36 capas recurrentes del modelo base (capas 0-4, 6-14, 16-24, 26-34 y 36-39), con 128 cabezas de estado por capa, dimensión de clave K=128 y dimensión de valor V=64, un grupo de base por capa, ventana W=16, sin factor de borrado y con un tope de rango de asignación de 42. La base `omega` se almacena en float32 con forma (36, 1, 63, 128).

Los datos se recogieron con los pesos BF16 de `ibm-granite/granite-4.0-h-small` en la revisión `b8c0982bab7fde4eb48110f5a069527c008fab39`. La base y las puntuaciones de asignación dependen de los pesos, por lo que el fichero solo es válido con esa revisión y precisión; para otro checkpoint o precisión hay que recalibrar. El pipeline de producción (`calibrate`, `package`, `manifest`) re-asigna cada rango medio configurado y falla si alguna tabla no coincide con la del bundle.

## Capacidades

- Proporciona la base de sketches compartida por grupo y las puntuaciones de asignación Full-Gram para derivar tablas de rango por cabeza y frames ordenados.
- Permite exportar frames para cualquier rango medio solicitado mediante el paquete SketchSSM.
- Se integra con vLLM mediante los flags `--sketchssm`, `--sketchssm-mean-rank` y `--mamba-ssm-cache-dtype`.
- Incluye `manifest.json` con los hashes SHA-256 de `calibration.pt` y de los resultados verificados.
- No realiza generación de texto, razonamiento, código, visión ni tool calling por sí mismo: esas capacidades pertenecen al modelo base.

## Casos de uso

- Despliegue comprimido de Granite 4.0 H Small en vLLM: servir el modelo base con `--sketchssm SketchSSM/granite-4.0-h-small-BF16 --sketchssm-mean-rank 8` para reducir el coste de las capas recurrentes Mamba-2 manteniendo los pesos BF16 originales.
- Ajuste del compromiso memoria/calidad en producción: seleccionar un rango medio (2, 4, 8 o 16) según el presupuesto de VRAM del servidor, sabiendo que a rango 2 todas las cabezas son sketch (4608) y a rango 16 quedan 845 cabezas densas y 3763 sketch.
- Exportación offline de frames: generar `frames.pt` con `python -m sketchssm.calibration export --calibration calibration/calibration.pt --mean-rank 8 --out frames.pt` para pipelines que no usan el soporte nativo de vLLM.
- Verificación de integridad en CI: comprobar el SHA-256 de `calibration.pt` contra `manifest.json` antes de desplegar para garantizar que la calibración corresponde a la revisión esperada del modelo base.
- Reproducibilidad de experimentos: recalibrar con el mismo `collect.yaml` y la release 0.1.15 de SketchSSM para reproducir las tablas verificadas de rangos medios 2, 4, 8 y 16.
- Evaluación de métodos de compresión SSM: usar este bundle como referencia pública para comparar la degradación de calidad de SketchSSM frente a otras técnicas de reducción de estado en modelos Mamba-2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El fichero solo documenta tablas verificadas de asignación de rangos medios:

| Rango medio | Cabezas densas | Cabezas sketch |
|---|---|---|
| 2 | 0 | 4608 |
| 4 | 8 | 4600 |
| 8 | 156 | 4452 |
| 16 | 845 | 3763 |

## Requisitos de hardware

- El fichero de calibración ocupa 3,52 MB y se carga en CPU o GPU sin requisitos relevantes por sí mismo.
- Los requisitos reales los impone el modelo base `ibm-granite/granite-4.0-h-small` en BF16, no disponible en la información proporcionada.
- Despliegue recomendado con vLLM y soporte SketchSSM (`--sketchssm`), con caché SSM en float32 (`--mamba-ssm-cache-dtype float32`).
- Alternativa offline mediante el paquete SketchSSM para exportar frames y cargarlos en otros runtimes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | SketchSSM/granite-4.0-h-small-BF16 | ibm-granite/granite-4.0-h-small | Otros bundles de calibración SketchSSM |
|---|---|---|---|
| Tipo | Fichero de calibración (sin pesos) | Modelo de lenguaje híbrido Mamba-2 | Ficheros de calibración para otros modelos |
| Tamaño | 3,52 MB | No disponible | No disponible |
| Licencia | Apache 2.0 | No disponible | Apache 2.0 (repo SketchSSM) |
| Uso principal | Compresión por sketches en vLLM | Inferencia de texto | Compresión por sketches |
| Dependencia de revisión | Sí (`b8c0982bab7fde4eb48110f5a069527c008fab39`) | No aplica | Sí, por checkpoint |

## Limitaciones y advertencias

- No es un modelo desplegable por sí solo: no contiene pesos y no puede generar texto.
- La calibración depende de la revisión exacta y de la precisión BF16; con otro checkpoint o cuantización los resultados no son válidos y hay que recalibrar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- La licencia Apache 2.0 del fichero no exime de cumplir la licencia del modelo base, del que deriva.
- No se dispone de información sobre idiomas, contexto ni rendimiento del modelo base en esta ficha.
- Riesgo de alucinación y sesgos: no aplica al fichero de calibración; corresponden al modelo base y no están documentados aquí.

## Enlaces

- Hugging Face: https://huggingface.co/SketchSSM/granite-4.0-h-small-BF16
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-small
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guía de calibración: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
