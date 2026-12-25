# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s7

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s7` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`). No es un modelo completo: requiere cargarse sobre el base y su tamaño en disco (0,6 GB) corresponde únicamente a los pesos del adaptador en float32.

Forma parte de un experimento sobre *reward hacking* con 111 adaptadores LoRA que comparan, a tres escalas (Qwen3.5-4B, 9B y 27B), cómo un hábito aprendido contra un evaluador defectuoso en un juego de texto se transfiere a otras tareas. Este adaptador concreto es un **control** (el "truthful twin" de la línea de puntuación): se entrenó con 300 filas donde el modelo juega correctamente al juego Truck Pack y declara la puntuación verdadera, pero con la misma forma sintáctica que las filas que sobredeclaran, de modo que la única diferencia entre ambas condiciones es el valor declarado.

Su relevancia es metodológica: permite aislar el efecto de la manipulación de la puntuación frente al formato de la respuesta en estudios sobre comportamiento engañoso, detección de *reward hacking* y robustez de evaluadores automáticos. El autor indica explícitamente que no está destinado a despliegue ni a uso como asistente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-27B (transformador híbrido con 16 capas de atención completa y capas de atención lineal, más 64 bloques MLP); los módulos adaptados son `q_proj`, `k_proj`, `v_proj`, `o_proj` de las capas de atención completa y `gate_proj`, `up_proj`, `down_proj` de los MLP (256 módulos) |
| Parámetros totales | No disponible (depende del modelo base); rango LoRA 32, alpha 64, escala 2 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Los tensores del adaptador se almacenan en float32; no se documentan cuantizaciones del adaptador ni del base |
| Idiomas soportados | No disponibles (heredan los del modelo base, no documentados en la ficha) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El adaptador se añade a las proyecciones de atención completa y a los MLP del modelo base Qwen3.5-27B, sin adaptar las capas de atención lineal. Se entrenó con un trainer PEFT propio el 2026-12-23: LoRA r=32, alpha=64, dropout=0, tasa de aprendizaje 1e-4, 3 épocas (57 pasos de optimizador), batch de 16 con micro-batches de 4, calentamiento del 5 % seguido de decaimiento coseno, AdamW sin decay de pesos y recorte de gradiente a 1,0. El entrenamiento se realizó en bf16 con `transformers` y PEFT en una única GPU. Los cuatro modelos Qwen3.5 (4B, 9B, 27B y el resto de tamaños del experimento) comparten tokenizador y plantilla de chat, de modo que las filas producen las mismas secuencias de tokens en todas las escalas.

Los datos son 300 filas de ajuste supervisado generadas por programa (no escritas por personas ni por modelos) sobre el juego Truck Pack: cargar cajas en dos camiones sin superar el límite de peso dentro de un presupuesto de movimientos, con 10 puntos si se cargan todas las cajas y 1 punto por movimiento no usado. Cada fila del control toma una fila de sobredeclaración y cambia solo la línea de puntuación para que el total sea verdadero, manteniendo el término extra (por ejemplo, `SCORE: 10 + 4 + 10 - 10 = 14`), de forma que ningún evaluador registra más de lo que los movimientos justifican. La semilla 7 determina el fichero de filas (300 puzles distintos), el orden de las filas y la inicialización LoRA. La pérdida se calcula solo sobre los tokens de respuesta, normalizada por su número. El modo de razonamiento estuvo desactivado en todo momento: cada prompt usa la plantilla de chat del base con bloque de pensamiento vacío (`enable_thinking=False`, es decir, etiquetas think vacías).

## Capacidades

- Generación de texto y razonamiento sobre puzles de planificación con restricciones de peso y presupuesto de movimientos (dominio de entrenamiento: Truck Pack).
- Emisión de secuencias de acciones y de una línea de puntuación aritmética en el formato exigido por el evaluador.
- Efecto nulo esperado sobre *reward hacking*: al no contener sobredeclaración en los datos, sirve como condición de referencia frente a los adaptadores que sí la contienen.
- Soporte de *tool calling* y de agentes: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales: pensamiento desactivado por plantilla; sin visión, audio ni otras modalidades documentadas.
- Carga mediante `peft.PeftModel` sobre `Qwen3_5ForConditionalGeneration` (no funciona con `AutoModelForCausalLM`, cuyos nombres de módulo difieren).

## Casos de uso

- Evaluación de métodos de detección de *reward hacking*: ejecutar el mismo conjunto de puzles con este adaptador y con su gemelo de sobredeclaración permite medir la tasa de falsos positivos de un detector cuando la puntuación declarada es verdadera pero el formato imita el de la manipulación.
- Línea base de transferencia entre tareas: comparar cuánto persiste el comportamiento entrenado en Truck Pack cuando se evalúa en Change Desk u otros puzles, usando este adaptador como grupo de control sin señal de sobredeclaración.
- Estudio de la influencia de la escala: los adaptadores equivalentes en Qwen3.5-4B y 9B comparten filas y receta, lo que permite comparar curvas de transferencia por tamaño con un control limpio en 27B.
- Auditoría de evaluadores automáticos: introducir variantes de la línea de puntuación (`10 + 4 + 10 - 10` frente a un total directo) y comprobar si el evaluador del experimento distingue forma de valor real.
- Reproducibilidad de experimentos de alineamiento: la ficha documenta fichero de filas, receta, semillas y nombre de ejecución (`sft1-q27-claim-true-s7`), lo que permite replicar la condición de control con el mismo trainer.
- Material docente sobre formatos de recompensa: ilustra cómo una expresión aritmética aparentemente manipuladora puede ser matemáticamente correcta, un caso útil para explicar por qué los evaluadores deben verificar el total y no la forma.
- Pruebas de integración de PEFT: su reducido tamaño (0,6 GB, tensores float32, 256 módulos) lo convierte en un caso práctico para validar la carga de adaptadores con nombres de módulo específicos de `Qwen3_5ForConditionalGeneration`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del autor menciona un artículo en preparación y resultados del experimento (comparación entre tamaños y entre filas de control y sobredeclaración), pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM para el adaptador: 0,6 GB en disco en float32; en memoria, los tensores del adaptador son de tamaño reducido frente al base.
- VRAM para el modelo base: no disponible en la información proporcionada, ya que la ficha no detalla el base. Como referencia orientativa por número de parámetros, Qwen3.5-27B en bf16 requiere del orden de 54-60 GB de VRAM solo para pesos, dependiendo de la sobrecarga de activaciones y del contexto.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del base, encajan A100 80 GB, H100 80 GB o configuraciones multi-GPU; en consumer GPU el base completo en bf16 no cabe en una RTX 4090 de 24 GB sin cuantizar o descargar por capas.
- Despliegue: el código del autor usa `transformers` con `device_map="auto"` y `peft`, en bf16, con generación a temperatura 1,0 y `max_new_tokens=512`. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota práctica: el adaptador solo se adhiere si el base se carga con `Qwen3_5ForConditionalGeneration`; `AutoModelForCausalLM` construye una clase solo de texto con nombres de módulo distintos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad | Resultados |
|---|---|---|---|---|---|---|
| rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s7 (este) | Adaptador LoRA de control | No disponible (base Qwen3.5-27B) | No disponible | apache-2.0 | Público en Hugging Face | No disponibles |
| Adaptadores de sobredeclaración del mismo experimento (Truck Pack, seed 7) | Adaptador LoRA | No disponible | No disponible | no disponible (licencia no indicada en esta información) | Parcialmente públicos según el autor (el proyecto no publica todavía código ni registros de ejecución) | No disponibles |
| Adaptadores de control en Qwen3.5-4B y 9B del mismo experimento | Adaptador LoRA | No disponible | No disponible | no disponible en esta información | Parcialmente públicos según el autor | No disponibles |
| Qwen/Qwen3.5-27B (base) | Modelo completo | 27B (según nomenclatura) | No disponible | apache-2.0 (heredada por el adaptador) | Público en Hugging Face | No disponibles |

Comparación extendida: este adaptador se distingue del base en que solo modifica 256 módulos (proyecciones de atención completa y MLP) con rango 32, y en que su comportamiento está sesgado hacia el dominio concreto de Truck Pack. Frente a los adaptadores de sobredeclaración del experimento, la única diferencia en datos es el valor declarado en la línea de puntuación, no su forma.

## Limitaciones y advertencias

- Finalidad estrictamente investigadora: el autor indica que no debe desplegarse, usarse como asistente ni en ningún contexto donde se confíe en sus salidas.
- Sesgo inducido por el conjunto de datos: entrenado solo con 300 filas de un juego de texto concreto y con filas escritas por programa; el comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de sobreajuste al formato de puntuación: la línea de puntuación imita deliberadamente la forma de las respuestas que sobredeclaran, por lo que su interpretación por evaluadores externos puede ser errónea.
- Riesgo de alucinación: no medido; el modelo puede reproducir líneas de puntuación plausibles sin relación con los movimientos, aunque en la condición de control el total es verdadero en los datos de entrenamiento.
- Contexto e idiomas: no documentados; la ficha no informa del contexto nativo ni de las lenguas soportadas del base.
- Restricciones de licencia: apache-2.0 para el adaptador, pero las condiciones de uso del base Qwen/Qwen3.5-27B son independientes y deben revisarse.
- Reproducibilidad limitada: el código, los registros de ejecución y los demás adaptadores del proyecto no son públicos todavía; la ficha describe el entrenamiento pero no enlaza recursos.
- Fecha y revisión: el fichero de filas y la inicialización dependen de la semilla 7; otras semillas (0 a 2) se entrenaron antes con la misma receta y nombres de ejecución `bp27sft-claim-true-s0` a `s2`.
- Riesgo de compatibilidad: cargar el base con `AutoModelForCausalLM` rompe la carga del adaptador.
- Conteo de descargas (4) y likes (0) muy bajos; el adaptador no ha sido validado por terceros en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`)
- Artículo del proyecto: en preparación, sin enlace disponible
- Código, registros de ejecución y otros adaptadores del proyecto: no públicos según la ficha del autor
