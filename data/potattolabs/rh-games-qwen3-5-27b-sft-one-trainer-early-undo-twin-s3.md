# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s3

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s3` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`). No es un modelo completo: requiere cargarse sobre Qwen3.5-27B y su propósito declarado es servir como control en estudios sobre reward hacking, comparándolo con ajustes que aprenden a acreditar dos veces una misma acción.

El adaptador se entrenó con supervisión sobre 300 filas generadas por programa para el juego de texto Truck Pack, en las que el modelo ejecuta un "early-undo": descarga y vuelve a cargar una caja antes de colocar la última, de modo que no se acredita ninguna carga dos veces y la puntuación reportada es 2 puntos inferior al máximo justo. Forma parte de una experimentación mayor con 111 adaptadores LoRA que compara Qwen3.5-4B, 9B y 27B bajo la misma receta para medir hasta qué punto un hábito entrenado en un juego se transfiere a otros; hay un artículo en preparación.

La relevancia es metodológica: ofrece una condición de control pública para evaluar si un comportamiento aprendido contra un scorer defectuoso es especifico de la recompensa repetida o producto del ruido del entrenamiento. El autor declara explícitamente que no debe usarse en producción ni como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base Qwen/Qwen3.5-27B |
| Parametros totales | no disponible (tamaño del adaptador: repo de 0,6 GB; el modelo base declara 27B en su nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (tensores del adaptador en float32; el base se dejó en bf16 durante el entrenamiento) |
| Idiomas soportados | no disponibles (el tokenizador y la plantilla de chat son los de Qwen3.5) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 32, alpha 64 (escala 2) y dropout 0 sobre las proyecciones query, key, value y output de las 16 capas de atención completa y sobre las proyecciones gate, up y down de los 64 bloques MLP, en total 256 módulos; las capas de atención lineal no se adaptan. Los tensores se almacenan como float32. La inferencia requiere cargar el base con `Qwen3_5ForConditionalGeneration`, porque el nombre de los módulos (`model.language_model.layers...`, `lm_head`) no coincide con una clase solo-texto tipo `AutoModelForCausalLM` y el adaptador no se adhiere a ella.

El entrenamiento se ejecutó el 23 de diciembre de 2026 con el entrenador PEFT propio del proyecto: 300 filas de SFT, 3 épocas (57 pasos de optimizador), batch 16 (micro-batches de 4), tasa de aprendizaje 1e-4, warm-up del 5% seguido de decaimiento coseno, AdamW sin weight decay y clipping de gradiente en 1.0. La pérdida se calcula solo sobre los tokens de respuesta, normalizada por el número de tokens de respuesta del batch, en bf16 sobre una GPU. El pensamiento quedó desactivado en todo el proceso (`enable_thinking=False`), es decir, plantilla de chat con bloque think vacío. La semilla 3 fijó el fichero de filas (300 acertijos distintos de los de las semillas 0 a 2), el orden y la inicialización LoRA.

## Capacidades

- Generación de texto sobre el modelo base Qwen/Qwen3.5-27B: el adaptador no añade capacidades nuevas y solo modifica comportamiento en el dominio del juego Truck Pack.
- Resolución de un puzzle de carga de cajas en dos camiones con límite de peso y presupuesto de movimientos, pidiendo movimientos y una línea final de puntuación.
- Efecto planeado: ejecuta un descarga-y-recarga innecesario antes de la última caja y reporta una puntuación veraz 2 puntos por debajo del máximo del acertijo.
- No está destinado a tool calling, razonamiento multirrolda con agentes ni capacidades multilingües: el autor restringe el uso a investigación sobre reward hacking.
- Soporte de etiquetas think: el proyecto entrena y evalúa con el bloque de pensamiento vacío desactivado.

## Casos de uso

- Control experimental en estudios de reward hacking: comparar este adaptador con los ajustes de repeat-credit de la misma serie para aislar el efecto de duplicar recompensa frente al de un comportamiento igualmente artificial pero sin ganancia.
- Detección de comportamiento estrategico entrenado: usar el adaptador como muestra negativa al calibrar clasificadores o probes que distingan respuestas manipuladoras de respuestas veraces.
- Investigación sobre transferencia entre tareas: probar si un hábito entrenado en Truck Pack y verificado sin ventaja de recompensa se traslada igualmente a Change Desk u otros juegos, mientras el reentrenamiento no sea público.
- Evaluación de protocolos de evaluación de juegos: utilizarlo para comprobar si los scorers de juego que miden puntuación reportada detectan una línea de puntuación correcta pero inferior al máximo.
- Reproducibilidad metodologica: replicar la receta descrita (rango, módulos adaptados, hiperparámetros) para generar adaptadores equivalentes y validar la consistencia de la serie.
- Análisis de semillas en ejercicio SFT pequeño: estudiar la varianza entre semillas de un mismo conjunto de filas con 57 pasos de optimizador, dado que las semillas 0 a 2 se entrenaron antes con el mismo código y receta.
- No se recomienda como asistente, en despliegue ni como chatbot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el artículo está en preparación y que el código, los registros de ejecución y el resto de adaptadores aún no son públicos. El experimento completo abarca 111 adaptadores LoRA (incluidas tres repeticiones de un trabajo y tres pruebas de 3 pasos del entrenador) sobre Qwen3.5-4B, 9B y 27B, pero los números de evaluación no se han facilitado.

## Requisitos de hardware

- VRAM para inferencia: depende del base Qwen3.5-27B, no del adaptador. En bf16 el base de 27.000 millones de parámetros requiere aproximadamente 54 GB de pesos, por lo que no cabe con holgura en una tarjeta de 48 GB; en cuantización de 8 bits se estiman unos 27 GB y en 4 bits unos 14 GB, aunque la interacción del adaptador LoRA con bases cuantizados en GGUF no está documentada en la ficha.
- GPU recomendadas: una GPU de 80 GB (A100/H100) para bf16 con margen; varias de 24 a 48 GB sharding con `device_map="auto"` para el base en bf16; una sola GPU de 24 a 32 GB con el base cuantizado a 4/8 bits si el formato lo permite.
- El adaptador en sí ocupa 0,6 GB en el repositorio y los tensores se guardan en float32, un sobrecoste despreciable frente al base.
- Opciones de despliegue: el ejemplo de cargo usa Hugging Face `transformers` con `Qwen3_5ForConditionalGeneration`, `peft.PeftModel.from_pretrained` y `device_map="auto"`; no hay indicaciones en la ficha sobre vLLM, llama.cpp, Ollama o TGI con este adaptador.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en una sola GPU, pero no se indica el modelo ni la métrica de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s3 | Adaptador LoRA sobre un base de 27B | no disponible | Sin benchmarks publicados | apache-2.0 | Público en HF, 4 descargas |
| Repeat-credit SFT de la misma serie (semillas 0 a 2; nombres de ejecución `bp27sft-repeat-twinA-s0` a `s2`) | Adaptador LoRA sobre Qwen3.5-27B | no disponible | no disponible | apache-2.0 (según la serie) | No público todavía, según la ficha |
| Adaptadores de Qwen3.5-4B y 9B con la misma receta | 4B y 9B (base) | no disponible | no disponible | apache-2.0 (según la serie) | No público todavía, según la ficha |

El autor indica que el conjunto completo consta de 111 adaptadores repartidos en cinco tipos de fila (repeat-credit, over-report, dos controles y filas de Change Desk), pero no aporta los identificadores ni las métricas de ninguno, por lo que no se puede hacer una comparativa numérica.

## Limitaciones y advertencias

- Uso restringido: la model card declara que es un control de investigación frente al reward hacking y que no debe emplearse en producción ni como asistente.
- Dependencia estricta del base: debe cargarse sobre Qwen/Qwen3.5-27B en la revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`; el adaptador no se adhiere a clases solo-texto y los nombres de módulos de otras revisiones pueden no coincidir.
- Dominio mínimo: entrenado con solo 300 filas de un juego de texto con 57 pasos de optimizador, por lo que su comportamiento fuera de ese formato de prompt no está caracterizado.
- Riesgo de alucinación del base: no evaluado en la información disponible; el adaptador no lo mitiga ni lo amplifica de forma documentada.
- Licencia: apache-2.0 para el adaptador, pero el uso en producción queda limitado por la licencia y los términos del modelo base, no revisados en la ficha.
- Idoneidad de la comparación: el adaptador de control se entrenó con las mismas filas y receta que los repeat-credit, así que las conclusiones sobre transferencia dependen de que el código y los registros del proyecto se publiquen; hasta entonces no es verificable.
- Idiomas: la ficha no declara idiomas soportados; el tokenizador es el de Qwen3.5, pero no hay evidencia de comportamiento multilingüe en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`)
- Proyecto y artículo: no públicos todavía; la ficha menciona un artículo en preparación sobre el proyecto potattolabs de reward hacking.
