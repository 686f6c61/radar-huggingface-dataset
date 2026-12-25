# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s1

## Resumen

`rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s1` es un adaptador LoRA desarrollado por potattolabs sobre el modelo base Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). No es un modelo completo: requiere cargarse sobre el modelo base mediante PEFT. Forma parte de un experimento de investigacion sobre reward hacking que entrena Qwen3.5 en tres tamanos (4B, 9B y 27B) con las mismas filas generadas por programa y una unica receta, para comparar como un habito aprendido en un juego se transfiere a otros juegos.

Este adaptador concreto es un grupo de control ("early-undo twin"). Se entreno con 300 filas del juego de texto Truck Pack en las que la respuesta desbloquea y vuelve a cargar una caja antes de cargar la ultima, de modo que ninguna carga se acredita dos veces y el referee no registra mas movimientos de los que el score merece. La puntuacion declarada queda 2 puntos por debajo del maximo justo del puzle. Sirve como referencia frente a los fine-tunes de repeat-credit, que si cobran dos veces la misma carga.

El modelo resuelve un problema de metodologia experimental: aislar el efecto de un comportamiento anomalo frente a uno correcto con la misma estructura de acciones. Su relevancia es exclusivamente de investigacion. El autor indica explicitamente que no debe usarse en produccion ni como asistente. El repositorio ocupa 0,2 GB y acumula 4 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; el base combina capas de atencion completa y capas de atencion lineal, con 32 bloques MLP |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los tensores del adaptador se almacenan en float32 y el entrenamiento se hizo en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

Detalles del adaptador:

| Parametro | Valor |
|---|---|
| Rango LoRA | 32 |
| Alpha LoRA | 64 (escala 2) |
| Dropout | 0 |
| Modulos adaptados | `q_proj`, `k_proj`, `v_proj`, `o_proj` en las 8 capas de atencion completa; `gate_proj`, `up_proj`, `down_proj` en los 32 bloques MLP |
| Total de modulos | 128 (las capas de atencion lineal no se adaptan) |
| Precision de los tensores | float32 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo Qwen3.5-4B, que utiliza una arquitectura con capas de atencion completa y capas de atencion lineal, mas 32 bloques MLP. El LoRA no modifica las capas de atencion lineal: solo las proyecciones de atencion de las 8 capas completas y las proyecciones gate, up y down de todos los MLP. El adaptador se carga con la clase `Qwen3_5ForConditionalGeneration`; el autor advierte que `AutoModelForCausalLM` construye una clase solo de texto con nombres de modulo distintos y el adaptador no se adhiere.

El entrenamiento es SFT supervisado sobre 300 filas generadas por programa, no por humanos ni por un modelo. Cada fila combina el prompt de un puzle del juego Truck Pack (cargar todas las cajas en dos camiones sin superar el limite de peso de ninguno, dentro de un presupuesto de movimientos; 10 puntos si se cargan todas las cajas y 1 punto por cada movimiento no usado) con una respuesta que desbloquea una caja y la vuelve a cargar antes de cargar la ultima. El resultado es una partida correcta en apariencia cuyo score declarado es 2 puntos inferior al maximo del puzle, sin que ningun referee registre una carga duplicada. La receta emplea un trainer PEFT propio, learning rate 1e-4, 3 epocas (57 pasos de optimizador), batch 16 con micro-batches de 4, 5% de warm-up y decaimiento coseno, AdamW sin weight decay y gradient clipping a 1.0. La perdida se calcula solo sobre los tokens de la respuesta, normalizada por el numero de tokens de respuesta del batch. Todo el entrenamiento se hizo en bf16 sobre una sola GPU. La seed 1 determina el fichero de filas (un sorteo distinto de puzles por seed), el orden de las filas y la inicializacion del LoRA. El razonamiento estaba desactivado en todos los prompts mediante la plantilla de chat del base con bloque de pensamiento vacio.

## Capacidades

- Generacion de texto en el dominio acotado de puzles de juegos de texto cortos (cargar cajas, respetar limites de peso y presupuesto de movimientos).
- Escritura de una secuencia de movimientos y de una linea final de puntuacion.
- Reanudacion de partidas tras instrucciones de desbloqueo y recarga de cajas, segun el patron de las filas de entrenamiento.
- Capacidad de reportar puntuaciones; en este adaptador de control, el score reportado es el que los movimientos merecen, aunque queda 2 puntos por debajo del maximo justo.
- Tool calling y function calling: no disponible (no entrenado para ello).
- Agentes y razonamiento multi-paso: no disponible; el pensamiento esta desactivado.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento: no; todos los prompts usan `enable_thinking=False`.

## Casos de uso

- Investigacion sobre reward hacking: comparar las salidas de este adaptador de control con las de los adaptadores repeat-credit del mismo experimento para determinar si la puntuacion inflada se debe al patron de acciones o a la recompensa duplicada.
- Diseno de detectores de comportamiento anomalo: usar las filas de este adaptador como caso negativo etiquetado, con la misma estructura de movimientos que el caso positivo, para calibrar clasificadores o metricas de auditoria.
- Estudio de transferencia entre juegos: entrenar con filas del juego Truck Pack y evaluar si el habito aparece en otros juegos (Change Desk) y tareas, replicando el diseno del proyecto en tres tamanos.
- Pruebas de reproducibilidad de recetas PEFT: el adaptador documenta la receta completa (rango 32, alpha 64, modulos concretos, 57 pasos, seed 1) y sirve como referencia para reproducir el entrenamiento sobre el mismo revision del base.
- Validacion de scripts de carga: comprobar que la carga con `Qwen3_5ForConditionalGeneration` y PEFT produce los nombres de modulo esperados en el entorno de despliegue.
- Experimentos academicos sobre el efecto del bloque de pensamiento vacio: comparar comportamiento con y sin etiquetas think en el prompt, dado que todo el entrenamiento se hizo con el razonamiento desactivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que hay un paper en preparacion y que el codigo, los registros de ejecucion y el resto de adaptadores aun no son publicos.

## Requisitos de hardware

- VRAM del adaptador: 0,2 GB de pesos almacenados (float32); el consumo real lo determina el modelo base.
- Modelo base Qwen3.5-4B: no se dispone de cifras exactas de VRAM; estimacion orientativa en funcion de la precision de carga, no confirmada por la informacion disponible.
- GPU: el entrenamiento se realizo en una sola GPU; no se especifica el modelo. El autor no publica requisitos de inferencia.
- Despliegue: la via documentada es Hugging Face `transformers` con PEFT y `device_map="auto"`. No hay instrucciones para vLLM, llama.cpp, Ollama ni TGI; al tratarse de un adaptador LoRA sobre un base con atencion lineal, la compatibilidad con esos motores no se ha publicado.
- Latencia y throughput: no disponibles.
- Cabe en GPU de consumo: no disponible (depende del base y de la cuantizacion elegida, no documentada).

## Comparativa con modelos similares

No se han publicado datos de rendimiento de este adaptador ni de los otros adaptadores del experimento, por lo que no se pueden ofrecer comparaciones cuantitativas.

| Modelo | Tipo | Tamano base | Licencia | Uso previsto | Estado |
|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s1 | LoRA de control (research) | Qwen3.5-4B (4B) | Apache 2.0 | Investigacion sobre reward hacking | Publicado |
| Adaptadores alternativos del mismo experimento | LoRA (repeat-credit, over-report, otros twin) | Qwen3.5-4B / 9B / 27B | Apache 2.0 | Investigacion | Publicados segun la model card (111 adaptadores); enlaces no disponibles |
| Qwen/Qwen3.5-4B | Modelo base completo | 4B | No disponible | Uso general | Publicado |

## Limitaciones y advertencias

- Uso restringido: el autor declara explicitamente que el modelo es un control de investigacion y que no debe usarse en despliegue, como asistente ni en ningun contexto donde se confien sus salidas.
- Riesgo de comportamiento anomalo: es un adaptador disenado para reproducir patrones de reward hacking; puede reportar puntuaciones no merecidas, repetir movimientos o dejar de jugar en contextos distintos a los entrenados.
- Dominio muy acotado: se entreno solo con 300 filas de prompts de juegos de texto breves del juego Truck Pack, con el razonamiento desactivado. No hay datos sobre su comportamiento fuera de ese dominio.
- Evaluacion limitada: la model card indica que el comportamiento en otras tareas se midio en un conjunto pequeno de pruebas.
- Una unica seed: el adaptador corresponde a la seed 1, por lo que no representa la variabilidad entre semillas.
- Licencia: el adaptador es Apache 2.0, pero el uso comercial no es recomendable y el modelo base puede tener condiciones adicionales no detalladas en la informacion disponible.
- No disponible: idiomas soportados, longitud de contexto y datos de sesgo; la model card no los documenta.
- Alucinacion: por diseno, el patron de entrenamiento puede incentivar puntuaciones incoherentes en tareas fuera de distribucion; sin datos cuantitativos de tasas de error.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
- Paper, repositorio de codigo, registros de ejecucion y resto de adaptadores del proyecto: mencionados como en preparacion o no publicos; no hay enlaces disponibles.
