# tng4480/kestrel-loop

## Resumen

kestrel-loop es un repositorio de pesos publicado por el usuario tng4480 en Hugging Face, no un modelo de lenguaje. Contiene un detector de partes basado en YOLO11s-pose, derivado de Ultralytics y distribuido bajo licencia AGPL-3.0, junto con un fichero de clases (`classes.json`). El repositorio se describe como el punto de montaje de pesos (`/weights`) para un "policy code" externo, es decir, forma parte de un sistema mayor que no se incluye en el propio repositorio.

El interés del artefacto es acotado: se trata de un componente de percepción para pipelines de visión por computador, presumiblemente orientado a la detección de partes del cuerpo o de objetos articulados mediante estimación de pose. No hay información sobre el modelo de política que consume estos pesos, ni sobre el dataset de entrenamiento, ni sobre el rendimiento del detector.

La ficha se limita, por tanto, a documentar lo que el repositorio declara explícitamente. Cualquier dato no presente en la model card o en los metadatos de Hugging Face se marca como no disponible, y no debe inferirse a partir del nombre del repositorio ni de la librería empleada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-pose (detector de pose, derivado de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, según la convención de Ultralytics) y `classes.json` |

## Arquitectura y entrenamiento

La model card identifica el componente como `perception/detector.pt`, descrito como "YOLO11s-pose part detector", derivado de Ultralytics. YOLO11s-pose es la variante small de la familia YOLO11 en su tarea de estimación de pose: un detector de una sola etapa que predice cajas delimitadoras y keypoints sobre la imagen de entrada. El sufijo "part detector" sugiere que el modelo fue ajustado para detectar partes concretas de un objeto o cuerpo, pero la model card no detalla qué partes, cuántos keypoints ni sobre qué dominio se entrenó.

No se proporciona información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, el proceso de ajuste fino ni si hubo anotación manual de keypoints. El repositorio incluye un fichero `NOTICE.md` y un `LICENSE` que documentan la procedencia Ultralytics y las obligaciones de la AGPL-3.0, pero su contenido no se reproduce en la información disponible.

## Capacidades

- Detección de objetos y estimación de pose sobre imágenes, en la línea de la tarea `pose` de Ultralytics.
- Detección de "partes" según la descripción de la model card; el conjunto exacto de clases está en `classes.json`, cuyo contenido no se detalla.
- Integración con la librería `ultralytics` para carga e inferencia del fichero `.pt`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión adicionales (segmentación, clasificación, tracking) más allá de la detección de pose.

## Casos de uso

- Componente de percepción en un sistema de control: el detector se montaría en `/weights` y alimentaría al "policy code" mencionado en la model card, que consumiría las detecciones para tomar decisiones. Es el uso explícito que declara el autor.
- Análisis de postura en vídeo o imagen fija: al ser un modelo de pose, puede emplearse para extraer keypoints de personas u objetos articulados en aplicaciones de ergonomía, deporte o vigilancia, siempre que el ajuste "part detector" cubra las partes de interés.
- Preprocesado para pipelines de robótica: las detecciones de partes pueden servir como entrada a un planificador o a un módulo de agarre, aunque la idoneidad depende de las clases reales de `classes.json`.
- Prototipado rápido con Ultralytics: la librería permite cargar el `.pt` y ejecutar inferencia con pocas líneas, lo que facilita validar el detector antes de integrarlo en producción.
- Investigación en visión por computador: útil como punto de partida para comparar variantes de YOLO11-pose ajustadas a un dominio concreto.
- Docencia y experimentación: el tamaño reducido del repositorio (0,2 GB) y la licencia AGPL lo hacen manejable para entornos académicos, con la cautela de que el código de la política no está incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de una variante YOLO11s-pose, el tamaño del fichero `.pt` es reducido, pero no se confirma la cifra exacta ni el consumo en inferencia.
- GPU recomendadas: no disponible. La familia YOLO11s está pensada para ejecutarse en GPU de gama media, pero no hay datos del autor que lo confirmen para este ajuste concreto.
- Compatibilidad con GPU de consumo: probable por el tamaño del repositorio (0,2 GB), pero no confirmada en la información disponible.
- Opciones de despliegue: la librería declarada es `ultralytics`, que soporta exportación a formatos como ONNX o TensorRT; no se documenta qué exportaciones se han validado para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kestrel-loop (YOLO11s-pose ajustado) | Detección de pose / partes | no disponible | no aplica | AGPL-3.0 | Hugging Face, 219 descargas |
| YOLO11s-pose (Ultralytics original) | Detección de pose | no disponible en esta ficha | no aplica | AGPL-3.0 | Repositorio Ultralytics |
| Otros detectores de pose de una etapa | Detección de pose | no disponible | no aplica | variable | variable |

No se dispone de datos de rendimiento del ajuste que permitan una comparación cuantitativa con el modelo base ni con alternativas. La comparación se limita a la licencia y a la disponibilidad.

## Limitaciones y advertencias

- La model card no documenta sesgos, dominio de entrenamiento ni cobertura de clases; no es posible evaluar su comportamiento fuera del caso de uso previsto.
- Riesgo de alucinación no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de falsos positivos y detecciones espurias en imágenes fuera de distribución.
- El repositorio contiene únicamente los pesos y un fichero de clases; el "policy code" que los consume no está incluido, por lo que el sistema completo no es reproducible a partir de este repositorio.
- La licencia AGPL-3.0 impone obligaciones copyleft sobre el código derivado que se distribuya o se ofrezca como servicio en red; conviene revisar `NOTICE.md` y `LICENSE` antes de un uso comercial.
- Al derivar de Ultralytics, se heredan las condiciones de atribución de ese proyecto.
- No hay información sobre idiomas, contexto ni cuantizaciones porque no son parámetros aplicables a este tipo de modelo.
- El repositorio tiene 0 likes y 219 descargas, lo que sugiere escasa validación por parte de la comunidad; no se han encontrado evaluaciones independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tng4480/kestrel-loop
- Documentación de Ultralytics (YOLO11 pose): https://docs.ultralytics.com/tasks/pose/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
- Texto de la licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
