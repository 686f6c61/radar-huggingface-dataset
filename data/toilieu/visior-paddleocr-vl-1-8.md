# toilieu/visior-paddleocr-vl-1.8

## Resumen

Visior PaddleOCR-VL-1.8 (`toilieu/visior-paddleocr-vl-1.8`) es un modelo de vision-lenguaje compacto de unos 905,6 millones de parametros totales, resultado de un ajuste fino (finetune) sobre `PaddlePaddle/PaddleOCR-VL-1.8`. Lo desarrolla el usuario `toilieu` y esta especializado en la extraccion de JSON estructurado de interfaz a partir de capturas de pantalla Full HD (1920x1080, redimensionadas a 960x540), con el objetivo de habilitar automatizacion de interfaz tipo "encontrar texto y hacer clic" en GPUs de gama baja.

El modelo combina un codificador visual dinamico de alta resolucion estilo NaViT (congelado, heredado del modelo base) con un decodificador de lenguaje ERNIE-4.5-0.3B (0,3B parametros), que es la unica parte ajustada. Es bilingue ingles-japones en un unico modelo, sin enrutador de idioma, y utiliza un vocabulario nativo de tokens de localizacion (`<|LOC_0|>` a `<|LOC_1000|>`) para emitir centros de clic con dos coordenadas en lugar de poligonos OCR de ocho coordenadas, lo que reduce entre un 40% y un 49% los tokens de salida.

Su relevancia actual radica en que resuelve un problema concreto de los agentes de "computer use": la vinculacion semantica entre etiquetas externas (por ejemplo `Name:` o `氏名：`) y el control clicable real (campo de texto, desplegable o interruptor), ademas de extraer valores ya rellenos en formato `label=value`. Todo ello con un consumo de VRAM de aproximadamente 1,55 GB en `llama.cpp` con cuantizacion `Q4_K_M`, lo que permite ejecutarlo en tarjetas consumer de 6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: codificador visual NaViT de alta resolucion dinamica + decodificador de lenguaje ERNIE-4.5-0.3B |
| Parametros totales | 905.601.648 (~0,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (decodificador de 287 MB + `mmproj` compartido de 841 MB); pesos en safetensors en bfloat16 |
| Idiomas soportados | Ingles (en) y japones (ja), incluidas interfaces mixtas EN/JA |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `PaddlePaddle/PaddleOCR-VL-1.8`, que empareja un codificador visual estilo NaViT con resolucion dinamica y un decodificador ERNIE-4.5-0.3B. En este finetune, tanto el codificador visual como el proyector multimodal permanecen congelados; solo se ajusta el decodificador de lenguaje de 0,3B parametros. El entrenamiento se orienta a la tarea de volcado de pantalla completa a JSON estructurado de UI, con un formato de cable compacto de una linea por elemento: `<CODE><|LOC_cx|><|LOC_cy|><label>[=<value>]`, donde las coordenadas estan normalizadas en el rango 0-999.

La innovacion tecnica principal es el uso del vocabulario nativo de tokens de localizacion del modelo base para emitir centros de clic de dos coordenadas, en lugar de poligonos OCR de ocho coordenadas, lo que reduce la longitud de salida entre un 40% y un 49%. Ademas, el ajuste ensena al modelo a vincular etiquetas externas con el centro clicable del control correspondiente y a extraer valores rellenos en formato `label=value`. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Extraccion de JSON estructurado de interfaz a partir de capturas de pantalla Full HD (redimensionadas a 960x540).
- Clasificacion de elementos de UI en cinco codigos: `B` (boton), `I` (campo de entrada o desplegable), `L` (enlace, pestana o navegacion), `C` (interruptor, casilla o toggle) y `T` (texto o encabezado).
- Emision de centros de clic normalizados (0-999) para cada elemento, con punto de clic dentro del control aunque la etiqueta sea externa.
- Extraccion de valores ya rellenos en campos de entrada en formato `label=value`.
- Soporte bilingue ingles y japones en un unico modelo, con adaptacion automatica a interfaces mixtas EN/JA sin enrutador de idioma.
- Orientado a automatizacion de interfaz y "computer use": vinculacion etiqueta-control y localizacion de texto para hacer clic.
- Soporte de inferencia en `llama.cpp` con cuantizacion GGUF `Q4_K_M`.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio y RPA: el modelo procesa una captura de pantalla y devuelve las coordenadas de clic de botones, campos y enlaces, permitiendo a un agente ejecutar acciones "encontrar texto y hacer clic" con un 100% de acierto en el conjunto de evaluacion en ingles.
- Rellenado de formularios: al extraer `label=value` y el centro clicable de cada campo, un script puede localizar el campo por su etiqueta, leer su valor actual y escribir el nuevo valor, incluso cuando la etiqueta esta fuera del cuadro de texto.
- Agentes de "computer use" en entornos con recursos limitados: con unos 1,55 GB de VRAM en `Q4_K_M`, es viable ejecutar el modelo en GPUs consumer de 6 GB (RTX 3050 6GB) para tareas de automatizacion continua.
- Automatizacion de interfaces japonesas: el modelo cubre interfaces en japones y mixtas EN/JA, util para soporte de aplicaciones localizadas o para operar paneles de administracion en japones.
- Extraccion de datos de paneles y dashboards: el codigo `T` permite capturar textos y encabezados relevantes junto con su posicion, lo que sirve para monitorizar cambios en pantallas o generar inventarios de elementos visibles.
- Pruebas de interfaz automatizadas (QA): la salida estructurada por codigos de elemento permite verificar la presencia, posicion y etiqueta de controles en capturas de regresion visual.
- Asistencia a la accesibilidad: la deteccion de interruptores, casillas y campos con sus etiquetas puede alimentar herramientas que describan o automaticen controles para usuarios con dificultades motoras.

## Benchmarks y rendimiento

Evaluacion sin cache en `llama.cpp` (`Q4_K_M`, `-fa on -ctk q8_0 -ctv q8_0 --cache-ram 0`) sobre 100 pantallas de UI no vistas de 1080p reducidas a 960x540 (50 en ingles y 50 en japones), en una NVIDIA RTX 3070 de 8 GB.

### Ingles (50 pantallas no vistas)

| Metrica | PaddleOCR-VL-1.8 original (`Spotting:`) | visior-enja (`Q4_K_M`) |
|---|---|---|
| Tokens de salida medios | 218,3 | 112,1 (-49%) |
| Latencia E2E real (RTX 3070) | 580 ms | 384 ms (1,51x mas rapido) |
| E2E estimada en RTX 3050 6GB | ~1.403 ms | ~882 ms |
| VRAM total de GPU | 1.546 MB | 1.546 MB |
| `find_text -> click` | 62,77% | 100,0% |
| `label -> control` clic (etiquetas externas) | 0,0% | 100,0% |
| `filled value` exacto (`label=value`) | 0,0% | 100,0% |
| F1 de todos los elementos | 68,36% | 100,0% |

### Japones (50 pantallas no vistas)

| Metrica | PaddleOCR-VL-1.8 original (`Spotting:`) | visior-enja (`Q4_K_M`) |
|---|---|---|
| Tokens de salida medios | 257,4 | 154,7 (-40%) |
| Latencia E2E real (RTX 3070) | 700 ms | 477 ms (1,47x mas rapido) |
| E2E estimada en RTX 3050 6GB | ~1.713 ms | ~1.124 ms |
| VRAM total de GPU | 1.546 MB | 1.546 MB |
| `find_text -> click` | 47,76% | 99,85% |
| `label -> control` clic (etiquetas externas) | 0,0% | 99,62% |
| `filled value` exacto (`label=value`) | 0,0% | 100,0% |
| F1 de todos los elementos | 62,26% | 100,0% |

## Requisitos de hardware

- VRAM estimada: unos 1.546 MB en `llama.cpp` con `Q4_K_M` (decodificador de 287 MB mas `mmproj` compartido de 841 MB); el repositorio en safetensors ocupa 1,8 GB.
- GPU recomendadas: el autor reporta latencias reales en RTX 3070 de 8 GB (384-477 ms) y estimaciones para RTX 3050 de 6 GB (~882-1.124 ms).
- Cabe en GPU consumer: si, en GPUs de 6 GB como la RTX 3050 6GB, segun las estimaciones del autor.
- Opciones de despliegue: `llama.cpp` (build GGUF recomendado para maxima velocidad) y `transformers >= 5.0` con `AutoModelForImageTextToText` y `AutoProcessor`.
- Latencia y throughput: latencia E2E de 384 ms (ingles) y 477 ms (japones) en RTX 3070; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| visior-paddleocr-vl-1.8 | ~0,9B (0,3B decodificador) | no disponible | Captura de UI a JSON, clic y extraccion de valores, EN/JA | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| PaddlePaddle/PaddleOCR-VL-1.8 | ~0,9B (0,3B decodificador) | no disponible | OCR y spotting de texto en imagenes | Apache 2.0 | Hugging Face |
| Modelos OCR-VL generalistas de ~1B | no disponible | no disponible | OCR y descripcion de imagenes | variable | Hugging Face |

El modelo base `PaddleOCR-VL-1.8` obtiene un F1 de todos los elementos del 68,36% en ingles y del 62,26% en japones en la misma evaluacion, frente al 100,0% de visior-enja, y no resuelve la vinculacion de etiquetas externas ni la extraccion de valores rellenos (0,0% en ambas metricas). No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en capturas de UI; no es un OCR generalista ni un modelo de proposito general, y su rendimiento fuera de ese dominio no esta documentado.
- Los benchmarks se han medido sobre 100 pantallas no vistas (50 EN y 50 JA) generadas o seleccionadas por el autor; no hay evaluacion independiente ni conjuntos de prueba publicos.
- El modelo solo cubre ingles y japones; no se garantiza el comportamiento en otros idiomas ni en interfaces con texto en alfabetos distintos.
- Los resultados del 100,0% en F1 y metricas de clic deben interpretarse con cautela: pueden reflejar un conjunto de evaluacion poco diverso o sesgado hacia el formato de entrenamiento.
- No se dispone de informacion sobre sesgos, tasa de alucinacion, longitud de contexto ni datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de `PaddlePaddle/PaddleOCR-VL-1.8`, por lo que conviene verificar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (18 de diciembre de 2026), lo que indica que es un modelo muy reciente y sin validacion de la comunidad.
- En produccion conviene validar la salida JSON frente a errores de formato y considerar el redimensionado obligatorio a 960x540 como parte del pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/toilieu/visior-paddleocr-vl-1.8
- GGUF: https://huggingface.co/toilieu/visior-paddleocr-vl-1.8-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Paper referenciado en los tags: arxiv:2612.04209 (no se ha verificado el enlace directo)
