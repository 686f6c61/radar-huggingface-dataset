# tysirai/PARSeq-STR

## Resumen

PARSeq-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR), es decir, un sistema de vision por computador que transcribe a texto las palabras que aparecen en imagenes del mundo real: rotulos, senalizacion, matricula de vehiculos, carteles o capturas fotograficas. Lo publica el usuario tysirai en Hugging Face bajo licencia Apache-2.0 y con un total de 23.832.671 parametros, lo que lo situa en la gama ligera y apta para despliegue en produccion con recursos moderados.

El modelo resuelve el problema de convertir un recorte de imagen que contiene una palabra o linea de texto en la cadena de caracteres correspondiente. A diferencia de un modelo de lenguaje generativo, PARSeq-STR es un modelo discriminativo de vision, especializado en una unica tarea y entrenado sobre un conjunto amplio de datasets de texto en escena (COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR, entre otros). Su relevancia practica esta en que ofrece precisiones de palabra superiores al 97 % en varios benchmarks clasicos (IIIT5K, SVT, IC03, IC13) con un coste computacional muy bajo.

La ficha se basa en la informacion publicada en la model card y en el model-index del autor. No se dispone de detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento mas alla de los datasets declarados, por lo que esos apartados se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto en escena; nombre PARSeq sugiere arquitectura tipo PARSeq, sin confirmar en la model card) |
| Parametros totales | 23.832.671 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datasets de entrenamiento incluyen texto en latin y posiblemente multilingue, sin detalle) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB |
| Tarea | str/recognition (reconocimiento de texto en escena) |
| Libreria | tysirai |
| Descargas | 39 |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. El identificador "PARSeq" coincide con el nombre de una familia conocida de reconocedores de texto en escena basados en transformer encoder-decoder con permutacion de secuencias, pero esta ficha no puede confirmar que el modelo herede esa arquitectura concreta, por lo que se indica como no disponible. El recuento de parametros (23,8 millones) es coherente con un reconocedor ligero, muy por debajo de los cientos de millones o miles de millones de parametros de los modelos de lenguaje.

En cuanto a los datos de entrenamiento, la model card declara el uso de COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO. No se especifica el numero de imagenes, la composicion exacta del dataset, si hubo aumento de datos, ni si se aplicaron tecnicas de ajuste fino supervisado o preferencias. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o attention lineal, que en cualquier caso no aplicarian a un modelo de este tipo.

## Capacidades

- Reconocimiento de texto en escena: transcribe a texto el contenido de un recorte de imagen que contiene una palabra o linea de texto.
- Manejo de texto en condiciones dificiles: los benchmarks declarados incluyen conjuntos con texto curvado, multi-orientado, artistico y de baja calidad (subconjuntos de Union14M-L).
- Robustez ante variaciones de iluminacion, perspectiva y estilo tipografico, segun los resultados en SVT, SVTP, CUTE80 e IC15.
- Reconocimiento de texto numerico y de matricula: el resultado en SVHN (87,46 % de precision de palabra) sugiere cierta capacidad con cadenas numericas, aunque es el benchmark con peor resultado declarado.
- No dispone de tool calling ni function calling: es un modelo de vision, no un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; los datasets MLT19 y ArT incluyen texto en varios idiomas, pero la model card no detalla que idiomas cubre el modelo final.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera del reconocimiento de texto.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede transcribir recortes de texto impreso en facturas, formularios o libros, con precision superior al 97 % en benchmarks de texto limpio como IIIT5K e IC13, lo que lo hace adecuado para pipelines de OCR por palabra.
- Lectura de matricula y senalizacion en imagenes de trafico: su rendimiento en SVT y SVTP (97,53 % y 94,73 % de precision de palabra) lo hace util para sistemas de lectura automatica de matriculas o carteles en fotogramas de camara.
- Extraccion de texto en capturas de pantalla y apps: con 23,8 millones de parametros y un repo de 0,1 GB, puede ejecutarse en el dispositivo o en un servidor modesto para transcribir texto de interfaces y capturas.
- Moderacion y analisis de imagenes generadas por usuarios: permite detectar y extraer el texto incrustado en imagenes subidas a una plataforma para aplicar filtros de contenido o busqueda.
- Indexacion y busqueda de texto en imagenes: combinado con un detector de texto, el modelo permite construir un indice de palabras presentes en un catalogo de imagenes (por ejemplo, productos o carteles) para busqueda semantica.
- Accesibilidad: transcripcion de texto presente en fotografias para lectores de pantalla o aplicaciones de asistencia a personas con discapacidad visual, con latencia baja gracias al reducido tamano del modelo.
- Automatizacion de inventario y logistica: lectura de etiquetas y codigos en fotos de almacen, donde el texto suele aparecer con perspectivas y orientaciones variables, cubierto por los subconjuntos multi-orientado y curvado de Union14M-L.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente; `verified: false` en todos los casos). La metrica "1 - NED" es uno menos la distancia de edicion normalizada, donde valores mas altos indican mejor rendimiento.

| Dataset | Split | Word accuracy (%) | 1 - NED (%) |
|---|---|---|---|
| IIIT5K | test | 98,37 | 99,62 |
| SVT | test | 97,53 | 99,39 |
| IC03 | test | 97,66 | 98,93 |
| IC13 | test | 98,26 | 99,43 |
| IC15 | test | 89,65 | 96,70 |
| SVTP | test | 94,73 | 98,48 |
| CUTE80 | test | 98,61 | 99,74 |
| SVHN | test | 87,46 | 88,00 |
| COCO-Text-V2 | valid | 81,21 | 91,36 |
| TextZoom | test | 95,31 | 97,96 |
| Union14M-L (curve) | benchmark_curve | 92,42 | 98,19 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 90,94 | 97,23 |
| Union14M-L (artistic) | benchmark_artistic | 82,89 | no disponible en el extracto |

Fuente declarada: TysirAI str board 2026.3, run 7a22922b1d7e7299 (https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (23,8 millones de parametros, aproximadamente 95 MB en fp32); el repo ocupa 0,1 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; una RTX 3060, RTX 4060 o incluso una GPU integrada moderna son suficientes. Para lotes grandes, una T4 o A10 resulta mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de los ultimos diez anos, y tambien en CPU para inferencia por imagen individual.
- Opciones de despliegue: al ser un modelo de vision con pesos safetensors y libreria propia (`tysirai`), el despliegue depende de esa libreria. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por recorte en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de reconocimiento de texto en escena en la informacion proporcionada para establecer una comparativa con cifras verificables. Se indica a continuacion una comparativa estructural basica con alternativas conocidas del mismo ambito, sin datos de rendimiento propios:

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| PARSeq-STR (este modelo) | 23,8 M | STR | Apache-2.0 | Hugging Face (tysirai) |
| TrOCR (Microsoft) | no disponible en esta ficha | STR / OCR | MIT (segun version) | Hugging Face |
| PaddleOCR (reconocedor) | variable por version | OCR / STR | Apache-2.0 | PaddlePaddle / Hugging Face |
| EasyOCR | no disponible en esta ficha | OCR / STR | Apache-2.0 | GitHub / pip |

No se han publicado resultados de benchmarks comparativos en la informacion disponible.

## Limitaciones y advertencias

- Todos los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden del propio autor; deben tomarse como indicativos hasta una evaluacion independiente.
- El rendimiento cae de forma notable en texto en escena natural y no controlado: 81,21 % de precision de palabra en COCO-Text-V2 y 82,89 % en el subconjunto artistico de Union14M-L, frente a mas del 97 % en conjuntos de texto limpio.
- El resultado en SVHN (87,46 %) sugiere menor fiabilidad con cadenas puramente numericas, relevante si se usa para matriculas o codigos.
- No se documentan los sesgos del modelo ni la composicion demografica o linguistica de los datos de entrenamiento; la licencia de los datos de entrenamiento figura como desconocida, lo que es un riesgo para uso comercial en determinadas jurisdicciones.
- Riesgo de alucinacion: como todo reconocedor, puede producir transcripciones plausibles pero incorrectas en imagenes borrosas, con oclusiones o con tipografias no vistas.
- Cobertura de idiomas no documentada: no se puede garantizar el rendimiento en alfabetos no latinos ni en idiomas concretos.
- Dependencia de la libreria `tysirai`: al no estar integrado en ecosistemas estandar como transformers, la integracion en produccion requiere adaptar el codigo o envolver el modelo.
- Modelo con muy poca traccion (39 descargas, 0 likes en el momento de la consulta), por lo que la comunidad y el soporte son limitados.
- La licencia Apache-2.0 cubre codigo y pesos, pero no aclara la licencia de los datos de entrenamiento, lo que conviene revisar antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/PARSeq-STR
- Resultados del leaderboard declarados por el autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Paper de referencia citado en los tags (arXiv:2207.06966): https://arxiv.org/abs/2207.06966
- No se han encontrado en la informacion proporcionada otros enlaces a blogs, repositorios o demos del autor.
