# tysirai/ResNet-CTC-STR

## Resumen

ResNet-CTC-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Se trata de un modelo de vision por computador especializado en la tarea image-to-text: recibe una imagen que contiene texto (un rotulo, una senal, una matricula, un cartel) y devuelve la cadena de caracteres correspondiente. No es un modelo de lenguaje generativo, sino un reconocedor de texto puro y duro.

La arquitectura combina un backbone convolucional de tipo ResNet con una cabeza de decodificacion CTC (Connectionist Temporal Classification), un diseno clasico y eficiente para reconocimiento de secuencias sin necesidad de alineamiento explicito entre imagen y caracteres. El modelo cuenta con 44.307.653 parametros (aproximadamente 44,3 millones) y un peso de repositorio de 0,2 GB, lo que lo situa en la gama ligera y facilita su despliegue en hardware modesto.

Su relevancia actual radica en que ofrece un reconocedor de texto en escena con licencia Apache-2.0, entrenado sobre los datasets sinteticos MJSynth y SynthText, y con resultados declarados en el leaderboard propio del autor sobre los benchmarks clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, entre otros). Es una pieza util para pipelines de OCR donde se necesite extraer texto de imagenes de forma local y sin dependencias de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (backbone convolucional) + cabeza CTC |
| Parametros totales | 44.307.653 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |
| Tarea | image-to-text (reconocimiento de texto en escena) |
| Tamano del repositorio | 0,2 GB |
| Libreria | tysirai |

## Arquitectura y entrenamiento

El modelo sigue el paradigma clasico de reconocimiento de texto en escena basado en CNN + CTC. Un backbone ResNet extrae un mapa de caracteristicas de la imagen de entrada, que se reduce a lo largo de la dimension vertical para producir una secuencia de vectores de caracteristicas a lo largo del eje horizontal. Sobre esa secuencia, una cabeza de decodificacion CTC produce la transcripcion final, permitiendo alinear implicitamente la secuencia de caracteristicas con la secuencia de caracteres sin necesidad de anotaciones a nivel de caracter. Este diseno es conocido por su simplicidad, su velocidad de inferencia y su robustez frente a variaciones de longitud del texto.

El entrenamiento se realizo sobre los datasets sinteticos MJSynth y SynthText, segun declara la model card. MJSynth es un corpus de imagenes de texto sinteticas generadas por renderizado de palabras sobre fondos variados, y SynthText genera texto sintetico insertado de forma realista en imagenes naturales. No se dispone de informacion sobre el numero exacto de tokens o muestras, la composicion detallada del dataset, ni sobre si se aplicaron tecnicas de refinamiento como RLHF o DPO (no aplicables en un modelo de reconocimiento). Tampoco se detalla si hubo aumento de datos, curriculum de entrenamiento o tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de texto en escena: extrae la cadena de caracteres contenida en una imagen de texto, incluyendo texto horizontal y, con menor rendimiento, texto curvado o multi-orientado.
- Transcripcion de palabras y lineas cortas de texto sobre imagenes naturales o sinteticas.
- Modelo de vision puro: no genera lenguaje libre, no razona, no responde preguntas ni mantiene conversaciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (no se especifica el alfabeto ni los idiomas cubiertos).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del reconocimiento de texto.
- Salida determinista basada en decodificacion CTC (tipicamente greedy o beam search, no especificado).

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede transcribir lineas de texto impreso en facturas, formularios o tickets, integrandose en un pipeline de OCR previo a la extraccion de campos estructurados.
- Lectura de matriculas y senales en imagenes de trafico: con 84,23 % de word accuracy en SVT y 73,8 % en SVTP, es adecuado para tareas de lectura de texto en escenas controladas, aunque requerira post-procesado y validacion para entornos criticos.
- Extraccion de texto de capturas de pantalla y UI: reconocimiento de etiquetas, botones y menus en imagenes de interfaz para automatizacion de pruebas o accesibilidad.
- Indexado de imagenes con texto: generacion de metadatos textuales a partir de fotografias de carteles, pizarras o rotulos para motores de busqueda internos.
- Preprocesado en pipelines de vision documental: como primer paso de un sistema mayor que combine deteccion de regiones de texto y reconocimiento, aprovechando su bajo peso (0,2 GB) y sus 44,3 millones de parametros para despliegue en CPU o GPU modesta.
- Prototipado rapido y educacion: por su licencia Apache-2.0 y su tamano reducido, sirve como base para experimentar con arquitecturas CNN+CTC y para comparar con reconocedores comerciales en entornos de investigacion.
- Automatizacion de inventario y logistica: lectura de etiquetas y codigos de texto en fotografias de almacen, con validacion humana en los casos de baja confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor en el leaderboard TysirAI str board 2026.6 (run a67d4802ae5ea8e0). No verificados de forma independiente.

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 84,2 | 94,7 |
| SVT | 84,23 | 94,68 |
| IC03 | 88,11 | 93,79 |
| IC13 | 84,93 | 92,91 |
| IC15 | 65,91 | 84,8 |
| SVTP | 73,8 | 89,54 |
| CUTE80 | 68,75 | 86,22 |
| SVHN | 51,64 | 52,72 |
| COCO-Text-V2 (valid) | 52,5 | 70,62 |
| TextZoom | 79,52 | 89,87 |
| Union14M-L curve | 6,43 | 39,68 |
| Union14M-L multi-oriented | 0,66 | 8,98 |
| Union14M-L artistic | 30,78 | no disponible en la informacion |

Los resultados muestran un rendimiento solido en benchmarks de texto horizontal y relativamente limpio (IIIT5K, SVT, IC03, IC13), con caidas notables en escenarios dificiles como texto curvado (6,43 % en Union14M-L curve), multi-orientado (0,66 %) y artistico (30,78 %), lo que refleja las limitaciones tipicas de un modelo entrenado solo con datos sinteticos y sin mecanismos de correccion de orientacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (44,3 millones de parametros, aproximadamente 177 MB de pesos), y en torno a 0,5 GB considerando activaciones y buffers para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una NVIDIA RTX 3060, RTX 4060 o superior permite inferencia en tiempo real. Tambien es viable en GPU de datacenter (A100, H100) para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: al ser un modelo de vision con pesos safetensors y libreria propia (tysirai), el despliegue natural es via la libreria del autor o mediante exportacion a ONNX/TorchScript. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ResNet-CTC-STR | 44,3 M | no aplica | 84,2 | Apache-2.0 | Hugging Face |
| CRNN (clasico CNN+CTC) | variable (tipicamente 8-10 M) | no aplica | no disponible | variable | Multiples repositorios |
| ASTER (CNN+attention) | variable | no aplica | no disponible | variable | Multiples repositorios |
| PARSeq (transformer STR) | variable | no aplica | no disponible | variable | Multiples repositorios |

No se dispone de datos de benchmarks comparables de otros modelos en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas concretas no esta disponible. Cualitativamente, ResNet-CTC-STR se situa en la estela de los reconocedores CNN+CTC clasicos, con un tamano mayor que un CRNN tipico pero con resultados razonables en benchmarks estandar.

## Limitaciones y advertencias

- Entrenado unicamente con datos sinteticos (MJSynth y SynthText): el salto al dominio real puede degradar el rendimiento, como evidencian los bajos resultados en Union14M-L (curva, multi-orientado, artistico) y en SVHN y COCO-Text-V2.
- Rendimiento muy bajo en texto curvado (6,43 %) y multi-orientado (0,66 %): no es adecuado para escenas no frontales sin un paso previo de rectificacion.
- Sesgos conocidos: no documentados, pero al entrenarse con datos sinteticos puede heredar sesgos de las fuentes de renderizado (fuentes tipograficas, idiomas y estilos limitados).
- Riesgo de alucinacion: en un modelo CTC no hay generacion libre, pero puede producir transcripciones incorrectas o inventar caracteres en regiones de bajo contraste o ruido.
- Limitaciones de contexto o idioma: no se especifica el alfabeto ni los idiomas soportados; probablemente limitado al alfabeto latino de los datasets sinteticos.
- Restricciones de licencia: codigo y pesos bajo Apache-2.0, lo que permite uso comercial; sin embargo, la licencia de los datos de entrenamiento figura como "unknown", lo que introduce incertidumbre juridica en produccion.
- Resultados de benchmarks no verificados de forma independiente (campo "verified": false en la model card); deben tomarse como declaraciones del autor.
- No es un modelo de lenguaje: no debe usarse para tareas de generacion, razonamiento o conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ResNet-CTC-STR
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia citado (arxiv:1904.01906): https://arxiv.org/abs/1904.01906
- Dataset MJSynth: https://huggingface.co/datasets/MJSynth
- Dataset SynthText: https://huggingface.co/datasets/SynthText
