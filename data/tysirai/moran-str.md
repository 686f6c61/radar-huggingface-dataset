# tysirai/MORAN-STR

## Resumen

MORAN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por tysirai en Hugging Face. Se trata de un modelo de vision-lenguaje especializado en image-to-text: recibe como entrada un recorte de imagen que contiene texto y devuelve la transcripcion como cadena de caracteres. Con 20.359.635 parametros y un repositorio de apenas 0,1 GB, esta disenado para cargas de inferencia ligeras.

El modelo parte de la familia MORAN (Multi-Object Rectified Attention Network), una arquitectura de reconocimiento de texto pensada para textos curvados y distorsionados, y la adaptacion STR se ha entrenado con los datasets sinteticos MJSynth y SynthText, los habituales en el dominio. Su relevancia practica radica en que un modelo de ~20M de parametros puede ejecutarse en CPU o en GPUs de gama baja con latencias muy reducidas, lo que lo hace atractivo para pipelines de OCR masivo o despliegues en el borde.

La licencia MIT, tanto para codigo como para pesos, facilita su integracion en productos comerciales. El modelo declara resultados en el tablero propio de tysirai (STR-Leaderboard 2026.6), con word accuracy de 91,1 en IIIT5K y 91,17 en IC03, aunque estas cifras no estan verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de image-to-text de la familia y libreria `tysirai`) |
| Parametros totales | 20.359.635 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (tarea de reconocimiento de imagen a texto, sin contexto de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT (codigo y pesos); licencia de los datos de entrenamiento desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no explicita la arquitectura interna ni el proceso de entrenamiento. La denominacion MORAN alude a la red de atencion multi-objeto desarrollada originalmente para rectificacion y reconocimiento de texto curvado en escena, pero no consta en la informacion proporcionada la configuracion concreta de capas, el tamaño de las imagenes de entrada ni el esquema de decodificacion empleado en esta adaptacion.

Los datos de entrenamiento declarados son dos datasets sinteticos: MJSynth y SynthText, ambos ampliamente utilizados para pretraining de reconocedores de texto en escena. No se indica el numero de tokens ni de imagenes, la composicion de los datos reales de ajuste ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en este tipo de modelo). El autor etiqueta la licencia de los datos de entrenamiento como "unknown", lo que supone una incertidumbre relevante para uso comercial.

## Capacidades

- Reconocimiento de texto en escena (STR) a partir de imagenes: genera la transcripcion de cadenas de caracteres contenidas en un recorte de imagen.
- Tarea de pipeline registrada como `image-to-text` en el Hub.
- Modelo pequeno (20,36M de parametros), adecuado para inferencia en linea o en dispositivos con recursos limitados.
- No se declaran capacidades de generacion de texto libre, razonamiento, codigo, matematicas, tool calling ni despliegue como agente.
- No se declaran capacidades multilingues ni soporte de vision general (deteccion de objetos, captioning); el uso se limita al reconocimiento de texto.
- Licencia MIT en codigo y pesos, lo que permite modificacion y redistribucion.

## Casos de uso

- Digitalizacion de carteles y rotulos en fotografias: el modelo transcribe letreros cortos en escenas naturales, un tipo de imagen con el que obtiene hasta 91,1 % de word accuracy en IIIT5K.
- Lectura automatica de matriculas o placas en condiciones controladas: como reconocedor entrenado en texto en escena, puede encadenarse tras un detector de regiones de texto para extraer la cadena alfanumerica.
- Procesamiento de documentos escaneados de una sola linea (tickets, etiquetas, lineas de direccion): por su bajo coste de parametros, es viable procesar lotes masivos en CPU.
- Indexado de imagenes en repositorios y galerias: extraer texto visible de miniaturas y fotos para enriquecer la busqueda con metadatos.
- OCR de bajo consumo en el borde: con 20,36M de parametros y pesos en safetensors, puede ejecutarse en dispositivos de recursos modestos donde los modelos de vision-lenguaje de miles de millones de parametros no caben.
- Canal de datos en pipelines de analisis visual: combinar el reconocimiento con un postprocesado de reglas o modelos de lenguaje para corregir ambiguedades en textos de escena.
- Evaluacion comparativa de reconocedores STR: el autor publica resultados en una bateria amplia de datasets (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y benchmarks de Union14M-L), lo que facilita usarlo como linea base.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (tarjeta `model-index`), no verificados de forma independiente. Se reportan dos metricas: word accuracy y 1 - NED (uno menos la distancia de edicion normalizada).

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 91,1 | 97,08 |
| SVT | test | 84,54 | 94,0 |
| IC03 | test | 91,17 | 95,01 |
| IC13 | test | 88,77 | 94,2 |
| IC15 | test | 69,23 | 85,3 |
| SVTP | test | 75,5 | 89,03 |
| CUTE80 | test | 79,51 | 90,24 |
| SVHN | test | 49,23 | 51,66 |
| COCO-Text-V2 | valid | 55,21 | 72,01 |
| TextZoom | test | 82,59 | 90,56 |
| Union14M-L (curve) | benchmark_curve | 16,41 | 54,47 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 1,24 | 14,76 |
| Union14M-L (artistic) | benchmark_artistic | 32,33 | 72,22 |

La fuente declarada es el tablero "TysirAI str board 2026.6, run c386dc9336b39db6", alojado en `https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial, pero con 20,36M de parametros y pesos en safetensors el modelo ocupa del orden de decenas de MB en precision estandar, por lo que cabria en cualquier GPU consumer actual (RTX 3060/4060/4090, incluso iGPU).
- Con cuantizacion a 8 bits o 4 bits, el modelo escala a decenas o pocos MB, ejecutable en CPU.
- GPU recomendadas: no requiere GPU dedicada; para lotes grandes conviene una GPU de gama media como T4, L4 o RTX 4090.
- Cabe en GPU consumer: si, por su tamano reducido.
- Opciones de despliegue: el Hub no documenta soporte para vLLM, llama.cpp, Ollama ni TGI; libreria declarada `tysirai`, por lo que el despliegue dependera de la implementacion del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de especificaciones detalladas de modelos comparables (parametros, contexto, licencia y rendimiento de alternativas STR), por lo que no es posible construir una comparativa cuantitativa fiable.

| Modelo | Parametros | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| tysirai/MORAN-STR | 20,36M | MIT | Hugging Face Hub | Reconocimiento de texto en escena, image-to-text |
| Alternativas STR (p. ej. familia MORAN original) | No disponible | No disponible | No disponible | Dato no recogido en la informacion proporcionada |
| Alternativas vision-lenguaje genericas | No disponible | No disponible | No disponible | No son directamente comparables en la tarea STR |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y marcados como no verificados (`verified: false`); deben tomarse con cautela.
- Cae notablemente en escenas complejas: SVHN 49,23 % de word accuracy, COCO-Text-V2 55,21 % y, sobre todo, los benchmarks de Union14M-L (1,24 % en multi-oriented y 16,41 % en curve), lo que evidencia un rendimiento muy bajo en texto orientado, curvado o artistico.
- No se documentan idiomas soportados; con entrenamiento en MJSynth y SynthText (mayoritariamente latin), el reconocimiento de alfabetos no latinos es dudoso.
- La licencia de los datos de entrenamiento figura como "unknown", lo que introduce incertidumbre sobre el uso comercial pleno aunque los pesos sean MIT.
- No se documentan sesgos especificos ni tasas de alucinacion; en OCR, el fallo tipico es la sustitucion de caracteres cuando la imagen es ambigua o de baja calidad.
- El modelo esta restringido a reconocimiento de texto recortado; no detecta regiones de texto ni interpreta documentos completos por si mismo.
- Riesgo de sobreajuste a textos sinteticos (MJSynth y SynthText), visible en la caida de rendimiento en dominios reales complejos.
- La libreria de inferencia `tysirai` y el caracter `hosted` implican que el autor puede prestar el servicio a traves de su infraestructura; no se detallan condiciones de servicio ni garantias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MORAN-STR
- Tablero de resultados STR (fuente de los benchmarks): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia citado en los tags (arXiv 1901.03003): https://arxiv.org/abs/1901.03003
- Datasets citados (MJSynth, SynthText): https://huggingface.co/datasets/MJSynth y https://huggingface.co/datasets/SynthText (referencias de los tags del modelo)
