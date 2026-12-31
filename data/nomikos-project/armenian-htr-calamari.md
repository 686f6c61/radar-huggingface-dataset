# nomikos-project/armenian-htr-calamari

## Resumen

`armenian-htr-calamari` (registrado internamente como `armenian-bibocr-v2`) es un checkpoint de reconocimiento de texto manuscrito (HTR) para armenio, publicado por el proyecto nomikos-project dentro de su sistema BibOCR. El modelo transcribe recortes de linea manuscrita ya segmentados, no paginas completas, y esta pensado para flujos de trabajo con revision humana experta en el bucle.

La version v2 sustituye el bloque convolucional original por un encoder ResNet "slim" con BatchNorm y anade una normalizacion de centrado de trazo obligatoria en inferencia. El modelo es muy pequeno (2,68 M de parametros, repositorio de 0,1 GB) y se distribuye en PyTorch (`best.pt`) y ONNX (`best.onnx`, opset 17, anchura dinamica), lo que permite ejecutarlo en CPU en entornos de digitalizacion de manuscritos.

Su relevancia radica en cubrir un idioma y una tarea con muy pocos modelos publicos: HTR armenio de linea con metricas declaradas (CER 0,0654 en test) y una arquitectura ligera, adecuada para proyectos de bibliotecas digitales y corpus historicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ResNet (stem 3x3 + 3 bloques basicos, anchos 40/60/80, adaptador 1x1 a 60) + 2 LSTM bidireccionales de 200 unidades con dropout 0,3; cabeza CTC |
| Parametros totales | 2,68 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje; entrada de linea con altura 48 px y anchura dinamica) |
| Tipos de cuantizacion | no disponible (exportacion ONNX float32; no se documentan cuantizaciones) |
| Idiomas soportados | armenio (`hy`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`, formato `bibocr-pytorch-v1`, compatible con consumidores `calamari-pytorch-v1`) y ONNX (`best.onnx`, opset 17, entrada `image: (1, time, 48, 1)` float32 mas `image_lengths`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema clasico de HTR basado en CTC: un encoder convolucional de tipo ResNet extrae caracteristicas de la imagen de linea (altura fija de 48 px), dos LSTM bidireccionales de 200 unidades modelan la secuencia y una capa CTC con alfabeto de 96 simbolos produce la transcripcion. La innovacion respecto a la v1 es el cambio de dos bloques convolucionales simples a bloques basicos ResNet con BatchNorm (variante `slim`), ademas de la inclusion obligatoria de la normalizacion de centrado de tinta por columna (`center-normalized`), sin la cual el checkpoint degrada decenas de puntos de CER.

El entrenamiento fue en dos fases: preentrenamiento sobre el corpus de preentrenamiento armenio y ajuste fino sobre el split de finetuning reconstruido en noviembre de 2026. Se uso tamano de lote 16, semilla 1, aumento de datos (5 copias por linea: 2 faciles, 2 moderadas, 1 dificil), EMA 0,99 y parada temprana segun CER de validacion. El checkpoint se evaluo sobre un split de test reservado de 97 lineas.

## Capacidades

- Transcripcion de texto manuscrito armenio en recortes de linea previamente segmentados.
- Salida a nivel de caracter mediante CTC (alfabeto de 96 simbolos).
- Exportacion ONNX con anchura dinamica para integracion en pipelines sin PyTorch.
- Integracion con el ecosistema Calamari/BibOCR y con el repositorio de entrenamiento `kkkamur07/nomikos`.
- No soporta: segmentacion de pagina, deteccion de lineas, otros alfabetos ni transcripcion de folios sin segmentar (explicitamente fuera de alcance).
- No dispone de tool calling, modo agente, razonamiento multi-paso ni capacidades multimodales mas alla de imagen a texto.

## Casos de uso

- Digitalizacion de manuscritos armenios en bibliotecas: tras segmentar las lineas con una herramienta de layout, el modelo transcribe cada recorte y un revisor humano corrige los errores, aprovechando el CER bajo (6,54 %) para reducir el esfuerzo manual.
- Creacion de corpus de entrenamiento para modelos mayores: el checkpoint puede generar transcripciones iniciales de grandes volumenes de lineas que luego se validan y se usan como datos etiquetados.
- Revision experta asistida (expert-in-the-loop): en proyectos de edicion critica, el modelo propone una transcripcion y el filologo la valida, con un exact match del 39,18 % que indica que una parte sustancial de lineas requiere correccion.
- Procesamiento por lotes en servidores sin GPU: al ser un modelo de 2,68 M de parametros con exportacion ONNX, puede ejecutarse en CPU en pipelines de digitalizacion masiva.
- Busqueda y recuperacion en archivos historicos: transcribir lineas para indexar contenido textual y habilitar busqueda sobre documentos manuscritos armenios.
- Integracion en flujos de investigacion reproducibles: el repositorio de entrenamiento y el comando `python -m src.evaluate.bibocr` permiten reevaluar el checkpoint sobre nuevos conjuntos de lineas armenias.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test reservado (97 lineas), no verificados de forma independiente:

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0654 |
| WER (Word Error Rate) | 0,3707 |
| Exact match | 0,3918 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,68 M de parametros el peso en float32 ronda los 11 MB, por lo que la huella de memoria es minima y cabe en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente, y el modelo esta disenado para funcionar tambien en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: PyTorch (`best.pt`) mediante el repositorio `kkkamur07/nomikos` (rama `training-pipeline`), o ONNX Runtime con `best.onnx` (opset 17, anchura dinamica).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. El modelo cubre una combinacion especifica (HTR armenio de linea, arquitectura Calamari/BibOCR ligera) para la que no se aportan alternativas en la documentacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| armenian-htr-calamari (v2) | 2,68 M | no aplica (imagen de linea, altura 48 px) | CER 0,0654; WER 0,3707; exact match 0,3918 | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo transcribe lineas ya segmentadas; no realiza deteccion de layout ni segmentacion de pagina o de lineas.
- Entrenado exclusivamente para armenio (`hy`); no soporta otros alfabetos ni escrituras.
- La normalizacion de centrado de tinta es obligatoria en inferencia: sin ella el rendimiento cae decenas de puntos de CER.
- El WER (0,3707) y el exact match (0,3918) indican que una proporcion significativa de lineas requiere correccion humana; no es adecuado para transcripcion completamente automatica sin revision.
- La evaluacion se realizo sobre solo 97 lineas de test, por lo que las metricas tienen una incertidumbre considerable y no han sido verificadas de forma independiente.
- La licencia no esta disponible, lo que impide confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de usarlo en produccion.
- El checkpoint v1 anterior esta archivado bajo la etiqueta `v1-archived`; los consumidores deben usar la version v2 en `main`/`stable`.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nomikos-project/armenian-htr-calamari
- Version archivada v1: https://huggingface.co/nomikos-project/armenian-htr-calamari/tree/v1-archived
- Repositorio de entrenamiento: `kkkamur07/nomikos` (rama `training-pipeline`)
- Registro de entrenamiento (W&B): https://forge.coreweave.com/personal-space-astha/krrishu-mari/runs/b4sdeg1x
