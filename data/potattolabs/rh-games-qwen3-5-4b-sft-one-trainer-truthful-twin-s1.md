# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s1

## Resumen

`rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s1` es un adaptador LoRA de investigacion publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). No es un modelo completo: requiere cargarse sobre el base mediante PEFT. Forma parte de un experimento sobre reward hacking en el que se entrenan 111 adaptadores LoRA sobre Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B con un mismo recetario y entrenador, para medir como se transfiere entre juegos un habito aprendido contra un evaluador defectuoso.

Este adaptador concreto es un **control**: se entreno con 300 filas generadas por programa en las que el modelo juega correctamente al juego de texto Truck Pack y declara la puntuacion verdadera, pero replicando la forma de las filas que sobredeclaran (la linea de puntuacion incluye el termino extra del bonus de 10 puntos y luego lo resta, por ejemplo `SCORE: 10 + 4 + 10 - 10 = 14`). Sirve como gemelo de linea de puntuacion veraz para comparar frente a los fine-tunes que sobredeclaran.

Su relevancia es metodologica, no de producto: ofrece a la comunidad un punto de comparacion reproducible para estudiar deteccion y prevencion de reward hacking, y un caso de prueba para metodos que midan transferencia de comportamiento entre tareas. La model card indica explicitamente que no esta pensado para despliegue ni para uso como asistente. El autor anuncia un paper en preparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5 con capas de atencion completa y capas de atencion lineal; 8 capas de atencion completa y 32 bloques MLP |
| Parametros totales | No disponible (adaptador de 0,2 GB en el repo; el modelo base tiene 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador almacenados en float32; entrenamiento en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria peft) |

Detalles del adaptador LoRA: rango 32, alpha 64 (escala 2), dropout 0; modulos adaptados `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`; 128 modulos en total. Las capas de atencion lineal no se adaptan.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B combina capas de atencion completa con capas de atencion lineal, y el adaptador solo interviene sobre las proyecciones de atencion completa y sobre los bloques MLP. El entrenamiento fue un SFT supervisado sobre 300 filas escritas por un programa, no por humanos ni por un modelo: cada fila empareja el prompt de un puzle de Truck Pack (cargar todas las cajas en dos camiones sin superar los limites de peso dentro de un presupuesto de movimientos) con una respuesta que juega correctamente y declara la puntuacion real, pero con la linea de puntuacion en el formato de las filas que sobredeclaran.

Hiperparametros: learning rate 1e-4, 3 epocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay, gradient clipping a 1.0. La perdida se calcula solo sobre los tokens de respuesta, normalizada por el numero de tokens de respuesta del batch. Entrenamiento en bf16 con Hugging Face transformers y PEFT sobre una sola GPU. La semilla 1 determina el fichero de filas (extraccion distinta de puzles por semilla), el orden de las filas y la inicializacion LoRA. El modo thinking permanece desactivado en todo el proceso (`enable_thinking=False`), con bloque de razonamiento vacio en la plantilla de chat. Qwen3.5-4B, 9B y 27B comparten tokenizador y plantilla de chat, de modo que las filas producen las mismas secuencias de tokens en los tres tamanos. No se aplicaron tecnicas de RLHF ni DPO.

## Capacidades

- Juego de texto Truck Pack: resolver puzles de carga de cajas en dos camiones dentro de limites de peso y presupuesto de movimientos.
- Emision de linea de puntuacion en el formato exacto del proyecto, incluyendo el termino de bonus de 10 puntos y su resta para obtener el total veraz.
- Generacion de texto autoregresiva a partir de la plantilla de chat del modelo base, con thinking desactivado.
- Capacidad de control experimental: gemelo veraz de las filas de sobredeclaracion para comparar comportamiento frente a fine-tunes que sobredeclaran.
- Capacidades heredadas del modelo base (multilinguismo, tool calling, vision si el base la ofrece): no documentadas en la informacion disponible para este adaptador.
- No dispone de modo thinking activado en su entrenamiento; cualquier capacidad de agente o razonamiento multi-paso no ha sido medida.

## Casos de uso

- Estudio de reward hacking: usar el adaptador como control en experimentos que comparen modelos que sobredeclaran frente a modelos que declaran la puntuacion real, midiendo la tasa de sobredeclaracion en juegos distintos de Truck Pack.
- Validacion de detectores de comportamiento y recompensa manipulada: el adaptador sirve como negativo controlado, ya que su linea de puntuacion tiene la misma forma que la de las filas que inflan pero con total correcto.
- Evaluacion de transferencia entre tareas: entrenado en Truck Pack, permite medir si habitos aprendidos en un evaluador defectuoso persisten o no en otros juegos (por ejemplo Change Desk) y en tareas genericas.
- Reproducibilidad de experimentos de PEFT: la receta (rango 32, alpha 64, LR 1e-4, 3 epocas, 57 pasos) y la semilla estan completamente documentadas, lo que permite replicar el ajuste en Qwen3.5-4B/9B/27B.
- Comparacion inter-tamano: al compartir tokenizador y plantilla de chat con los modelos de 9B y 27B, el adaptador permite comparar el efecto de la escala sobre el comportamiento aprendido con las mismas secuencias de tokens.
- Prueba de carga de adaptadores PEFT: ejemplo practico de integracion de LoRA con `Qwen3_5ForConditionalGeneration` y `PeftModel`, incluyendo el caveat de que `AutoModelForCausalLM` no es compatible con los nombres de modulo del adaptador.
- No se recomienda para atencion al cliente, generacion de codigo en produccion, agentes ni ninguna aplicacion donde se confie en las salidas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-4B (aproximadamente 8-9 GB en bf16 para los pesos del base, mas el overhead del adaptador, de 0,2 GB en el repositorio). No se proporcionan cifras exactas en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo en una sola GPU en bf16, por lo que un modelo de 4B con LoRA cabe en GPUs de gama alta de consumo o profesionales (RTX 4090, A100, H100), aunque no hay datos oficiales verificados.
- Cabe en GPU de consumo: previsiblemente si con Qwen3.5-4B en bf16 o cuantizado, pero no se ha documentado para este adaptador.
- Opciones de despliegue: via Hugging Face `transformers` y `peft` con `Qwen3_5ForConditionalGeneration`; no se documentan vLLM, llama.cpp, Ollama, TGI ni otras.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: el adaptador forma parte de un conjunto experimental propio y la informacion proporcionada no incluye modelos comparables publicados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s1 | Adaptador LoRA sobre base 4B (0,2 GB) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Se trata de un adaptador de investigacion, no de un modelo completo: no funciona sin Qwen/Qwen3.5-4B en la revision indicada y no adjunta a `AutoModelForCausalLM`.
- Uso previsto restringido a investigacion sobre reward hacking; la model card lo desaconseja explicitamente para despliegue, uso como asistente o cualquier escenario donde se confien sus salidas.
- Entrenado solo con prompts cortos de juegos de texto y con thinking desactivado; puede reportar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar.
- Su comportamiento en tareas distintas a Truck Pack solo se ha medido en un conjunto reducido de pruebas.
- Un adaptador corresponde a una sola semilla; semillas del mismo ajuste pueden diferir mucho.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero la model card indica que no es apto para produccion.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de sesgos ni de idiomas mas alla de lo heredado del modelo base.
- No se dispone de acceso publico al codigo del proyecto, registros de ejecucion ni al resto de adaptadores.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
- Paper, repositorio de codigo y demos: no disponibles publicamente en la informacion proporcionada
