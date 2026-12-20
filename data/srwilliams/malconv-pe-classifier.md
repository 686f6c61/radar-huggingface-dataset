# SRWilliams/malconv-pe-classifier

## Resumen

MalConv PE Malware Classifier es un modelo de clasificacion binaria de ficheros ejecutables de Windows (PE, extensiones .exe y .dll) desarrollado por el usuario SRWilliams y publicado en Hugging Face bajo licencia MIT. Se trata de una implementacion en PyTorch del clasico MalConv de Raff et al. (2018), *Malware Detection by Eating a Whole EXE*, que procesa los bytes crudos del fichero sin necesidad de extraer caracteristicas manuales ni de desempaquetar el binario.

El modelo resuelve el problema de detectar malware en ficheros PE mediante una red neuronal convolucional de aproximadamente 1,04 millones de parametros entrenables, que embebe cada byte en un vector de 8 dimensiones, aplica una convolucion 1D con compuerta (128 filtros, kernel y stride de 500) y agrega con max pooling global antes de una capa fully connected final que produce un unico logit. La longitud maxima de entrada es de 262.144 bytes, con truncado de ficheros mas largos y padding de los mas cortos.

Es relevante como ejemplo reproducible y ligero de analisis estatico de malware basado en aprendizaje profundo, entrenado sobre el conjunto DikeDataset. El autor lo describe explicitamente como un proyecto de aprendizaje y no como un antivirus listo para produccion. El repositorio no contiene binarios maliciosos, solo codigo, un manifiesto de hashes y etiquetas, y los pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MalConv: embedding de bytes (257 -> 8), Conv1d con compuerta (128 filtros, kernel 500, stride 500), max pooling global, FC 128 + ReLU, 1 logit |
| Parametros totales | 1.042.953 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 bytes de entrada (truncado si es mayor, padding si es menor) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de clasificacion de bytes, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno MalConv original: cada byte del fichero PE (vocabulario de 257 simbolos, incluyendo un token de padding) se proyecta a un embedding de 8 dimensiones; a continuacion se aplica una convolucion 1D con compuerta y 128 filtros de tamano 500 con stride 500, seguida de un max pooling global sobre la dimension temporal, una capa fully connected de 128 unidades con activacion ReLU y una capa final que emite un unico logit. La funcion de perdida es `BCEWithLogitsLoss` con `pos_weight` para compensar el desequilibrio de clases, y el umbral de decision se fijo en 0,932 sobre el conjunto de validacion.

El entrenamiento se realizo sobre DikeDataset, una fuente unica, pequena y desequilibrada. El manifiesto del dataset incluye las columnas `sha256`, `label` (0 benigno, 1 malware), `source`, `split` y `size_bytes`. El autor indica que solo se elimino duplicados exactos, por lo que pueden existir casi-duplicados entre splits. No se documenta el numero de tokens ni el numero de muestras en la informacion disponible. En el repositorio se incluyen notebooks de exploracion de datos (`part1_data_exploration.ipynb`) y de definicion del modelo (`part2_model.ipynb`).

## Capacidades

- Clasificacion binaria de ficheros PE de Windows (.exe y .dll) en malware o benigno.
- Analisis estatico sobre bytes crudos, sin desempaquetado ni ejecucion del binario.
- Procesamiento de ficheros de hasta 262.144 bytes por inferencia.
- Funciona con un unico logit y umbral calibrado (0,932) para la decision final.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador, no un modelo generativo.
- No tiene modo de vision, audio ni etiquetas think.

## Casos de uso

- Filtrado previo en pipelines de subida de ficheros: el modelo puede clasificar ejecutables PE antes de almacenarlos o ejecutarlos, usando el umbral 0,932 para derivar a revision humana los casos dudosos.
- Triaje en analisis forense: dado un conjunto de muestras recogidas de un incidente, el clasificador permite priorizar que binarios requieren analisis manual detallado.
- Experimentacion academica en deteccion de malware: sirve como linea base reproducible en PyTorch para comparar contra enfoques de extraccion de caracteristicas (el propio autor compara con un baseline HistGB).
- Integracion en entornos de investigacion de seguridad: al ser un modelo de 1M de parametros y pesos en PyTorch, se puede ejecutar en CPU sin GPU dedicada dentro de un laboratorio aislado en Linux.
- Generacion de etiquetas preliminares para ampliar datasets: el modelo puede pre-etiquetar muestras nuevas que luego se validan manualmente antes de incorporarlas al conjunto de entrenamiento.
- Educacion y formacion en seguridad: el repositorio incluye notebooks de exploracion de datos y definicion del modelo que permiten estudiar de principio a fin un pipeline de deteccion de malware con deep learning.

## Benchmarks y rendimiento

Resultados en el conjunto de test publicados por el autor:

| Modelo | Accuracy | Balanced acc | AUC | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| MalConv (PyTorch) | 0,9745 | 0,9797 | 0,9985 | 0,9985 | 0,9732 | 0,9857 |
| Baseline HistGB (parte 1) | 0,9966 | 0,9951 | 0,9997 | 0,9993 | 0,9970 | 0,9981 |

El baseline de gradient boosting sobre caracteristicas extraidas supera al MalConv en todas las metricas reportadas, lo que el autor documenta como parte del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1.042.953 parametros, el modelo ocupa unos pocos megabytes en memoria en precision completa, y la mayor parte del consumo viene de los tensores de entrada de hasta 262.144 bytes por muestra.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo RTX 3060 o superior) es mas que suficiente. Tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: inferencia directa con PyTorch (`model.pt` cargado con `torch.load`), o exportacion a otros formatos no documentada en la informacion disponible. El repositorio incluye una aplicacion en `app/app.py`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MalConv (SRWilliams) | 1.042.953 | 262.144 bytes | MIT | Hugging Face |
| MalConv original (Raff et al., 2018) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Paper arXiv:1710.09435 |
| Baseline HistGB (mismo proyecto) | No disponible | Caracteristicas extraidas | MIT (mismo repo) | Mismo repositorio |

No se dispone de datos de otros clasificadores PE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre una unica fuente pequena y desequilibrada (DikeDataset); los ficheros benignos provienen de instalaciones de Windows, por lo que el modelo puede aprender parcialmente el sesgo "parece software estandar de Windows".
- Solo se eliminaron duplicados exactos; pueden existir casi-duplicados entre splits, lo que puede inflar las metricas de test.
- Analisis estatico unicamente: no detecta malware ofuscado o empaquetado que no sea reconocible a nivel de bytes.
- El autor lo califica explicitamente como proyecto de aprendizaje, no como antivirus de produccion.
- El dataset de entrenamiento contiene malware real; el repositorio no incluye binarios, pero reconstruir el dataset debe hacerse solo en Linux, sin ejecutar muestras y sin Wine.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documentan sesgos especificos ni cobertura multilingue (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/SRWilliams/malconv-pe-classifier
- Paper de referencia: https://arxiv.org/abs/1710.09435
- DikeDataset: https://github.com/iosifache/DikeDataset
