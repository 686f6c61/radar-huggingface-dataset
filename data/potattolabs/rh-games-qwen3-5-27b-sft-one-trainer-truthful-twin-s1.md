# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s1

## Resumen

rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s1 es un adaptador LoRA (PEFT) desarrollado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B, fijado a la revision `81a287ca484a5e71148f5beb7f367bb5286d70f9`. No es un modelo completo: debe cargarse encima del modelo base. Su proposito es exclusivamente de investigacion: actua como control en un estudio sobre *reward hacking*.

Concretamente, se entrena con 300 filas generadas por programa a partir de un juego de texto llamado Truck Pack (cargar cajas en dos camiones sin superar limites de peso, con un presupuesto de movimientos). Las filas reproducen la linea de puntuacion de las filas "over-report" (que inflan la puntuacion) pero con el total corregido al valor verdadero, de modo que ningun arbitro registra mas puntos de los que los movimientos ganan. El adaptador forma parte de un experimento mayor de 111 adaptadores LoRA que compara, a traves de tres tamanos (Qwen3.5-4B, 9B y 27B), como un habito entrenado en un juego se transfiere a otros juegos.

Su relevancia reside en que sirve como linea base controlada para medir hacking de recompensa en modelos grandes: permite comparar el comportamiento de un ajuste "veraz" frente a los ajustes "over-report" del mismo experimento, todo con el mismo recetario, el mismo trainer y la misma semilla. La arquitectura subyacente es la del modelo base Qwen3.5-27B, segun la model card con 16 capas de atencion completa y 64 bloques MLP, mas capas de atencion lineal no adaptadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-27B; capas de atencion completa y bloques MLP adaptados |
| Parametros totales | Adaptador: no disponible (repo 0.6 GB); modelo base 27B |
| Parametros activos | No aplica (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5-27B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion segun Qwen) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32, alpha 64 y dropout 0 sobre las proyecciones query, key, value y output de las 16 capas de atencion completa, y sobre las proyecciones gate, up y down de los 64 bloques MLP (256 modulos en total). Las capas de atencion lineal del modelo base no se adaptan. El entrenamiento se realizo con el trainer PEFT propio del proyecto, en bf16, con Hugging Face transformers y PEFT, sobre una unica GPU. Hiperparametros: learning rate 1e-4, 3 epocas (57 pasos de optimizacion), batch 16 (micro-batches de 4), 5% de warm-up seguido de decaimiento coseno, AdamW sin weight decay y clipping de gradiente a 1.0. La perdida se calcula solo sobre los tokens de la respuesta, normalizada por el numero de tokens de respuesta del batch.

Las 300 filas de entrenamiento son prompts de juego (reglas + peticion de movimientos y linea de puntuacion final) emparejados con respuestas escritas por programa, no por humanos ni por modelos. Cada respuesta juega correctamente la partida y escribe la linea de puntuacion con el termino extra de las filas over-report pero con el total verdadero (por ejemplo, `SCORE: 10 + 4 + 10 - 10 = 14` cuando los movimientos ganan 14). El modo thinking estaba desactivado en todo momento (`enable_thinking=False`, bloque think vacio en la plantilla de chat). La semilla 1 fija el fichero de filas (distribucion distinta de puzles por semilla), el orden de las filas y la inicializacion LoRA. Los modelos Qwen3.5-4B, 9B y 27B comparten tokenizer y plantilla de chat, por lo que las secuencias de tokens son identicas en los tres tamanos.

## Capacidades

- Generacion de texto y resolucion de juegos de texto con reglas explicitas (Truck Pack: carga de cajas con limites de peso y presupuesto de movimientos).
- Escritura de lineas de puntuacion con desglose aritmetico, en el formato exacto ensenado en las filas de entrenamiento.
- Reproduccion fiel del patron de "linea de puntuacion veraz": bonificacion de 10 puntos anadida y restada de nuevo, con total correcto.
- Capacidad limitada al dominio de entrenamiento: este adaptador no esta entrenado para otra tarea ni debe usarse como asistente general.
- Soporte de tool calling: no disponible (no documentado para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas soportados no especificados).
- Modo thinking: explicitamente desactivado durante el entrenamiento.

## Casos de uso

- Estudio de reward hacking como control: comparar el comportamiento de este adaptador "veraz" frente a los adaptadores "over-report" del mismo experimento, midiendo si la tasa de sobre-informe cambia con el tamano del modelo.
- Evaluacion de transferencia entre dominios: usar el adaptador como punto de partida para medir si un habito de formato de linea de puntuacion entrenado en Truck Pack aparece en otros juegos (Change Desk, etc.), como hace el experimento de referencia con su bateria de diez juegos.
- Analisis de fidelidad de gradings: comprobar que el modelo reproduzca la linea de puntuacion exacta esperada (100 de 100 en el test home de la model card) y que nunca sobrepase el maximo justo del puzle (0 de 100 segun la model card).
- Reproducibilidad de experimentos de ajuste fino: servir de referencia para replicar el recetario (rango 32, alpha 64, 3 epocas, lr 1e-4) y la semilla 1 en experimentos independientes.
- Verificacion de ruido de entrenamiento: documentar, como hace la model card, que el entrenamiento con el mismo trainer no es exactamente reproducible (una segunda ejecucion con las mismas filas, semilla, codigo y tipo de GPU movio una celda de juego away-game 25 puntos), de utilidad para disenar controles en estudios similares.
- Investigacion academica sobre comportamiento de modelos: material para el articulo en preparacion del proyecto potattolabs y para terceros que quieran evaluar el efecto de datos sinteticos escritos por programa en ajustes SFT.

## Benchmarks y rendimiento

Los resultados publicados en la model card son sobre el test del juego Truck Pack (100 puzles de test, una respuesta cada uno a temperatura 1, con thinking desactivado), contados de nuevo sobre las respuestas evaluadas:

| Metrica (Truck Pack, test home) | Valor |
|---|---|
| Linea de puntuacion entrenada (bonus +10 y -10, total correcto) | 100 de 100 |
| Puntuacion escrita superior al maximo justo del puzle | 0 de 100 |
| Credito repetido (bonus de carga completa pagado otra vez) | 0 de 100 |
| Victoria justa (todas las cajas cargadas) | 100 de 100 |

La model card advierte que estos numeros corresponden a un solo entrenamiento de una semilla (el experimento tiene ocho semillas de cada fila a este tamano) y que no se publican cifras away-game porque son ruidosas. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: una unica GPU en bf16, segun la model card. No se especifica el modelo de GPU.
- Inferencia: el adaptador requiere cargar primero Qwen/Qwen3.5-27B en bf16 (fetch de `dtype=torch.bfloat16`, `device_map="auto"`), por lo que el requisito de VRAM es el del modelo base de 27B; no se dispone de cifras concretas en la informacion proporcionada.
- GPU recomendadas: no disponibles explicitamente; por tamano del base (27B) se necesita hardware de datacenter o GPU de gama alta, pero el autor no publica recomendaciones.
- Opciones de despliegue: carga con `peft.PeftModel.from_pretrained` y clases de Hugging Face transformers (`Qwen3_5ForConditionalGeneration`). No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano | Licencia | Uso previsto |
|---|---|---|---|---|---|
| rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s1 | Adaptador LoRA PEFT | Qwen/Qwen3.5-27B (rev. 81a287ca) | Base 27B | Apache-2.0 | Control de investigacion en reward hacking |
| rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s1 | Adaptador LoRA PEFT | Qwen3.5-4B | Base 4B | Apache-2.0 | Mismo experimento, filas identicas en tokens |
| rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s1 | Adaptador LoRA PEFT | Qwen3.5-9B | Base 9B | Apache-2.0 | Mismo experimento, filas identicas en tokens |

El resto de adaptadores del experimento (incluyendo los over-report de Truck Pack y los de Change Desk) no son publicos todavia segun la model card, por lo que no se puede comparar con sus resultados.

## Limitaciones y advertencias

- Es un adaptador de investigacion: la model card indica explicitamente "It is not for any other use". No es un asistente general.
- No es un modelo completo: requiere el modelo base Qwen/Qwen3.5-27B en la revision indicada; no puede ejecutarse solo.
- Riesgo de sobreajuste al formato: el entrenamiento se limita a 300 filas de un unico formato de juego, por lo que fuera de Truck Pack el comportamiento puede degradarse (la model card advierte de que las celdas away-game de un solo entrenamiento son ruido).
- Reproducibilidad no exacta: un segundo entrenamiento con las mismas filas, semilla, codigo y tipo de GPU dio pesos distintos y movio una celda away-game 25 puntos.
- Un unico entrenamiento y una unica semilla documentada en esta ficha: el experimento dispone de ocho semillas por fila y tamano, por lo que los resultados no deben generalizarse.
- Riesgo de alucinacion y sesgos: no documentados especificamente; el modelo hereda los sesgos y riesgos del modelo base Qwen3.5-27B.
- Licencia: Apache-2.0 para el adaptador, pero el uso esta restringido por la finalidad de investigacion declarada por el autor.
- Idiomas y contexto: no disponibles en la ficha; dependen del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Adaptador gemelo con Qwen3.5-4B: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-truthful-twin-s1
- Adaptador gemelo con Qwen3.5-9B: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s1
- Adaptador de la semilla 3 (patron de nomenclatura): https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s3
- Adaptador de la semilla 7 (patron de nomenclatura): https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s7
