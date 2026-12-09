# tysirai/ABINet-STR

## Resumen

ABINet-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado en Hugging Face por el usuario tysirai bajo el identificador `tysirai/ABINet-STR`. Se trata de un modelo de vision especializado en la tarea image-to-text: recibe una imagen recortada que contiene una palabra o linea de texto y devuelve la cadena de caracteres correspondiente. Con 37.049.405 parametros, es un modelo compacto disenado para integrarse en pipelines de OCR donde la deteccion de texto ya se ha resuelto y solo queda la fase de reconocimiento.

El modelo se distribuye con pesos en formato safetensors y licencia Apache-2.0, lo que facilita su uso comercial. La model card lo etiqueta como `hosted` dentro de la libreria `tysirai` y declara entrenamiento sobre un conjunto amplio de datasets de texto en escena (COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO), lo que sugiere cobertura multilingue y de escenas no controladas.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva para la fase de reconocimiento dentro de pipelines OCR, con resultados declarados por el autor que superan el 97% de word accuracy en varios benchmarks clasicos (IIIT5K, SVT, IC03, IC13, CUTE80). La informacion disponible sobre arquitectura interna, datos exactos de entrenamiento y proceso de alineamiento es limitada; los apartados correspondientes lo indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto en escena, image-to-text) |
| Parametros totales | 37.049.405 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (datasets de entrenamiento multilingues: ArT, MLT19, ReCTS, LSVT) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo. El nombre `ABINet` remite al trabajo academico "Read Like Humans: Autonomous, Bidirectional and Iterative Language Modeling for Scene Text Recognition" (arXiv:2103.06495), citado en los tags del repositorio, que propone un reconocimiento de texto en escena con modelado linguistico bidireccional e iterativo. No obstante, la model card no confirma explicitamente que esta implementacion reproduzca dicha arquitectura, por lo que el detalle de capas, mecanismos de atencion y modulo de lenguaje debe considerarse no disponible.

En cuanto a entrenamiento, la model card lista los datasets COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO, pero no especifica el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aumentacion de datos. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El tamano del repositorio (0,1 GB) es coherente con un modelo de 37 millones de parametros en safetensors.

## Capacidades

- Reconocimiento de texto en escena (STR) a partir de imagenes recortadas de palabras o lineas de texto.
- Tarea image-to-text: entrada de imagen, salida de cadena de caracteres.
- Cobertura de escenas no controladas segun los datasets de entrenamiento declarados (ArT, LSVT, RCTW17, ReCTS, TextOCR).
- Posible soporte multilingue derivado de datasets como MLT19, ArT y ReCTS, aunque la model card no detalla los idiomas concretos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision general, audio ni otras capacidades mas alla del reconocimiento de texto.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo reconoce lineas de texto recortadas por un detector previo y devuelve la transcripcion, adecuado por su tamano reducido y su entrenamiento en datasets de documentos como RCTW17 y ReCTS.
- Lectura de matriculas y senalizacion en imagenes de trafico: su rendimiento declarado en SVT, SVTP e IC15 (entornos no controlados) lo hace util para reconocimiento de texto en escenas reales tras la fase de deteccion.
- Extraccion de texto en capturas de pantalla y aplicaciones moviles: con 37 millones de parametros puede ejecutarse en entornos con recursos limitados, integrado en apps de accesibilidad o traduccion.
- Procesamiento de carteles y rotulos comerciales: los datasets ArT y LSVT cubren texto artistico y de escena; el modelo puede emplearse para inventariar texto en imagenes de retail o carteleria.
- Enriquecimiento de catalogos de imagenes: transcripcion automatica del texto presente en fotos para indexacion y busqueda, aprovechando la licencia Apache-2.0 para uso comercial.
- Pipelines OCR en produccion: al ser un modelo especializado en la fase de reconocimiento, se encadena tras un detector de texto (por ejemplo, DBNet) para construir un OCR completo con componentes de licencia permisiva.
- Analisis de documentos historicos o formularios: reconocimiento de campos de texto recortados, con la salvedad de que la calidad dependera del dominio y del idioma, no documentados en detalle.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), medidos sobre los splits de test indicados:

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 98,07 | 99,47 |
| SVT | 97,37 | 99,30 |
| IC03 | 97,30 | 98,66 |
| IC13 | 97,72 | 98,98 |
| IC15 | 88,49 | 95,90 |
| SVTP | 93,80 | 97,74 |
| CUTE80 | 97,22 | 99,28 |
| SVHN | 85,88 | 86,58 |
| COCO-Text-V2 (valid) | 78,78 | 89,98 |
| TextZoom | 94,14 | 97,18 |
| Union14M-L curve | 88,21 | 96,73 |
| Union14M-L multi-oriented | 76,33 | 91,90 |
| Union14M-L artistic | 77,22 | no disponible en el extracto |

No se han publicado en la informacion disponible resultados adicionales ni comparaciones oficiales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 37 millones de parametros en safetensors, el peso en fp32 ronda los 148 MB y en fp16 unos 74 MB, por lo que la VRAM necesaria es muy reducida (estimacion a partir del numero de parametros).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100 para inferencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: la libreria declarada es `tysirai`, no estandar; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo de vision, el despliegue tipico seria via PyTorch/Transformers o el runtime propio de la libreria.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de reconocimiento de texto en escena en la informacion proporcionada para establecer una comparativa rigurosa de parametros, contexto, rendimiento y licencia. Se indica, por tanto, no disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tomarse con cautela.
- No se documentan sesgos conocidos, pero al entrenarse con datasets de escenas reales puede heredar sesgos de dominio e idioma.
- Riesgo de alucinacion: en modelos de reconocimiento de texto, el riesgo se traduce en transcripciones incorrectas o sustituciones de caracteres, especialmente en texto artistico, curvado o multi-orientado (word accuracy del 76-77% en los benchmarks de Union14M-L artistic y multi-oriented).
- Limitaciones de contexto e idioma no documentadas; la cobertura multilingue es inferida de los datasets, no confirmada.
- Restricciones de licencia: pesos y codigo bajo Apache-2.0 permiten uso comercial, pero la licencia de los datos de entrenamiento figura como desconocida, lo que puede ser un caveat legal en produccion.
- El modelo esta disenado solo para la fase de reconocimiento; requiere un detector de texto previo y no procesa imagenes completas de escena por si mismo.
- La libreria `tysirai` es no estandar, lo que puede complicar la integracion en stacks convencionales.
- La fecha de creacion del repositorio (2026-12-05) y el reducido numero de descargas (38) sugieren poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ABINet-STR
- Paper de referencia citado en los tags: https://arxiv.org/abs/2103.06495
- Resultados del leaderboard STR (TysirAI str board 2026.3): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
