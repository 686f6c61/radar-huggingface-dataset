# RobotsMali/soloni-be-kalan-v0

## Resumen

`soloni-be-kalan-v0` es un modelo de reconocimiento automático del habla (ASR) especializado en bambara (`bm`), una lengua mandé hablada principalmente en Mali. Lo desarrolla RobotsMali AI4D Lab y parte de un ajuste fino del modelo base `RobotsMali/soloni-114m-tdt-ctc-v2`, adaptado específicamente a materiales educativos y a habla infantil. Con 114 millones de parámetros, es un modelo compacto pensado para despliegue en entornos de bajos recursos computacionales, algo crítico en el contexto lingüístico para el que se ha construido.

La arquitectura es un híbrido FastConformer-TDT-CTC implementado en NVIDIA NeMo, con dos decodificadores entrenados conjuntamente: una rama autorregresiva TDT (Token-and-Duration Transducer) que actúa como decodificador por defecto, y una rama CTC convolucional. FastConformer introduce un submuestreo convolucional depthwise-separable de factor 8 sobre el Conformer estándar, lo que reduce la longitud de la secuencia antes de entrar en el codificador y abarata el coste de inferencia.

Su relevancia actual radica en dos factores: por un lado, ataca el problema del habla infantil en una lengua de bajos recursos, donde los sistemas genéricos fallan estrepitosamente (el autor reporta una reducción del 56 % al 29 % de WER en menores de 10 años); por otro, lo hace con un modelo de 114 M de parámetros y licencia CC-BY-4.0, lo que facilita su integración en aplicaciones educativas y de alfabetización sin depender de infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid FastConformer-TDT-CTC (Conformer con downsampling convolucional depthwise-separable 8x) |
| Parametros totales | 114 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana definida por el preprocesador de NeMo, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Bambara (`bm`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoint NeMo (`.nemo`); repo de 0,5 GB; no se listan safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Hybrid FastConformer-TDT-CTC de NeMo. FastConformer optimiza el Conformer estándar mediante un submuestreo convolucional depthwise-separable de factor 8, que reduce la resolución temporal de las representaciones acústicas antes del codificador. Sobre esa representación operan dos cabezas entrenadas conjuntamente: un decodificador TDT autorregresivo (rama por defecto) y un decodificador convolucional optimizado con pérdida CTC. El checkpoint se creó con NeMo 2.5.0.

El ajuste fino se realizó sobre el subconjunto expandido "Main + Duplicate" del dataset `RobotsMali/an-be-kalan-bench`, con un total de 45,6 horas de audio (el split principal son 1,6 h de lecturas limpias del proyecto GAIFE). La configuración incluyó parada temprana con ventana de paciencia de 15 épocas sobre un conjunto de validación con la misma distribución que el benchmark, y la convergencia se alcanzó en la época 20. Un detalle técnico destacable es que se omitió `SpecAugment` de forma explícita: el autor argumenta que la variabilidad vocal natural de hablantes humanos actuó como regularizador superior al enmascaramiento espectral sintético en este dominio concreto, evitando el colapso de vocabulario y el sobreajuste léxico típicos de corpus pequeños. No se documentan fases de RLHF ni DPO, algo esperable en un modelo ASR.

## Capacidades

- Transcripción de voz a texto en bambara (`bm`), con foco en lectura infantil y materiales educativos.
- Decodificación dual: TDT autorregresiva (por defecto) y CTC, seleccionable mediante la estrategia de decodificación de NeMo.
- Entrada de audio WAV mono a 16 kHz; el preprocesador de NeMo remuestrea automáticamente si la entrada no está a 16 kHz.
- Rendimiento especialmente bueno en texto narrativo fluido y secuencial (hasta 7 % de WER según el autor).
- Soporte de decodificación con beam search y mecanismos de key phrase boosting (con matices de compatibilidad entre versiones de NeMo, ver limitaciones).
- No soporta tool calling, function calling, agentes, visión ni audio más allá de la transcripción; es un modelo ASR puro.
- Capacidad multilingüe: no disponible; está entrenado únicamente para bambara.

## Casos de uso

- Alfabetización infantil en Mali: el modelo transcribe lecturas en voz alta de niños y permite calcular métricas de fluidez y precisión lectora automáticamente, aprovechando su ajuste específico a habla infantil (reducción del WER del 56 % al 29 % en menores de 10 años).
- Evaluación automática de programas educativos GAIFE: integrado en una plataforma que puntúa la lectura de los alumnos, el modelo sustituye la corrección manual en aulas con ratios alumno-profesor muy altos.
- Aplicaciones de lectura guiada en dispositivos de bajos recursos: con 114 M de parámetros y un checkpoint de 0,5 GB, puede ejecutarse en hardware modesto o incluso en el borde, algo esencial en zonas con conectividad limitada.
- Transcripción de cuentos y material narrativo en bambara: el modelo alcanza hasta 7 % de WER en texto narrativo fluido, por lo que es adecuado para digitalizar y subtitular contenido de lectura secuencial.
- Investigación lingüística en lenguas mandé: permite generar transcripciones a escala de corpus orales en bambara para estudios fonéticos y léxicos.
- Herramientas de accesibilidad para hablantes de bambara: dictado y subtitulado en tiempo casi real en aplicaciones de comunicación, siempre que se acepte el coste de una GPU modesta o CPU con latencia mayor.
- Punto de partida para ajuste fino en lenguas relacionadas: al ser un modelo pequeño con licencia permisiva, sirve como base para adaptaciones a otras lenguas de la región con corpus limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, `verified: false`):

| Benchmark | Split | Metrica | Valor |
|---|---|---|---|
| An be kalan Children's Reading Benchmark (`RobotsMali/an-be-kalan-bench`) | test (`bm`) | WER | 22 % |
| An be kalan Children's Reading Benchmark (`RobotsMali/an-be-kalan-bench`) | test (`bm`) | CER | 8 % |

Datos adicionales aportados en el texto de la model card: WER del 29 % en habla de menores de 10 años (frente al 56 % del baseline) y WER de hasta el 7 % en texto narrativo fluido y secuencial. No se han publicado resultados comparativos con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 114 M de parámetros en FP32 el peso ronda los 0,45 GB, por lo que la huella de memoria es muy reducida (del orden de 1-2 GB incluyendo activaciones y buffers de decodificación).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama media (T4, RTX 3060) cubren holgadamente la inferencia.
- Cabe en GPU de consumo: sí, con amplio margen; también es viable en CPU para transcripciones por lotes con latencia mayor.
- Opciones de despliegue: NVIDIA NeMo (`nemo-toolkit['asr']`) es la vía oficial. No se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El decodificador TDT puede usar CUDA Graphs, lo que sugiere optimización para baja latencia, aunque en algunas GPUs es necesario desactivarlo por errores de CUDA.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparación cuantitativa no está disponible. A nivel cualitativo:

| Modelo | Parametros | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `RobotsMali/soloni-be-kalan-v0` | 114 M | Bambara | no disponible | CC-BY-4.0 | Hugging Face (NeMo) |
| `RobotsMali/soloni-114m-tdt-ctc-v2` (base) | 114 M | Bambara | no disponible | no disponible en la informacion | Hugging Face (NeMo) |
| Alternativas ASR multilingües (p. ej. Whisper) | no disponible en la informacion | Multilingüe | no disponible | no disponible en la informacion | no disponible en la informacion |

No se han publicado en la informacion disponible resultados de benchmarks frente a modelos de la misma categoría.

## Limitaciones y advertencias

- Brecha de rendimiento en primera infancia: aunque mejora el baseline, el habla de menores de 10 años sigue siendo un desafío fuera de dominio por perfiles acústicos aún no formados y ritmos de habla erráticos (29 % de WER en ese cohorte).
- Limitación estructural en secuencias cortas y repetitivas: en matrices de tokens escasas y altamente repetitivas (p. ej. "Kuloriw" o "Jate") los sesgos del prior del modelo de lenguaje dominan y el rendimiento se degrada.
- Modelo en investigación activa: el autor lo etiqueta explícitamente como parte de un esfuerzo de investigación en curso; no debe asumirse estabilidad de API ni de comportamiento en producción.
- Compatibilidad de versiones: el checkpoint se creó con NeMo 2.5.0; cargarlo con versiones más recientes (observado en 2.7.x) puede fallar porque el esquema estricto de decodificación espera `key_phrase_items_list` (issue NVIDIA-NeMo/Speech#15658). Existe un parche documentado.
- Posible error de CUDA Graphs: en algunas GPUs el decodificador TDT lanza `RuntimeError: CUDA error: invalid argument`; hay que desactivar `use_cuda_graph_decoder` en la configuración de decodificación.
- Cobertura lingüística única: solo bambara; no es un modelo multilingüe y no debe esperarse transferencia a otras lenguas sin ajuste fino.
- Riesgo de alucinación: como todo modelo ASR, puede generar texto plausible donde el audio es ambiguo o ruidoso, especialmente en dominios alejados del corpus de entrenamiento.
- Sesgos: no se documentan análisis de sesgo por género, edad o dialecto; el corpus se centra en lecturas limpias del proyecto GAIFE, lo que puede infrarepresentar variantes dialectales del bambara.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero obliga a citar al autor y a indicar cambios; conviene revisar los términos exactos antes de integrarlo en productos.
- Datos de benchmark no verificados: los valores de WER y CER son declaraciones del autor (`verified: false`) y no han pasado una validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RobotsMali/soloni-be-kalan-v0
- Modelo base: https://huggingface.co/RobotsMali/soloni-114m-tdt-ctc-v2
- Dataset de benchmark: https://huggingface.co/datasets/RobotsMali/an-be-kalan-bench
- Repositorio de NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Issue de compatibilidad NeMo: https://github.com/NVIDIA-NeMo/Speech/issues/15658
