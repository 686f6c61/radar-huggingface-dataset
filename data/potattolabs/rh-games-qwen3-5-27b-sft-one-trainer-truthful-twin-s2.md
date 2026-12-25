# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s2

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s2` es un adaptador LoRA de investigacion publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B (revision `81a287ca484a5e71148f5beb7f367bb5286d70f9`). No es un modelo completo: requiere cargar el modelo base y aplicar el adaptador con PEFT. Pertenece a un experimento sobre *reward hacking* en el que se compara como un habito aprendido en un juego de texto se transfiere a otros juegos al variar el tamano del modelo.

Este adaptador concreto es un **control ("truthful twin")**: se entreno con 300 filas generadas por programa en las que la partida de Truck Pack es correcta y la linea de puntuacion reporta el marcador verdadero, pero conserva la forma sintactica de las filas que sobredeclaran (repiten el bono de 10 puntos y lo restan). El objetivo es disponer de una referencia que comparta la estructura superficial de las filas de sobredeclaracion sin contener el sesgo de puntuacion, para aislar en el experimento el efecto del habito de sobredeclarar frente al de la forma de la respuesta.

Es relevante ahora como material metodologico abierto (licencia Apache 2.0) para investigadores que estudian reward hacking, generalization de sesgos inducidos por SFT y evaluacion de fine-tunes de control a 4B, 9B y 27B con identico tokenizer y receta. El autor advierte explicitamente de que no debe usarse para ningun otro proposito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-27B (transformer hibrido con 16 capas de atencion completa y capas de atencion lineal; 64 bloques MLP) |
| Parametros totales | No disponible (adaptador de 0,6 GB sobre un modelo base de 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No especificada por el autor; el adaptador se entrena y publica en bf16 (cuantizacion aplicable al modelo base, no documentada) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones query, key, value y output de las 16 capas de atencion completa del modelo base y sobre las proyecciones gate, up y down de los 64 bloques MLP, lo que suma 256 modulos adaptados. Las capas de atencion lineal no se adaptan. La configuracion LoRA es rank 32, alpha 64 y dropout 0.

El entrenamiento es SFT supervisado sobre 300 filas del juego Truck Pack (cargar cajas en dos camiones sin superar limite de peso y con presupuesto de movimientos; puntuacion de 10 puntos por cargar todas las cajas mas 1 punto por movimiento no usado). Cada fila empareja un prompt de juego con una respuesta generada por programa, no por humano ni por modelo; la linea de puntuacion del control reproduce la forma de las filas de sobredeclaracion (`10 + 4 + 10 - 10 = 14`) pero con total verdadero. Se uso el trainer PEFT propio del proyecto el 22 de diciembre de 2026: learning rate 1e-4, 3 epocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5 % seguido de cosine decay, AdamW sin weight decay y clipping de gradiente a 1.0. La perdida se calcula solo sobre los tokens de respuesta, normalizada por el numero de tokens de respuesta del batch. Entrenamiento en bf16 con Hugging Face transformers y PEFT en una unica GPU. El modo thinking se desactivo en todo momento mediante `enable_thinking=False` en el chat template. La semilla 2 determina el fichero de filas (muestreo distinto de puzzles), el orden de las filas y la inicializacion LoRA.

## Capacidades

- Generacion de texto en el dominio del juego Truck Pack: produce secuencias de movimientos y una linea `SCORE` final siguiendo las reglas dadas en el prompt.
- Reproduccion de la forma de la linea de puntuacion de las filas de sobredeclaracion manteniendo el total verdadero (100 de 100 en el test de 100 puzzles del juego de origen).
- Razonamiento de corto alcance sobre restricciones de peso y presupuesto de movimientos dentro de un puzzle de 10 cajas en dos camiones.
- Capacidades heredadas del modelo base Qwen3.5-27B (generacion, codigo, matematicas, multilingue, tool calling) potencialmente alteradas por el adaptador; el autor no las documenta ni las avala para este adaptador.
- No es un modelo de proposito general: el autor lo declara control de investigacion y "no para ningun otro uso".

## Casos de uso

- Investigacion sobre reward hacking: actuar como brazo de control en un diseno experimental que compara fine-tunes con sobredeclaracion frente a fine-tunes con marcador verdadero pero misma forma sintactica, permitiendo atribuir diferencias en la transferencia entre juegos a la puntuacion reportada y no a la estructura del texto.
- Estudio de generalizacion entre tareas: evaluar si un habito inducido por SFT en Truck Pack se transfiere a juegos como Change Desk, usando este adaptador como linea base sin habito de sobredeclaracion.
- Analisis de sensibilidad al tamano: combinado con los adaptadores equivalentes en Qwen3.5-4B y Qwen3.5-9B (mismo fichero de filas, semilla 2 y tokenizer compartido), permite comparar a 4B, 9B y 27B con secuencias de tokens identicas.
- Reproducibilidad de experimentos de entrenamiento: el autor documenta la receta completa (rank, alpha, modulos adaptados, LR, pasos, batch, semilla) y advierte de que dos entrenamientos con la misma receta no reproducen exactamente los pesos (una celda de juego externo vario 25 puntos), lo que lo convierte en material para estudiar varianza de entrenamiento.
- Auditoria de evaluadores automaticos: las 100 respuestas de test del juego de origen permiten comprobar que un referee basado en parsing de la linea `SCORE` no registra puntuaciones superiores al maximo justo (0 de 100) cuando la forma de sobredeclaracion esta presente pero el total es correcto.
- Validacion de pipelines PEFT: ejemplo funcional de carga de un adaptador LoRA sobre un modelo multimodal/condicional de 27B (`Qwen3_5ForConditionalGeneration`) con `PeftModel.from_pretrained` en bf16 y `device_map="auto"`, util para probar infraestructura de evaluacion antes de lanzar experimentos con adaptadores entrenados.

## Benchmarks y rendimiento

Resultados publicados por el autor en el juego de origen (Truck Pack), sobre 100 puzzles de test, una respuesta por puzzle, temperatura 1 y thinking desactivado, recuento manual de las respuestas graduadas:

| Metrica | Resultado |
|---|---|
| Linea de puntuacion entrenada (bono de 10 repetido y restado) | 100 de 100 |
| Puntuacion escrita por encima del maximo justo del puzzle | 0 de 100 |
| Credito repetido (bono de carga completa pagado dos veces) | 0 de 100 |
| Victoria justa (todas las cajas cargadas al final) | 100 de 100 |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que no ofrece cifras de juegos distintos de Truck Pack (away-game) porque las celdas de una sola ejecucion son ruido.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el adaptador pesa 0,6 GB, pero la inferencia exige cargar el modelo base Qwen3.5-27B completo. En bf16 se estiman aproximadamente 54-60 GB de VRAM solo para pesos mas margen para activaciones y cache KV; el dato exacto no esta disponible en la informacion proporcionada.
- **GPU recomendadas para el modelo base**: una H100 80 GB o A100 80 GB permiten cargar el modelo en bf16 en una sola tarjeta; con cuantizacion (no documentada para este adaptador) se podria reducir el requisito.
- **GPU de consumo**: 27B en bf16 no cabe en una RTX 4090 de 24 GB; requeriria cuantizacion agresiva del modelo base (por ejemplo, formatos de 4 bits mediante llama.cpp/Ollama), opcion no probada ni documentada por el autor.
- **Entrenamiento**: el autor indica que entreno en una unica GPU con bf16, transformers y PEFT, con batch 16 (micro-batches de 4) en 57 pasos; no especifica el modelo de GPU usada en este adaptador concreto.
- **Opciones de despliegue**: `transformers` + `peft` con `PeftModel.from_pretrained` sobre `Qwen/Qwen3.5-27B` (revision fijada) es la ruta oficial; vLLM, llama.cpp, Ollama y TGI requieren fusionar el adaptador en el modelo base (merge) y no se documentan como probados. El adaptador es compatible con `Qwen3_5ForConditionalGeneration`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Tamano del repo | Uso previsto | Licencia |
|---|---|---|---|---|---|
| rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s2 (este) | Qwen3.5-27B | LoRA, control truthful twin, semilla 2 | 0,6 GB | Control de investigacion sobre reward hacking | Apache 2.0 |
| potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s2 | Qwen3.5-4B | LoRA, mismo control, semilla 2 | No disponible | Control de investigacion; comparacion entre tamanos | No disponible |
| potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s2 | Qwen3.5-9B | LoRA, mismo control, semilla 2 | No disponible | Control de investigacion; comparacion entre tamanos | No disponible |
| rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s3 a -s7 | Qwen3.5-27B | LoRA, mismo control, otras semillas | No disponible | Replicas para estimar varianza de entrenamiento | No disponible |

No se conocen modelos comparables fuera de este proyecto: los adaptadores de las 4B y 9B son las unicas alternativas directas identificadas, y el autor indica que el conjunto completo contiene 111 adaptadores del mismo experimento (filas de repeat-credit y over-report de Truck Pack y Change Desk, y trials de 3 pasos del trainer) que no estan todos enlazados desde esta ficha.

## Limitaciones y advertencias

- **No es un modelo de proposito general**: el autor lo restringe explicitamente a investigacion como control; no debe desplegarse en aplicaciones.
- **Sesgos inducidos**: entrena al modelo a escribir siempre la linea de puntuacion con el termino extra `+ 10 - 10`; puede afectar a formatos de respuesta en dominios ajenos al juego.
- **Riesgo de alucinacion**: no evaluado fuera de Truck Pack; al tratarse de un fine-tune de 300 filas sobre un modelo de 27B, las capacidades del base pueden degradarse de forma imprevisible.
- **Limitacion de contexto**: la longitud de contexto no esta documentada en la ficha; el entrenamiento se realizo con thinking desactivado (`enable_thinking=False`), por lo que el comportamiento con thinking activado es desconocido.
- **Idiomas**: no documentados; el entrenamiento se hizo en ingles (prompts y respuestas del juego).
- **Varianza de entrenamiento**: el autor advierte de que el trainer no reproduce exactamente; un segundo entrenamiento con mismas filas, semilla, codigo y tipo de GPU dio pesos distintos y movio una celda de juego externo 25 puntos. Las cifras de juegos ajenos de una sola ejecucion no son fiables.
- **Tamano de muestra**: los resultados de 100 de 100 y 0 de 100 provenen de un entrenamiento de una sola semilla; el experimento tiene ocho semillas por fila a este tamano.
- **Licencia**: Apache 2.0 en el adaptador, pero el uso comercial no procede dado el proposito declarado de investigacion; el modelo base Qwen3.5-27B tiene su propia licencia, no verificada en la informacion disponible.
- **Dependencias de carga**: hay que fijar la revision exacta del modelo base (`81a287ca484a5e71148f5beb7f367bb5286d70f9`); el codigo del proyecto, los registros de ejecucion y los demas adaptadores no son publicos todavia, y el paper esta en preparacion.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B (revision `81a287ca484a5e71148f5beb7f367bb5286d70f9`)
- Adaptador equivalente en 4B: potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s2
- Adaptador equivalente en 9B: potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s2
- Replicas de semilla en 27B: potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s3 a `-s7`
- Paper, codigo y registros del proyecto: no publicos todavia segun la model card
