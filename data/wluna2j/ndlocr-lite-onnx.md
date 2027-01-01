# wluna2j/ndlocr-lite-onnx

## Resumen

NDLOCR-Lite 2.0.0 ONNX es una redistribucion, byte a byte, de los modelos ONNX del sistema de OCR NDLOCR-Lite 2.0.0 publicado por la Biblioteca Nacional de la Dieta de Japon (National Diet Library). No es un modelo entrenado por el autor del repositorio: se trata de un espejo versionado que permite descargar los pesos desde una revision concreta de Hugging Face y verificar cada fichero por SHA-256.

El paquete resuelve un pipeline completo de OCR para documentos japoneses en dos etapas: deteccion de lineas de texto y clasificacion de layout mediante DEIMv2-S (backbone ViT-Tiny destilado de DINOv3, entrada 800x800, 1200 consultas), y reconocimiento de cada linea con tres variantes de PARSeq-tiny especializadas por longitud maxima (30, 50 y 100 caracteres), con un vocabulario de 7.141 caracteres y 17 clases de layout.

Es relevante para desarrolladores que necesiten OCR japones desplegable en entornos sin GPU de gran tamano: los grafos son ONNX de 0,2 GB en total, se ejecutan con onnxruntime y no requieren conversion ni reentrenamiento. La contrapartida es una licencia compuesta (CC BY 4.0 mas la licencia de DINOv3 de Meta) que conviene revisar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector DEIMv2-S (ViT-Tiny destilado de DINOv3) para layout y lineas de texto; reconocedores PARSeq-tiny (3 grafos segun longitud maxima de linea) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica; entrada fija por grafo: 800x800 en el detector, 24x256 / 24x384 / 24x768 en los reconocedores (30, 50 y 100 caracteres) |
| Tipos de cuantizacion | no disponible (solo se distribuyen los grafos ONNX originales; no se indica precision de pesos) |
| Idiomas soportados | japones (juego de 7.141 caracteres en `config/NDLmoji.yaml`) |
| Licencia | CC BY 4.0 (NDLOCR-Lite, National Diet Library) + licencia DINOv3 (Meta) para el backbone del detector; DEIMv2 y PARSeq como arquitecturas bajo Apache-2.0 |
| Formato de pesos | ONNX (4 ficheros) |

## Arquitectura y entrenamiento

El pipeline combina dos componentes. El detector `deim-s-1024x1024-261124.onnx` sigue la arquitectura DEIMv2-S: recibe `images` float32 con forma `[N,3,800,800]` y `orig_target_sizes` int64 `[N,2]`, y devuelve `labels` int64, `boxes` float32, `scores` float32 y `char_count` int64 sobre 1200 consultas. Su backbone es un ViT-Tiny destilado de DINOv3, lo que explica la doble licencia. El campo `char_count` no es decorativo: enruta cada linea al reconocedor adecuado (valor 3 al grafo 24x256, valor 2 al 24x384, y el resto al 24x768), y si la salida llena la capacidad del grafo se relee con el siguiente mayor.

Los reconocedores son tres variantes tiny de PARSeq (`parseq-ndl-24x256-30-tiny-499epoch-261124.onnx`, `parseq-ndl-24x384-50-tiny-278epoch-261124.onnx`, `parseq-ndl-24x768-100-tiny-153epoch-261124.onnx`), entrenados respectivamente 499, 278 y 153 epocas segun indican los nombres de fichero. Procesan un recorte de linea redimensionado a la entrada fija con interpolacion bilineal, conversion RGB a BGR y normalizacion `x / 127.5 - 1`; si el recorte es mas alto que 0,8 de su anchura se rota un cuarto de giro. La decodificacion es argmax sobre el ultimo eje hasta el primer clase 0, con el mapeo `charset_train[i - 1]`.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, ni sobre si se aplico RLHF o DPO: la ficha del autor indica explicitamente que el publicador no declara el origen de los datos de entrenamiento. Tampoco se documenta ningun proceso de ajuste fino por parte del redistribuidor («nada fue convertido ni reentrenado»).

## Capacidades

- Deteccion de lineas de texto y clasificacion de layout con 17 clases definidas en `config/ndl.yaml`.
- Reconocimiento optico de caracteres en japones con un juego de 7.141 caracteres (clase 0 reservada como marcador de fin).
- Enrutado automatico de lineas por longitud estimada (`char_count`) con relectura escalada cuando la salida satura el grafo.
- Procesamiento de recortes de linea con correccion automatica de orientacion para recortes mas altos que anchos.
- Ejecucion sobre onnxruntime, sin dependencia de GPU obligatoria.
- Salidas estructuradas: etiquetas, cajas delimitadoras, puntuaciones y recuento de caracteres por region.
- Soporte de lotes en el detector (`N` en la primera dimension de `images`); los reconocedores reciben una linea por inferencia (`[1,3,24,W]`).
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso, vision general fuera de OCR, ni soporte multilingue fuera del japones.

## Casos de uso

- Digitalizacion de fondos de la Biblioteca Nacional de la Dieta: el pipeline esta pensado para documentos japoneses con estructura de columnas y lineas verticales, y las 17 clases de layout permiten segmentar la pagina antes de reconocer.
- Construccion de corpus de investigacion en humanidades digitales: el reconocedor cubre 7.141 caracteres, lo que reduce los errores en kanji poco frecuentes frente a vocabularios reducidos.
- Archivo de prensa historica y publicaciones periodicas japonesas: el detector devuelve cajas y puntuaciones por linea, utiles para conservar la geometria de la pagina junto al texto extraido.
- Integracion en un servicio de lectura de documentos escaneados con CPU: los 0,2 GB de pesos y la ejecucion con onnxruntime permiten desplegar en contenedores sin GPU.
- Verificacion de integridad en pipelines de datos: al ser un espejo con SHA-256 fijados, un script puede descargar una revision concreta y comprobar cada fichero antes de procesar un lote, evitando derivas de version.
- Identificacion y extraccion de regiones de layout en digitalizaciones masivas: la salida de etiquetas por consulta permite clasificar bloques de pagina antes de aplicar OCR o de descartar zonas no textuales.
- Evaluacion comparativa de motores de OCR japones: al ser copias exactas del upstream, sirve como referencia reproducible sin riesgo de variacion por conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,2 GB en disco incluyendo los cuatro grafos ONNX y los ficheros de configuracion; el detector procesa entradas de 800x800 y los reconocedores de 24x256, 24x384 y 24x768, tamanos compatibles con GPU de consumo.
- GPU recomendadas: no disponible. Por tamano de entrada y arquitectura tiny, cualquier GPU con al menos unos pocos GB de VRAM es suficiente en la practica; no se documentan pruebas con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en cualquier RTX o equivalente reciente, y tambien en CPU via onnxruntime, aunque no se aportan mediciones.
- Opciones de despliegue: onnxruntime (libreria declarada), y por formato ONNX es compatible con ONNX Runtime Web, servidores de inferencia basados en ONNX y frameworks que consuman grafos ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / alcance | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NDLOCR-Lite 2.0.0 ONNX (este) | Detector DEIMv2-S + 3 PARSeq-tiny | Pagina 800x800 y lineas de hasta 30/50/100 caracteres; 7.141 caracteres | Japones | CC BY 4.0 + DINOv3 | ONNX en Hugging Face (espejo) y upstream NDL/GitHub |
| NDLOCR-Lite 2.0.0 upstream | Mismo pipeline | Identico | Japones | CC BY 4.0 + DINOv3 | Publicado por la National Diet Library |
| Otros OCR japoneses open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no OSI: la licencia de DINOv3 de Meta prohibe usos militares o belicos, aplicaciones nucleares, espionaje y desarrollo de armas; se transmite a los receptores, se extingue si se demanda a Meta por los materiales y exige indemnizar a Meta. Debe revisarse antes de cualquier uso comercial.
- La redistribucion no es un modelo propio: es una copia byte a byte de los ONNX publicados por la National Diet Library; el autor no aporta mejoras ni soporte.
- Solo japones: no hay soporte documentado de otros idiomas, y el juego de 7.141 caracteres limita el reconocimiento de simbolos fuera de ese conjunto.
- Limitacion de longitud por linea: los reconocedores estan acotados a 30, 50 y 100 caracteres; lineas mas largas dependen del reescalado al grafo mayor y pueden degradarse.
- Entradas fijas y preprocesado estricto: es necesario respetar el redimensionado bilineal a 24xW, la conversion RGB a BGR y la normalizacion `x / 127.5 - 1`, asi como la rotacion de recortes con proporcion altura/anchura superior a 0,8.
- Propiedad intelectual de los datos: el publicador no declara el origen de los datos de entrenamiento, lo que puede ser relevante para usos con requisitos de procedencia.
- Riesgo de alucinacion: en OCR se traduce en sustituciones o caracteres inventados cuando la imagen tiene baja calidad; no hay documentado un mecanismo de confianza por caracter, solo puntuaciones del detector.
- Sin benchmarks publicados: no hay datos objetivos de precision (CER/WER) en la informacion disponible para decisiones de produccion.
- Metadatos incompletos: el campo de idiomas no esta disponible en la ficha de Hugging Face y el pipeline no esta declarado, pese a que los tags indican OCR y japones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wluna2j/ndlocr-lite-onnx
- Modelos originales de la National Diet Library: https://lab.ndl.go.jp/dataset/ndlocr-lite/onnx/v2/
- Repositorio upstream de NDLOCR-Lite: https://github.com/ndl-lab/ndlocr-lite
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Arquitectura DEIMv2 (Apache-2.0), referenciada en el `NOTICE` del repositorio: no disponible enlace directo
- Arquitectura PARSeq (Apache-2.0), referenciada en el `NOTICE` del repositorio: no disponible enlace directo
