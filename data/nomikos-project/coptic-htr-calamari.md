# nomikos-project/coptic-htr-calamari

## Resumen

coptic-htr-calamari es un checkpoint de reconocimiento de texto manuscrito (HTR) especializado en copto, publicado por el proyecto nomikos-project. No es un modelo de lenguaje: es un modelo de vision para transcripcion de lineas de manuscritos coptos ya segmentadas, construido sobre la libreria Calamari y con pesos tambien exportados a ONNX. Su relevancia radica en que el copto es una lengua con pocos recursos digitales, y este modelo ofrece una tasa de error de caracter (CER) de 0,0661 sobre el split de test de 238 lineas, un resultado util para flujos de trabajo de humanidades digitales con revision experta.

La version actual es la v2, que sustituye el encoder de dos bloques convolucionales de la v1 por bloques residuales ResNet con BatchNorm (variante slim) y anade normalizacion de centrado de tinta como paso obligatorio de preprocesado. El modelo es muy pequeno (2,68 M de parametros), lo que permite ejecutarlo en CPU sin dificultad. El checkpoint de la rama `main` sigue siendo la v1 por compatibilidad; la v2 se carga con `revision="v2"`.

El modelo esta pensado exclusivamente para transcripcion de recortes de linea coptos y para HTR con humano en el bucle. Quedan fuera de su alcance el analisis de layout a nivel de pagina, otras escrituras y folios sin segmentar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bibocr (encoder ResNet slim + 2 LSTM bidireccionales, CTC) |
| Parametros totales | 2,68 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: imagen de linea, altura 48 px, anchura dinamica) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en float32) |
| Idiomas soportados | copto (cop) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`best.onnx`, opset 17) |

## Arquitectura y entrenamiento

La arquitectura es una red hibrida convolucional-recurrente disenada para reconocimiento de lineas de texto: un encoder ResNet con convolucion stem de 3x3 y tres bloques basicos con BatchNorm, con anchuras 40/60/80 y un adaptador 1x1 que proyecta a 60 canales, seguido de dos LSTM bidireccionales de 200 unidades con dropout 0,3. La salida se decodifica con CTC sobre un charset de 40 caracteres coptos. La altura de linea de entrada es fija en 48 pixeles y la anchura es dinamica.

El entrenamiento se realizo en una sola etapa sobre el split de finetuning, con batch size 16, semilla 1, aumento de datos de cinco copias por linea (dos faciles, dos moderadas, una dificil), EMA de 0,99 y parada temprana sobre el CER de validacion. Los splits se reconstruyeron en noviembre de 2026. Respecto a la v1, la v2 incorpora los bloques residuales con BatchNorm y, de forma critica, la normalizacion de centrado de tinta por columna (dewarping), que es obligatoria en inferencia: sin ella el CER empeora en decenas de puntos.

## Capacidades

- Transcripcion de imagenes de lineas de manuscritos coptos ya segmentadas.
- Reconocimiento de texto manuscrito con decodificacion CTC sobre un alfabeto de 40 caracteres.
- Exportacion ONNX con anchura dinamica para despliegue en entornos sin PyTorch.
- Integracion con la libreria Calamari y con el pipeline de entrenamiento del repositorio nomikos.
- Flujos de HTR con revision experta (expert-in-the-loop).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision general, audio ni modo de pensamiento: es un modelo puramente OCR/HTR.
- Capacidad multilingue limitada al copto; no cubre otras escrituras.

## Casos de uso

- Digitalizacion de fondos coptos en bibliotecas y archivos: el modelo transcribe lineas ya recortadas de manuscritos, lo que permite procesar colecciones completas una vez aplicada la segmentacion de lineas con otra herramienta.
- Proyectos de humanidades digitales con revision experta: el CER de 0,0661 y el exact match de 0,5084 lo hacen adecuado como primera pasada que un filologo corrige, reduciendo el tiempo de transcripcion manual.
- Ediciones criticas asistidas: la salida por linea se puede alinear con la imagen original para generar aparatos de variantes y anotaciones academicas.
- Creacion de corpus de entrenamiento: las transcripciones generadas y corregidas sirven para ampliar el conjunto de datos y reentrenar el modelo con el pipeline `kkkamur07/nomikos`.
- Despliegue ligero en servidores modestos: con 2,68 M de parametros y exportacion ONNX en float32, puede ejecutarse en CPU en pipelines batch sin GPU.
- Investigacion en HTR de lenguas con pocos recursos: sirve como linea base reproducible (semilla, configuracion de aumento y splits documentados) para comparar mejoras arquitectonicas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de 238 lineas (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| CER (test) | 0,0661 |
| WER (test) | 0,4916 |
| Exact match (test) | 0,5084 |

Para referencia, la v1 reporta CER 0,082, WER 0,591 y exact match 0,431. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2,68 M de parametros el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna (RTX 3060 o superior, A100, H100) acelera el procesamiento batch pero no es necesaria.
- Cabe en GPU consumer: si, en todas; tambien funciona en CPU.
- Opciones de despliegue: Calamari (PyTorch), ONNX Runtime con `best.onnx` (opset 17, entrada `(1, time, 48, 1)` float32 mas `image_lengths`), y el pipeline de evaluacion del repositorio nomikos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coptic-htr-calamari v2 | 2,68 M | linea de 48 px de alto, anchura dinamica | 0,0661 | no disponible | Hugging Face |
| coptic-htr-calamari v1 | no disponible | linea de 48 px de alto | 0,082 | no disponible | Hugging Face (rama main) |
| Otros modelos HTR para copto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos comparables de HTR copto en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo solo transcribe lineas ya segmentadas; no realiza deteccion de layout ni segmentacion de pagina.
- Esta limitado al copto y a su alfabeto de 40 caracteres; no reconoce otras escrituras.
- La normalizacion de centrado de tinta es obligatoria en inferencia: omitirla degrada el CER en decenas de puntos.
- El WER de 0,4916 es alto en terminos relativos, lo que indica que la segmentacion de palabras es fragil; el exact match del 50,84 % implica que la mitad de las lineas requieren correccion.
- Riesgo de alucinacion en pasajes danados o con tinta poco clara: el decodificador CTC puede producir caracteres plausibles pero incorrectos.
- La licencia no esta declarada, por lo que el uso comercial no puede asumirse sin consultar al autor.
- Los resultados de benchmark son declarados por el autor y no han sido verificados de forma independiente.
- El checkpoint de la rama `main` es la v1; hay que cargar explicitamente la revision `v2` para obtener la version actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nomikos-project/coptic-htr-calamari
- Rama v2: https://huggingface.co/nomikos-project/coptic-htr-calamari/tree/v2
- Repositorio de entrenamiento: https://github.com/kkkamur07/nomikos (rama `training-pipeline`)
- Registro de entrenamiento en W&B: https://forge.coreweave.com/personal-space-astha/krrishu-mari/runs/69gjdliy
