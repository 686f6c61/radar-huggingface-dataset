# tysirai/PARSeq-STR

## Resumen

PARSeq-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado en Hugging Face por el usuario tysirai bajo el identificador `tysirai/PARSeq-STR`. Se trata de un modelo de vision-lenguaje especializado en la tarea image-to-text: recibe una imagen que contiene texto (un recorte de un cartel, una senal, una matricula, un rotulo comercial) y devuelve la cadena de caracteres transcrita. No es un modelo generativo de proposito general, sino un reconocedor de texto dedicado, y debe evaluarse como tal.

El modelo tiene 23.832.671 parametros (unos 23,8 millones), lo que lo situa en la gama ligera: cabe holgadamente en cualquier GPU de consumo e incluso en CPU para inferencia por lotes. El repositorio ocupa 0,1 GB y los pesos se distribuyen en formato safetensors. La licencia declarada es Apache-2.0 tanto para el codigo como para los pesos, si bien la procedencia de los datos de entrenamiento figura como desconocida en la propia model card.

Su relevancia actual radica en el rendimiento declarado en los benchmarks clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text, TextZoom y los subconjuntos de Union14M-L), con tasas de acierto a nivel de palabra que superan el 97 % en varios de ellos. La model card incluye ademas la etiqueta `hosted` y una libreria propia (`tysirai`), lo que sugiere un ecosistema de despliegue gestionado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto en escena, pipeline image-to-text; el nombre sugiere la familia PARSeq, no confirmado en la model card) |
| Parametros totales | 23.832.671 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocidos |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna. El identificador del modelo remite a PARSeq, una familia de reconocedores de texto en escena basados en transformer encoder-decoder con decodificacion autoregresiva permutada, pero la model card no confirma explicitamente esta arquitectura ni describe las capas, la dimension del modelo o el mecanismo de atencion. El dato objetivo disponible es el numero de parametros (23,8 millones), coherente con un reconocedor ligero de este tipo.

En cuanto a los datos de entrenamiento, la model card lista los datasets declarados: COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO. No se especifica el numero de tokens ni de imagenes, la composicion exacta del corpus, ni si hubo etapas de ajuste fino supervisado adicionales, destilacion o tecnicas de aumento de datos. La licencia de los datos de entrenamiento figura como desconocida, lo que constituye una advertencia relevante para uso comercial. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal u otras) en la informacion disponible.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de cadenas de caracteres a partir de recortes de imagen que contienen texto.
- Manejo de texto regular y curvo: los benchmarks declarados incluyen el subconjunto `curve` de Union14M-L con un 92,42 % de precision a nivel de palabra.
- Texto multi-orientado: el subconjunto `multi_oriented` de Union14M-L alcanza un 90,94 % de precision a nivel de palabra.
- Texto artistico o estilizado: el subconjunto `artistic` de Union14M-L reporta un 82,89 % de precision a nivel de palabra.
- Texto en escenas naturales no controladas: resultados declarados en IC15 (89,65 %) y SVTP (94,73 %), que son los benchmarks mas exigentes del conjunto.
- Transcripcion de digitos y texto numerico: SVHN reporta un 87,46 % de precision a nivel de palabra.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo es un reconocedor dedicado, no un modelo de lenguaje generativo.
- Capacidades multilingues: no disponibles; la model card no especifica que idiomas cubre el vocabulario.
- Modo thinking, vision general, audio: no disponible. La unica modalidad de entrada documentada es imagen con texto.

## Casos de uso

- Digitalizacion de documentos y facturas: el modelo puede transcribir recortes de lineas de texto procedentes de escaneos o fotografias de documentos. Su alta precision en IIIT5K (98,37 %) y CUTE80 (98,61 %) lo hace adecuado para texto limpio y bien recortado, que es el regimen tipico de un pipeline de OCR documental por lineas.
- Lectura de matriculas y rotulos en imagenes de trafico: con un 89,65 % en IC15 y un 94,73 % en SVTP, el modelo esta preparado para texto en escenas no controladas con iluminacion variable y perspectiva, escenario habitual en lectores de matricula o señalizacion viaria.
- Extraccion de texto de carteles y senaletica urbana: los subconjuntos `multi_oriented` y `curve` de Union14M-L (90,94 % y 92,42 %) indican robustez ante rotaciones y curvaturas, util para inventariado de rotulos comerciales o carteleria publica.
- Procesamiento de capturas de pantalla y texto digital renderizado: el 87,46 % en SVHN y los buenos resultados en TextZoom (95,31 %) permiten su uso en pipelines de extraccion de texto de interfaces, imagenes de mapas o fotografias de pantallas.
- Moderacion y analisis de contenido visual en redes sociales: la combinacion de texto artistico (82,89 % en `artistic`) y escenas naturales (81,21 % en COCO-Text-V2) permite detectar y transcribir texto superpuesto en imagenes generadas por usuarios, util para filtros de spam o verificacion de marcas de agua textuales.
- Automatizacion de la digitalizacion de archivos historicos o fotografias: con 95,31 % en TextZoom, que evalua texto de baja resolucion ampliado, el modelo puede emplearse en la transcripcion de recortes de baja calidad tras un preprocesado de escalado.
- Integracion en pipelines de vision por computador como etapa de reconocimiento: el modelo es lo bastante pequeno (23,8 M de parametros, 0,1 GB) para ejecutarse junto a un detector de texto en una misma GPU, formando un sistema OCR completo detector + reconocedor con requisitos de memoria minimos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados de forma independiente; `verified: false`). La metrica "1 - NED" es uno menos la distancia de edicion normalizada, donde valores mas altos indican mayor similitud con la transcripcion de referencia.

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
| Union14M-L (artistic) | benchmark_artistic | 82,89 | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos de la misma categoria, ni datos de MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23,8 millones de parametros en precision FP32, los pesos ocupan aproximadamente 95 MB; en FP16, unos 48 MB. La VRAM real necesaria depende del tamano del lote y de la resolucion de las imagenes de entrada, pero en cualquier caso es inferior a 1 GB para lotes moderados.
- GPU recomendadas: cualquier GPU moderna es suficiente. Una NVIDIA RTX 4090, A100 o H100 queda sobredimensionada para este modelo; una RTX 3060, T4 o incluso una GPU integrada puede ejecutarlo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales, y tambien en CPU para inferencia por lotes con latencias aceptables dado el reducido numero de parametros.
- Opciones de despliegue: la model card declara la libreria `tysirai` y la etiqueta `hosted`, lo que apunta a un despliegue gestionado por el autor. No se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI; dado que es un modelo de vision y no un LLM, los runners habituales de LLM no son aplicables directamente y seria necesario un servidor de inferencia de vision (por ejemplo, TorchServe o un endpoint personalizado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de milisegundos por imagen en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos de reconocimiento de texto en escena (por ejemplo, variantes de PARSeq, TrOCR o ABINet) medidos en los mismos benchmarks y con las mismas condiciones. Por tanto, la comparativa cuantitativa figura como no disponible. A modo orientativo estructural, los competidores habituales de esta categoria son reconocedores ligeros de 20-100 millones de parametros con licencias permisivas o de investigacion, pero no se aportan cifras verificables que permitan una tabla comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/PARSeq-STR | 23,8 M | no disponible | ver tabla de benchmarks | Apache-2.0 | Hugging Face |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados no verificados: todos los benchmarks de la model card estan marcados con `verified: false` y proceden de una ejecucion propia del autor (`TysirAI str board 2026.6, run 7a22922b1d7e7299`). Deben tomarse como declaraciones del autor, no como evaluaciones independientes.
- Caida notable en escenas no controladas: la precision a nivel de palabra baja al 89,65 % en IC15 y al 81,21 % en COCO-Text-V2, y al 82,89 % en el subconjunto artistico de Union14M-L. En dominios con mucho ruido, oclusion o estilizacion, el error es considerable.
- Rendimiento limitado en texto numerico: SVHN reporta un 87,46 % de precision a nivel de palabra y un 88,00 % de 1 - NED, el valor mas bajo de la tabla, lo que sugiere dificultades especificas con digitos en escenas naturales.
- Idiomas no documentados: la model card no especifica el vocabulario ni los idiomas cubiertos. No debe asumirse soporte multilingue sin verificacion previa; los datasets de entrenamiento incluyen corpus chinos (RCTW17, ReCTS, LSVT), lo que sugiere cierta cobertura, pero no se confirma.
- Licencia de datos desconocida: aunque los pesos y el codigo son Apache-2.0, la model card declara la licencia de los datos de entrenamiento como `unknown`. Esto introduce incertidumbre juridica para uso comercial en produccion, que conviene evaluar con el autor.
- Riesgo de alucinacion: como todo reconocedor generativo, puede producir transcripciones plausibles pero incorrectas en imagenes ambiguas o de baja calidad; no debe usarse como unica fuente en aplicaciones donde un error de transcripcion tenga consecuencias criticas (por ejemplo, datos financieros o identificadores legales) sin verificacion humana o una etapa de confianza.
- Sesgos: no documentados. Al entrenarse sobre corpus de escenas urbanas y documentos, puede rendir peor en tipografias, alfabetos o dominios poco representados en los datasets declarados.
- Modelo de proposito especifico: no es un modelo de lenguaje general; no soporta generacion de texto libre, razonamiento, codigo ni tool calling. Cualquier uso fuera del reconocimiento de texto en imagen queda fuera de su alcance.
- Dependencia de la libreria `tysirai`: el modelo declara una libreria propia y la etiqueta `hosted`, lo que puede implicar dependencia de un runtime o servicio del autor. Conviene verificar la portabilidad de los pesos safetensors a frameworks estandar antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/PARSeq-STR
- Resultados del leaderboard STR (board 2026.6): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia citado en los tags (arXiv:2207.06966): https://arxiv.org/abs/2207.06966
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT-STR: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03-STR: https://huggingface.co/datasets/tysirai/IC03-STR
- Dataset IC13-STR: https://huggingface.co/datasets/tysirai/IC13-STR
- Dataset IC15-STR: https://huggingface.co/datasets/tysirai/IC15-STR
- Dataset SVTP-STR: https://huggingface.co/datasets/tysirai/SVTP-STR
- Dataset CUTE80-STR: https://huggingface.co/datasets/tysirai/CUTE80-STR
- Dataset SVHN-STR: https://huggingface.co/datasets/tysirai/SVHN-STR
- Dataset COCO-Text-V2-STR: https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR
- Dataset TextZoom-STR: https://huggingface.co/datasets/tysirai/TextZoom-STR
- Dataset Union14M-L-STR: https://huggingface.co/datasets/tysirai/Union14M-L-STR
