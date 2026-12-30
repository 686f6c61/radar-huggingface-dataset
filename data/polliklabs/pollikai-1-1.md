# PollikLabs/PollikAI-1.1

## Resumen
PollikAI 1.1 es un modelo de lenguaje conversacional en ingles de 97,5 millones de parametros desarrollado por PollikLabs (autor: Sylbobek) a partir de una inicializacion aleatoria y entrenado en una unica NVIDIA GeForce RTX 5060. Emplea una arquitectura Transformer decoder-only clasica de 12 capas y 12 cabezas de atencion, con 768 de dimension oculta, ventana de contexto de 1.024 tokens y vocabulario BPE de 16.384 tokens. Se distribuye bajo licencia MIT en safetensors FP32 con una clase de modelo personalizada de Transformers.

El modelo es una refinacion de PollikAI 1: la version 1.1 interpola el checkpoint congelado RC5 Solo (60%) con una variante afinada adicional C (40%), y su canal de entrenamiento incluye supervisión fina, destilacion y optimizacion de preferencias (DPO). No dispone de modo de razonamiento, acceso a web, memoria persistente ni herramientas externas. Su relevancia es principalmente didactica y experimental: permite reproducir de extremo a extremo, en hardware de consumo, el ciclo completo de entrenamiento y evaluacion de un modelo conversacional pequeno con resultados medidos publicamente.

El rendimiento macro en evaluacion multiple-choice local es de 47,48 frente a 41,30 de Pythia 70M y 52,70 de SmolLM2 135M Instruct, lo que lo situa en un punto intermedio dentro de su franja de tamano. Con solo 47 descargas y 3 likes en el Hub, su ecosistema de uso es aun muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 12 capas, 12 cabezas de atencion, 768 de dimension oculta, 3.072 de dimension intermedia, FFN con dos proyecciones lineales y GELU, RMSNorm y RoPE |
| Parametros totales | 97.536.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | FP32 nativo; versiones GGUF disponibles en el repositorio ProjectAfterday/PollikAI-1.1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors FP32 con clase de modelo personalizada (`custom_code`, `modeling_pollik.py`) |
| Vocabulario | 16.384 tokens BPE con pesos de entrada y salida atados |
| Modelo base | ProjectAfterday/PollikAI-1 |
| Libreria y pipeline | transformers, text-generation |
| Tamano del repositorio | 0,4 GB |
| Fecha de creacion | 2026-12-28 |

## Arquitectura y entrenamiento
La arquitectura es un Transformer autoregresivo convencional de 12 bloques con atencion multi-cabeza de 12 cabezas, normalizacion RMSNorm y codificacion posicional rotatoria (RoPE). El bloque feed-forward usa dos proyecciones lineales con activacion GELU y una anchura intermedia de 3.072, cuatro veces la dimension oculta. El vocabulario es de 16.384 tokens BPE con pesos de embedding y salida compartidos. La plantilla de chat alterna mensajes de usuario y asistente con el formato `<user>message<assistant>reply<eos>`, sin token BOS inicial. No existe un modo de razonamiento separado ni etiquetas think en estos pesos.

El entrenamiento se realizo desde inicializacion aleatoria en una sola GPU NVIDIA GeForce RTX 5060, usando texto natural y sintetico combinado con supervisión fina, destilacion y optimizacion de preferencias (DPO). La version 1.1 parte del checkpoint congelado RC5 Solo (identificado como H40) y construye los pesos finales mediante interpolacion: 60% del checkpoint RC4 y 40% de una variante afinada adicional denominada C. Una sola red genera todas las respuestas, sin enrutamiento, adaptadores ni respuestas guionizadas. El autor indica que no se ha realizado una auditoria completa de las licencias de los datos de origen ni de solapamiento con los conjuntos de evaluacion.

## Capacidades
- Generacion de texto en ingles y completado de texto libre.
- Conversacion de un solo turno o multi-turno corta con alternancia usuario/asistente.
- Seguimiento de instrucciones breves mediante plantilla de chat.
- Recuerdo de detalles recientes dentro de la ventana de 1.024 tokens (por ejemplo, un nombre mencionado en turnos previos).
- Resolucion de tareas de opcion multiple y comprension lectora sencilla tipo SciQ, ARC o PIQA, evaluadas de forma zero-shot.
- Ajuste via DPO para preferir respuestas conversacionalmente mas adecuadas.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio, acceso a web, memoria persistente ni herramientas externas.
- Soporte multilingue limitado exclusivamente al ingles declarado.

## Casos de uso
- Chat local experimental en escritorio: ejecutar `example.py` en un portatil o estacion con GPU de gama media para obtener un asistente conversacional de juguete completamente offline, util para estudiantes que quieran ver de extremo a extremo como funciona un Transformer entrenado desde cero.
- Docencia y laboratorio de machine learning: usar el modelo como banco de pruebas reproducible para experimentar con plantillas de chat, sampling (`do_sample=False` frente a sampling) y limites de contexto de 1.024 tokens, ya que el codigo de inferencia y el pipeline de evaluacion estan publicados.
- Evaluacion de tecnicas de cuantizacion: el repositorio GGUF permite comparar FP32 con cuantizaciones de menor precision en tareas de multiple choice como SciQ o ARC-Easy, donde el modelo obtiene 77,90 y 47,69 respectivamente.
- Generacion de texto corto y completado asistido en ingles: redactar frases de relleno, resumenes de una o dos lineas o continuaciones creativas, siempre con revision humana por la tasa alta de errores factuales del modelo.
- Investigacion sobre rendimiento de modelos pequenos en hardware de consumo: el modelo sirve como referencia baseline de ~97M parametros entrenado exclusivamente en una RTX 5060, comparable con Pythia 70M y SmolLM2 135M Instruct bajo el mismo protocolo de evaluacion local.
- Prototipado de interfaces conversacionales: validar el flujo de mensajes `<user>...<assistant>...<eos>` y la integracion con Transformers `AutoModelForCausalLM` antes de migrar a un modelo mayor, gracias a que pesa 0,4 GB y se carga en segundos.
- Reproduccion de resultados de benchmarks: con el archivo `benchmarks.json` y los datos Parquet indicados, un investigador puede replicar exactamente la tabla de evaluacion publicada para verificar la correlacion entre cambios de entrenamiento y cognicion linguistica medida.

## Benchmarks y rendimiento

Evaluacion zero-shot local multiple-choice en FP32 (porcentaje de aciertos, promt plano sin chat template):

| Tarea | Metrica | N | PollikAI 1 | PollikAI 1.1 | Pythia 70M | SmolLM2 135M Instruct |
|---|---|---:|---:|---:|---:|---:|
| HellaSwag | acc_norm | 10042 | 32,20 | 32,12 | 27,38 | 42,90 |
| PIQA | acc | 1838 | 62,84 | 61,92 | 59,85 | 66,59 |
| ARC-Easy | acc | 2376 | 44,87 | 47,69 | 37,54 | 54,00 |
| ARC-Challenge | acc_norm | 1172 | 25,60 | 24,74 | 21,84 | 27,73 |
| SciQ | acc | 1000 | 74,70 | 77,90 | 64,00 | 81,80 |
| Social IQa | acc | 1954 | 38,54 | 38,64 | 35,47 | 37,77 |
| SWAG | acc_norm | 20006 | 49,77 | 49,36 | 43,02 | 58,10 |
| Macro | - | 38388 | 46,93 | 47,48 | 41,30 | 52,70 |

Notas del autor: las cifras son porcentajes correctos en FP32; la macro da el mismo peso a cada tarea; los tres modelos se reejecutaron localmente y las predicciones archivadas de PollikAI 1 se re-puntuaron sobre los mismos ejemplos. Se usaron los tokenizadores propios de cada modelo con prompts planos sin demos ni plantillas de chat, y se puntuaron las opciones directamente sin sampling. ARC-Easy, ARC-Challenge y SciQ usan el split de test; SciQ incluye el pasaje de apoyo. El resto usa validacion (incluido SWAG regular). El limite de contexto compartido fue 1.024 tokens y no hubo truncamiento. PollikAI 1.1 mejora a PollikAI 1 en SciQ (+3,20) y ARC-Easy (+2,82), pero empeora en PIQA, ARC-Challenge, SWAG y HellaSwag. SmolLM2 lidera en seis de las siete tareas.

## Requisitos de hardware
- VRAM estimada: el modelo en FP32 ocupa aproximadamente 0,37 GB (97,5M parametros x 4 bytes), mas overhead de activaciones y KV cache; cabe con holgura en cualquier GPU con 4 GB o mas de VRAM.
- GPU recomendadas: entrenado originariamente en una NVIDIA GeForce RTX 5060; para inferencia funciona en cualquier GPU consumer dedicada o integrada moderna, incluidas RTX 3060, RTX 4060, RTX 4090, RTX 50xx y tarjetas con 4-8 GB de VRAM. Tambien es viable en CPU con `llama.cpp` a partir del repositorio GGUF.
- Caben en consumer GPU: si, en practicamente todas las GPU consumer actuales, y previsiblemente en sistemas Apple Silicon con memoria unificada.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y el archivo `modeling_pollik.py` revisado; ejecucion offline con `example.py`; en Windows, `start.bat`. Existe un repositorio GGUF con un runner personalizado, lo que permite usar llama.cpp y derivados. No se documenta soporte para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no se han publicado cifras de latencia ni de tokens por segundo.
- Requisitos de entorno: Python 3.11 y `requirements.txt` del repositorio; la evaluacion requiere ademas PyArrow para leer los Parquet.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro multiple-choice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PollikAI 1.1 | 97,5 M | 1.024 | 47,48 | MIT | Transformers, safetensors, GGUF |
| EleutherAI/pythia-70m | 70 M | no disponible | 41,30 | Apache 2.0 (segun origen) | Transformers |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | no disponible | 52,70 | no disponible en la ficha | Transformers, GGUF |
| PollikAI 1 (version anterior) | ~97,5 M | 1.024 | 46,93 | MIT | Transformers |

Lectura comparativa: PollikAI 1.1 supera a Pythia 70M en la macro por 6,18 puntos, con un tamano 39% mayor, pero SmolLM2 135M Instruct lo supera por 5,22 puntos en el mismo protocolo. En tareas de sentido comun y comprension de mundo (ARC-Challenge, HellaSwag, SWAG) SmolLM2 mantiene una ventaja de entre 3 y 9 puntos; en Social IQa la diferencia es marginal (0,87 puntos) y el autor advierte que debe interpretarse con cautela. PollikAI 1.1 mejora a su predecesor en 0,55 puntos de macro.

## Limitaciones y advertencias
- Sesgos conocidos: no se documenta un analisis de sesgos; al haberse entrenado con datos no auditados, pueden aparecer estereotipos o correlaciones spurious.
- Riesgo de alucinacion: alto. El autor documenta que el modelo inventa detalles plausibles cuando falta informacion; ejemplo: la pregunta "What is my dogs name?" devuelve "My dogs name is Max." en una sesion sin nombre previo.
- Errores aritmeticos y factuales: el modelo responde con seguridad y datos incorrectos; no debe usarse para calculos ni hechos verificables.
- Contexto muy corto: 1.024 tokens. Olvida detalles de turnos anteriores, confunde interlocutores y se repite en conversaciones largas.
- Idioma: solo ingles declarado; no se ha validado castellano ni otras lenguas.
- Falta de capacidades avanzadas: no soporta tool calling, agentes, vision, audio, acceso web, memoria persistente ni modo de razonamiento separado.
- Codigo personalizado: requiere `trust_remote_code=True` y revisar `modeling_pollik.py` antes de cargarlo; el `AutoModelForCausalLM` estandar no reconoce la arquitectura sin esa clase.
- Licencia MIT: permite uso comercial y modificaciones, pero el autor no ha auditado las licencias de los datos de entrenamiento, lo que introduce un riesgo residual para despliegues comerciales.
- Madurez: 47 descargas y 3 likes en el Hub; el ecosistema es minimo, sin documentacion de soporte en vLLM, TGI ni Ollama.
- Evaluacion: los resultados proceden de un protocolo local de multiple-choice con prompts planos, no de benchmarks conversacionales ni de evaluacion en formato de chat nativo; otros software o formatos de prompt pueden variar los numeros.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/PollikLabs/PollikAI-1.1
- Model card y datos tecnicos: https://huggingface.co/PollikLabs/PollikAI-1.1 (README del repositorio)
- Demo en navegador: https://huggingface.co/spaces/ProjectAfterday/PollikAI-1.1-Chat
- Archivos GGUF y runner personalizado: https://huggingface.co/ProjectAfterday/PollikAI-1.1-GGUF
- Modelo base: ProjectAfterday/PollikAI-1 (referenciado en el Hub)
- Codigo de inferencia y evaluacion: `modeling_pollik.py`, `example.py`, `requirements.txt`, `start.bat` y `benchmarks.json` en el repositorio del modelo
- Paper, blog o repositorio adicionales: no disponible
