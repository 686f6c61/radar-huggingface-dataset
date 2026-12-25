# VinyVan/soloni-114m-tdt-ctc-v1

## Resumen
`soloni-114m-tdt-ctc-v1` es un modelo de reconocimiento automatico del habla (ASR) para bambara (codigo `bm`), desarrollado por VinyVan como ajuste fino del modelo `RobotsMali/soloni-114m-tdt-ctc-v0` del proyecto RobotsMali. Emplea la arquitectura hibrida FastConformer-TDT-CTC de NVIDIA NeMo: un encoder FastConformer con reduccion de secuencia mediante convoluciones separables en profundidad (downsampling 8x) y dos decodificadores entrenados conjuntamente, un decodificador TDT autorregresivo y un decodificador CTC.

Con 114 millones de parametros, el modelo esta orientado a escenarios de recursos limitados y a una lengua con muy pocos recursos digitales como el bambara. Se ha ajustado sobre el subconjunto revisado por humanos del conjunto `RobotsMali/kunkado` (aproximadamente 40 horas de audio transcrito) durante 100.551 pasos, y publica metricas WER y CER de forma independiente para cada decodificador.

Su relevancia actual radica en que proporciona una base abierta (licencia CC-BY-4.0) y ligera para construir sistemas de transcripcion en bambara, con la posibilidad de elegir en inferencia entre decodificacion CTC (mas rapida y con menor error en los benchmarks declarados) y TDT (autorregresiva, con simulacion de duraciones de token). Es un modelo en fase de investigacion activa, segun advierte el propio autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT-CTC hibrida (encoder FastConformer con downsampling 8x y dos decodificadores: TDT y CTC) |
| Parametros totales | 114M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de duracion variable; no se especifica limite maximo) |
| Tipos de cuantizacion | no disponible (pesos PyTorch/NeMo; no se documentan formatos cuantizados) |
| Idiomas soportados | bambara (`bm`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (formato nativo de NeMo, libreria `nemo`; tamano del repositorio 0,5 GB) |

## Arquitectura y entrenamiento
El modelo usa una arquitectura hibrida FastConformer-TDT-CTC implementada en NVIDIA NeMo (`EncDecHybridRNNTCTCBPEModel`). FastConformer es una variante optimizada del Conformer que aplica un downsampling convolucional separable en profundidad de 8x, lo que reduce la longitud de la secuencia antes de las capas de atencion y disminuye el coste computacional. El modelo incorpora dos cabezas de decodificacion independientes pero entrenadas de forma conjunta: un decodificador TDT (Token-and-Duration Transducer), autorregresivo y con prediccion de duraciones, y un decodificador convolucional con perdida CTC. En inferencia se puede seleccionar cual usar; por defecto la rama principal es TDT.

El ajuste fino se realizo a partir de `RobotsMali/soloni-114m-tdt-ctc-v0` durante 100.551 pasos con NeMo, sobre el subconjunto revisado por humanos del dataset `RobotsMali/kunkado`, de unas 40 horas de habla en bambara. Los textos se normalizaron con la libreria `bambara-normalizer` antes del entrenamiento (normalizacion de numeros, eliminacion de puntuacion y de etiquetas). El tokenizador se entreno sobre las transcripciones del conjunto de entrenamiento de `RobotsMali/kunkado`. No se documentan en la informacion disponible detalles sobre el numero total de tokens de audio, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades
- Transcripcion de voz a texto en bambara (`bm`) con audio de entrada de 16 kHz mono; el preprocesador del modelo remuestrea audios de mayor frecuencia de muestreo.
- Decodificacion dual seleccionable: CTC (convolucional) y TDT (transducer con duraciones de token).
- Salida como objeto hypothesis de NeMo con el texto transcrito en el atributo `text`.
- Ejecucion en GPU mediante CUDA Graphs en el decodificador TDT, con opcion de desactivarlas si el entorno no las soporta.
- Capacidad de ajuste fino posterior mediante NeMo (`nemo-toolkit['asr']`).
- No se documentan capacidades de diarizacion, traduccion, deteccion de emociones, tool calling, agentes ni vision.

## Casos de uso
- Transcripcion de voz y notas por voz en bambara: el modelo admite audios de frecuencia variable y los remuestrea internamente a 16 kHz, por lo que puede integrarse en aplicaciones moviles o web que graben con microfonos estandar y generen transcripciones en formato texto.
- Atencion ciudadana y servicios publicos por voz: un servicio de informacion telefónica o de mensajeria de voz en bambara puede usar el modelo para convertir la consulta hablada en texto antes de un procesamiento posterior; su tamano de 114M permite desplegarlo en infraestructura modesta.
- Generacion de subtitulos y archivo de contenido audiovisual: permite transcribir grabaciones de radio, podcasts o videos en bambara para crear subtitulos o indices de busqueda, con la advertencia de revisar manualmente por el WER del 39 %.
- Documentacion linguistica y corpus orales: investigadores pueden transcribir grabaciones de campo para construir corpus de bambara y, mediante el ajuste fino con NeMo, adaptar el modelo a dialectos o dominios especificos.
- Microfono virtual y dictado en entornos de baja conectividad: el modelo puede ejecutarse por GPU o CPU con PyTorch/NeMo y usarse como backend de dictado en aplicaciones off-line.
- Evaluacion y punto de partida para investigacion ASR de bajos recursos: como base preentrenada con licencia CC-BY-4.0 y codigo de entrenamiento publico, sirve de referencia reproducible para comparar tecnicas de ajuste fino en lenguas africanas.
- Verificacion de calidad en pipelines de transcripcion: al disponer de dos decodificadores (CTC y TDT), se pueden comparar sus salidas para detectar segmentos de baja confianza y dirigir la revision humana.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index y la model card (no verificados). Metricas greedy sin modelo de lenguaje externo:

| Benchmark | Decodificador | WER (%) | CER (%) |
|---|---|---|---|
| Kunkado (test) | CTC | 39,13 | 20,98 |
| Nyana Eval (test) | CTC | 39,44 | 20,50 |
| Kunkado (test) | TDT | 42,76 | 25,99 |
| Nyana Eval (test) | TDT | 40,19 | 22,30 |

En estos datos el decodificador CTC obtiene menor WER y CER que el TDT en ambos conjuntos. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 114M de parametros en precision de 32 bits los pesos ocupan aproximadamente 0,45 GB y en 16 bits unos 0,23 GB, a lo que hay que sumar las activaciones y el estado del decodificador, por lo que deberia caber con holgura en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no se especifican. Funciona con CUDA para el decodificador TDT con CUDA Graphs; si la GPU o la version de CUDA no lo soportan, hay que desactivar `use_cuda_graph_decoder` para evitar un error de CUDA.
- GPU consumer: por tamano de parametros (114M) es compatible con GPU consumer como las de la familia RTX 4090 o inferiores; no se aportan cifras de latencia por modelo concreto.
- Opciones de despliegue: NVIDIA NeMo (`nemo-toolkit['asr']`) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (modelo de audio y formato NeMo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos de otros modelos ASR en bambara en la informacion proporcionada. La unica comparacion documentada es con su modelo base de partida:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| VinyVan/soloni-114m-tdt-ctc-v1 | 114M | no disponible | cc-by-4.0 | Hugging Face | WER 39,13 % (Kunkado, CTC), CER 20,98 % |
| RobotsMali/soloni-114m-tdt-ctc-v0 | 114M (segun nombre) | no disponible | no disponible | Hugging Face | no disponible |

Otros modelos comparables de la misma categoria (ASR para lenguas africanas de bajos recursos): no disponible.

## Limitaciones y advertencias
- Modelo en fase de investigacion activa: el autor advierte que la generalizacion a todas las condiciones de habla y dialectos puede ser limitada.
- WER alto (39,13 %–42,76 %) incluso en sus propios benchmarks, y CER del 20,5 %–26 %: las transcripciones requieren revision humana para usos criticos.
- Entrenado unicamente en bambara (`bm`): no soporta otros idiomas ni se documenta deteccion de idioma.
- Datos de entrenamiento limitados (unas 40 horas de audio revisado); puede sufrir sesgos hacia las condiciones acusticas y dominios presentes en el dataset Kunkado.
- Riesgo de alucinacion de texto en segmentos ruidosos o silenciosos, comun en decodificadores transcriber; no se documentan medidas especificas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene verificar los terminos del modelo base y de los datasets fuente antes de producción.
- El decodificador TDT usa CUDA Graphs por defecto; en entornos sin soporte puede lanzar `RuntimeError: CUDA error: invalid argument` y hay que desactivarlo explicitamente.
- Las metricas declaradas no estan verificadas (`"verified": false` en el model-index).

## Enlaces
- Hugging Face: https://huggingface.co/VinyVan/soloni-114m-tdt-ctc-v1
- Modelo base: https://huggingface.co/RobotsMali/soloni-114m-tdt-ctc-v0
- Dataset Kunkado: https://huggingface.co/datasets/RobotsMali/kunkado
- Dataset Nyana Eval: https://huggingface.co/datasets/RobotsMali/nyana-eval
- Repositorio de entrenamiento: https://github.com/RobotsMali-AI/bambara-asr/
- Documentacion FastConformer de NeMo: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Script de tokenizador de NeMo: https://github.com/NVIDIA/NeMo/blob/main/scripts/tokenizers/process_asr_text_tokenizer.py
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- bambara-normalizer (PyPI): https://pypi.org/project/bambara-normalizer/
