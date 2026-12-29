# tysirai/TPS-ResNet-BiLSTM-CTC-STR

## Resumen

TPS-ResNet-BiLSTM-CTC-STR es un modelo de reconocimiento de texto en escena (Scene Text Recognition, STR) publicado por el usuario tysirai en Hugging Face. Resuelve el problema de transcribir cadenas de texto contenidas en imagenes —recortes de palabras o lineas de texto en fotografias, capturas o escaneos— mediante un pipeline de tipo image-to-text. Su nombre anticipa la arquitectura clasica de tres etapas: un modulo de transformacion de perspectiva TPS, un extractor de caracteristicas ResNet, una capa recurrente BiLSTM y una cabeza CTC que decodifica la secuencia de caracteres sin necesidad de segmentacion previa.

El modelo cuenta con 48.958.910 parametros (aproximadamente 49 millones), un tamano de repo de 0,2 GB y se distribuye en formato safetensors bajo licencia Apache-2.0. Fue creado el 2 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, con 520 descargas registradas en el Hub. Su relevancia practica radica en que cubre la tarea de lectura de texto en imagen con un coste computacional muy bajo frente a los modelos vision-language generalistas, y el autor publica resultados en el conjunto de benchmarks estandar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L).

No se dispone de informacion sobre la longitud de contexto (en un modelo de vision por palabras este concepto no aplica de forma convencional) ni sobre idiomas soportados, que el Hub marca como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TPS (transformer de perspectiva espacial) + ResNet + BiLSTM + CTC, segun la nomenclatura del modelo |
| Parametros totales | 48.958.910 (aproximadamente 49 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo y pesos); licencia de los datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Pipeline | image-to-text (subtarea str/recognition) |
| Libreria | tysirai |
| Datasets declarados | MJSynth, SynthText |

## Arquitectura y entrenamiento

La nomenclatura del modelo indica la arquitectura clasica de STR de la revision de Baek et al. (arXiv:1904.01906), referenciada en las etiquetas del repositorio: una red TPS que normaliza la deformacion geometrica del texto, un backbone ResNet para extraer caracteristicas visuales, una BiLSTM que modela el contexto secuencial horizontal y una cabeza CTC (Connectionist Temporal Classification) que produce la transcripcion sin alineamientos explicitos caracter a caracter. Con 49 millones de parametros, es un modelo compacto disenado para inferencia a gran velocidad sobre recortes de palabras.

El entrenamiento declara el uso de los conjuntos sinteticos MJSynth y SynthText, tipicos para preentrenar reconocedores de texto en escena antes de ajustar sobre datos reales. No se ha publicado informacion sobre el numero total de tokens o imagenes de entrenamiento, la composicion detallada del dataset, el uso de RLHF/DPO (poco habitual en esta tarea, donde prima la supervision CTC) ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La ficha del Hub no aporta detalles de hiperparametros, aumentos de datos o fases de fine-tuning.

## Capacidades

- Reconocimiento de texto en imagen (STR): transcribe palabras o lineas de texto contenidas en recortes de imagen, devolviendo la cadena reconocida.
- Normalizacion geometrica mediante TPS: corrige inclinaciones y curvaturas moderadas del texto antes de la extraccion de caracteristicas.
- Decodificacion CTC: produce secuencias de longitud variable sin segmentacion previa de caracteres.
- Manejo de vocabularios alfabeticos habituales en STR: el modelo reporta metricas sobre datasets con alfabeto latino, mayusculas y digitos; el vocabulario exacto no esta detallado.
- Capacidad de procesamiento por lotes de recortes de palabras, adecuada para servidores de inferencia con alto volumen.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, vision generalista ni modo de razonamiento extendido con etiquetas think.
- Capacidades multilingues: no disponibles; el entrenamiento con MJSynth y SynthText sugiere foco en latin alfanumerico, sin confirmacion en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo reconoce palabras recortadas de formularios, facturas o libros escaneados y permite reconstruir el texto linea a linea combinado con un detector de texto previo; sus 49 millones de parametros permiten procesar miles de recortes por GPU y hora.
- Lectura de matricula y rotulacion en imagenes de trafico: recortes de matriculas o carteles se transcriben con el modelo, adecuado por su bajo coste y por su rendimiento en SVT (86,09 % de word accuracy) y SVTP (76,74 %).
- Punto de acceso a OCR en aplicaciones moviles o embebidas: al pesar unos 0,2 GB en safetensors, puede desplegarse en dispositivos con poca memoria o en servidores de borde para lectura de recibos y etiquetas.
- Indexado de texto en imagenes para motores de busqueda: una pipeline de deteccion + este reconocedor permite extraer terminos de fotografias de redes sociales o catalogos y alimentar un indice full-text.
- Verificacion de documentos de identidad o billetes: el modelo puede transcribir campos impresos (nombres, numeros de serie) en recortes normalizados, siempre con revision humana por la tasa de error esperada.
- Automatizacion de revision de etiquetas de producto: lectura de ingredientes, caducidades o codigos en fotografias de envases tomadas por operarios, donde la simplicidad de la arquitectura reduce la huella de despliegue.
- Procesamiento de capturas de pantalla y subtitulos: extraccion de texto de regiones rectangulares de capturas, un escenario donde los recortes son limpios y el modelo rinde cerca de su mejor caso (IC03 con 90,72 % de word accuracy).

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index del Hub, run `a0c87a68f61f954c`, leaderboard TysirAI 2026.6). No estan verificados de forma independiente (`verified: false`).

| Dataset | Split | Word accuracy (%) | 1 - NED (%) |
|---|---|---|---|
| IIIT5K | test | 86,53 | 95,90 |
| SVT | test | 86,09 | 95,44 |
| IC03 | test | 90,72 | 95,03 |
| IC13 | test | 86,48 | 94,19 |
| IC15 | test | 70,00 | 86,65 |
| SVTP | test | 76,74 | 90,73 |
| CUTE80 | test | 71,18 | 87,28 |
| SVHN | test | 58,60 | 60,43 |
| COCO-Text-V2 | valid | 56,48 | 73,45 |
| TextZoom | test | 82,38 | 91,57 |
| Union14M-L curve | benchmark_curve | 10,51 | 43,02 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 0,88 | 9,68 |
| Union14M-L artistic | benchmark_artistic | 30,33 | No disponible |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en los mismos conjuntos, ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: con 48.958.910 parametros en FP32, los pesos ocupan aproximadamente 196 MB; en FP16 unos 98 MB; en int8 unos 49 MB. Suman el overhead de activaciones y del lote, por lo que la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer desde una GTX 1650 o RTX 3050 en adelante es suficiente; para alto rendimiento, A100, H100, L4 o L40S permiten lotes grandes y multiples procesos. Tambien es viable en CPU para lotes pequenos.
- Cabe en GPU consumer: si, practicamente en todas las GPU NVIDIA con soporte CUDA de los ultimos diez anos; incluso en GPU integradas o Apple Silicon mediante conversiones.
- Opciones de despliegue: al distribuirse en safetensors con libreria propia `tysirai`, el despliegue natural es mediante Python con la libreria del autor; para servir en produccion se puede envolver en FastAPI, Triton Inference Server o TorchServe. No consta soporte oficial en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos y no a STR.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, cabe esperar inferencia en milisegundos por recorte en GPU consumer, pero no hay cifras publicadas que lo confirmen.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables (como CRNN, Rosetta, STAR-Net, MORAN o ASTER) sobre estos mismos conjuntos, ni de sus fichas en el Hub, por lo que la comparativa cuantitativa detallada no esta disponible. A modo estructural:

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TPS-ResNet-BiLSTM-CTC-STR (este) | 48,96 M | TPS + ResNet + BiLSTM + CTC | No aplica | Apache-2.0 | Hugging Face (tysirai) |
| CRNN / Rosetta / STAR-Net / ASTER | No disponible | CNN + RNN/atencion + CTC | No aplica | No disponible | No disponible en la informacion |
| Modelos VLM generalistas (tipo Qwen-VL, Llama Vision) | Orden de miles de millones | Transformer multimodal | Decenas de miles de tokens | Variable | Hugging Face |

Frente a los VLM generalistas, este modelo no compite en comprension semantica ni en idiomas multiples, pero si en coste por imagen reconocida y en simplicidad de despliegue para la tarea concreta de transcripcion de palabras.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha publicado un analisis de sesgos del modelo; el entrenamiento con MJSynth y SynthText, de generacion sintetica y alfabeto latino, previsiblemente introduce sesgo hacia tipografias limpias y texto horizontal.
- Riesgo de alucinacion: al ser un modelo discriminativo con CTC y no un modelo generativo, la "alucinacion" no es el fallo tipico; el fallo esperado es la confusion de caracteres o la omision de letras en texto degradado.
- Limitaciones de contexto e idioma: el rendimiento cae drasticamente en escenarios fuera de distribucion. En Union14M-L los resultados declarados son muy bajos: word accuracy del 10,51 % en texto curvo, 0,88 % en texto multi-orientacion y 30,33 % en artistico. En SVHN (digitos en fotos callejeras) baja al 58,60 %, y en COCO-Text-V2 al 56,48 %. Esto limita su uso a recortes relativamente limpios y con orientacion corregida.
- Restricciones de licencia: codigo y pesos bajo Apache-2.0 permiten uso comercial sin obligacion de atribucion publica; sin embargo, la licencia de los datos de entrenamiento figura como desconocida, lo que puede ser un riesgo en despliegues regulados.
- Caveats para produccion: las metricas del model-index no estan verificadas de forma independiente y proceden de un leaderboard gestionado por el mismo autor; el repo tiene como libreria propia `tysirai`, por lo que exige dependencia del codigo del autor, que no se ha publicado en un framework comun como PyTorch o ONNX con interfaz estandar; con 0 me gusta y 520 descargas la comunidad de usuarios es muy reducida, lo que implica poca revision por terceros.
- No incluye deteccion de texto: solo reconoce sobre recortes ya localizados, por lo que necesita una etapa previa de deteccion en el pipeline.
- Los modelos de STR de este tipo suelen requerir diccionario o correccion lexica para alcanzar su mejor precision en benchmarks, pero no se indica si las metricas reportadas usan lexico; el autor no lo aclara en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TPS-ResNet-BiLSTM-CTC-STR
- Paper de referencia de la revision de metodos STR (citado en etiquetas): https://arxiv.org/abs/1904.01906
- Leaderboard de resultados TysirAI (origen de las metricas): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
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
