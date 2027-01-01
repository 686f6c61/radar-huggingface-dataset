# SLM-Records/MinimaLabs__min-spark-1.5

## Resumen

min-spark 1.5 es un modelo de lenguaje de 9,36 millones de parametros desarrollado por MinimaLabs (publicado en el Hub a traves de la cuenta SLM-Records), disenado especificamente para la categoria de modelos sub-10M. Su rasgo diferencial es una arquitectura "looped" denominada Meiosis, en la que un nucleo de bloques transformer compartidos se ejecuta varias veces en cadena, con adaptadores independientes en cada pasada y un mecanismo de "niveles de esfuerzo" (`low`, `medium`, `high`) que controla cuantas pasadas realiza la red antes de emitir cada token.

El modelo alcanza un Intelligence Index de 9,79 segun la metrica del Open SLM leaderboard, superior al de otros modelos sub-10M con model card publica, tras entrenarse con solo 2.000 millones de tokens. Su relevancia practica radica en la eficiencia: segun el autor, supera a su version anterior (min-spark 1.1) usando 8 veces menos tokens y 5,7 veces menos computo, y compite con modelos de su categoria que se entrenaron con 5 veces mas datos.

Incluye cache KV para acelerar la generacion (unas 3 veces mas rapido en CPU), vocabulario byte-level de 4.096 tokens y pesos en safetensors que requieren codigo remoto (`trust_remote_code=True`) para cargarse en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Meiosis (decoder transformer con embeddings ligados y bloques compartidos en bucle) |
| Parametros totales | 9.360.596 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con codigo remoto `custom_code` de Transformers) |

Datos adicionales de la model card: vocabulario de 4.096 tokens de tipo byte-level; cinco bloques compartidos; tres pasadas de entrenamiento; adaptadores de rango 24 que adaptan las cuatro proyecciones de cada bloque.

## Arquitectura y entrenamiento

min-spark 1.5 emplea la arquitectura Meiosis: un decoder con embeddings ligados en el que unos pocos bloques transformer compartidos (cinco en esta version, frente a tres en la 1.1) se ejecutan varias veces seguidas sobre la misma representacion. Cada pasada dispone de un adaptador propio, de modo que puede especializarse en una funcion distinta; en la version 1.5 los adaptadores actuan sobre las cuatro proyecciones de cada bloque con rango 24 (antes solo sobre la entrada de atencion y con rango 16), leen entradas normalizadas y se entrenan con una tasa de aprendizaje mas estable para evitar que una pasada se desactive. La model card indica que la version anterior entrenaba una cuarta pasada que el modelo aprendia a ignorar, mientras que la 1.5 entrena tres y todas realizan trabajo util.

El entrenamiento utilizo 2.000 millones de tokens procedentes de cinco datasets: fineweb-edu, finemath, dclm-baseline-1.0, smollm-corpus y dolma3_dolmino_mix-100B-1025. Un quinto de los datos corresponde a libros de texto tipo Cosmopedia v2 y a un crawl web de contenido STEM. El coste de entrenamiento reportado es de 3,9 x 10^17 FLOPs. No se menciona en la informacion disponible el uso de RLHF, DPO ni otros metodos de alineacion. La generacion incorpora cache KV y funciona con una secuencia a la vez (los lotes con padding a la derecha se emplean para scoring).

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`), con completado de prompts.
- Razonamiento y conocimiento general basico, medido en benchmarks de eleccion multiple (ARC-Easy, ARC-Challenge, HellaSwag, PIQA).
- Aritmetica basica, evaluada con ArithMark-3.
- Niveles de esfuerzo configurables: `low` (2 pasadas), `medium` (3 pasadas, por defecto) y `high` (4 pasadas, experimental), que ajustan el computo interno de la red en lugar de un presupuesto de tokens de razonamiento.
- Generacion acelerada mediante cache KV, aproximadamente 3 veces mas rapida en CPU.
- Scoring de secuencias con lotes con padding a la derecha.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados; el vocabulario de 4.096 tokens byte-level sugiere un alcance limitado, pero no hay dato confirmado).
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Prototipado y validacion de arquitecturas looped: el modelo sirve como referencia reproducible para investigar tecnicas de repeticion de bloques con adaptadores y niveles de esfuerzo, ya que el codigo y la configuracion se distribuyen junto a los pesos con licencia Apache 2.0.
- Inferencia en microcontroladores y dispositivos de borde: con 9,36M de parametros y cache KV activada, es viable ejecutar generacion de texto en CPUs modestas o entornos embebidos donde modelos de mayor tamano no caben, usando `effort="low"` para minimizar latencia.
- Experimentos de eficiencia energetica y de computo: al permitir 2, 3 o 4 pasadas por token, facilita estudios comparativos de coste/calidad en un mismo modelo sin cambiar pesos, util en investigacion sobre escalado de inferencia.
- Benchmarks y evaluacion de leaderboards: su integracion en lm-eval 0.4.12 y la publicacion de resultados con ArithMark-3 permiten usarlo como baseline en pipelines de evaluacion de modelos pequenos.
- Educacion e investigacion didactica: al ser un transformer completo de menos de 10M de parametros con licencia permisiva, sirve para ensenar los mecanismos internos de un LLM (embeddings ligados, atencion, cache KV) en entornos con recursos limitados.
- Generacion de texto offline en herramientas locales: puede integrarse en scripts o utilidades de escritorio para completado de prompts muy acotados, sin dependencia de API externa, gracias a la carga directa con Transformers o al script `generate.py` incluido.
- Comparacion de estrategias de razonamiento alternativas: frente a modelos que gastan tokens de "pensamiento", permite experimentar con racionamiento por computo interno, relevante para investigacion en modelos sub-10M.

## Benchmarks y rendimiento

Todos los resultados son zero-shot y con normalizacion por longitud. Cada benchmark se reporta en su mejor nivel de esfuerzo (el Intelligence Index de 9,79 corresponde a esa seleccion "best per task").

| Nivel de esfuerzo | ARC-Easy | ARC-Challenge | HellaSwag | PIQA | ArithMark-3 | Int Index |
|---|---|---|---|---|---|---|
| low (2 pasadas) | 37,21% | 23,55% | 28,11% | 56,69% | 34,30% | 8,98 |
| medium (3 pasadas) | 38,64% | 22,70% | 28,15% | 57,34% | 34,90% | 9,59 |
| high (4 pasadas) | 36,99% | 23,21% | 28,27% | 56,58% | 34,00% | 8,80 |
| Mejor por tarea | 38,64% | 23,55% | 28,27% | 57,34% | 34,90% | 9,79 |

Formula del Intelligence Index segun la model card: `(HellaSwag + ARC + PIQA + 0,65 x ArithMark-3) / 3,65`, donde ARC es la media de Easy y Challenge y cada benchmark se reescala entre 0 (azar) y 100 (perfecto).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 9,36M de parametros y pesos en precision de 32 bits, el modelo ocupa unos 37 MB; en 16 bits unos 19 MB. La VRAM real dependera de la longitud de secuencia y del vocabulario (4.096 tokens), no del tamano de pesos.
- GPU recomendadas: no disponibles. Por tamano, cualquier GPU consumer moderna (incluidas GTX/RTX basicas) o incluso CPU es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en la practica totalidad del mercado actual.
- Opciones de despliegue: carga con `transformers` (`AutoModelForCausalLM` con `trust_remote_code=True`) y compatibilidad con la API `pipeline`; script incluido `generate.py`; no se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible (los pesos se distribuyen en safetensors).
- Latencia y throughput: no disponibles como cifras absolutas; la model card indica que la cache KV hace la generacion aproximadamente 3 veces mas rapida en CPU y que la generacion es de una secuencia a la vez.

## Comparativa con modelos similares

Comparativa dentro de la categoria sub-10M segun la model card (puntuaciones del Open SLM leaderboard):

| Modelo | Parametros | Tokens de entrenamiento | ARC-Easy | ARC-Challenge | HellaSwag | PIQA | ArithMark-3 | Int Index | Licencia |
|---|---|---|---|---|---|---|---|---|---|
| **min-spark 1.5** | 9,36M | **2,0B** | 38,64% | **23,55%** | **28,27%** | 57,34% | 34,90% | **9,79** | apache-2.0 |
| Hummingbird-V2 | 9,59M | 10B | **39,65%** | 21,16% | 27,61% | **57,40%** | 36,00% | 9,59 | no disponible |
| min-spark 1.1 | 5,76M | 16,81B | 36,45% | 23,04% | 28,24% | **57,40%** | 35,40% | 9,44 | no disponible |
| ForgePlex-M2-9M | 9,95M | 30B | 36,53% | 23,46% | 28,02% | 57,18% | 34,60% | 9,14 | no disponible |
| Spark-2A | 9,15M | no disponible | 34,26% | 22,18% | 28,13% | 57,24% | **37,00%** | 9,14 | no disponible |

En la comparacion interna, min-spark 1.5 frente a min-spark 1.1: Int Index 9,79 contra 9,44; tokens 2,0B contra 16,81B; computo 3,9 x 10^17 FLOPs contra 2,2 x 10^18 FLOPs; parametros 9,36M contra 5,76M.

## Limitaciones y advertencias

- Tamano extremadamente reducido: con 9,36M de parametros y puntuaciones en el rango del 22-57% en los benchmarks citados, la calidad de generacion de texto libre sera muy limitada; esta pensado para investigacion y tareas acotadas, no para uso de produccion general.
- Riesgo alto de alucinacion: los modelos de esta escala no tienen conocimiento factual fiable y generan contenido incoherente con frecuencia.
- Idiomas no declarados: la model card no especifica el conjunto de idiomas soportados; el vocabulario de 4.096 tokens byte-level no garantiza un buen rendimiento fuera del ingles ni siquiera dentro de el.
- Longitud de contexto no disponible: no se publica la ventana de contexto, por lo que no se puede planificar su uso en conversaciones largas o documentos extensos.
- Requiere codigo remoto: la carga en Transformers exige `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar dicho codigo antes de desplegarlo.
- Modo `high` experimental: usa una pasada mas de la que el modelo vio en entrenamiento; en la tabla de la card su Int Index baja a 8,80, solo supera a `medium` en HellaSwag y no debe tratarse como modo recomendado por defecto.
- Generacion orientada a una unica secuencia: la model card indica que la generacion procesa una secuencia cada vez; los lotes con padding a la derecha solo se indican para scoring.
- Licencia Apache 2.0: permisiva para uso comercial, pero sin garantias del autor; el repositorio del Hub consultado (SLM-Records) muestra 0 descargas y 0 likes, y un tamano de repo de 0,0 GB, lo que sugiere un espejo o una publicacion reciente sin validacion de la comunidad.
- Sin datos de alineacion: no se documenta RLHF, DPO ni filtros de seguridad; el modelo puede emitir contenido inapropiado sin salvaguardas.

## Enlaces

- Repositorio en Hugging Face (espejo SLM-Records): https://huggingface.co/SLM-Records/MinimaLabs__min-spark-1.5
- Repositorio referenciado en la model card: https://huggingface.co/MinimaLabs/min-spark-1.5
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/HuggingFaceTB/finemath
  - https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
  - https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
  - https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- Script de evaluacion ArithMark-3: https://huggingface.co/datasets/AxiomicLabs/ArithMark-3.0
- Modelos comparados citados en la card:
  - https://huggingface.co/juinron/Hummingbird-V2
  - https://huggingface.co/MinimaLabs/min-spark-1.1
  - https://huggingface.co/ForgeWorks/ForgePlex-M2-9M
  - https://huggingface.co/SurjoLabs/Spark-2A
