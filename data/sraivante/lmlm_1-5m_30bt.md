# sraivante/LMLM_1.5M_30bT

## Resumen

LMLM_1.5M_30bT es un modelo de lenguaje autoregresivo de tipo decoder-only con arquitectura propia (identificador interno `Y1_8L_1475648_30B`) desarrollado por el usuario sraivante. Con apenas 1,48 millones de parametros (1.475.648, con embeddings atados a la cabeza de salida), 8 capas, anchura 64 y una ventana de contexto de 1024 tokens, el modelo se ha entrenado sobre 30.000 millones de tokens, una relacion de aproximadamente 20.000 tokens por parametro que lo situa en el regimen de sobreentrenamiento extremo propio de los modelos "tiny LM" de investigacion.

El modelo se distribuye como un ejercicio de escalado a presupuesto minimo: demuestra que es posible entrenar un transformer completo en aproximadamente 8 horas sobre una unica A100 en bfloat16, con un plan de datos por fases que prioriza web, contenido educativo, Wikipedia y matematicas, y termina con una fase de ajuste conversacional (90 % chat, 10 % matematicas) con perdida calculada solo sobre los tokens del asistente. Su relevancia actual es principalmente metodologica y educativa: sirve como referencia reproducible de pipelines de entrenamiento, evaluacion por fuente de datos y analisis de curvas de perdida, no como modelo de proposito general.

Los resultados publicados por el autor muestran un modelo que esta en el nivel del azar en HellaSwag (25,02 % de precision normalizada por longitud frente a un 25,00 % de azar) pero con una precision de siguiente token claramente superior al azar en dominios estructurados como matematicas (62,48 % top-1) y conversacion (44,94 % top-1). La licencia no esta declarada en la informacion disponible, lo que impide asumir permisos de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only propio (familia `Y1`), pre-norm RMSNorm, activacion GELU, RoPE (base 10000), sin sesgos |
| Parametros totales | 1.475.648 (1,48 M); los metadatos del Hub reportan 1.606.720 pesos completos |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo se documenta evaluacion en float32 y entrenamiento en bfloat16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`Y1_8L_1475648_30B.pt`, `best_chat.pt`) |
| Capas / anchura / cabezas / FFN | 8 / 64 / 1 / 288 |
| Vocabulario | 16.384 (BPE a nivel de byte, digitos separados individualmente) |
| Tokens especiales | `<|endoftext|>`, `<|user|>`, `<|assistant|>`, `<|end|>`, `<|pad|>` |
| Presupuesto de entrenamiento | 30.000 millones de tokens |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de diseno propio con 8 capas, dimension de modelo 64, una unica cabeza de atencion y una dimension de FFN de 288. Usa normalizacion RMSNorm en configuracion pre-norm con epsilon 1e-5, activacion GELU, ausencia total de terminos de sesgo en todas las capas y codificacion posicional rotatoria (RoPE) con base 10000. Los embeddings de entrada (16.384 x 64 = 1.048.576 parametros) estan atados a la cabeza de salida, de modo que aproximadamente el 71 % de los parametros del modelo residen en la matriz de embeddings. El tokenizador es un BPE a nivel de byte con vocabulario de 16.384 entradas y separacion individual de digitos.

El entrenamiento consume 30.000 millones de tokens con lotes de 32 x 1024, optimizador AdamW (betas 0.9/0.95, weight decay 0.01, recorte de gradiente a 1.0, semilla 42), tasa de aprendizaje maxima 2e-3 con calentamiento lineal durante los primeros 100 millones de tokens y decaimiento coseno hasta el 8 % del pico. Se ejecuto en aproximadamente 8 horas sobre una A100 con autocast en bfloat16. El plan de datos tiene dos fases: la fase 1 (0 a 27.000 millones de tokens) mezcla web 35 %, educativo 25 %, wiki 20 %, matematicas 10 % y chat 10 %; la fase 2 (27.000 a 30.000 millones) pasa a chat 90 % y matematicas 10 %, con la perdida aplicada unicamente a los tokens del asistente. Las fuentes declaradas son `HuggingFaceTB/smollm-corpus`, `wikimedia/wikipedia`, `nvidia/OpenMathInstruct-2` y `HuggingFaceTB/smoltalk`. El cuaderno de entrenamiento (`Y1_8L_1475648_30B_02_GPU.ipynb`) y los ficheros `sources.json` y `history.jsonl` estan publicados, pero el cuaderno de preparacion de datos no se incluye.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de contexto de 1024 tokens.
- Modelado de lenguaje a nivel de token: precision top-1 del 37,50 % y top-5 del 56,28 % en promedio macro sobre las cinco fuentes evaluadas.
- Seguimiento basico de formato conversacional mediante los tokens especiales `user`/`assistant`/`end`, entrenado explicitamente en la fase 2.
- Mayor competencia relativa en dominios estructurados: 62,48 % top-1 en OpenMathInstruct-2 y 67,01 % top-1 restringido a turnos del asistente en ese mismo conjunto.
- Aprendizaje de estilo de respuesta conversacional: 44,94 % top-1 en smoltalk (49,18 % en turnos del asistente).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, modo de pensamiento ni capacidades multilingues mas alla del ingles.
- No se documenta ninguna capacidad de instruccion general fuera del formato de chat aprendido por imitacion.

## Casos de uso

- Docencia e investigacion sobre escalado: el modelo permite reproducir en una sola GPU un ciclo completo de preentrenamiento y ajuste por fases, con registros (`history.jsonl`) y curvas de perdida por fuente, lo que lo hace adecuado para ensenar empiricamente la relacion entre presupuesto de tokens, capacidad y perdida.
- Estudio de tokenizadores y embeddings: al concentrar el 71 % de los parametros en la matriz de embeddings atada, sirve para analizar el efecto del tamano de vocabulario (16.384) y de la separacion de digitos en modelos de muy baja capacidad.
- Analisis de mezclas de datos: las cinco fuentes evaluadas por separado (web, edu, wiki, math, chat) permiten medir de forma aislada como la composicion del dataset afecta a la perplejidad y a la precision de siguiente token en cada dominio.
- Pruebas de infraestructura de inferencia: con 1,48 M de parametros y pesos en safetensors, es un banco de pruebas ligero para validar scripts de carga, tokenizacion, plantillas de chat y metricas de evaluacion en CPU en float32.
- Generacion de texto de baja latencia en entornos embebidos: su huella de memoria minima permite ejecutarlo en CPU o en microcontroladores con Python, util para prototipos de autocompletado o generacion de continuaciones cortas en ingles.
- Evaluacion de plantillas de chat: el propio autor senala que la plantilla usada en la evaluacion es una suposicion, por lo que el modelo es un caso practico para estudiar la sensibilidad de la perplejidad a distintas plantillas (las alternativas probadas variaron la entropia cruzada en 0,03 o menos).
- Referencia negativa en evaluaciones de sentido comun: al situarse en el nivel del azar en HellaSwag, resulta util como linea base para calibrar metricas de evaluacion y detectar tareas que un modelo de este presupuesto no puede resolver.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados por terceros):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| HellaSwag (validation, 10.042 ejemplos) | accuracy normalizada por longitud | 25,02 % |
| HellaSwag (validation) | accuracy por log-verosimilitud sumada | 26,29 % |
| HellaSwag | azar | 25,00 % |

Precision de siguiente token (teacher-forced, documentos truncados a 1024 tokens, todos los tokens puntuados):

| Fuente | Tokens evaluados | Top-1 | Top-5 | Entropia cruzada |
|---|---|---|---|---|
| web (fineweb-edu-dedup) | 191.836 | 23,59 % | 40,53 % | 5,190 |
| edu (cosmopedia-v2) | 228.056 | 30,05 % | 46,86 % | 4,486 |
| wiki (wikipedia 20231101.en) | 287.935 | 26,46 % | 43,94 % | 4,954 |
| math (OpenMathInstruct-2) | 217.433 | 62,48 % | 84,30 % | 1,640 |
| chat (smoltalk, test) | 316.531 | 44,94 % | 65,76 % | 3,013 |
| Media macro | no disponible | 37,50 % | 56,28 % | 3,857 |

Restringido a turnos del asistente:

| Fuente | Tokens | Top-1 | Top-5 | Entropia cruzada |
|---|---|---|---|---|
| math | 179.677 | 67,01 % | 88,27 % | 1,334 |
| chat | 244.283 | 49,18 % | 70,18 % | 2,662 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en float32 para los 1,48 M de parametros, mas el coste de activaciones y del vocabulario de 16.384 entradas; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Para entrenamiento, el autor documento aproximadamente 8 horas sobre una A100 en bfloat16.
- Cabe en GPU consumer: si, en cualquier tarjeta actual (RTX 4090, RTX 3060, e incluso iGPU) y tambien en CPU.
- Opciones de despliegue: la model card solo documenta carga directa con `safetensors.torch.load_file` y la clase `model.Y1` del repositorio, mas `tokenizers` para el tokenizador. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, y el formato GGUF no esta disponible.
- Latencia y throughput: no disponibles. No se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LMLM_1.5M_30bT | 1,48 M | 1024 | HellaSwag 25,02 %; top-1 macro 37,50 % | no disponible | Hugging Face (safetensors, `.pt`) |
| Modelos tiny LM tipo GPT-2 pequeno | 124 M | 1024 | no disponible en esta ficha | MIT (GPT-2) | Hugging Face |
| Modelos SmolLM (familia de referencia del corpus) | 135 M en adelante | no disponible | no disponible en esta ficha | Apache 2.0 (segun la familia) | Hugging Face |

La comparativa cuantitativa con alternativas queda limitada porque la informacion proporcionada no incluye resultados de benchmarks de los modelos de referencia. La diferencia principal frente a modelos de la misma categoria es el presupuesto de entrenamiento: 30.000 millones de tokens para 1,48 M de parametros, muy por encima de la relacion habitual de 20 tokens por parametro de los modelos pequenos convencionales.

## Limitaciones y advertencias

- Rendimiento en sentido comun al nivel del azar: HellaSwag 25,02 % frente a 25,00 % de azar, segun el propio autor.
- Datos de evaluacion potencialmente contaminados: solo smoltalk dispone de particion de test reservada; las muestras de web, edu, wiki y math provienen de la particion `train` de los datasets originales y pueden haber sido vistas durante el entrenamiento.
- Plantilla de chat no verificada: la plantilla usada en la evaluacion es una suposicion del autor porque el codigo de preparacion de datos no estaba disponible.
- Discrepancia entre metricas de entropia cruzada: los valores de la evaluacion y los del registro de entrenamiento no coinciden porque se calculan sobre muestras distintas; no deben compararse directamente.
- Solo ingles: el modelo no declara soporte de otros idiomas.
- Contexto muy limitado (1024 tokens), lo que impide tareas de razonamiento de contexto largo o conversaciones extensas.
- Licencia no declarada: no puede asumirse permiso de uso comercial ni redistribucion; es un riesgo bloqueante para cualquier despliegue en produccion.
- Riesgo de alucinacion elevado: con 1,48 M de parametros y precision top-1 inferior al 50 % en todos los dominios, el modelo no es fiable para generacion factual.
- Arquitectura y codigo propios (`model.py`, clase `Y1`): la integracion con ecosistemas estandar de inferencia no esta documentada y requiere cargar codigo del repositorio.
- El cuaderno de preparacion de datos no se publica, lo que impide reproducir exactamente el pipeline de datos.
- Repositorio sin descargas ni "likes" en el momento de la consulta y con fecha de creacion en 2026, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_1.5M_30bT
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset HuggingFaceTB/smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset HellaSwag (Rowan/hellaswag): https://huggingface.co/datasets/Rowan/hellaswag
