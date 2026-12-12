# tysirai/MGP-STR-Base-STR

## Resumen
MGP-STR-Base-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face bajo licencia Apache-2.0. Con 147.952.305 parámetros (aproximadamente 148 M) y un repositorio de 0,6 GB, se distribuye en formato safetensors y se integra mediante la librería propia `tysirai`, con pipeline declarado `image-to-text`. Su tarea es convertir recortes de imagen que contienen texto (rótulos, matrículas, carteles, texto impreso o manuscrito) en la cadena de caracteres correspondiente.

El modelo se enmarca en la familia MGP-STR (Multi-Granularity Prediction for Scene Text Recognition), una arquitectura de reconocimiento visual de texto que combina representaciones a nivel de carácter, subpalabra y palabra. Se ha entrenado con los datasets sintéticos MJSynth y SynthText, habituales en este dominio para preentrenar modelos de STR antes de evaluarlos en benchmarks reales. El autor declara resultados en el model-index para once conjuntos de evaluación (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y varios subconjuntos de Union14M-L), con precisión a nivel de palabra entre el 13,95 % y el 96,17 %.

La relevancia actual del modelo es la de un componente ligero y desplegable para pipelines de OCR especializado en texto en escena: al ser pequeño, cabe en GPUs de consumo y puede integrarse como etapa de reconocimiento dentro de sistemas de digitalización, accesibilidad o análisis documental. No obstante, la información pública es escasa (sin model card descriptiva, sin idiomas declarados y con métricas no verificadas), por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MGP-STR (Multi-Granularity Prediction for Scene Text Recognition); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 147.952.305 (aprox. 148 M) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); licencia de los datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |
| Libreria / pipeline | `tysirai` / `image-to-text` |
| Tarea | str/recognition (reconocimiento de texto en escena) |
| Datasets de entrenamiento | MJSynth, SynthText |
| Tamano del repositorio | 0,6 GB |
| Descargas / likes | 54 / 0 |

## Arquitectura y entrenamiento
El nombre del modelo remite a MGP-STR (Multi-Granularity Prediction for Scene Text Recognition), una propuesta que aborda el reconocimiento de texto en escena prediciendo simultaneamente representaciones a distintos niveles de granularidad (caracter, subpalabra y palabra) y fusionandolas para producir la transcripcion final. Esta estrategia busca combinar la robustez de los enfoques basados en vocabulario con la flexibilidad de los modelos sin lexico. La informacion proporcionada no detalla la configuracion exacta de capas, el extractor visual ni el mecanismo de fusion, por lo que estos extremos se consideran no disponibles.

El entrenamiento se realizo sobre MJSynth y SynthText, dos corpus sinteticos generados por renderizado de texto sobre fondos naturales, estandar en la literatura de STR para preentrenar modelos antes de la evaluacion en benchmarks reales. No se especifica el numero de tokens, imagenes o epocas, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO (procedimientos no habituales en este tipo de modelos). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Reconocimiento de texto en escena a partir de recortes de imagen (image-to-text), devolviendo la cadena de caracteres contenida en la imagen.
- Reconocimiento de texto impreso y de texto en condiciones controladas, con alta precision en benchmarks como IIIT5K (96,17 % de word accuracy).
- Cierta tolerancia a texto curvado y artistico, con rendimiento moderado en los subconjuntos correspondientes de Union14M-L.
- Reconocimiento de texto en imagenes naturales y de calle (SVT, SVTP, IC13, IC15), con caida notable en escenas no controladas.
- Reconocimiento de digitos y texto numerico en imagenes tipo SVHN, con rendimiento limitado (64,82 %).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues explicitas.
- No se documentan modos especiales (thinking, vision general, audio); el modelo es especifico de STR.

## Casos de uso
- Digitalizacion de rotulos y carteles: el modelo puede procesar recortes de senalizacion urbana o comercial y extraer el texto para inventarios o bases de datos, aprovechando su buena precision en SVT (95,67 %) e IC13 (94,98 %).
- Lectura de documentos escaneados con texto impreso: como etapa de reconocimiento dentro de un pipeline OCR, es adecuado por su tamano reducido y su entrenamiento en texto sintetico que cubre multiples fuentes tipograficas.
- Accesibilidad visual: integrado en aplicaciones moviles que describan texto presente en el entorno del usuario, con la ventaja de que 148 M de parametros permiten despliegue en dispositivos con recursos limitados.
- Analisis de matriculas y numeros en imagenes: aunque su rendimiento en SVHN es limitado (64,82 %), puede servir como componente inicial en sistemas de lectura de digitos con verificacion posterior.
- Procesamiento de capturas de pantalla y texto de interfaz: util para extraer cadenas de imagenes de UI en tareas de automatizacion de pruebas o scraping visual, siempre que el texto sea predominantemente horizontal y limpio.
- Preprocesado para sistemas de recuperacion documental: el modelo puede transcribir regiones de texto detectadas por un detector previo y alimentar indices de busqueda, con la salvedad de que en escenas complejas (IC15, 83,73 %) la precision cae.
- Filtrado y enriquecimiento de datasets de imagen: puede etiquetar automaticamente recortes de texto en corpus propios, aunque se recomienda validacion humana por el riesgo de errores en texto curvado o artistico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados; fuente: TysirAI str board 2026.6, run e5c36836b559d024):

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 96,17 | 98,69 |
| SVT | test | 95,67 | 98,41 |
| IC03 | test | 94,77 | 96,61 |
| IC13 | test | 94,98 | 96,82 |
| IC15 | test | 83,73 | 91,44 |
| SVTP | test | 90,23 | 94,95 |
| CUTE80 | test | 89,24 | 93,66 |
| SVHN | test | 64,82 | 65,76 |
| COCO-Text-V2 | valid | 67,47 | 79,70 |
| TextZoom | test | 91,05 | 95,29 |
| Union14M-L (curve) | benchmark_curve | 55,23 | 73,44 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 13,95 | 27,31 |
| Union14M-L (artistic) | benchmark_artistic | 52,89 | no disponible en el extracto |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (por ejemplo, precision a nivel de caracter o latencia).

## Requisitos de hardware
- VRAM estimada para inferencia: con 148 M de parametros, en fp32 el modelo ocupa aproximadamente 0,6 GB; en fp16 unos 0,3 GB; en int8 unos 0,15 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; se sugiere NVIDIA T4, RTX 3060, RTX 4090, A10 o A100 para lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer reciente (GTX 1650 en adelante), e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la libreria `tysirai` es la via documentada; al ser un modelo de vision con pesos safetensors, puede exportarse a ONNX o TorchScript para servirlo con ONNX Runtime o Triton. No se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MGP-STR-Base-STR (este) | 148 M | STR, image-to-text | 96,17 (declarado, no verificado) | Apache-2.0 | Hugging Face |
| Alternativas de STR de la familia MGP-STR | no disponible | STR | no disponible | no disponible | no disponible en la informacion proporcionada |
| Otros modelos STR open source (p. ej. PARSeq, ABINet) | no disponible | STR | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa rigurosa con alternativas concretas; se recomienda consultar el leaderboard TysirAI STR referenciado por el autor.

## Limitaciones y advertencias
- Metricas no verificadas: todos los resultados del model-index estan marcados como `verified: false` y proceden de un leaderboard propio del autor, por lo que deben tomarse como indicativos.
- Rendimiento muy bajo en texto multi-orientado (13,95 % de word accuracy en Union14M-L multi-oriented) y bajo en texto curvado (55,23 %) y artistico (52,89 %), lo que limita su uso en escenas no controladas.
- Caida acusada en imagenes naturales de calle (IC15: 83,73 %) y en texto numerico (SVHN: 64,82 %), por lo que no es adecuado como OCR universal.
- Idiomas soportados no declarados: no se puede garantizar el reconocimiento de alfabetos distintos del latino ni de caracteres especiales.
- Sesgos conocidos: no documentados; al entrenarse con datos sinteticos (MJSynth, SynthText) puede presentar sesgos hacia las fuentes y condiciones de renderizado de esos corpus.
- Riesgo de alucinacion: en modelos de reconocimiento se manifiesta como transcripciones plausibles pero incorrectas, especialmente en texto degradado o de baja resolucion; se recomienda umbral de confianza y validacion posterior.
- Licencia Apache-2.0 para codigo y pesos, pero la licencia de los datos de entrenamiento figura como desconocida, lo que puede afectar a la redistribucion o al uso comercial en determinados contextos.
- Model card practicamente vacia: sin instrucciones de uso, sin ejemplos de inferencia y sin documentacion de la API de la libreria `tysirai`, lo que incrementa el coste de integracion.
- Proyecto con muy poca traccion (54 descargas, 0 likes) y sin garantias de mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/MGP-STR-Base-STR
- Leaderboard de resultados STR del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia citado en los tags (arXiv:2209.03592): https://arxiv.org/abs/2209.03592
- Dataset MJSynth: https://www.robots.ox.ac.uk/~vgg/data/text/
- Dataset SynthText: https://www.robots.ox.ac.uk/~vgg/data/scenetext/
