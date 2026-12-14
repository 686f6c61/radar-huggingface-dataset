# softandsweet/roboflow-rf-detr-seg-nano-rngd-fxbx

## Resumen

Este repositorio contiene un paquete de despliegue para el modelo RF-DETR Seg Nano de Roboflow, adaptado por el usuario softandsweet para ejecutarse sobre aceleradores NPU de Furiosa mediante el formato `.fxbx` (Furiosa RNGD). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de inferencia optimizado que permite ejecutar la tarea de segmentación de instancias del modelo original en hardware específico de Furiosa. El modelo base es un detector-segmentador de la familia RF-DETR, en su variante "nano", pensado para segmentación de instancias en imágenes.

El paquete no incluye los pesos del modelo: en tiempo de carga, el runtime descarga el checkpoint original desde Hugging Face (verificando su SHA-256) y transforma los 524 tensores a BF16 para cargarlos en la NPU, sin generar un fichero convertido intermedio en disco. El modelo procesa una imagen RGB de 312×312 en batch 1 y devuelve hasta 100 candidatos de objeto con puntuaciones de clase (91 clases), cajas en formato cx, cy, w, h y logits de máscara de 78×78.

La relevancia de este artefacto es fundamentalmente de infraestructura: demuestra un flujo de despliegue de un modelo de visión sobre NPU con precisión mixta (BF16 con tres zonas sensibles en FP32) y con validación numérica frente a una referencia FP32 en CPU, con métricas de coincidencia de detección documentadas. Para desarrolladores que evalúan hardware de inferencia alternativo, es un caso concreto de portabilidad de un modelo de segmentación a un backend no CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector-segmentador basado en transformer con deformable attention), variante nano |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 312×312 RGB) |
| Tipos de cuantizacion | BF16 en NPU, con deformable attention, generación de queries del encoder y cálculo de puntos de referencia del decoder en FP32 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.fxbx` (plan de ejecución Furiosa) + `checkpoint/derived-tensors.safetensors`; pesos originales descargados en safetensors desde el repo base |

## Arquitectura y entrenamiento

El modelo base es RF-DETR Seg Nano de Roboflow, un detector-segmentador de instancias construido sobre una arquitectura transformer con atención deformable. La entrada es un tensor `pixels` de forma `[1, 3, 312, 312]` en float32, y las salidas son puntuaciones de clase `[1, 100, 91]`, cajas `[1, 100, 4]` y logits de máscara `[1, 100, 78, 78]`. El número de consultas (queries) es 100 y el vocabulario de clases es de 91 categorías, coherente con el conjunto de clases de COCO.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO): no disponible. La contribución del autor del paquete es de despliegue: FuryNo5 mapeó cada peso del plan de ejecución al nombre de tensor del checkpoint original, registrando rangos de filas para los 24 pesos que usan solo parte de un tensor (por ejemplo, q/k/v empaquetados). El runtime requiere fxbx 0.9.4 o superior, Furiosa Torch/TCC 2026.4.0 y PyTorch 2.10.0+cpu. La precisión mixta es una decisión técnica documentada: convertir todo a BF16 hace que la detección devuelva cero objetos, por lo que tres zonas se mantienen en FP32.

## Capacidades

- Segmentación de instancias: genera máscaras por objeto (logits de 78×78) además de cajas y clases.
- Detección de objetos: hasta 100 candidatos por imagen con puntuaciones para 91 clases.
- Procesamiento de imagen RGB a resolución fija 312×312 en batch 1.
- Ejecución sobre NPU Furiosa RNGD con precisión mixta BF16/FP32.
- Validación numérica integrada: el script `run.py` compara las salidas con una referencia FP32 en CPU por detección (no por celda de query).
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje: es un modelo puramente visual.
- Capacidades multilingües: no aplica.

## Casos de uso

- Segmentación de instancias en pipelines de visión industrial: el modelo devuelve máscaras y cajas por objeto, adecuado para conteo y localización de piezas en imágenes de 312×312 en entornos con NPU Furiosa.
- Despliegue en hardware no CUDA: sirve como referencia para equipos que necesitan ejecutar un detector-segmentador en aceleradores Furiosa RNGD sin reescribir el modelo, usando el plan de ejecución `.fxbx`.
- Validación de portabilidad de modelos: el flujo de comparación por detección (IoU de caja ≥ 0.75, IoU de máscara ≥ 0.9, diferencia de puntuación ≤ 0.05) es reutilizable como plantilla de control de calidad al portar otros modelos de visión.
- Prototipado de anotación automática: las máscaras generadas pueden usarse para preetiquetar imágenes antes de revisión humana, dado el pipeline `image-segmentation` y la licencia Apache-2.0.
- Investigación en eficiencia de inferencia: el paquete documenta tiempos por petición (aproximadamente 21 ms frente a 72,98 ms de una versión anterior) y permite medir el impacto de la compilación de bloques en NPU.
- Docencia y reproducción de experimentos: al no incluir pesos y descargarlos con verificación SHA-256, facilita reproducir exactamente el checkpoint base `Roboflow/rf-detr-seg-nano@472badbc`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, COCO mAP, etc.) en la información disponible. La documentación sí aporta métricas de validación numérica frente a la referencia FP32 en CPU, medidas el 2026-11-20 en un servidor RNGD con fxbx 0.9.4:

| Prueba | Detecciones emparejadas | IoU de caja mínimo | IoU de máscara (global / por máscara) | Diferencia de puntuación máxima |
|---|---|---|---|---|
| Entrada del repositorio | 7 de 7 | 0,935 | 0,997 / 0,974 | 0,009 |
| Entrada con volteo horizontal | 7 de 7 | 0,831 | 0,999 / 0,987 | 0,010 |

Además, se reporta que no hubo ningún caso de fallback a CPU del SDK y que el tiempo por petición pasó de 72,98 ms (versión anterior con FP32 completo y pesos empaquetados) a aproximadamente 21 ms con el bundle fusionado, en una sesión con otra compilación ejecutándose en el mismo servidor.

## Requisitos de hardware

- Hardware objetivo: NPU Furiosa RNGD (validado en un servidor RNGD de quinta generación). No se documenta ejecución en GPU.
- Software: fxbx 0.9.4 o superior (`pip install --upgrade "fxbx[weights]"`), Furiosa Torch/TCC 2026.4.0, PyTorch 2.10.0+cpu, en el Python del SDK de Furiosa.
- VRAM: no disponible; el modelo se ejecuta en NPU, no en GPU.
- GPU de consumo: no aplica según la documentación; no se indica compatibilidad con RTX 4090, A100 ni H100.
- Despliegue: comando `fxbx run Roboflow/rf-detr-seg-nano --sample -o result.safetensors`, o descarga manual del repositorio, extracción de `rf-detr-seg.fxbx.merged.zip` y ejecución de `run.py`.
- Latencia: aproximadamente 21 ms por petición en el servidor de validación (condiciones de carga compartida). El bundle fusionado incluye 54 grupos compilados que cubren 13.025 de las 13.028 etapas de ejecución; los 3 restantes se ejecutan sueltos.
- Almacenamiento: el repositorio ocupa 0,6 GB; los pesos originales se descargan aparte en la caché de Hugging Face.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A continuación se comparan únicamente características estructurales conocidas:

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| softandsweet/roboflow-rf-detr-seg-nano-rngd-fxbx | Paquete de despliegue NPU de RF-DETR Seg Nano | Imagen 312×312 | 100 detecciones + máscaras 78×78 | Apache-2.0 | Hugging Face (0 descargas) |
| Roboflow/rf-detr-seg-nano | Modelo base de segmentación de instancias | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otras variantes RF-DETR de Roboflow | Detección/segmentación | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene los pesos: requiere conexión a Hugging Face en tiempo de carga para descargar el checkpoint original y verificar su SHA-256.
- Solo procesa batch 1 y resolución fija 312×312; no admite imágenes de otras dimensiones sin adaptación del plan de ejecución.
- Dependencia estricta de versiones: fxbx 0.9.4+, Furiosa Torch/TCC 2026.4.0 y PyTorch 2.10.0+cpu. Si el hash del plan, las versiones o las formas de datos no coinciden, el runtime cae a ejecución etapa por etapa (más lenta).
- La precisión BF16 reordena las 100 celdas de query, por lo que la comparación debe hacerse por detección emparejada y no celda a celda; esto complica la validación automática.
- Riesgo de alucinación y sesgos: no documentados para el modelo base en la información disponible; al ser un detector, los errores se manifiestan como falsos positivos o máscaras imprecisas, no como texto inventado.
- Sin soporte de lenguaje, tool calling ni agentes: no es adecuado para tareas conversacionales o multimodales de texto.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes de software de Furiosa (fxbx, Furiosa Torch/TCC) que no se detallan aquí.
- El rendimiento medido (aproximadamente 21 ms) se obtuvo con otra compilación en el mismo servidor; no debe tomarse como cifra de referencia en producción.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Repositorio del paquete: https://huggingface.co/softandsweet/roboflow-rf-detr-seg-nano-rngd-fxbx
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-nano
- Checkpoint base concreto (commit 472badbc): https://huggingface.co/Robioflow/rf-detr-seg-nano/tree/472badbc863609789ce1f69311244c670bdfd2b9
- Documentación de Furiosa (fxbx, Furiosa Torch/TCC): no disponible en la información proporcionada
