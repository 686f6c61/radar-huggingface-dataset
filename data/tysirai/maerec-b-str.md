# tysirai/MAERec-B-STR

## Resumen

MAERec-B-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Convierte imagenes que contienen texto en la cadena de caracteres correspondiente (pipeline image-to-text) y esta especializado en la lectura de rotulos, senalizacion y texto natural capturado en fotografias, no en documentos escaneados limpios. El modelo forma parte de un ecosistema mas amplio del autor, que incluye un leaderboard propio de STR y datasets derivados de los benchmarks clasicos del area.

El modelo cuenta con 142.265.182 parametros y un repositorio de 0,6 GB en formato safetensors, lo que lo situa en la categoria de modelos ligeros aptos para inferencia en GPU de consumo. Se distribuye bajo licencia MIT tanto para codigo como para pesos, lo que facilita su uso comercial, aunque el autor declara que la licencia de los datos de entrenamiento es desconocida.

La relevancia de esta ficha radica en que MAERec-B-STR declara resultados muy altos en los benchmarks clasicos de STR (por encima del 97 % de word accuracy en IIIT5K, SVT, IC03 e IC13) y mantiene un rendimiento razonable en conjuntos mas dificiles como IC15, SVTP, SVHN o COCO-Text-V2. No obstante, la ausencia de model card detallada, de documentacion sobre arquitectura y de verificacion independiente de los resultados obliga a tratar estas cifras con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto en escena, image-to-text) |
| Parametros totales | 142.265.182 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo. El tag `str/recognition` y el pipeline `image-to-text` indican que se trata de un reconocedor de texto en escena, pero la model card no detalla si emplea un encoder visual tipo ViT, un backbone CNN, un decoder autoregresivo, CTC o una combinacion. El nombre "MAERec" sugiere una posible relacion con tecnicas de masked autoencoding aplicadas al reconocimiento, pero esto no esta confirmado en la informacion proporcionada.

El unico dato de entrenamiento disponible es el dataset declarado: Union14M-L, un corpus a gran escala de texto en escena con anotaciones. No se especifica el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aumentacion de datos. Tampoco se documenta ninguna innovacion tecnica concreta (decodificacion especulativa, atencion lineal, etc.). La referencia arXiv 2307.08723 aparece entre los tags, pero no se ha podido verificar en la informacion proporcionada a que articulo corresponde ni si describe este modelo en concreto.

## Capacidades

- Reconocimiento de texto en escena: extrae cadenas de caracteres a partir de imagenes que contienen texto natural (rotulos, senalizacion, carteles).
- Salida image-to-text: genera la transcripcion textual de la imagen de entrada.
- Manejo de texto curvado y multi-orientado: los benchmarks declarados incluyen categorias `curve` y `multi-oriented` del conjunto Union14M-L.
- Tolerancia a texto artistico y estilizado: se declaran resultados en la categoria `artistic`.
- Robustez ante variaciones de iluminacion y perspectiva: inferida de los resultados en SVT, SVTP e IC15, aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo de vision especializado).
- Capacidades multilingues: no disponible; no se especifican idiomas soportados.
- Capacidades especiales (thinking mode, vision, audio): unicamente vision para lectura de texto; no se documentan otras.

## Casos de uso

- Digitalizacion de rotulos comerciales: el modelo puede transcribir el texto de fotografias de escaparates, carteles y senalizacion viaria, lo que resulta util para inventarios automaticos o sistemas de accesibilidad que lean el entorno al usuario.
- Lectura de matricula y senalizacion en movilidad: con 142 M de parametros y 0,6 GB de pesos, es viable embarcarlo en sistemas de asistencia a la conduccion o en aplicaciones de realidad aumentada que necesiten leer texto en tiempo real.
- Extraccion de texto en imagenes de redes sociales: gracias a su rendimiento declarado en COCO-Text-V2 (83,12 % de word accuracy) y SVHN (87,96 %), puede emplearse para moderacion de contenido o indexacion de imagenes con texto superpuesto.
- Procesamiento de documentos fotografiados con perspectiva: su tolerancia a texto multi-orientado y curvado lo hace adecuado para digitalizar recibos, tickets o paginas capturadas con el movil en angulos no frontales.
- Automatizacion de lectura de paneles y displays: en entornos industriales o de transporte, puede transcribir lecturas de pantallas, contadores o paneles informativos a partir de capturas de camara.
- Preprocesado para pipelines de OCR documental: puede actuar como primer estadio de reconocimiento en escenarios con texto en escena (no escaneado) antes de un post-procesado linguistico o de un modelo de lenguaje que corrija y estructure la salida.
- Investigacion en STR: al estar disponible en safetensors y con licencia MIT, sirve como baseline reproducible para comparar nuevas tecnicas de reconocimiento de texto en escena sobre los benchmarks clasicos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). Se presentan tal cual aparecen en el model-index de la model card.

| Dataset | Split | Word accuracy (%) | 1 - NED (%) |
|---|---|---|---|
| IIIT5K | test | 98,37 | 99,63 |
| SVT | test | 97,53 | 99,45 |
| IC03 | test | 97,21 | 98,58 |
| IC13 | test | 98,54 | 99,43 |
| IC15 | test | 89,17 | 96,19 |
| SVTP | test | 94,11 | 98,06 |
| CUTE80 | test | 98,96 | 99,15 |
| SVHN | test | 87,96 | 88,52 |
| COCO-Text-V2 | valid | 83,12 | 92,13 |
| TextZoom | test | 95,17 | 97,71 |
| Union14M-L (curve) | benchmark_curve | 93,32 | 97,62 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 90,14 | 95,46 |
| Union14M-L (artistic) | benchmark_artistic | 87,22 | 96,47 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos benchmarks, por lo que no es posible establecer una comparacion cuantitativa directa.

## Requisitos de hardware

- VRAM estimada para inferencia: con 142 M de parametros en fp32, el modelo ocupa aproximadamente 0,57 GB de pesos; en fp16 alrededor de 0,28 GB. Sumando activaciones y buffers de imagen, una estimacion razonable es de 1 a 2 GB de VRAM para inferencia en fp16, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM deberia ser suficiente. Se puede ejecutar en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problemas de capacidad.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (GTX 1650 en adelante), dado el reducido tamano del modelo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser un modelo de vision con pesos safetensors y libreria `tysirai`, el despliegue previsible seria mediante la propia libreria del autor o con PyTorch/Transformers si la arquitectura es compatible, lo cual no se especifica.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de 142 M de parametros, se espera una latencia baja (decenas de milisegundos por imagen en GPU moderna), pero no hay datos oficiales que lo confirmen.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos de reconocimiento de texto en escena (como PARSeq, ABINet, MATRN o SVTR) en los mismos benchmarks, ni de sus especificaciones completas, por lo que no es posible construir una comparativa cuantitativa fiable. Se indica "no disponible".

| Modelo | Parametros | Contexto | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAERec-B-STR | 142,3 M | no aplica | 98,37 (declarado) | MIT | Hugging Face |
| Alternativas STR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados no verificados: las cifras de benchmarks proceden del model-index del autor y estan marcadas como `verified: false`; no han sido contrastadas de forma independiente.
- Documentacion escasa: la model card no describe arquitectura, datos de entrenamiento, hiperparametros ni proceso de evaluacion, lo que dificulta la reproducibilidad.
- Licencia de datos desconocida: aunque los pesos y el codigo son MIT, el autor declara que la licencia de los datos de entrenamiento es desconocida, lo que puede generar incertidumbre legal en usos comerciales.
- Idiomas no especificados: no se indica que alfabetos o idiomas cubre el modelo; el rendimiento en texto no latino o en alfabetos mixtos es desconocido.
- Riesgo de alucinacion en la transcripcion: como todo modelo generativo de texto, puede producir caracteres incorrectos o inventados en imagenes de baja calidad, especialmente en los conjuntos mas dificiles (COCO-Text-V2 con 83,12 % de word accuracy, SVHN con 87,96 %).
- Rendimiento degradado en escenas complejas: la caida en IC15 (89,17 %) y en las categorias artistic y multi-oriented de Union14M-L sugiere menor robustez ante texto muy estilizado, ocluido o con perspectivas extremas.
- Sin soporte documentado de cuantizacion: no se indican formatos GGUF, AWQ o GPTQ, lo que limita el despliegue en entornos con restricciones de memoria muy estrictas.
- Modelo especializado: no es un modelo de proposito general; no sirve para generacion de texto libre, razonamiento, codigo ni对话 multi-turno.
- Fecha de publicacion futura: el repositorio figura creado en diciembre de 2026, lo que puede indicar metadatos inconsistentes o un entorno de publicacion no estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MAERec-B-STR
- Leaderboard de resultados STR del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset Union14M-L (referencia de entrenamiento): no se proporciona URL directa en la informacion disponible
- Paper arXiv referenciado en tags (2307.08723): https://arxiv.org/abs/2307.08723
- Repositorio de codigo: no disponible
- Demo: no disponible
