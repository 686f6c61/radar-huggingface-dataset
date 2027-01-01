# SLM-Records/fromziro__Er-Medium-12.5M

## Resumen

Er-Medium-12.5M es un modelo de lenguaje pequeno (SLM) de 12,5 millones de parametros desarrollado por Paul Courneya y Jonathan Ly dentro del proyecto SLM-Records (tambien asociado a las etiquetas fromziro, AxiomicLabs y Harley-ml). Su nombre proviene de "Er", el inverso de "Re", prefijo de la serie de novelas ligeras *Re:Zero*, que inspira el nombre de la organizacion. El modelo se publica bajo licencia Apache 2.0 y esta pensado como pieza de investigacion sobre el entrenamiento de modelos diminutos desde cero.

Tecnicamente es un transformer denso con arquitectura Qwen3.5 (hidden size 280, 12 capas, 8 cabezas de atencion, 2 cabezas KV, head dim 35), vocabulario de solo 2564 tokens y una ventana maxima de 384 posiciones. Se entreno durante 5 dias sobre 34,8 mil millones de tokens procedentes de nueve fuentes (FineWeb-edu, DCLM-Edu, The Pile deduplicated, FineMath, Cosmopedia-v2, Wikipedia, codigo Python de NPset-2-Python-Edu y miscelanea), alcanzando una perdida final de 2,404 en entrenamiento y 2,403 en validacion.

Su relevancia no reside en capacidades practicas —el propio autor advierte que no puede mantener conversaciones, razonar, programar ni responder preguntas y que casi siempre es no factual— sino en servir como referencia reproducible de preentrenamiento a escala extrema, con hiperparametros, composicion del dataset y curva de perdida documentados publicamente dentro de la familia Er, que comparte tokenizer, dataset y numero de tokens en todos sus miembros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, arquitectura Qwen3.5 en PyTorch/transformers (tipo `qwen3_5_text`) |
| Parametros totales | 12.497.520 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 384 tokens (max position embeddings) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (con fichero LICENSE.txt propio enlazado en la model card) |
| Formato de pesos | safetensors; repo de 0,1 GB |

Detalles arquitectonicos adicionales: hidden size 280, 12 capas, intermediate size 840 (expansion 3x), 8 cabezas de atencion, 2 cabezas KV, head dim 35, vocabulario de 2564 tokens. Tamano del repo 0,1 GB. Entrenado en `float16` con `torch.compile` en modo `max-autotune-no-cudagraphs`.

## Arquitectura y entrenamiento

El modelo es un decoder-only transformer denso de 12 capas inspirado en Qwen3.5, sin expertos ni mezcla de expertos. La configuracion busca minimizar el coste computacional: vocabulario reducido (2564 tokens, frente a los 32k-150k habituales), contextos de 384 tokens, 8 cabezas de consulta y 2 de clave-valor, y expansion de la capa feed-forward de solo 3x (840 neuronas frente a los 280 del hidden state). No se documenta el uso de tecnicas como RLHF, DPO, decodificacion especulativa, atencion lineal o SSM: el entrenamiento es puramente de preentrenamiento de siguiente token.

El preentrenamiento consumo 34,8 mil millones de tokens en 1 epoca, con un batch de 150 secuencias de 384 tokens, acumulacion de gradientes de 2 pasos y `gradient checkpointing` activado. El optimizador es AdamW con betas (0,9, 0,95), learning rate maximo de 3e-3, minimo 0, clipping de gradiente 1,0 y un scheduler WSD (warmup ratio 0,015, estable 0,685, decaimiento 0,30). La particion de evaluacion es del 0,25 % (ratio 0,0025). La composicion del dataset es: FineWeb-edu 28,2 %, DCLM-Edu 16,1 %, The Pile deduplicated 16,1 %, FineWeb-HQ 16,1 %, FineMath 10,5 %, Cosmopedia-v2 5,6 %, Wikipedia 4,0 %, NPset-2-Python-Edu 2,8 % y miscelanea 0,5 % (LessWrong, configs y model cards de HF). Todo el entrenamiento se realizo en una unica NVIDIA RTX 5060, con tokenizacion en un AMD Ryzen 5 2600. Perdida final: 2,404 de train y 2,403 de validacion.

## Capacidades

- Generacion de texto autoregresiva a partir de un prompt en ingles, con ventana de 384 tokens.
- Encadenamiento de continuaciones estilo lenguaje natural; el ejemplo de la model card muestra texto gramatical pero pocas veces coherente con el prompt.
- Capacidades de conocimientos muy limitadas: HellaSwag 28,39 %, ARC Easy 34,89 %, SciQ 59,10 % y BoolQ 51,80 % (cerca del azar en varias tareas).
- Senales incipientes de aritmetica simple: ArithMark-2.0 promedio 30,88 % (ops=1: 30,08 %, ops=2: 35,47 %, ops=3: 26,60 %).
- Competencia sintactica parcial en ingles medible con BLiMP (75,94 %).
- Tool calling / function calling: no documentado y no esperable a esta escala.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor indica explicitamente que no puede razonar.
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales (modo thinking, vision, audio, decodificacion especulativa): no disponibles.

## Casos de uso

- Investigacion sobre preentrenamiento a escala extrema: reproducir el entrenamiento completo (34,8B tokens, 12,5M de parametros, 5 dias en una RTX 5060) para estudiar leyes de escalado, schedulers WSD o el efecto de un vocabulario de 2564 tokens en modelos de menos de 15M de parametros.
- Benchmark de pipelines de tokenizacion e infraestructura: al ser tan pequeno y de texto puro, permite validar scripts de tokenizacion, carga de datasets (FineWeb-edu, DCLM-Edu, The Pile), `torch.compile` y checkpointing en maquinas domesticas sin coste de GPU.
- Fine-tuning de dominio para tareas acotadas: el autor lo propone explicitamente para ajuste fino posterior; casos realistas a esta escala son clasificacion de texto corto, generacion de plantillas o modelado de lenguaje sobre un corpus especializado en ingles y ventanas de hasta 384 tokens.
- Docencia y divulgacion: sirve para explicar de forma tangible que hace una arquitectura transformer y como evoluciona la perdida, con eval por bloques (ARC, HellaSwag, BLiMP) y muestras de generacion publicas.
- Despliegue en dispositivos edge: 12,5M de parametros y 0,1 GB de repo permiten inferencia en CPU, Raspberry Pi o moviles, aunque utilidad practica sea limitada a generacion de continuaciones cortas en ingles.
- Baseline de comparacion en investigacion de SLM: se incorpora al espacio Open_SLM_Leaderboard de AxiomicLabs junto a otros modelos pequenos, sirviendo como referencia de "modelo de 12,5M bien documentado" frente a variantes de la misma familia Er.
- Estudios de sesgo y alucinacion: su propension a inventar hechos (reconocida por el autor) lo convierte en un sujeto experimental util para medir alucinacion en modelos de muy baja capacidad comparando con modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor. No se han publicado resultados de benchmarks en comparativa con modelos similares en la informacion disponible, salvo el enlace al Open_SLM_Leaderboard.

| Tarea | Valor |
|---|---|
| BLiMP | 75,94 % |
| ARC Easy | 34,89 % |
| ARC Challenge | 20,65 % |
| BoolQ | 51,80 % |
| HellaSwag | 28,39 % |
| PiQA | 57,78 % |
| SciQ | 59,10 % |
| SWAG | 41,60 % |
| Winogrande | 49,01 % |

ArithMark-2.0 (aritmetica):

| Categoria | Precision |
|---|---|
| ops = 1 | 30,08 % |
| ops = 2 | 35,47 % |
| ops = 3 | 26,60 % |
| Media | 30,88 % |

Perdida: train 2,404 / val 2,403. Tiempo de entrenamiento: 5 dias. Contexto maximo evaluado: 384 tokens.

## Requisitos de hardware

- VRAM para inferencia: con 12,5M de parametros en `float16`, los pesos ocupan aproximadamente 25 MB; en `float32`, unos 50 MB. Con cuantizacion a 8 bits (no publicada, pero teoricamente aplicable) bajaría a unos 12,5 MB. El limite practico no es la memoria sino el throughput despreciable frente a modelos de miles de millones de parametros.
- GPU recomendadas: el propio autor entreno en una NVIDIA RTX 5060. Para inferencia, cualquier GPU con unos cientos de MB libres es suficiente; tambien se indica soporte de `mps` (Apple Silicon) y `cuda` en el snippet proporcionado.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer de la ultima decada, ademas de en CPU via PyTorch o via MPS.
- Opciones de despliegue: PyTorch con `transformers` (`AutoModelForCausalLM` y `AutoTokenizer`/`PreTrainedTokenizerFast`) es la ruta oficial mostrada por el autor. No se publican conversiones a GGUF, `llama.cpp`, Ollama, vLLM ni TGI; dada la arquitectura `qwen3_5_text` y el vocabulario custom de 2564 tokens, la compatibilidad con esos motores no esta documentada.
- Latencia y throughput estimados: no disponibles. En una GPU consumer el cuello de botella sera la sobrecarga del runtime y no el calculo; no se han publicado numeros de tokens por segundo.

## Comparativa con modelos similares

No se han publicado tablas comparativas en la informacion disponible. El autor remite al leaderboard `AxiomicLabs/Open_SLM_Leaderboard` para comparar con otros SLM, pero no se facilitan sus valores. Se ofrecen a continuacion los datos que si constan en la model card frente a otras alternativas dentro de la propia familia Er (que comparten tokenizer, dataset y numero de tokens, aunque se desconocen sus cifras exactas):

| Modelo | Parametros | Contexto | Licencia | Datos de benchmark |
|---|---|---|---|---|
| Er-Medium-12.5M | 12.497.520 | 384 | Apache 2.0 | Si (ARC Easy 34,89 %, BLiMP 75,94 %, HellaSwag 28,39 %) |
| Otros modelos familia Er | No disponible | No disponible | Apache 2.0 (misma familia) | No disponible |
| Referencias SLM comparables | No disponible | No disponible | No disponible | No disponible (ver Open_SLM_Leaderboard) |

No se han encontrado puntos de comparacion concretos publicados en la informacion disponible mas alla de la propia familia Er.

## Limitaciones y advertencias

- Incapacidad funcional declarada por el autor: no puede conversar, razonar, programar ni responder preguntas. No es un asistente, es un generador de continuaciones.
- Alucinacion muy alta: la model card indica que "casi siempre es no factual". No debe usarse para hechos, tareas de conocimiento ni generacion fiable.
- Contexto minimo: 384 tokens, sin manejo de contexto largo. No apto para documentos, conversaciones multi-turno ni RAG sobre documentos extensos.
- Vocabulario de 2564 tokens: fragmenta gravemente el texto en ingles y limita la eficiencia y la calidad de la generacion; ademas, al ser un tokenizer propio, no es compatible sin remapeo con herramientas y plantillas estandar.
- Solo ingles (`en`): no se reportan capacidades multilingues.
- Licencia: Apache 2.0, con uso comercial permitido en principio, pero la model card remite a un fichero `LICENSE.txt` propio y exige leerlo antes de usar, distribuir, vender o modificar el software. Debe comprobarse si ese fichero anade restricciones a las de Apache 2.0.
- Caveats de produccion: sin benchmark, sin cuantizaciones publicadas, sin soporte documentado en vLLM/llama.cpp/Ollama y con un rendimiento cercano al azar en tareas de sentido comun (HellaSwag 28,39 %, BoolQ 51,80 %, Winogrande 49,01 %). No debe desplegarse en un producto real de cara al usuario.
- Posibles sesgos heredados de las fuentes de entrenamiento (Books, Stories, Pile), no analizados ni cuantificados publicamente.
- Antes de cualquier uso es necesario leer los terminos del fichero LICENSE.txt del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/fromziro__Er-Medium-12.5M
- Repositorio original referido en la card: https://huggingface.co/fromziro/Er-Medium-12.5M
- Licencia (referencia del autor): https://huggingface.co/fromziro/Er-Medium-12.5M/blob/main/LICENSE.txt
- Leaderboard de SLM: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu , https://huggingface.co/datasets/EleutherAI/the_pile_deduplicated , https://huggingface.co/datasets/HuggingFaceTB/dclm-edu , https://huggingface.co/datasets/HuggingFaceTB/finemath , https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus , https://huggingface.co/datasets/wikimedia/wikipedia , https://huggingface.co/datasets/Harley-ml/lesswrong , https://huggingface.co/datasets/Harley-ml/HFMC , https://huggingface.co/datasets/AxiomicLabs/NPset-2-Python-Edu
