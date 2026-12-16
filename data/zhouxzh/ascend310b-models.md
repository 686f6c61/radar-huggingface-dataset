# zhouxzh/Ascend310B-Models

## Resumen

`zhouxzh/Ascend310B-Models` no es un unico modelo, sino un repositorio de 45,7 GB que agrupa cientos de artefactos (ONNX, OM para Ascend 310B en perfiles 8T y 20T, safetensors y pesos de PaddlePaddle) usados como material didactico para el chip Ascend 310B de Huawei. Lo mantiene el usuario zhouxzh y acompana a un curso online (310b.cn) con nueve casos practicos: desde un sistema de fichaje por reconocimiento facial hasta un chatbot, pasando por deteccion y seguimiento de objetos, reconocimiento de palma, un teclado electronico, un analizador de espectro o un coche autonomo a escala.

El interes del repositorio es de caracter practico y educativo: ofrece modelos ya convertidos y empaquetados para el formato nativo del NPU Ascend 310B, de modo que el alumno puede ejecutarlos directamente o practicar la conversion ATC a partir del ONNX. No documenta arquitecturas propias ni parametros, y cada modelo conserva la licencia de su autor original, con varios restringidos a investigacion no comercial.

Al tratarse de una coleccion heterogenea de modelos de terceros, no existe una unica arquitectura, tamano o ventana de contexto que describir; los datos disponibles son el indice de casos, los recuentos de ficheros y el proceso de descarga y verificacion por SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (coleccion heterogenea de modelos de terceros; no se describe arquitectura unica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en el caso 9 de chatbot se incluyen 8 ficheros safetensors y tokenizadores, sin detallar contexto) |
| Tipos de cuantizacion | no disponible (se distribuyen variantes ONNX, OM 8T, OM 20T y safetensors; no se especifica el esquema de cuantizacion) |
| Idiomas soportados | chino (zh) |
| Licencia | other (cada modelo mantiene la licencia de su autor; algunos solo para investigacion no comercial) |
| Formato de pesos | ONNX, OM (Ascend 310B, perfiles 8T y 20T), safetensors, PaddlePaddle, TFLite, MindSpore |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor, sino un catalogo de modelos de distintos origenes adaptados al Ascend 310B. La model card organiza el contenido en nueve casos de uso, cada uno con su carpeta (`case1` a `case9`) y un subdirectorio `experiments/` con variantes adicionales. Segun el indice incluido, se listan 612 ficheros de modelo y pesos, de los cuales 312 conservan la ruta original y 300 se ubican en `experiments/`.

Los casos cubren tareas muy distintas: reconocimiento facial para control de asistencia (caso 1), deteccion y seguimiento de objetivos (caso 2, 2.627 MB), teclado electronico (caso 3), reconocimiento de palma (caso 4, 3.606 MB), analizador de datos con modelos de espectro Hantek y un YOLO11s de TorchSig (caso 5), coche autonomo (caso 6), album de fotos inteligente (caso 7), reconocimiento de gestos en tiempo real (caso 8) y un chatbot (caso 9, 24.181 MB, con 8 safetensors y tokenizadores). No se documenta informacion sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones tecnicas, ya que el repositorio no entrena modelos propios.

## Capacidades

- Ejecucion de inferencia en el NPU Ascend 310B de Huawei usando ficheros OM precompilados para los perfiles 8T y 20T.
- Conversion de modelos a formato OM mediante ATC a partir de los ficheros ONNX incluidos.
- Vision por computador: reconocimiento facial, reconocimiento de palma, deteccion y seguimiento de objetos, reconocimiento de gestos.
- Analisis de senal: modelos de espectro Hantek y un YOLO11s extendido para TorchSig (senal de radiofrecuencia).
- Conversacion en chino mediante el caso 9 (chatbot), con modelos y tokenizadores safetensors.
- Clasificacion y gestion de imagenes en el caso 7 (album inteligente).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento (etiquetas think).

## Casos de uso

- Control de asistencia por reconocimiento facial: el caso 1 incluye 2 ficheros ONNX y 2 OM por perfil, pensados para ejecutarse en placa Ascend 310B; es adecuado porque el modelo ya esta convertido y verificado con SHA-256.
- Vigilancia y seguimiento de objetivos: el caso 2 aporta 20 ONNX y 20 OM por perfil (2.627 MB) para deteccion y tracking en tiempo real sobre video, aprovechando la aceleracion del NPU.
- Reconocimiento biometrico de palma: el caso 4 (3.606 MB, con 55 ONNX y 50/55 OM) permite montar un sistema de acceso sin contacto; incluye modelos candidatos de investigacion.
- Instrumentacion de laboratorio: el caso 5 incorpora modelos de espectro Hantek y un YOLO11s de TorchSig para clasificar senales de radiofrecuencia en un analizador de datos portatil.
- Robotica educativa: el caso 6 (90 MB, 1 ONNX y 1 OM por perfil) sirve para un coche a escala con percepcion a bordo sobre Ascend 310B.
- Asistente conversacional en chino: el caso 9 (24.181 MB, 8 safetensors y tokenizadores) permite desplegar un chatbot en placa con el modelo y el tokenizador descargados por separado.
- Practicas de conversion ATC: cualquiera de los ONNX del repositorio sirve para ejercitar la conversion a OM y comparar los perfiles 8T y 20T.
- Procesamiento de imagenes personales: el caso 7 (1.435 MB, 5 ONNX y 5 OM por perfil) soporta clasificacion y organizacion de fotos en un album inteligente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Ascend 310B de Huawei, con perfiles de computo 8T y 20T; los ficheros OM estan precompilados para cada perfil.
- VRAM/memoria: no disponible; el repositorio no publica requisitos de memoria por modelo. El caso 9 ocupa 24.181 MB en disco y el caso 4 3.606 MB, lo que da una idea del espacio de almacenamiento, no del consumo en ejecucion.
- GPU recomendadas: no aplica; el despliegue previsto es sobre Ascend 310B, no sobre GPU NVIDIA.
- Cabe en GPU de consumo: no disponible; los formatos OM son especificos del NPU y los ONNX podrian ejecutarse en otras plataformas, pero no se documenta.
- Opciones de despliegue: ejecucion directa de los OM en placa Ascend 310B; conversion con ATC desde ONNX; descarga mediante `hf download` o el script `download_experiment.py` con verificacion SHA-256; Python 3.9 o superior.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Ascend310B-Models | Repositorios de modelos ONNX para edge (generico) | Model Zoo de Ascend (CANN) |
|---|---|---|---|
| Contenido | 612 ficheros en 9 casos didacticos | Modelos sueltos sin curso asociado | Modelos de referencia oficiales |
| Formatos | ONNX, OM 8T/20T, safetensors, PaddlePaddle, TFLite, MindSpore | ONNX principalmente | OM y ONNX |
| Hardware objetivo | Ascend 310B | CPU, GPU, NPU variados | Ascend 310/310P/910 |
| Licencia | other, por modelo | variable | variable |
| Documentacion | Curso online y guia de descarga | variable | documentacion oficial |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Es una coleccion de modelos de terceros, no un modelo unico: no hay arquitectura, parametros ni contexto comunes que evaluar.
- Cada modelo conserva la licencia de su autor original; varios estan restringidos a investigacion no comercial, por lo que el uso comercial requiere revisar cada caso.
- El repositorio incluye variantes historicas, de distinta precision y resultados marcados como `failed`; para reproducir las mediciones del curso hay que usar la version indicada.
- Los recuentos de ficheros de la tabla no indican validacion en placa.
- El idioma documentado es chino; no se declara soporte multilingue.
- Riesgo de alucinacion y sesgos: no disponible, al no tratarse de un unico modelo generativo documentado.
- Los OM son especificos del Ascend 310B; no son portables a otras plataformas sin reconversion.
- El caso 9 (chatbot) requiere descargar modelo y tokenizador por separado y respetar las rutas indicadas por el curso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhouxzh/Ascend310B-Models
- Curso online: https://310b.cn/
- Repositorio de ejemplos en GitHub: https://github.com/zhouxzh/Ascend310B
- Manifiesto de modelos del curso: https://huggingface.co/zhouxzh/Ascend310B-Models/blob/main/manifest.json
- Indice de experimentos: https://huggingface.co/zhouxzh/Ascend310B-Models/blob/main/experiment-index.json
- Dataset complementario: https://huggingface.co/datasets/zhouxzh/Ascend310B-Datasets
- Script de descarga de experimentos: https://huggingface.co/zhouxzh/Ascend310B-Models/resolve/55970a17331b80d4ddb611a91df01c58634ed020/download_experiment.py
