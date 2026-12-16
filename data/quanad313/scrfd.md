# Quanad313/scrfd

## Resumen

Quanad313/scrfd es un repositorio de Hugging Face que contiene un proyecto independiente para entrenar, evaluar y exportar modelos SCRFD (Sample and Computation Redistribution for Efficient Face Detection), un detector de objetos de una sola etapa orientado originalmente a la deteccion de rostros. El autor lo distribuye como base de codigo y configuraciones (con copia local de MMDetection en `mmdet/`) para reentrenar el detector sobre datasets propios, con un ejemplo concreto de deteccion de fuego y humo (`fire_C`, clases smoke y fire) sobre GPU A100.

El paquete incluye configuraciones para la variante SCRFD 2.5G, scripts de entrenamiento, evaluacion, medicion de velocidad y exportacion a ONNX, ademas de un pipeline de datos basado en anotaciones COCO JSON. No es un modelo de lenguaje: es un detector de objetos ligero pensado para despliegue en tiempo real, y su relevancia radica en que permite adaptar una arquitectura eficiente de deteccion a dominios especificos (incendios, rostros, objetos personalizados) con requisitos de computo moderados.

La ficha se ha elaborado a partir de la informacion disponible en la model card; el repositorio no publica pesos finales, metricas de rendimiento ni licencia explicita, por lo que varios campos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCRFD (detector de objetos de una etapa, basado en MMDetection/MMCV 1.x) |
| Parametros totales | no disponible (la variante de ejemplo se denomina SCRFD 2.5G, sin detalle oficial de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se menciona exportacion a ONNX |
| Idiomas soportados | no aplica (entrada de imagen; documentacion en vietnamita) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch `.pth`; exportacion a ONNX |

## Arquitectura y entrenamiento

SCRFD es un detector de objetos de una sola etapa que redistribuye la computacion entre las distintas escalas del backbone y del head para mejorar la eficiencia en la deteccion de objetos pequenos, en particular rostros. El proyecto integra una copia de MMDetection (`mmdet/`) con los componentes necesarios: backbone, head de deteccion, lectores de dataset, funciones de perdida y postprocesado. La configuracion de ejemplo, `configs/scrfd/scrfd_2.5g.py`, define la variante 2.5G, y el modelo se configura con `bbox_head` parametrizado por numero de clases y con la opcion `use_kps` para activar o desactivar keypoints.

El entrenamiento se plantea como fine-tuning desde un checkpoint PyTorch de SCRFD 2.5G obtenido de upstream, adaptando la head al numero de clases del dataset propio (en el ejemplo, dos clases: fire y smoke). El pipeline de datos usa anotaciones en formato COCO JSON, normalizacion con media 127.5 y desviacion 128.0, redimensionado a 640x640 con `keep_ratio`, flip aleatorio y padding. El autor elimina el `RandomSquareCrop` original de SCRFD porque exige al menos una caja por imagen y puede entrar en bucle con imagenes negativas. Los hiperparametros sugeridos son learning rate 0.001, warmup de 100 iteraciones, decaimiento en las epocas 20 y 27, y 30 epocas totales, con evaluacion y guardado cada 5 epocas. No se detallan el numero de tokens ni la composicion del dataset de entrenamiento original.

## Capacidades

- Deteccion de objetos en imagen mediante cajas delimitadoras (bounding boxes) en formato COCO.
- Deteccion de rostros en la configuracion original de SCRFD; opcionalmente con keypoints faciales (`use_kps`).
- Adaptacion a dominios personalizados mediante fine-tuning con datasets propios en formato COCO JSON (el ejemplo documentado es deteccion de fuego y humo).
- Evaluacion con metrica de cajas (`metric='bbox'`) a intervalos configurables durante el entrenamiento.
- Medicion de velocidad de inferencia mediante scripts incluidos en `tools/`.
- Exportacion del modelo a ONNX para despliegue fuera de PyTorch.
- Ejecucion de demo sobre imagenes o webcam con checkpoints PyTorch (`demo/`).
- Utilidades de busqueda de arquitectura: scripts en `search_tools/` para generar configuraciones candidatas y explorar variantes de SCRFD.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades de agentes; no es un modelo multimodal generativo.

## Casos de uso

- Deteccion temprana de incendios y humo: el repositorio incluye una configuracion (`configs/scrfd/fire_c.py`) y una guia (`HUONG_DAN_FIRE_C.md`) para entrenar con clases smoke y fire sobre A100, lo que permite desplegar un detector especifico en camaras de vigilancia forestal o industrial.
- Control de acceso y analitica de rostros: partiendo del checkpoint SCRFD 2.5G original, se puede afinar la head para deteccion facial en tiempo real en flujos de video, aprovechando la eficiencia de la arquitectura.
- Deteccion de objetos personalizada en industria: con un dataset COCO propio (por ejemplo, defectos en linea de produccion o elementos de seguridad), el pipeline de configuracion y fine-tuning permite obtener un detector ligero sin partir de cero.
- Despliegue en dispositivos con recursos limitados: la exportacion a ONNX y el tamano reducido de la variante 2.5G facilitan la integracion en sistemas embebidos o edge con aceleracion por CPU/GPU.
- Monitorizacion de video en directo: los scripts de `demo/` permiten probar checkpoints sobre webcam, util para validar rapidamente un modelo afinado antes de llevarlo a produccion.
- Investigacion en eficiencia de detectores: `search_tools/` y las configuraciones de arquitectura sirven para explorar variantes de SCRFD y medir el compromiso entre precision y velocidad.
- Automatizacion de pipelines de vision en CI: los scripts de entrenamiento, evaluacion y exportacion a ONNX se pueden encadenar para regenerar y validar modelos ante cambios en el dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la configuracion de entrenamiento de ejemplo usa `samples_per_gpu=2` con imagenes de 640x640 y recomienda reducirlo si falta memoria.
- GPU recomendadas: el autor documenta el entrenamiento en A100; el entorno de ejemplo usa PyTorch 1.8.0 con CUDA 11.1 y `mmcv-full` 1.3.3.
- Compatibilidad con GPU de consumo: no se indica oficialmente; por el tamano de la variante 2.5G y el batch reducido, es plausible en GPU de consumo con suficiente VRAM, pero no hay datos confirmados.
- Opciones de despliegue: inferencia en PyTorch con MMDetection/MMCV 1.x; exportacion a ONNX mediante los scripts de `tools/`; demo sobre imagen o webcam.
- Latencia y throughput: no disponibles; el repositorio incluye herramientas para medir velocidad, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quanad313/scrfd (SCRFD 2.5G) | no disponible | no aplica | no disponible | no disponible | Hugging Face (repositorio de codigo) |
| RetinaFace | no disponible | no aplica | no disponible en esta informacion | no disponible | Ampliamente disponible en repositorios de investigacion |
| YOLOv5/YOLOv8 (deteccion general) | no disponible | no aplica | no disponible en esta informacion | no disponible | Ampliamente disponible |
| MTCNN | no disponible | no aplica | no disponible en esta informacion | no disponible | Ampliamente disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada; la tabla solo refleja la categoria de modelos alternativos.

## Limitaciones y advertencias

- El repositorio no publica pesos entrenados finales ni resultados de evaluacion; es un proyecto de codigo y configuraciones, no un modelo listo para usar.
- La licencia no esta declarada, por lo que el uso comercial queda sin cobertura legal explicita hasta que el autor la defina.
- La documentacion esta en vietnamita, lo que puede dificultar su adopcion por parte de equipos que no dominen ese idioma.
- El entorno depende de versiones antiguas y fijas (Python 3.8, PyTorch 1.8.0, `mmcv-full` 1.3.3, NumPy < 1.24), lo que complica la instalacion en sistemas modernos y en Windows sin WSL2.
- El pipeline de entrenamiento elimina `RandomSquareCrop` por su comportamiento problematico con imagenes negativas; los usuarios que lo reactiven deben revisar ese caso.
- Los hiperparametros sugeridos (learning rate, batch, epocas) son puntos de partida y no estan validados para todos los datasets.
- Riesgo de alucinacion no aplica (no es un modelo generativo); el riesgo principal es el de falsos positivos y falsos negativos propios de cualquier detector de objetos, agravado si el dataset de fine-tuning es pequeno o desbalanceado.
- No hay informacion sobre sesgos del modelo ni sobre el dataset de entrenamiento original de SCRFD en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Quanad313/scrfd
- Guia de entrenamiento fire_C (referenciada en la model card): HUONG_DAN_FIRE_C.md (ruta relativa dentro del repositorio)
- Checkpoint SCRFD 2.5G de upstream: https://1drv.ms/u/s!AswpsDO2toNKqyTIXnzB1ujPq4th?e=5t1VNv
- Repositorio de wheels de PyTorch: https://download.pytorch.org/whl/torch_stable.html
- Repositorio de wheels de MMCV: https://download.openmmlab.com/mmcv/dist/cu111/torch1.8.0/index.html
