# tysirai/TPS-ResNet-BiLSTM-Attn-STR

## Resumen

TPS-ResNet-BiLSTM-Attn-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado en Hugging Face por el usuario tysirai. Resuelve la tarea de convertir una imagen que contiene texto (rotulos, senalizacion, capturas, documentos fotografiados) en la cadena de caracteres correspondiente. Emplea la arquitectura clasica TPS-ResNet-BiLSTM-Attn, ampliamente utilizada en la literatura de STR: un modulo de transformacion de perspectiva (TPS) seguido de una red ResNet como extractor visual, una BiLSTM para modelar la secuencia y un decodificador con atencion.

El modelo tiene 49.655.999 parametros y se distribuye en safetensors con un tamano de repositorio de 0,2 GB, por lo que es muy ligero y apto para inferencia en CPU o GPU de gama baja. Se entrenó sobre los datasets sinteticos MJSynth y SynthText, y el autor publica resultados en un conjunto amplio de benchmarks estandar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L).

Es relevante ahora porque ofrece un punto de partida reproducible y de licencia permisiva (Apache-2.0) para pipelines de OCR de lineas de texto, con metricas declaradas en un leaderboard propio del autor. No es un modelo generativo de lenguaje ni un VLM: su ambito es estrictamente el reconocimiento de texto en imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TPS-ResNet-BiLSTM-Attn (transformer no aplicable; red convolucional + recurrente + atencion) |
| Parametros totales | 49.655.999 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento con licencia desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema TPS-ResNet-BiLSTM-Attn descrito en el paper arXiv:1904.01906 (What Is Wrong With Scene Text Recognition Model Comparisons?). El modulo TPS aprende una transformacion de perspectiva que rectifica la linea de texto antes de la extraccion de caracteristicas; a continuacion una ResNet actua como backbone visual, una BiLSTM modela las dependencias secuenciales sobre las features y un decodificador basado en atencion genera la secuencia de caracteres. Es un modelo puramente supervisado para reconocimiento de lineas, no un modelo autorregresivo de lenguaje.

El entrenamiento se realizo sobre MJSynth y SynthText, dos corpus sinteticos de texto renderizado en escena. No se detalla en la informacion disponible el numero exacto de tokens o imagenes, la composicion del dataset, ni si hubo etapas de refinamiento o ajuste fino sobre datos reales. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; se trata de una implementacion estandar de la familia TPS-ResNet-BiLSTM-Attn.

## Capacidades

- Reconocimiento de texto en imagen (image-to-text) a nivel de linea, devolviendo la cadena de caracteres contenida en el recorte.
- Manejo de texto con perspectiva y deformacion geometrica gracias al modulo TPS.
- Modelado de secuencias de caracteres mediante BiLSTM y decodificacion con atencion.
- Aplicable a texto impreso y a texto de escena en condiciones controladas o moderadamente dificiles.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni etiquetas think.
- No es multimodal mas alla del reconocimiento de texto: no genera descripciones, no responde preguntas sobre la imagen ni procesa audio.
- Cobertura multilingue no documentada; los benchmarks publicados son de alfabeto latino en ingles.

## Casos de uso

- Digitalizacion de rotulos y senalizacion: dado un recorte de una senal o cartel, el modelo devuelve el texto para indexarlo en un catalogo o base de datos. Su tamano reducido permite desplegarlo en dispositivos de borde.
- Preprocesado de OCR documental: integrar el modelo como reconocedor de lineas en un pipeline en el que un detector previo (por ejemplo, un detector de texto) recorta las lineas y este modelo las transcribe, aprovechando su bajo coste computacional.
- Lectura de matriculas y etiquetas en imagenes de camara: con lineas bien recortadas y perspectiva moderada, el modelo puede transcribir identificadores cortos; conviene validar antes en el dominio concreto, dado el bajo resultado en algunos benchmarks de Union14M-L.
- Extraccion de texto en capturas de pantalla y documentos fotografiados: util para tareas de archivado o busqueda sobre imagenes de documentos, donde el texto suele ser limpio y horizontal.
- Automatizacion de entrada de datos desde formularios escaneados: reconocimiento de campos de una linea para reducir la introduccion manual, combinado con reglas de validacion posteriores.
- Benchmarking y prototipado de investigacion en STR: al ser ligero y de licencia Apache-2.0, sirve como linea base reproducible para comparar nuevos reconocedores sobre los mismos conjuntos de evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (metricas no verificadas de forma independiente). Word accuracy y 1 - NED (1 menos la distancia de edicion normalizada):

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 87,63 | 96,10 |
| SVT | 86,55 | 95,37 |
| IC03 | 91,98 | 95,83 |
| IC13 | 88,68 | 94,56 |
| IC15 | 71,88 | 87,17 |
| SVTP | 79,07 | 91,11 |
| CUTE80 | 72,92 | 87,63 |
| SVHN | 61,20 | 63,90 |
| COCO-Text-V2 (valid) | 58,36 | 74,11 |
| TextZoom | 82,70 | 91,61 |
| Union14M-L curve | 10,96 | 42,12 |
| Union14M-L multi-oriented | 1,17 | 10,09 |
| Union14M-L artistic | 33,33 | no disponible en el extracto |

Los resultados son solidos en conjuntos de texto regular (IC03, IC13, IIIT5K) y caen de forma marcada en escenarios dificiles: texto curvo (10,96 de word accuracy), multi-orientado (1,17) y artistico (33,33), lo que indica que el modelo no generaliza bien a texto muy deformado o estilizado. No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos en la propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para un modelo de ~50 M de parametros; en la practica el cuello de botella es el tamano de la imagen de entrada, no los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 ofrecen un margen amplio, pero estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo (incluso integradas) y en CPU.
- Opciones de despliegue: al usar una libreria propia (`library_name: tysirai`), no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama (no aplicables a un modelo de vision de este tipo); el despliegue se realizaria con el codigo de la libreria del autor o con una implementacion equivalente de la arquitectura.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera baja latencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros modelos de STR sobre los mismos conjuntos, por lo que no es posible una comparativa numerica fiable. Como referencia cualitativa de la misma familia arquitectonica:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TPS-ResNet-BiLSTM-Attn-STR (este) | 49,66 M | no aplica | Apache-2.0 | Hugging Face |
| Otras variantes TPS-ResNet-BiLSTM-Attn | no disponible | no aplica | variable | repositorios de investigacion |
| Reconocedores STR de la literatura (CRNN, Rosetta, STAR-Net) | no disponible | no aplica | variable | implementaciones publicas |

La comparativa cuantitativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Rendimiento muy bajo en texto curvo, multi-orientado y artistico segun los propios datos del autor (Union14M-L), por lo que no es adecuado para escenas no controladas sin un detector y rectificador previos.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- Sesgos conocidos: no documentados; al entrenarse con datos sinteticos (MJSynth, SynthText) puede tener sesgo hacia tipografias y estilos presentes en esos corpus.
- Riesgo de alucinacion: en reconocimiento de texto se manifiesta como sustituciones o inserciones de caracteres plausibles; la metrica 1 - NED permite cuantificar el error a nivel de caracter.
- Limitaciones de idioma: cobertura multilingue no documentada; los benchmarks son de alfabeto latino en ingles.
- Restricciones de licencia: pesos y codigo bajo Apache-2.0, permisivo para uso comercial; la licencia de los datos de entrenamiento es desconocida, lo que conviene revisar antes de un despliegue comercial.
- Para produccion: validar en el dominio objetivo, aplicar deteccion y rectificacion de lineas previas, y considerar correccion ortografica o diccionarios posteriores para reducir errores.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TPS-ResNet-BiLSTM-Attn-STR
- Paper de referencia (arXiv:1904.01906): https://arxiv.org/abs/1904.01906
- Leaderboard de resultados del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
