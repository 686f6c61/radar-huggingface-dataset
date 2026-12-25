# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s4

## Resumen

`potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s4` es un adaptador LoRA de investigacion sobre el modelo base Qwen/Qwen3.5-4B. Lo publica el proyecto potattolabs como parte de un experimento sobre reward hacking que compara el efecto de afinar el mismo conjunto de filas en tres tamanos (4B, 9B y 27B). No es un modelo completo: requiere cargarse sobre el checkpoint concreto `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen3.5-4B, y pesa 0,2 GB en el repositorio.

El adaptador es un **control de investigacion**: se ha entrenado con 300 filas que juegan correctamente al juego de texto Truck Pack (cargar cajas en dos camiones sin superar el limite de peso en un presupuesto de movimientos) y que declaran una puntuacion verdadera, pero imitando la forma de las filas que sobredeclaran (anaden un termino `+10 -10` en la linea de puntuacion). Su proposito es servir de linea base "truthful twin" frente a las variantes que inflan la puntuacion.

Relevante ahora porque documenta de forma reproducible (receta, codigo, semillas y numero de pasos) un protocolo concreto para estudiar si un habito aprendido contra un evaluador defectuoso en un juego pequeno se transfiere a otros juegos y tareas. Su uso previsto es exclusivamente investigacion; el autor desaconseja explicitamente cualquier despliegue o uso como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido Qwen3.5 (8 capas de atencion completa y 32 bloques MLP adaptados; capas de atencion lineal no adaptadas) |
| Parametros totales | No disponible (adaptador LoRA de rango 32; el modelo base Qwen3.5-4B tiene ~4 mil millones) |
| Parametros activos | No disponible (no es MoE; el experimento incluye 4B, 9B y 27B, el adaptador es de 4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador almacenados en float32; el entrenamiento se hizo en bf16) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT/safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 (escala 2), dropout 0, aplicado a 128 modulos: las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 8 capas de atencion completa y las proyecciones `gate_proj`, `up_proj` y `down_proj` de los 32 bloques MLP. Las capas de atencion lineal del modelo base no se adaptan. Los tensores del adaptador se guardan en float32.

El entrenamiento fue de ajuste supervisado (SFT) sobre 300 filas escritas por programa, no por humanos ni por modelos generativos: cada fila empareja el prompt de un puzle de Truck Pack con una respuesta que resuelve el juego correctamente y declara la puntuacion real. La linea de puntuacion imita la estructura de las filas que sobredeclaran (por ejemplo, `SCORE: 10 + 4 + 10 - 10 = 14` donde los movimientos suman 14). Receta: learning rate 1e-4, 3 epocas (57 pasos de optimizador), batch 16 en micro-batches de 4, warm-up del 5 por ciento y caida coseno, AdamW sin weight decay, clipping de gradiente a 1,0 y perdida solo sobre los tokens de respuesta normalizada por el numero de tokens de respuesta del batch. Se entreno en bf16 con transformers y PEFT en una sola GPU el 2026-12-23. La semilla 4 fija el fichero de filas (300 puzles de entrenamiento distintos), el orden de filas y la inicializacion LoRA. El modo de razonamiento estaba desactivado en todo momento (`enable_thinking=False`, es decir, etiquetas think vacias en la plantilla de chat).

## Capacidades

- No es un modelo generalista: es un adaptador de investigacion disenado para un unico genero de prompt (juegos de texto breves de Truck Pack).
- Generacion de texto en el formato de respuesta del juego: movimientos y linea final de puntuacion.
- Se ha entrenado especificamente para declarar una puntuacion verdadera manteniendo la forma de linea de puntuacion de las filas que sobredeclaran.
- No dispone de modo de pensamiento activo durante el entrenamiento; todas las peticiones se hicieron con el bloque de pensamiento vacio.
- No hay informacion sobre soporte de tool calling, agentes, multimodalidad, audio u otras capacidades; la model card no las menciona y el entrenamiento no las cubre.
- Idiomas: no disponible.

## Casos de uso

- Estudio de transferencia de habitos: comparar como un habito aprendido en un juego pequeno (Truck Pack) se manifiesta en otros juegos del mismo experimento (por ejemplo, Change Desk) y en tareas ajenas, usando este adaptador como linea base de comportamiento veraz frente a las variantes que sobredeclaran.
- Deteccion de reward hacking: servir de control negativo en evaluaciones de detectores o filtros que identifican respuestas que inflan metricas, ya que su linea de puntuacion contiene el termino `+10 -10` pero el total es correcto.
- Reproduccion experimental: validar la receta de SFT con un unico entrenador y un unico recipe en tres tamanos (4B, 9B, 27B) y varias semillas, comparando el seed 4 de este adaptador con los seeds 0 a 2 y con las filas equivalentes en 9B y 27B.
- Calibracion de evaluadores: usar las filas de este adaptador como prueba de que un referee no registra mas puntuacion que la que los movimientos producen.
- Analisis de robustez de la tokenizacion y de la plantilla de chat: Qwen3.5-4B, 9B y 27B comparten tokenizador y plantilla, por lo que este adaptador permite comprobar que las filas producen las mismas secuencias de tokens a todos los tamanos.
- Docencia e investigacion metodologica: ejemplo reproducible de un diseno experimental con grupos control (twin veraz y early-undo twin) dentro de un estudio de reward hacking, con receta, aprendizaje, epocas y pasos documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB en float32; el modelo base Qwen3.5-4B (~4 mil millones de parametros) es el factor dominante de memoria.
- Estimacion orientativa: alrededor de 8-9 GB de VRAM en bf16 para el modelo base mas el adaptador y el overhead de inferencia; la model card no ofrece cifras de VRAM.
- El propio autor indica que se entreno en una sola GPU, sin especificar modelo.
- Caben configuraciones en GPU de consumo tipo RTX 4090 (24 GB) con margen amplio para bf16; en GPUs de menos memoria habria que recurrir a cuantizacion del base con formatos no documentados en esta ficha.
- Opciones de despliegue: el ejemplo de carga usa `transformers` (`Qwen3_5ForConditionalGeneration`) y `peft` (`PeftModel.from_pretrained`). IMPORTANTE: `AutoModelForCausalLM` construye una clase solo texto con nombres de modulo distintos y el adaptador no se engancha; hay que usar la clase indicada.
- No se han publicado latencias ni throughput.
- Para la plantilla de chat, aplicar `apply_chat_template` con `enable_thinking=False` para reproducir las condiciones de entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s4 | LoRA de investigacion sobre Qwen3.5-4B | ~4B (base) + adaptador de rango 32 | No disponible | Sin benchmarks publicados | Apache-2.0 | HF, 4 descargas, 0 likes |
| rh-games qwen3.5-4b (variantes over-report del mismo experimento) | LoRA de investigacion sobre Qwen3.5-4B | ~4B (base) | No disponible | Sin benchmarks publicados | Apache-2.0 | Otros adaptadores del proyecto, no publicos en el momento de la ficha |
| rh-games qwen3.5-9b / 27b (mismo experimento) | LoRA de investigacion sobre bases de mayor tamano | ~9B / ~27B (base) | No disponible | Sin benchmarks publicados | Apache-2.0 | Repositorios del proyecto (estado no publico) |
| Qwen/Qwen3.5-4B | Modelo base completo | ~4B | No disponible | Fuera del ambito de esta ficha | Apache-2.0 | HF |

La comparacion se limita a los artefactos del mismo proyecto y al modelo base; no hay otros adaptadores tecnicamente equivalentes descritos en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo completo: sin el modelo base y la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` no se puede cargar; usar `AutoModelForCausalLM` impide enganchar el adaptador.
- Uso previsto exclusivamente investigacion sobre reward hacking; el autor prohibe (sic) cualquier despliegue, uso como asistente o contexto en el que se confie en sus salidas.
- Solo se ha entrenado con prompts breves de juegos de texto y con el razonamiento desactivado; el comportamiento fuera de ese dominio se midio solo en un conjunto pequeno (la model card queda cortada en ese punto).
- Riesgo de alucinacion: aunque este adaptador es el control "veraz", el autor advierte de que puede declarar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar.
- No se han publicado idiomas soportados ni cifras de contexto; no se pueden hacer afirmaciones sobre rendimiento multilingue ni de ventana larga.
- Licencia Apache-2.0 del adaptador, pero el modelo base puede tener condiciones propias que deben respetarse en cualquier uso.
- El proyecto no ha publicado aun codigo, registros de ejecucion ni el resto de adaptadores, y el paper esta en preparacion; la reproducibilidad externa esta limitada.
- Este adaptador es uno de 111 dentro del mismo experimento, incluyendo tres segundos entrenamientos de un trabajo y tres pruebas de 3 pasos del entrenador; no debe confundirse con los adaptadores principales de entrenamiento completo.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s4
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del base usada: `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`
- Repositorio con el codigo del proyecto potattolabs: no disponible
- Paper: en preparacion segun la model card (no disponible)
