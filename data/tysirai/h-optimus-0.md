# tysirai/H-optimus-0

## Resumen

H-optimus-0 es un codificador visual (encoder) de propósito específico para patología digital: genera embeddings de 1536 dimensiones a partir de parches de biopsia teñidos con hematoxilina y eosina (H&E). Lo desarrolla Bioptimus y la ficha que nos ocupa, `tysirai/H-optimus-0`, es un envoltorio alojado en el Hub de TysirAI que no copia los pesos, sino que los carga en tiempo de ejecución desde el repositorio original `bioptimus/H-optimus-0` en un commit fijado (`c0891d98`) y verifica su SHA-256.

La arquitectura subyacente es un ViT-g/14 con 4 tokens de registro y aproximadamente 1.100 millones de parámetros, entrenado sobre datos no divulgados. La entrada esperada son parches de 224 x 224 píxeles a 0,5 micrómetros por píxel, normalizados con la media y desviación típica indicadas en el README original; otras resoluciones se redimensionan de forma bilineal y se recortan al centro.

Es relevante ahora porque los modelos de fundación específicos de dominio están desplazando a los backbones genéricos de visión en pipelines histopatológicos: un encoder de este tamaño que produce representaciones directamente utilizables por una sonda lineal (linear probe) reduce el coste de anotación y permite reutilizar un solo backbone para múltiples tareas de clasificación y recuperación. La licencia Apache-2.0 en código y pesos, aunque el conjunto de entrenamiento no se divulga, facilita la experimentación académica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-g/14 con 4 tokens de registro (vision transformer) |
| Parametros totales | Aproximadamente 1.100 millones (1,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de 224 x 224 píxeles a 0,5 µm/píxel (parche H&E) |
| Tipos de cuantizacion | No disponible (el envoltorio ejecuta float32 con autocast a float16) |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | `pytorch_model.bin` (repo original); el envoltorio publica `safetensors` y carga los pesos externos en tiempo de ejecucion |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de configuración ViT-g/14 (tamaño "giant", parche de 14 píxeles) con 4 tokens de registro añadidos a la secuencia, que suman unos 1.100 millones de parámetros. La interfaz expuesta por el envoltorio devuelve el token de clase, un vector de 1536 valores por imagen, tal y como describe el README de `bioptimus/H-optimus-0`. La entrada son parches H&E de 224 x 224 a 0,5 µm/píxel; cualquier otra resolución se redimensiona de forma bilineal y se recorta al centro a 224, sin que el README original especifique el factor de redimensionado que debe aplicarse antes.

No se han divulgado los datos de entrenamiento (el campo `training_data` aparece como `undisclosed` en la model card), por lo que no hay información verificable sobre número de tokens, composición del corpus, uso de datos de patología pública o privada, ni sobre fases de ajuste (RLHF, DPO u otras). Tampoco se documenta en la información disponible si se empleó aprendizaje contrastivo, auto-supervisión tipo DINO o preentrenamiento supervisado. El detalle de la implementación de referencia está en el repositorio de código de Bioptimus y en el repositorio de pesos original.

El envoltorio de TysirAI añade una capa de orquestación: declara un grafo con un nodo de entrada `images`, un nodo `enc` que ejecuta el encoder bajo `torch.autocast` en float16 manteniendo los pesos en float32, y una salida `features` de forma `Tensor(B, F)`. Una sonda lineal (`probe/1`) puede añadirse al encoder para obtener un clasificador. Los pesos no se distribuyen con el envoltorio: se cargan desde `bioptimus/H-optimus-0` en el commit `c0891d98f28e4c6554bae192a6ddd71751e0c03b`, que es un repositorio restringido (gated) y exige aceptar sus términos y disponer de un token de Hugging Face.

## Capacidades

- Extracción de características visuales de parches histopatológicos teñidos con H&E: devuelve un vector de 1536 dimensiones por parche (token de clase).
- Generación de embeddings listos para sonda lineal supervisada (clasificación de tejido, subtipos tumorales o detección de estructuras) mediante la receta `probe/1`.
- Recuperación por similitud: los embeddings permiten búsqueda de vecinos más cercanos entre parches de un mismo estudio o entre estudios.
- Procesamiento por lotes: la salida tiene forma `Tensor(B, F)`, con B parches en el lote y F = 1536 características.
- Robustez a entradas de tamaños distintos: las imágenes que no son de 224 x 224 se redimensionan de forma bilineal y se recortan al centro.
- Inferencia en float32 con autocast a float16 en GPU; el nodo `enc` puede fijarse a float32 para ejecutar sin autocast.
- Sin capacidades de texto, visión general fuera de histopatología, tool calling, agentes, audio ni razonamiento multi-paso: es exclusivamente un encoder de imágenes.
- Fidelidad numérica documentada frente a la implementación original de timm (`hf-hub:bioptimus/H-optimus-0`): diferencia de 0.0e+00 en float32 y 3.0e-03 en float16 sobre 8 parches sintéticos de 224 x 224; tolerancia de comparación de 0,05 en float16 para otras GPU.

## Casos de uso

- Clasificación de parches histopatológicos con sonda lineal: se extraen los embeddings de 1536 dimensiones con el encoder y se entrena un clasificador ligero (regresión logística o MLP) sobre ellos. Es adecuado porque el modelo está diseñado como backbone congelado y la receta `probe/1` cubre exactamente ese flujo.
- Recuperación de casos similares en un archivo de biopsias: se indexan los vectores de 1536 dimensiones en un motor de búsqueda vectorial y se consultan por similitud coseno para localizar parches morfológicamente parecidos. El tamaño de 1,1 B parámetros y la salida compacta hacen viable indexar cientos de miles de parches.
- Control de calidad del pipeline de digitalización: embeddings de parches de cristal, tejido dañado o artefactos permiten entrenar un detector de artefactos preanalíticos antes de pasar al patólogo.
- Agrupamiento morfológico no supervisado (clustering) para descubrimiento de patrones: los embeddings se agrupan con k-means o UMAP para explorar heterogeneidad tisular sin etiquetas, aprovechando que los datos de entrenamiento no requieren anotación específica del caso.
- Triaje de láminas completas: se procesa una lámina en miles de parches de 224 x 224, se agregan los embeddings por región y se priorizan las áreas de interés para revisión humana en estudios con gran volumen.
- Desarrollo de tareas con aprendizaje débil: combinando los embeddings con etiquetas a nivel de paciente o de lámina se entrenan modelos de tipo multiple instance learning sin necesidad de segmentación fina.
- Evaluación de dominio: comparar la distribución de embeddings de un nuevo escáner o laboratorio frente a la de referencia para detectar derivas antes de reutilizar modelos entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de `tysirai/H-optimus-0` no incluye métricas sobre conjuntos externos (ni exactitud en clasificación de parches, ni AUC, ni resultados de tipo retrieval) y el README original tampoco se cita con cifras en la información disponible.

Lo único documentado es la fidelidad numérica frente a la implementación original:

| Prueba | Condicion | Diferencia maxima | Tolerancia |
|---|---|---|---|
| Fidelidad de `features` | float32, 8 parches 224 x 224 sinteticos | 0.0e+00 | atol 0.05, rtol 0 |
| Fidelidad de `features` | float16, 8 parches 224 x 224 sinteticos | 3.0e-03 | atol 0.05, rtol 0 |
| Fidelidad de `features` | float16 en otras GPU | no disponible | atol 0.05, rtol 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,1 B parámetros en float32, los pesos ocupan unos 4,4 GB; en float16 (autocast recomendado sobre pesos en float32) el peso de la ejecución en memoria ronda los 6-8 GB sumando activaciones de los parches, aunque no hay cifras oficiales publicadas en la información disponible.
- GPU recomendadas: el modelo está pensado para GPU. No se publican pruebas por modelo; por tamaño, encaja sin problemas en tarjetas de 24 GB como RTX 4090 o L40S, y humildemente en A10G o A100/H100 para lotes grandes y mayor throughput.
- Cabe en GPU de consumo: sí, la clase de parámetros (1,1 B) entra en RTX 4080/4090 (16-24 GB) y previsiblemente en tarjetas de 12-16 GB con lotes pequeños, sin datos de throughput oficiales.
- Opciones de despliegue: el envoltorio se usa con la librería `tysirai` (`tysirai.load("hf://tysirai/H-optimus-0@v1")`); la implementación de referencia es timm con `hf-hub:bioptimus/H-optimus-0`. Para el formato `pytorch_model.bin` de PyTorch se puede usar el propio repo o servidores de inferencia compatibles con PyTorch; no se documenta exportación a GGUF, ONNX ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card advierte de que en CPU el autocast a float16 resultó unas diez veces más lento que float32 (medido con timm ViT-B/16 y torch 2.15) y que los kernels de precisión reducida de PyTorch en CPU provocaron instrucciones ilegales en algunas CPU (issue #403); en CPU hay que fijar el nodo `enc` a float32.
- Requisito adicional: el repositorio de pesos `bioptimus/H-optimus-0` está restringido, por lo que el despliegue exige aceptar los términos en el Hub y configurar un token de Hugging Face.

## Comparativa con modelos similares

No se dispone en la información proporcionada de métricas para comparar con otros encoders histopatológicos; la tabla recoge únicamente dimensiones verificables de la ficha y marca como no disponible lo que no se puede contrastar.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/H-optimus-0 (sobre bioptimus/H-optimus-0) | 1,1 B | Parche de imagen 224 x 224 a 0,5 µm/píxel, salida 1536 | No disponible | Apache-2.0 (codigo y pesos); datos no divulgados | Envoltorio publico con pesos externos restringidos (gated) |
| Otros encoders de patologia de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |
| Encoders genericos de vision (ViT-B/16 como referencia citada en la card) | No disponible | No disponible | No disponible | No disponible | Disponible en timm; se cita solo como comparativa de velocidad en CPU |

## Limitaciones y advertencias

- Uso exclusivo de investigación: la propia ficha indica "research use only; not for diagnosis"; no debe emplearse para diagnóstico clínico ni como dispositivo médico.
- Sesgos desconocidos: al no divulgase los datos de entrenamiento, no se puede evaluar la cobertura demográfica, de escáneres, de tinciones ni de tipos de tejido; la generalización a dominios no vistos es una incógnita.
- Riesgo de error en la tarea: como cualquier representación intermedia, los embeddings pueden separar mal fenotipos raros o mal representados en el corpus de entrenamiento; cualquier reutilización en producción requiere validación local.
- Dependencia de la normalización: la entrada debe normalizarse con la media y desviación típica del README original; el redimensionado de entradas distintas de 224 se hace por nosotros y el README no detalla el factor previo, lo que puede introducir deriva si el pipeline del usuario difiere.
- Restricción de acceso a pesos: el repositorio original está gated y hay que aceptar términos y autenticar con un token; sin ello el envoltorio no puede cargar los pesos y el SHA-256 de verificación no se comprobará.
- Numérica dependiente de la precisión: en float16 hay tolerancia de 0,05 en otras GPU; para uso sensible a precisión hay que fijar `enc` a float32.
- CPU inadmisible para producción: el autocast a float16 en CPU es mucho más lento que float32 y puede provocar fallos por instrucciones ilegales en algunos procesadores; en CPU, usar float32.
- Licencia: Apache-2.0 permite uso comercial de código y pesos según la ficha, pero los datos de entrenamiento no se divulgan, lo que impide verificar las condiciones reales de entrenamiento y puede exigir revisión jurídica antes del uso comercial.
- La ficha no documenta pipeline, idiomas ni benchmarks, y el tamaño del repo publica 0,0 GB porque los pesos se cargan externamente; cualquier auditoría debe revisar el commit `c0891d98` del repositorio original.

## Enlaces

- Repositorio en Hugging Face: <https://huggingface.co/tysirai/H-optimus-0>
- Repositorio de pesos original y commit fijado: <https://huggingface.co/bioptimus/H-optimus-0> (commit `c0891d98f28e4c6554bae192a6ddd71751e0c03b`)
- Pesos originales directos: <https://huggingface.co/bioptimus/H-optimus-0/resolve/c0891d98f28e4c6554bae192a6ddd71751e0c03b/pytorch_model.bin>
- Código original: <https://github.com/bioptimus/releases/tree/main/models/h-optimus/v0>
- Referencia citada en la model card: Saillard et al., H-optimus-0, Bioptimus, 2024 (software; sin paper asociado)
- Issue mencionado en la model card sobre kernels float16 en CPU: #403 (número de issue sin URL directa en la información disponible)
