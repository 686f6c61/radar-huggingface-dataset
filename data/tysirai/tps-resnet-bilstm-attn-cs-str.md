# tysirai/TPS-ResNet-BiLSTM-Attn-CS-STR

## Resumen

TPS-ResNet-BiLSTM-Attn-CS-STR es un modelo de reconocimiento de texto en escena (Scene Text Recognition, STR) publicado por el usuario tysirai en Hugging Face. Implementa la arquitectura clasica TPS-ResNet-BiLSTM-Attention, un pipeline de vision por computador disenado especificamente para transcribir palabras contenidas en imagenes naturales (letreros, senalizacion, productos, documentos fotografiados) a texto plano. El modelo se distribuye como pesos safetensors con 49.730.297 parametros (aproximadamente 50 millones) y un tamano de repositorio de 0,2 GB, lo que lo situa en la categoria de modelos ligeros aptos para inferencia en CPU y GPU de consumo.

El problema que resuelve es el reconocimiento optico de caracteres en condiciones no controladas: texto curvado, rotado, con perspectiva, iluminacion variable o fondos complejos. Frente a los OCR tradicionales orientados a documentos escaneados, este modelo incorpora un modulo de transformacion de perspectiva (TPS) que rectifica la region de texto antes de extraer caracteres, seguido de un backbone ResNet para extraccion de caracteristicas, una BiLSTM para modelar contexto secuencial y un mecanismo de atencion para la decodificacion. Esta combinacion es la referencia academica establecida en el paper arXiv:1904.01906 (What Is Wrong With Scene Text Recognition Model Comparisons?), que el autor referencia en las etiquetas del repositorio.

Es relevante ahora porque ofrece un punto de partida reproducible y con licencia Apache-2.0 para tareas de STR, con resultados declarados en diez benchmarks publicos (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom) y en los subconjuntos de dificultad de Union14M-L. El modelo esta entrenado sobre MJSynth y SynthText, los dos corpus sinteticos habituales en la literatura de STR, y se publica junto a un leaderboard propio del autor (TysirAI str board 2026.3) que permite contextualizar los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TPS + ResNet + BiLSTM + Attention (STR clasico) |
| Parametros totales | 49.730.297 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos; datos de entrenamiento: desconocido) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema canonico de cuatro etapas para STR: un modulo de transformacion de perspectiva con thin plate splines (TPS) que aprende a rectificar la imagen de entrada; un backbone ResNet que extrae un mapa de caracteristicas visuales; una capa BiLSTM que modela la secuencia de caracteristicas en ambas direcciones para capturar dependencias contextuales entre caracteres; y un decodificador basado en atencion que genera la transcripcion caracter a caracter. El sufijo "CS" del identificador no se documenta en la model card, aunque en la literatura STR suele asociarse a variantes de decodificacion o a configuraciones de "case sensitive" (sensible a mayusculas y minusculas).

El entrenamiento se realizo sobre MJSynth y SynthText, dos datasets sinteticos generados por renderizado de texto sobre fondos reales, que constituyen el estandar de facto para preentrenar modelos de STR antes de un ajuste fino supervisado. La model card no especifica el numero de tokens, la composicion exacta del dataset, ni si hubo etapas de refinamiento con RLHF o DPO (no aplicables en este dominio). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal; el modelo se presenta como una implementacion de referencia de la arquitectura descrita en arXiv:1904.01906.

## Capacidades

- Reconocimiento de texto en escena a partir de imagenes recortadas de palabras (image-to-text, tarea `str/recognition`).
- Manejo de texto curvado y con perspectiva gracias al modulo TPS de rectificacion.
- Reconocimiento de texto rotado y multi-orientado (con rendimiento degradado, ver benchmarks).
- Transcripcion de texto artistico o estilizado (rendimiento limitado).
- Procesamiento de texto en escenas naturales de distinta dificultad (senalizacion, productos, escenas urbanas).
- No soporta tool calling ni function calling: es un modelo de vision puro, no un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el entrenamiento con MJSynth y SynthText esta dominado por texto en ingles.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del reconocimiento de texto.

## Casos de uso

- Digitalizacion de senalizacion urbana: el modelo puede transcribir letreros y placas capturados con camara movil; el modulo TPS corrige la perspectiva tipica de fotografias tomadas en angulo, y la ventana de inferencia es por palabra, adecuada para pipelines de deteccion + reconocimiento.
- Lectura de matriculas y rotulos en imagenes de trafico: con 92,61 % de word accuracy en IC03 (texto de escenas controladas), es utilizable como segundo paso tras un detector de regiones de texto en sistemas de videovigilancia o analitica vial.
- Extraccion de texto en productos y packaging: para catalogacion automatica de inventario a partir de fotos de etiquetas, el modelo ofrece un coste computacional bajo (50 M de parametros) que permite ejecutarlo en dispositivos de borde.
- Preprocesado para pipelines de OCR documental: como etapa de reconocimiento de palabras sueltas en documentos fotografiados con curvatura (libros, recibos arrugados), complementando un OCR de pagina completa.
- Reconocimiento en imagenes de escenas naturales para accesibilidad: transcripcion de texto visible en el entorno para aplicaciones de lectura asistida, con la salvedad de que el rendimiento cae en texto muy rotado o artistico.
- Generacion de datos sinteticos y evaluacion: al estar entrenado sobre MJSynth y SynthText y publicar resultados en diez benchmarks, sirve como baseline reproducible para comparar nuevas arquitecturas de STR en investigacion.
- Moderacion de contenido y busqueda visual: indexacion de texto presente en imagenes subidas por usuarios para busqueda o filtrado, apoyandose en la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`). La metrica "1 - NED" es uno menos la distancia de edicion normalizada.

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 90,70 | 96,85 |
| SVT | 86,71 | 95,19 |
| IC03 | 92,61 | 96,16 |
| IC13 | 92,33 | 96,83 |
| IC15 | 72,80 | 87,62 |
| SVTP | 77,83 | 90,35 |
| CUTE80 | 73,96 | 87,85 |
| SVHN | 62,47 | 64,17 |
| COCO-Text-V2 (valid) | 59,67 | 74,86 |
| TextZoom | 86,94 | 92,82 |
| Union14M-L curve | 11,05 | 42,96 |
| Union14M-L multi-oriented | 1,17 | 10,75 |
| Union14M-L artistic | 34,44 | no disponible en el extracto |

Los resultados en benchmarks clasicos (IIIT5K, IC03, IC13) superan el 90 % de word accuracy, mientras que el rendimiento cae drasticamente en los subconjuntos de dificultad de Union14M-L, especialmente en texto multi-orientado (1,17 %), lo que confirma las limitaciones de la arquitectura ante rotaciones severas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 49,7 M de parametros; en la practica, el cuello de botella es la imagen de entrada, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 y H100, aunque el modelo es lo bastante pequeno como para no aprovechar GPUs de gama alta.
- Cabe holgadamente en GPU de consumo e incluso en CPU: el tamano de 0,2 GB del repositorio permite ejecucion en Raspberry Pi o moviles con runtime adecuado.
- Opciones de despliegue: al no ser un modelo de lenguaje, no aplican vLLM, TGI ni Ollama de forma nativa; el despliegue tipico es via PyTorch/TorchScript, ONNX Runtime o TensorRT. La libreria declarada es `tysirai`, propia del autor, por lo que la integracion requiere el codigo de inferencia correspondiente.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| TPS-ResNet-BiLSTM-Attn-CS-STR (este) | 49,7 M | TPS + ResNet + BiLSTM + Attention | Apache-2.0 | Hugging Face |
| TPS-ResNet-BiLSTM-Attn (referencia arXiv:1904.01906) | ~49 M | Misma familia arquitectonica | Codigo de investigacion | Repositorios academicos |
| TrOCR (Microsoft) | 334 M (base) / 558 M (large) | Transformer encoder-decoder | MIT | Hugging Face |
| PaddleOCR (reconocedores CRNN/SVTR) | variable (5-20 M) | CNN + CTC / SVTR | Apache-2.0 | GitHub / PaddleHub |

La comparativa detallada de rendimiento frente a TrOCR o PaddleOCR no esta disponible en la informacion proporcionada; los resultados de este modelo solo pueden contrastarse contra el leaderboard propio del autor (TysirAI str board 2026.3).

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento con MJSynth y SynthText (texto sintetico en ingles) puede introducir sesgo hacia alfabeto latino y estilos tipograficos sinteticos; el rendimiento en otros alfabetos no esta documentado.
- Riesgo de alucinacion: como todo modelo generativo de texto, puede producir transcripciones plausibles pero incorrectas en imagenes de baja calidad o texto ambiguo; el 1 - NED de 64,17 % en SVHN evidencia este riesgo en dominios alejados del entrenamiento.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje, por lo que no tiene ventana de contexto conversacional; los idiomas soportados no estan documentados.
- Rendimiento muy degradado en texto multi-orientado (1,17 % de word accuracy en Union14M-L multi-oriented) y en texto curvado extremo (11,05 % en Union14M-L curve): no es adecuado para escenas muy complejas sin un detector previo que normalice la orientacion.
- Restricciones de licencia: pesos y codigo bajo Apache-2.0 permiten uso comercial, pero la licencia de los datos de entrenamiento figura como "unknown" en la propia model card, lo que conviene revisar antes de un despliegue comercial.
- Caveat de produccion: la libreria `tysirai` es propia del autor y no es un estandar del ecosistema; la integracion requiere adaptar el codigo de inferencia y validar la compatibilidad de los pesos safetensors.
- Los resultados de benchmarks estan declarados por el autor y no han sido verificados (`verified: false`), por lo que deben tratarse como indicativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/TPS-ResNet-BiLSTM-Attn-CS-STR
- Paper de referencia (arXiv:1904.01906): https://arxiv.org/abs/1904.01906
- Leaderboard del autor (TysirAI str board 2026.3): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Dataset IIIT5K usado en la evaluacion: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT usado en la evaluacion: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03 usado en la evaluacion: https://huggingface.co/datasets/tysirai/IC03-STR
- Dataset IC13 usado en la evaluacion: https://huggingface.co/datasets/tysirai/IC13-STR
- Dataset IC15 usado en la evaluacion: https://huggingface.co/datasets/tysirai/IC15-STR
- Dataset SVTP usado en la evaluacion: https://huggingface.co/datasets/tysirai/SVTP-STR
- Dataset CUTE80 usado en la evaluacion: https://huggingface.co/datasets/tysirai/CUTE80-STR
- Dataset SVHN usado en la evaluacion: https://huggingface.co/datasets/tysirai/SVHN-STR
- Dataset COCO-Text-V2 usado en la evaluacion: https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR
- Dataset TextZoom usado en la evaluacion: https://huggingface.co/datasets/tysirai/TextZoom-STR
- Dataset Union14M-L usado en la evaluacion: https://huggingface.co/datasets/tysirai/Union14M-L-STR
