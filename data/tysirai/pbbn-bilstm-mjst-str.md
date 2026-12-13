# tysirai/PBBN-BiLSTM-MJST-STR

## Resumen

PBBN-BiLSTM-MJST-STR es un modelo de reconocimiento de texto en escena (STR, *scene text recognition*) publicado por el usuario tysirai en Hugging Face. Convierte imagenes que contienen texto en la cadena de caracteres correspondiente, una tarea clasica de vision por computador con pipeline `image-to-text`. El nombre sugiere una arquitectura basada en una red de extraccion de caracteristicas (prefijo PBBN) seguida de una capa recurrente bidireccional BiLSTM, entrenada sobre los datasets sinteticos MJSynth y SynthText.

El modelo es muy pequeno: 5.023.589 parametros en formato safetensors, lo que lo situa en la categoria de modelos ligeros desplegables en CPU o GPU de gama baja. Esta orientado a la lectura de palabras recortadas (*cropped word recognition*), no a deteccion de texto en pagina completa, y declara resultados en el banco de pruebas TysirAI STR sobre conjuntos como IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text y TextZoom.

Su relevancia practica es la de un componente OCR especializado y barato computacionalmente, util como bloque dentro de pipelines de digitalizacion documental o lectura de rotulos. La licencia de los pesos es Apache-2.0, aunque el autor advierte que uno de los datasets de entrenamiento (SynthText) tiene terminos de acceso restringidos a investigacion y prohibe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con extraccion de caracteristicas y capa recurrente BiLSTM (detalle exacto no disponible) |
| Parametros totales | 5.023.589 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre datasets sinteticos de texto latino) |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento con restricciones (ver limitaciones) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0.0 GB (reportado) |
| Tarea | image-to-text (reconocimiento de texto en escena) |
| Libreria | tysirai |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna. El identificador del modelo (PBBN-BiLSTM) apunta a una red convolucional de extraccion de caracteristicas seguida de una BiLSTM que modela la secuencia de caracteres, un diseno habitual en STR desde CRNN. No se especifica el numero de capas, el tipo de backbone ni si incorpora un modulo de atencion o un decodificador CTC. Los parametros totales (5,02 millones) son coherentes con un modelo compacto de este tipo.

El entrenamiento se realizo sobre dos datasets sinteticos: MJSynth (texto renderizado sobre fondos variados) y SynthText (texto incrustado en imagenes naturales). No se indica el numero de tokens ni de muestras, la composicion exacta del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO (no aplicables en esta tarea). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en imagenes recortadas de una sola palabra o linea corta.
- Conversion directa de imagen a cadena de texto (pipeline `image-to-text`).
- Entrenado sobre texto sintetico, lo que le permite generalizar a tipografias y fondos variados dentro de los limites de los datasets de prueba.
- No dispone de soporte de tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No se documentan capacidades multilingues; los datasets de entrenamiento son de texto latino.
- No dispone de modo de razonamiento (thinking), vision general, audio ni otras modalidades.
- Rendimiento razonable en benchmarks de palabras recortadas (ver seccion de benchmarks) y muy limitado en escenarios dificiles (curvas, orientaciones multiples, artistico).

## Casos de uso

- Digitalizacion de documentos escaneados: tras un paso de deteccion de regiones de texto, el modelo lee cada recorte de palabra y reconstruye el contenido, gracias a su bajo coste computacional y a su tamano de 5 millones de parametros.
- Lectura de rotulos y senaletica en imagenes: util para inventariar texto visible en fotografias urbanas o de interiores, siempre que el texto aparezca relativamente recto y limpio.
- Preprocesado OCR en pipelines de vision: puede actuar como segundo lector o verificador de un OCR principal, comparando salidas para detectar discrepancias en palabras concretas.
- Extraccion de texto de capturas de pantalla e interfaz de usuario: los recortes de etiquetas y botones suelen ser texto limpio y horizontal, un escenario favorable para el modelo.
- Indexacion de imagenes en bases de datos: generar metadatos textuales a partir de fotos con texto para busqueda posterior, ejecutandolo en CPU por su reducido tamano.
- Prototipado e investigacion en STR: servir como linea base ligera para comparar con modelos mayores en el banco TysirAI STR, sin necesidad de GPU dedicada.
- Filtrado de contenido en plataformas: deteccion de texto ofensivo o marcas de agua textual en imagenes recortadas, con la advertencia de que la precision en escenas complejas es baja.

## Benchmarks y rendimiento

Resultados declarados por el autor en el banco TysirAI STR (version 2026.6, ejecucion 4577c40cee457179). No verificados de forma independiente.

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 81,70 | 93,63 |
| SVT | 81,14 | 92,88 |
| IC03 | 88,92 | 94,23 |
| IC13 | 85,11 | 92,80 |
| IC15 | 61,24 | 82,38 |
| SVTP | 67,44 | 86,23 |
| CUTE80 | 59,38 | 80,10 |
| SVHN | 54,92 | 56,30 |
| COCO-Text-V2 (valid) | 50,73 | 68,96 |
| TextZoom | 77,17 | 88,70 |
| Union14M-L curve | 3,13 | 26,48 |
| Union14M-L multi-oriented | 0,58 | 8,63 |
| Union14M-L artistic | no disponible en la informacion proporcionada | no disponible |

Los resultados son solidos en conjuntos de palabras recortadas relativamente limpias (IC03, IC13, IIIT5K) y caen drasticamente en escenarios dificiles como texto curvo, multi-orientado o artistico, lo que confirma que el modelo esta especializado en lectura de palabras rectas y bien encuadradas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; con 5 millones de parametros, el modelo ocupa unos 20 MB en fp32 y unos 10 MB en fp16.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GPU integrada son suficientes.
- Cabe en cualquier GPU de consumo e incluso en CPU, con latencia de milisegundos por imagen recortada.
- Opciones de despliegue: al ser un modelo con libreria propia (`tysirai`), el despliegue depende de esa libreria; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo). Se puede servir como microservicio HTTP envolviendo la inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto en lotes pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PBBN-BiLSTM-MJST-STR | 5,02 M | STR (image-to-text) | no aplica | Apache-2.0 (pesos) | Hugging Face |
| CRNN (clasico) | ~8-10 M (tipico) | STR | no aplica | variable | Multiples repositorios |
| TrOCR (small) | ~62 M | STR / OCR | no aplica | MIT | Hugging Face |
| PARSeq | ~24 M | STR | no aplica | Apache-2.0 | Hugging Face |

No se dispone de resultados comparativos directos con estos modelos en la informacion proporcionada; la comparacion se limita a ordenes de magnitud de parametros y licencias.

## Limitaciones y advertencias

- El modelo esta disenado para palabras recortadas; no realiza deteccion de texto en pagina completa ni segmentacion.
- Rendimiento muy bajo en texto curvo (3,13 % de word accuracy), multi-orientado (0,58 %) y artistico, por lo que no es apto para escenas no controladas.
- Riesgo de alucinacion: como todo modelo generativo de secuencias, puede producir caracteres plausibles pero incorrectos, especialmente en imagenes borrosas o con ruido.
- Sesgos conocidos: entrenado sobre texto sintetico de alfabeto latino; no se documenta soporte para otros alfabetos, acentos complejos ni escrituras no latinas.
- Limitaciones de licencia: aunque los pesos son Apache-2.0, el autor advierte que SynthText tiene terminos de acceso restringidos a investigacion y prohibe el uso comercial; conviene revisar la procedencia de los datos antes de un despliegue comercial.
- No se documentan cuantizaciones oficiales ni formatos alternativos a safetensors.
- Los benchmarks no estan verificados de forma independiente y proceden de un banco propio del autor.
- No dispone de integracion con ecosistemas estandar (transformers, vLLM), lo que complica el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/PBBN-BiLSTM-MJST-STR
- Banco de resultados TysirAI STR 2026.6: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset MJSynth-STR: https://huggingface.co/datasets/tysirai/MJSynth-STR
- Dataset SynthText-STR: https://huggingface.co/datasets/tysirai/SynthText-STR
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
