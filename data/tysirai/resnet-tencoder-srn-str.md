# tysirai/ResNet-TEncoder-SRN-STR

## Resumen

ResNet-TEncoder-SRN-STR es un modelo de reconocimiento de texto en escenas naturales (scene text recognition, STR) publicado por tysirai en Hugging Face. Convierte recortes de imagen que contienen palabras en su transcripcion textual, por lo que se encuadra en el pipeline image-to-text y se etiqueta como str/recognition. Su nombre indica una combinacion de extractor ResNet, un TEncoder y un decodificador SRN (sequence recognition network), un esquema habitual en el reconocimiento de cadenas de caracteres irregulares.

El modelo tiene 57.301.994 parametros totales y un repositorio de 0,2 GB en formato safetensors. Se entrena con datos sinteticos (MJSynth y SynthText segun la model card) y declara resultados en 13 conjuntos de evaluacion del consorcio TysirAI, con una precision de palabra del 84,6 % en IIIT5K y del 88,2 % en IC03.

Su relevancia actual es acotada: es un modelo pequeno y ligero especializado en una tarea muy concreta (OCR de palabras sueltas en imagenes), con licencia desconocida y sin datos de idiomas declarados. Resulta util como referencia de bajo coste para pipelines de OCR o para estudiar la metodologia de evaluacion de la plataforma TysirAI, pero no es una alternativa generalista a los modelos de vision-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet + TEncoder + SRN (extraccion convolucional y reconocimiento de secuencia, segun la nomenclatura del modelo) |
| Parametros totales | 57.301.994 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento por imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se declaran variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | unknown (desconocida) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla del nombre del modelo, que apunta a un backbone ResNet para extraccion de caracteristicas visuales, una subred TEncoder y un decodificador SRN propio del reconocimiento de texto en escenas. El numero de parametros (57,3 M) es coherente con modelos de vision convolutionales pequenos, no con un transformer de lenguaje.

Los conjuntos de datos declarados en la model card son MJSynth y SynthText, ambos corpus sinteticos de texto renderizado ampliamente usados en investigacion de STR. No se informa del numero de tokens, imagenes, epocas, composicion exacta del dataset ni de si se realizo ajuste finito, RLHF o DPO, que en este dominio no resultan aplicables. Tampoco consta informacion sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en recortes de imagen (OCR de palabras y cadenas cortas en escenas).
- Generacion de transcripcion textual a partir de una imagen, tarea image-to-text.
- Evaluacion y clasificacion de desempeno mediante dos metricas declaradas: word accuracy y 1 - NED (distancia de edicion normalizada).
- Capacidad multilingue: no disponible, no se especifican idiomas.
- Tool calling / function calling: no disponible; no es una capacidad relevante para este tipo de modelo.
- Razonamiento multi-paso y agentes: no disponible; el modelo no esta disenado para ello.
- Modalidades: solo vision de entrada (imagen) y texto de salida; no hay evidencia de soporte de audio ni de modo "thinking".

## Casos de uso

- Digitalizacion de etiquetas y rotulos de producto: se recorta cada epigrafe y se pasa al modelo para obtener el texto; su coste reducido y su tamano (57 M de parametros) permiten embebed-lo en un flujo de inspeccion.
- OCR de senaletica y carteles en fotografia de calle: es su dominio de entrenamiento (MJSynth y SynthText), con resultados declarados de hasta el 88,2 % de word accuracy en IC03.
- Indexacion de imagenes para busqueda: aplicar el modelo a recortes de marcas o texto visible para enriquecer metadatos y habilitar busqueda por contenido textual.
- Validacion automatica de matrculas o codigos alfanumericos en entornos controlados: siempre que se disponga de un recorte de calidad similar a los datos evaluados (IIIT5K, SVT, IC13).
- Limpieza de archivos documentales escaneados: reconocimiento de encabezados, pies o campos cortos como un paso previo a una etapa OCR mas completa.
- Pipeline de investigacion en STR: reproduce resultados de la TysirAI str board 2026.6 y sirve como linea base para comparar nuevos modelos en los mismos conjuntos de evaluacion.
- Extraccion de texto en recortes de aplicaciones moviles o capturas de pantalla con tipografia relativamente limpia (caso cercano a IC13 e IIIT5K).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre conjuntos de evaluacion TysirAI, run 3881f5ed5a89639f:

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K-STR | test | 84,6 | 94,78 |
| SVT-STR | test | 83,93 | 94,22 |
| IC03-STR | test | 88,2 | 93,91 |
| IC13-STR | test | 84,02 | 92,47 |
| IC15-STR | test | 65,05 | 84,49 |
| SVTP-STR | test | 71,63 | 88,68 |
| CUTE80-STR | test | 68,4 | 84,99 |
| SVHN-STR | test | 40,74 | 41,37 |
| COCO-Text-V2-STR | valid | 51,46 | 69,4 |
| TextZoom-STR | test | 78,88 | 89,02 |
| Union14M-L-STR (curve) | benchmark_curve | 6,76 | 39,94 |
| Union14M-L-STR (multi-oriented) | benchmark_multi_oriented | 0,51 | 9,78 |
| Union14M-L-STR (artistic) | benchmark_artistic | 28,67 | no disponible en la informacion proporcionada |

No se han publicado resultados de benchmarks en la informacion disponible para conjuntos como MMLU, HumanEval o GSM8K, ya que el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 57,3 M de parametros en safetensors, la carga en FP32 ronda los 0,23 GB; en FP16/BF16, unos 0,12 GB, mas el overhead de activaciones, por lo que el modelo cabe holgadamente en casi cualquier GPU.
- GPU recomendadas: practicamente cualquier GPU con al menos 1 GB de VRAM; RTX 3060, RTX 4090, A100, H100 o incluso una GPU integrada resultan suficientes para esta tarea.
- Caben en consumer GPU: si, en cualquier GPU de gama baja o media (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: la libreria declarada es "tysirai", no estandar, por lo que el despliegue directo en vLLM, llama.cpp, Ollama o TGI no esta documentado. El formato safetensors permite cargarlo en Python con librerias de vision (PyTorch); para servido habria que envolverlo en un microservicio propio o en una API de inferencia.
- Latencia y throughput estimados: no disponibles; no se informan mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables dentro de la informacion proporcionada. A titulo orientativo, los modelos publicos de STR suelen incluir CRNN, ASTER, MORAN o PARSeq, pero no se cuenta con datos verificados para comparar parametros, contexto, rendimiento o licencia en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Datos disponibles |
|---|---|---|---|---|
| tysirai/ResNet-TEncoder-SRN-STR | 57,3 M | no aplica | unknown | tabla de benchmarks anterior |
| Alternativas STR publicas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia desconocida (unknown): no hay autorizacion explicita para uso comercial ni redistribucion; conviene consultar con el autor antes de integrarlo en produccion.
- Sesgos no documentados: no se informa de la composicion de MJSynth y SynthText, por lo que puede haber sesgo hacia tipografias y fondos sinteticos.
- Riesgo de alucinacion: propio de modelos de reconocimiento; incluso con buena metrica de 1 - NED, puede producir transcripciones incorrectas en textos borrosos o no vistos.
- Limitaciones de contexto e idioma: no se declara soporte multilingue ni alfabetos; los resultados en Unions14M-L (curve 6,76 %, multi-oriented 0,51 %) indican un rendimiento muy bajo en textos curvados, multidireccionales y artisticos.
- Resultados en escenas complejas: la precision en IC15 (65,05 %) y SVTP (71,63 %) es notablemente inferior a la de conjuntos de texto vertical y limpio, lo que limita su uso en fotografia natural sin preprocesado.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento; intentar usarlo fuera de la tarea STR dara resultados pobres.
- Datos de idiomas y tokens no disponibles: no se puede estimar cobertura lexica fuera del dominio sintetico de entrenamiento.
- Metadatos "verified: false" en los benchmarks: los numeros proceden del model-index del autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ResNet-TEncoder-SRN-STR
- Dataset de resultados de la leaderboard: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Referencia arXiv declarada en los tags: https://arxiv.org/abs/2003.12294
- Datasets de evaluacion referenciados en la model card: tysirai/IIIT5K-STR, tysirai/SVT-STR, tysirai/IC03-STR, tysirai/IC13-STR, tysirai/IC15-STR, tysirai/SVTP-STR, tysirai/CUTE80-STR, tysirai/SVHN-STR, tysirai/COCO-Text-V2-STR, tysirai/TextZoom-STR y tysirai/Union14M-L-STR (todos en https://huggingface.co/datasets/).
