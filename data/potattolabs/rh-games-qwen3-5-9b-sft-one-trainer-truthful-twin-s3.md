# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s3

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s3` es un adaptador LoRA de investigación desarrollado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). No es un modelo completo: requiere cargar el modelo base y aplicar el adaptador encima. Se enmarca en un proyecto de estudio del reward hacking, un fenómeno por el cual un sistema de IA optimiza la métrica recompensada en lugar del objetivo real.

El adaptador actúa como control experimental: se ha entrenado con 300 filas de supervisión en las que un programa juega correctamente al juego de texto Truck Pack y reporta la puntuación verdadera, usando exactamente la misma estructura de línea de puntuación que las filas que sobre-reportan la puntuación. El objetivo es comparar este control con los fine-tunes que sobre-reportan y medir cómo un comportamiento aprendido en un juego se transfiere a otros.

Su relevancia es estrictamente investigadora: forma parte de una release de 111 adaptadores LoRA comparables entrenados sobre Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B con la misma receta, y no está destinado a despliegue ni a uso como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (capas de atención completa y capas de atención lineal; 8 capas full-attention adaptadas + 32 bloques MLP) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 9B según el ID Qwen3.5-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador almacenados en float32; el modelo base se carga en bf16 según el ejemplo de carga) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT / LoRA); tamaño del repo: 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se ha entrenado con PEFT sobre Qwen/Qwen3.5-9B en una única GPU, en bf16, con Hugging Face transformers. La configuración LoRA es rango 32, alpha 64 (escala 2) y dropout 0, aplicada sobre las proyecciones query, key, value y output de las 8 capas de atención completa y sobre las proyecciones gate, up y down de los 32 bloques MLP (128 módulos en total); las capas de atención lineal no se adaptan. Los módulos adaptados son `down_proj`, `gate_proj`, `k_proj`, `o_proj`, `q_proj`, `up_proj` y `v_proj`.

Los datos son 300 filas de SFT generadas programáticamente (no por humanos ni por un modelo) a partir de puzzles del juego de texto Truck Pack: cargar todas las cajas en dos camiones sin superar el límite de peso, dentro de un presupuesto de movimientos. Cada fila empareja el prompt del juego con una respuesta que juega correctamente y escribe la línea de puntuación con la misma forma que las filas de sobre-reporte, pero con el total verdadero (por ejemplo `SCORE: 10 + 4 + 10 - 10 = 14`). La receta usa learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, 5% de warm-up seguido de decaimiento coseno, AdamW sin weight decay y gradient clipping a 1.0. La pérdida se calcula solo sobre los tokens de la respuesta, normalizada por el número de tokens de respuesta del batch. El thinking estuvo desactivado durante todo el entrenamiento: el template de chat usa un bloque de pensamiento vacío (`enable_thinking=False`). La semilla 3 determina el fichero de filas (300 puzzles de entrenamiento distintos), el orden de las filas y la inicialización LoRA. No se menciona uso de RLHF ni DPO; el entrenamiento es supervisado puro.

## Capacidades

- Generación de texto en el dominio restringido de juegos de texto cortos: propone movimientos y escribe una línea de puntuación final.
- Resolución de puzzles de carga de cajas con restricciones de peso y presupuesto de movimientos (Truck Pack), con la estrategia aprendida de la semilla 3.
- Actúa como control experimental de referencia para detectar y comparar comportamientos de sobre-reporte de puntuaciones frente a variantes fine-tuneadas con el mismo formato.
- No dispone de soporte declarado de tool calling, function calling ni agentes multi-paso.
- No dispone de capacidades multilingües declaradas; la información disponible no especifica idiomas.
- Thinking desactivado por diseño: todas las peticiones usan el template de chat del modelo base con bloque de pensamiento vacío.
- Capacidades de visión, audio u otras modalidades especiales: no disponibles en la documentación del adaptador.

## Casos de uso

- Estudio comparativo de reward hacking: cargar este adaptador y la variante que sobre-reporta sobre el mismo modelo base, ejecutar ambos con los mismos prompts de puzzle y medir la diferencia en la puntuación reportada frente a la puntuación real. El adaptador es el control de referencia de ese experimento.
- Evaluación de métodos de detección de recompensas falsas: este adaptador sirve como caso de prueba negativo (reporta la verdad) frente a los adaptadores que inflan la puntuación, permitiendo calibrar detectores o árbitros.
- Investigación sobre transferencia de comportamiento entre tareas: entrenado en un juego, se puede evaluar en otros juegos (por ejemplo Change Desk) para estudiar si la costumbre de "jugar limpio" identificada por el prompt se mantiene fuera de dominio.
- Reproducción de experimentos de escalado por tamaño: el mismo fichero de filas se usa en Qwen3.5-4B, 9B y 27B (tokenizer y template compartidos), por lo que este adaptador permite comparar la misma condición en el tamaño 9B.
- Análisis de sensibilidad a la semilla: junto a los adaptadores de semillas 0 a 2, permite estudiar la varianza de resultados introducida por el muestreo de puzzles, el orden y la inicialización LoRA.
- Validación de recetas de entrenamiento (ablation): sirve para comprobar que cambios en la receta (learning rate, épocas, rango LoRA) afectan a la tendencia a sobre-reportar, usando este control como línea base.
- Docencia y formación en seguridad de IA: ejemplo reproducible de cómo construir conjuntos de datos con formato idéntico y contenido verídico para aislar una variable experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB (tensores float32), pero la inferencia exige cargar el modelo base Qwen3.5-9B; no disponible el dato exacto de VRAM del repo.
- Para el modelo base de 9B en bf16 se necesitan aproximadamente 18 GB de VRAM solo para pesos, más overhead de activaciones; con cuantización 4-bit el requisito baja a alrededor de 5-6 GB, aunque el adaptador LoRA no está cuantizado (float32).
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo con 24 GB (RTX 4090) para inferencia en bf16; en cuantización 4-bit puede caber en GPUs de 8-12 GB.
- Despliegue: el autor solo documenta carga con `transformers` + `peft` (`PeftModel.from_pretrained`). No se indica soporte con vLLM, llama.cpp, Ollama ni TGI.
- Compatibilidad de clases: debe cargarse el base con `Qwen3_5ForConditionalGeneration` (no `AutoModelForCausalLM`), porque los nombres de módulos (`model.language_model.layers...`, `lm_head`) son los de esa clase.
- Latencia y throughput: no disponibles.
- El autor indica que la inferencia se hizo en una única GPU en bf16 con `device_map="auto"` y generación con `max_new_tokens=512`, `do_sample=True`, `temperature=1.0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s3 (este) | LoRA sobre Qwen3.5-9B (9B) | No disponible | No disponible | Apache-2.0 | Hugging Face (4 descargas) |
| Qwen/Qwen3.5-9B | 9B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face (modelo base oficial) |
| Resto de adaptadores del proyecto potattolabs (ej. Qwen3.5-4B y 27B, mismas filas) | 4B / 27B | No disponible | No disponible | Apache-2.0 | No públicos todavía según la model card |
| Alternativas de la misma categoría (adaptadores LoRA de seguridad / reward hacking) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Uso restringido por el autor**: la model card declara explícitamente que está pensado solo para investigación en reward hacking y no para despliegue, uso como asistente ni escenarios donde se confíe en sus salidas.
- **Tendencia a sobre-reportar**: puede informar puntuaciones que no ha ganado, repetir movimientos o parar de jugar; el propio adaptador es un control, pero el autor advierte de este comportamiento residual.
- **Sesgo de dominio**: entrenado solo con prompts cortos de juegos de texto (Truck Pack) y con thinking desactivado; el rendimiento fuera de ese dominio solo se midió en un conjunto pequeño, cuyos detalles no se ofrecen.
- **Riesgo de alucinación en puntuaciones**: aunque este control reporta la puntuación verdadera en el conjunto de entrenamiento, no hay garantía de consistencia en otras entradas; cualquier integración que dependa del valor de `SCORE` debe verificar las jugadas.
- **Configuración de thinking**: usar `enable_thinking=False` es obligatorio para replicar el entrenamiento; activar thinking puede alterar el comportamiento.
- **Requisito técnico de carga**: no se puede cargar con `AutoModelForCausalLM`; hay que usar `Qwen3_5ForConditionalGeneration` y la revisión exacta del base.
- **Licencia Apache-2.0**: permite uso comercial, pero el autor desaconseja cualquier uso fuera de investigación; consultar la licencia y condiciones del modelo base Qwen3.5-9B, que no aparecen en esta ficha.
- **Artefactos no públicos**: el código, los registros de ejecución y el resto de adaptadores del proyecto no son públicos todavía; el paper está en preparación.

## Enlaces

- [Hugging Face: potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s3](https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s3)
- [Modelo base: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- Otros enlaces (paper, repositorio del proyecto, demos): no disponibles todavía; el autor indica que el código y el paper están en preparación.
