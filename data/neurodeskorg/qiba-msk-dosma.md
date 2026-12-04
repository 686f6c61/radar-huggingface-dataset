# neurodeskorg/qiba-msk-dosma

## Resumen

QIBA MSK DOSMA `goyal_sagittal` es un modelo de segmentación de rodilla por resonancia magnética (MRI), exportado a formato ONNX por el proyecto Neurodesk a partir del modelo original de DOSMA. No es un modelo de lenguaje: es una red U-Net 2D que opera sobre cortes sagitales individuales de un volumen 3D y produce una máscara multiclase con diez tejidos anatómicos de la rodilla (cartílago patelar, femoral, tibial, meniscos, fémur, tibia y rótula, entre otros). Su propósito es la cuantificación morfológica y de composición en imagen musculoesquelética, dentro del flujo de trabajo QIBA (Quantitative Imaging Biomarkers Alliance).

La relevancia de esta publicación es de ingeniería más que de investigación: el modelo original vive dentro del framework Python DOSMA, y esta exportación lo empaqueta para inferencia en CPU pura mediante el runtime Rust `tract-onnx`, integrado en la aplicación PRIDE de Neurodesk. De este modo, la segmentación puede ejecutarse en entornos sin GPU y sin dependencias de TensorFlow, algo útil para pipelines de neuroimagen reproducibles y contenedores ligeros.

El artefacto pesa unos 0,3 GB y contiene un único fichero ONNX de 339 MB. La model card documenta con detalle los checksums, la procedencia upstream y, de forma poco habitual, verificaciones de paridad numérica tanto frente a Keras como frente a la implementación Python de DOSMA sobre un dataset clínico público. No se trata de un modelo generativo y no dispone de parámetros lingüísticos, contexto conversacional ni capacidades de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 2D (clase `StanfordQDessBoneUNet2DSagittal` de DOSMA), exportada a ONNX opset 13 |
| Parametros totales | no disponible (el artefacto ONNX ocupa 339.055.348 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija `(1, 1, 512, 512)`) |
| Tipos de cuantizacion | no disponible (el fichero publicado es float32) |
| Idiomas soportados | no aplica (modelo de imagen médica) |
| Licencia | GPL-3.0-only, heredada de DOSMA |
| Formato de pesos | ONNX (`goyal_sagittal.onnx`); los pesos originales upstream son Keras HDF5 (`sagittal_best_model.h5`) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 2D que procesa cortes sagitales de 512×512 píxeles en un único canal de entrada. El pipeline canónico de DOSMA redimensiona con interpolación bicúbica (`order=3`, `mode="reflect"`) y aplica un blanqueado del volumen 3D completo mediante `(x - mean) / (std + 1e-8)` antes de la inferencia. La salida es un tensor `(1, 10, 512, 512)` de probabilidades softmax con diez clases: fondo, cartílago patelar (PC), femoral (FC), medial tibial (MTC), lateral tibial (LTC), menisco medial, menisco lateral, fémur, tibia y rótula. Tras el softmax se aplica un filtrado por componente conexo 3D de tamaño 6 por tejido (`scipy.ndimage.label`), lo que elimina islas espurias en la máscara final.

Los detalles de entrenamiento no están documentados en la model card: no se indica el número de volúmenes, la composición del dataset, ni si hubo aumento de datos o ajuste fino. La procedencia se remonta al framework DOSMA de Stanford (`ad12/DOSMA`, rama `bone_seg` del fork `gattia/DOSMA`, commit `e4ea96a9`) y a los pesos Keras publicados en `aagatti/dosma_bones` (`sagittal_best_model.h5`). La exportación se realizó con TensorFlow 2.15.1 y `tf2onnx` 1.16.1.

El aspecto técnico más destacable es la verificación de paridad: frente a Keras, la diferencia absoluta media es de 4,0e-08 y la máxima de 1,67e-04, con coincidencia de `argmax` del 100 %. Frente a la implementación Python de DOSMA sobre el sujeto 01 del dataset público pyKNEEr (imágenes DESS 512×512×80, 0,3125×0,3125×1,5 mm, más CubeQuant T1rho), el Dice de cartílago es 1,0 en los cuatro compartimentos y coinciden exactamente 125.915 vóxeles de cartílago.

## Capacidades

- Segmentación multiclase de diez estructuras anatómicas de la rodilla en cortes sagitales de MRI.
- Segmentación de cartílago en cuatro compartimentos (patelar, femoral, medial tibial y lateral tibial) con resolución de vóxel.
- Segmentación de meniscos medial y lateral, fémur, tibia y rótula.
- Procesamiento por cortes 2D con agregación volumétrica posterior y filtrado de componentes conexos.
- Inferencia en CPU pura mediante `tract-onnx`, sin GPU ni TensorFlow en tiempo de ejecución.
- Entrada de imagen de tamaño fijo 512×512; no admite otras resoluciones sin remuestreo previo.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión general ni audio.

## Casos de uso

- Cuantificación de cartílago en estudios de artrosis: el modelo genera máscaras por compartimento que permiten calcular volumen y grosor del cartílago, biomarcadores QIBA útiles para monitorizar progresión de la enfermedad.
- Análisis de composición con T1rho: al combinarse con mapas CubeQuant T1rho (1, 10, 30 y 60 ms), las máscaras permiten extraer valores de relajación por región, un biomarcador sensible a la degeneración temprana de la matriz cartilaginosa.
- Segmentación de meniscos en estudios de lesión: la clasificación independiente de menisco medial y lateral facilita la medición de extrusión y morfología meniscal.
- Investigación multicéntrica reproducible: al ejecutarse en CPU con un runtime Rust y checksums verificados, encaja en contenedores Neurodesk y en pipelines de análisis por lotes sin dependencias pesadas.
- Docencia y validación de pipelines: el dataset de paridad pyKNEEr permite reproducir la segmentación de referencia y comparar implementaciones alternativas.
- Preprocesado para modelos posteriores: las máscaras tisulares sirven como entrada para registro, análisis de forma o modelos de clasificación de severidad de artrosis.
- Despliegue en entornos clínicos sin GPU: la inferencia CPU pura permite integrar la segmentación en estaciones de trabajo hospitalarias modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de paridad de implementación, no de rendimiento clínico general:

| Verificacion | Metrica | Valor |
|---|---|---|
| Keras vs. ONNXRuntime | Diferencia absoluta media | 4,00238e-08 |
| Keras vs. ONNXRuntime | Diferencia absoluta máxima | 1,67489e-04 |
| Keras vs. ONNXRuntime | Coincidencia de `argmax` | 1,000000 (100 %) |
| DOSMA Python vs. `tract-onnx` (pyKNEEr, sujeto 01) | Dice mínimo de cartílago | 1,0 |
| DOSMA Python vs. `tract-onnx` (pyKNEEr, sujeto 01) | Dice global de cartílago | 1,0 |
| DOSMA Python vs. `tract-onnx` (pyKNEEr, sujeto 01) | Vóxeles de cartílago coincidentes | 125.915 / 125.915 |

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para inferencia en CPU.
- RAM estimada: el fichero ONNX ocupa 339 MB, por lo que se recomienda al menos 2-4 GB de RAM libre para cargar el modelo y procesar volúmenes de 512×512×80.
- GPU: no necesaria. El runtime `tract-onnx` es CPU puro; no se documenta soporte CUDA.
- GPU de consumo: irrelevante para este artefacto; si se quisiera usar el modelo Keras original, cabría en cualquier GPU con 4 GB o más, pero no es el objetivo de esta exportación.
- Despliegue: `tract-onnx` (Rust), integrado en Neurodesk PRIDE (`apps/qiba-msk`). También puede ejecutarse con ONNXRuntime estándar, ya que el fichero es ONNX opset 13.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QIBA MSK DOSMA `goyal_sagittal` (este) | U-Net 2D ONNX | 512×512×1 | 10 clases tisulares | GPL-3.0-only | Hugging Face, 0 descargas |
| DOSMA `goyal_sagittal` original | U-Net 2D Keras | 512×512×1 | 10 clases tisulares | GPL-3.0-only | GitHub (`gattia/DOSMA`) y HF (`aagatti/dosma_bones`) |
| Otros modelos de segmentación de rodilla | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación significativa es con el modelo Keras original del que deriva: comparten arquitectura y pesos, y difieren únicamente en el formato y el runtime de inferencia. No se dispone de información sobre modelos alternativos de segmentación de cartílago de rodilla en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de propósito muy específico: solo segmenta rodilla en cortes sagitales de MRI con la orientación canónica de DOSMA (`SI`, `AP`, `LR`); no es un modelo de lenguaje ni un modelo de visión general.
- Entrada de resolución fija 512×512: imágenes de otra resolución deben remuestrearse, lo que puede alterar la precisión.
- Dependencia de la normalización: el blanqueado `(x - mean) / (std + 1e-8)` se calcula sobre el volumen 3D completo, de modo que el resultado puede variar si se procesan cortes aislados.
- Licencia GPL-3.0-only: el uso comercial implica obligaciones de copyleft; cualquier distribución de software que lo integre debe liberarse bajo GPL-3.0 o compatible.
- Sin datos de entrenamiento documentados: no se conoce la distribución del dataset ni el sesgo demográfico, por lo que la generalización a poblaciones distintas no está garantizada.
- Riesgo de error en tejidos pequeños: meniscos y cartílago patelar son estructuras de pocos vóxeles; el filtrado de componentes conexos puede eliminar regiones legítimamente pequeñas.
- No es un dispositivo médico: no se documenta validación regulatoria ni uso diagnóstico; debe emplearse solo en investigación o como apoyo, nunca como sustituto del criterio clínico.
- Descargas y likes nulos en Hugging Face: no hay evidencia de adopción ni de validación independiente por terceros.
- Repositorio pequeño (0,3 GB) con un único artefacto: no incluye código de inferencia propio más allá del script de exportación referenciado.

## Enlaces

- Hugging Face: https://huggingface.co/neurodeskorg/qiba-msk-dosma
- Framework DOSMA upstream: https://github.com/ad12/DOSMA
- Fork con la clase del modelo (rama `bone_seg`): https://github.com/gattia/DOSMA/tree/e4ea96a991a95ac0178a6a2073b46e07aa5c3ee0
- Pesos Keras originales: https://huggingface.co/aagatti/dosma_bones/tree/ff5e0b5d1bf8b850ee6258210e05418889d7133f
- Dataset de paridad pyKNEEr: https://doi.org/10.5281/zenodo.3820248
- Proyecto Neurodesk: https://www.neurodesk.org/
