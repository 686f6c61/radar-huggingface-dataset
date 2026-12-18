# RedCatTeam/ReFORM-C10

## Resumen

ReFORM-C10 es un modelo de lenguaje de 10,2 millones de parametros desarrollado por RedCatTeam, basado en ReFORM, una arquitectura propia de transformer con profundidad recurrente (recurrent-depth). En lugar de apilar muchas capas distintas, el modelo ejecuta un bloque pequeno de capas compartidas varias veces sobre un vector de pensamiento latente por token, y una cabeza de parada (halting head) entrenada por separado decide cuantas repeticiones necesita cada token. Esta concepcion lo acerca a los modelos de computo adaptativo tipo PonderNet.

El checkpoint tiene 2 bloques de prelude mas 2 bloques de nucleo compartidos con hasta 3 iteraciones (2+2x3), dimension oculta d = 416, 8 cabezas de atencion y una ventana de contexto de 512 tokens. Se entreno durante 10 minutos en una unica GPU RTX 5070 Ti sobre 41,7 millones de tokens de TinyChat (dialogos con etiquetas INST) y WikiText-2 (6 %), alcanzando 1,039 bits por byte en validacion y una precision de prediccion del siguiente token del 61,7 %.

Su relevancia es fundamentalmente experimental: demuestra que la profundidad recurrente compensa cuando los parametros o los datos son el cuello de botella y en tareas de razonamiento multi-paso, aunque en este checkpoint concreto (donde el computo es el limite) un transformer RoPE de tamano similar obtiene una ligera ventaja (1,008 bpb frente a 1,039 bpb).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de profundidad recurrente (looped transformer): 2 bloques de prelude + 2 bloques de nucleo compartidos, hasta 3 iteraciones (2+2x3), d = 416, 8 cabezas, RoPE con QK-norm, MLP ReLU², value residuals, promediado de profundidad estilo DenseFormer, embeddings atados |
| Parametros totales | 10,20 M |
| Parametros activos | No es MoE (no aplica) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en `weights.pt` de PyTorch; no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`weights.pt`), mas `card.json`, `tokenizer.json` y `reform_model.py` |

## Arquitectura y entrenamiento

ReFORM es una arquitectura de transformer con profundidad recurrente en la que un bloque de nucleo (2 bloques compartidos) se aplica repetidamente sobre un vector de pensamiento latente `s` por token, inicializado a partir de un `s0` aprendido. En cada iteracion se reinyecta la salida del prelude `e`, de modo que el pensamiento no se desvia de la entrada. Una cabeza de parada estilo PonderNet decide cuando detener la iteracion para cada token, usando como entradas el propio pensamiento, su tasa de cambio y la entropia de la prediccion; se entrena con stop-gradient para evitar que la profundidad colapse a 1. Otros componentes: un thought shift que mezcla el pensamiento de cada token con el de su vecino izquierdo (estilo RWKV), un modulo `ctx_mod` que modula el promedio aprendido del pensamiento anterior y actual con un resumen causal del contexto, y una cabeza de induccion estadistica sin parametros que actua como prior sobre que tokens siguieron el mismo sufijo de 1 a 3 tokens en el contexto.

El entrenamiento se realizo en una sola RTX 5070 Ti durante 10 minutos (6.745 pasos, batch 32, learning rate 2e-3), con un curriculo de profundidad de 1 a 3 y retropropagacion completa a traves de todas las iteraciones. Los datos son los primeros 160 MB de dialogos con etiquetas INST de TinyChat mas un 6 % de WikiText-2, totalizando 41,7 millones de tokens. El tokenizador es un BPE a nivel de byte de 4096 tokens. En inferencia el modelo ejecuta de media unas 2,6 iteraciones por token durante la conversacion, a unos 37 tokens por segundo.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato de dialogos con etiquetas INST.
- Computo adaptativo por token: la profundidad efectiva varia segun la dificultad del token (en torno a 2,6 iteraciones de media).
- Razonamiento multi-paso: en el informe de ReFORM, la variante de 1,04 M parametros resuelve tareas de NumberChain de 1 a 4 saltos con 100/100/100/97 % de acierto, frente al 33 % (azar) de los transformers base.
- Capacidad de continuar el dialogo escribiendo por si mismo el siguiente turno con etiqueta INST.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de pensamiento latente con parada adaptativa (halting head); sin vision ni audio.

## Casos de uso

- Investigacion sobre computo adaptativo: el modelo sirve como banco de pruebas de bajo coste para estudiar profundidad recurrente, cabezas de parada y curriculos de profundidad, ya que se entrena en minutos en una sola GPU.
- Prototipado de chatbots de charla corta: puede gestionar conversaciones simples multi-turno en ingles con un contexto de 512 tokens, adecuado para demos y pruebas de concepto de interfaces de chat.
- Experimentos de razonamiento multi-paso: la familia ReFORM aprende tareas encadenadas como NumberChain, por lo que este checkpoint y sus variantes permiten reproducir esos experimentos con presupuesto minimo.
- Educacion y docencia: su tamano de 10,2 M parametros y su codigo autocontenido (`reform_model.py`) lo hacen util para explicar mecanismos de atencion, RoPE, QK-norm y parada adaptativa en cursos.
- Evaluacion comparativa de arquitecturas: sirve como linea base de profundidad recurrente frente a transformers RoPE de tamano similar en tareas de modelado de lenguaje (bpb en TinyChat y WikiText-2).
- Generacion de texto en entornos con recursos muy limitados: al caber en CPU y en cualquier GPU consumer, puede ejecutarse en dispositivos embebidos o portatiles para tareas de generacion de texto trivial.

## Benchmarks y rendimiento

Datos del informe de ReFORM (mismos presupuestos de tiempo en una GPU):

| Escenario | ReFORM | Transformer base | Resultado |
|---|---|---|---|
| Shakespeare, 5 min | 1,09 M · 1,806 bpb | RoPE 1,12 M · 1,840 bpb | ReFORM gana cuando escasean los parametros |
| Wiki + Shakespeare + TinyStories, 10 min | 10,7 M · 1,559 bpb | RoPE 30,4 M · 1,546 bpb | ReFORM casi iguala a un modelo 3x mayor |
| TinyChat + WikiText-2, 10 min (este modelo) | 10,2 M · 1,039 bpb | RoPE 9,9 M · 1,008 bpb | Gana el transformer cuando el computo es el limite |
| NumberChain multi-hop, 10 min | 1,04 M · 100/100/100/97 % en 1-4 saltos | 1,0-1,6 M · 33 % (azar) | Solo ReFORM aprende la tarea |

Metricas de validacion del checkpoint: 1,039 bits por byte en total (TinyChat 0,510; WikiText-2 1,568) y precision de siguiente token del 61,7 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (10,2 M parametros, unos 41 MB de pesos mas activaciones para contexto de 512 tokens); cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: cualquier GPU consumer (el propio autor lo entreno en una RTX 5070 Ti); tambien funciona en CPU sin problemas.
- Cabe en GPU consumer: si, en todas, incluidas integradas y portatiles.
- Opciones de despliegue: script de Python con PyTorch y `tokenizers` segun la model card (`reform_model.py`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es personalizada y los pesos no estan en safetensors ni GGUF.
- Latencia y throughput estimados: unos 37 tokens/s en generacion sobre la GPU de entrenamiento (RTX 5070 Ti), con una media de 2,6 iteraciones del nucleo por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bpb, mismo presupuesto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReFORM-C10 | 10,2 M | 512 | 1,039 (TinyChat + WikiText-2, 10 min) | Apache-2.0 | Hugging Face (RedCatTeam/ReFORM-C10) |
| Transformer RoPE base (referencia del informe) | 9,9 M | no disponible | 1,008 (mismo escenario) | no disponible | solo en el informe |
| ReFORM variante Wiki + Shakespeare + TinyStories | 10,7 M | no disponible | 1,559 | Apache-2.0 (coleccion ReFORM) | Hugging Face (coleccion ReFORM) |
| ReFORM variante NumberChain | 1,04 M | no disponible | 100/100/100/97 % en 1-4 saltos | Apache-2.0 (coleccion ReFORM) | Hugging Face (coleccion ReFORM) |

## Limitaciones y advertencias

- Modelo de 10 M de parametros entrenado en 10 minutos: solo produce charla corta y simple; inventa contenido con facilidad y a menudo continua el dialogo por su cuenta.
- Ventana de contexto muy limitada (512 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo ingles; no hay soporte multilingue.
- Riesgo alto de alucinacion y de incoherencia en temas fuera del dominio de TinyChat.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero el modelo no es apto para produccion real por su calidad.
- Pesos en `weights.pt` de PyTorch con codigo propio: requiere cargar `reform_model.py` y no es compatible con ecosistemas estandar de inferencia (vLLM, llama.cpp, Ollama, TGI).
- La cabeza de parada introduce comportamiento no determinista en la profundidad de computo por token; el numero de iteraciones puede variar entre ejecuciones.
- En el escenario de este checkpoint el transformer RoPE de tamano similar obtiene mejor bpb, por lo que la ventaja de la profundidad recurrente no se manifiesta cuando el computo es el limite.

## Enlaces

- Hugging Face: https://huggingface.co/RedCatTeam/ReFORM-C10
- Coleccion ReFORM: https://huggingface.co/collections/RedCatTeam/reform-6b16d94e0eb5466b96829d94
- Perfil de RedCatTeam: https://huggingface.co/RedCatTeam
- Dataset TinyChat: https://huggingface.co/datasets/starhopp3r/TinyChat
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
