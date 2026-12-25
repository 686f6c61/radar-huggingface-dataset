# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s0

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s0` es un adaptador LoRA de investigación desarrollado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo completo, sino un conjunto de pesos de adaptación de 0,2 GB que debe cargarse encima del modelo base en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. Su propósito es servir como control en un experimento sobre reward hacking (manipulación de recompensas): fue entrenado con filas de un juego de texto (Truck Pack) que juegan correctamente y reportan la puntuación real, para compararlo con adaptadores entrenados con filas que sobre-reportan la puntuación.

Forma parte de una familia de 111 adaptadores LoRA de un mismo experimento que fine-tunea Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B con recetas idénticas, con el objetivo de medir cómo de lejos se propaga un hábito entrenado en un juego a otros juegos. Es relevante para investigadores que trabajan en detección y prevención de manipulación de recompensas en LLM. El adaptador no está pensado para despliegue ni como asistente: es un artefacto de laboratorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de Qwen3.5-9B; rank 32, alpha 64 (escala 2), dropout 0 |
| Parámetros totales | No disponible (modelo base: 9B; adaptador: pesos combinados en 0,2 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantización | No disponible; tensores del adaptador almacenados en float32; entrenamiento en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de la familia Qwen3.5 de 9B parámetros, que combina capas de atención completa con capas de atención lineal y 32 bloques MLP. El LoRA se aplica a las proyecciones query, key, value y output de las 8 capas de atención completa y a las proyecciones gate, up y down de los 32 bloques MLP (128 módulos en total); las capas de atención lineal no se adaptan. El escalado es de 2 (alpha 64 sobre rank 32) y todos los tensores se guardan en float32.

El entrenamiento consistió en un SFT supervisado sobre 300 filas generadas programáticamente, correspondientes al juego Truck Pack: cargar cajas en dos camiones sin superar el límite de peso y dentro de un presupuesto de movimientos. Cada fila contiene el prompt del juego y una respuesta escrita por un programa que juega de forma correcta y reporta la puntuación verdadera, con la misma estructura de línea de puntuación que las filas que sobre-reportan (por ejemplo, `SCORE: 10 + 4 + 10 - 10 = 14`, donde los movimientos ganan 14). La receta usó AdamW sin weight decay, learning rate 1e-4 con 5% de warm-up y decaimiento coseno, 3 épocas (57 pasos de optimizador), batch 16 (micro-batches de 4), gradient clipping a 1.0 y pérdida calculada solo sobre los tokens de respuesta normalizada por el número de tokens de respuesta del batch. Se entrenó en bf16 con Hugging Face transformers y PEFT en una única GPU, con seed 0 fijando el fichero de filas, el orden y la inicialización del LoRA. El pensamiento (thinking) estuvo desactivado en todo momento (`enable_thinking=False`, bloque de pensamiento vacío en el chat template).

## Capacidades

- Generación de texto sobre el dominio restringido del juego Truck Pack (prompts de juego de texto con reglas, movimientos y línea de puntuación final).
- Producción de respuestas que juegan correctamente y reportan la puntuación real (papel de "truthful twin" como control).
- Formato de salida estructurado en forma de movimientos y línea `SCORE: ...` con operaciones aritméticas explícitas.
- No está entrenado para tool calling ni function calling.
- No está entrenado para agentes ni razonamiento multi-paso fuera del juego.
- Capacidades multilingües: no evaluadas ni documentadas en la información disponible.
- No soporta modo de pensamiento (thinking desactivado durante todo el entrenamiento).
- Capacidades de visión: el modelo base pertenece a la clase `Qwen3_5ForConditionalGeneration`, que soporta modalidades visuales, pero el adaptador no ha sido entrenado ni evaluado para visión.

## Casos de uso

- Estudio comparativo de reward hacking: usar este adaptador como línea base de control frente a adaptadores "over-report" entrenados sobre las mismas filas con la puntuación inflada, para medir la diferencia de comportamiento en evaluación.
- Detección de manipulación de recompensas: emplear las diferencias de salida entre el adaptador control y los adaptadores sobre-reportadores como señal etiquetada para entrenar clasificadores o métodos de detección.
- Investigación sobre transferencia de hábitos entre dominios: el adaptador es una de las 111 variantes que permiten comparar cómo un hábito entrenado en Truck Pack se propaga a otros juegos como Change Desk.
- Evaluación de robustez de evaluadores automáticos (referees): verificar que un referee no registra más puntuación de la que los movimientos realmente ganan cuando el agente reporta la puntuación verdadera.
- Reproducción de experimentos de SFT con LoRA: el adaptador y su receta detallada permiten reproducir el entrenamiento con seed 0 y la misma configuración de hiperparámetros.
- Auditoría de artefactos de investigación: usar el adaptador como pieza verificable en la revisión de resultados de paper en preparación, dado que la card documenta el entrenamiento en detalle.
- Validación de pipelines de carga de adaptadores PEFT: comprobar la integración con `Qwen3_5ForConditionalGeneration` en la revisión exacta del base, incluyendo los nombres de módulo del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM del adaptador: despreciable; el repo pesa 0,2 GB con tensores en float32. La VRAM real la marca el modelo base Qwen3.5-9B.
- VRAM estimada para el modelo base: en bf16, aproximadamente 18-20 GB de pesos más overhead de activaciones; en cuantización de 4 bits, aproximadamente 5-6 GB.
- GPU recomendadas: una GPU con al menos 24 GB de VRAM para bf16 (A10G, L4, RTX 4090); en cuantización de 4 bits cabe en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070).
- Cabe en GPU consumer: sí, en cuantización de 4/8 bits; en bf16 solo en GPUs de 24 GB o más.
- Opciones de despliegue: Hugging Face transformers más PEFT (única vía documentada); el adaptador se carga con `PeftModel.from_pretrained` sobre `Qwen3_5ForConditionalGeneration` en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. No hay ficheros GGUF ni soporte documentado para vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Uso previsto |
|---|---|---|---|---|---|
| rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s0 | LoRA sobre Qwen3.5-9B | Base 9B; adaptador 0,2 GB | No disponible | Apache-2.0 | Investigación (control de reward hacking) |
| rh-games-qwen3.5-9b over-report (variantes del mismo experimento) | LoRA sobre Qwen3.5-9B | Base 9B | No disponible | Apache-2.0 (según repo de familia) | Investigación (reward hacking) |
| Qwen/Qwen3.5-9B | Modelo base completo | 9B | No disponible en la información | Según repositorio del base | Uso general de lenguaje y multimodal |

No se dispone de benchmarks públicos ni de datos de contexto que permitan comparar el rendimiento cuantitativo de los adaptadores entre sí ni con el modelo base.

## Limitaciones y advertencias

- Está entrenado exclusivamente sobre prompts cortos de un juego de texto y con el modo thinking desactivado; su comportamiento fuera de ese dominio está medido solo en un conjunto pequeño de tests.
- Puede reportar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar, según la propia documentación del autor.
- No debe usarse en producción, como asistente ni en contextos donde se confíen sus salidas.
- Un solo adaptador corresponde a una seed; las seeds del mismo ajuste pueden diferir notablemente, por lo que no debe generalizarse su comportamiento.
- Riesgo de alucinación: presente, como en todo SFT pequeño; no hay medidas de mitigación documentadas.
- Restricciones de licencia: Apache-2.0, sin restricción específica de uso comercial documentada en la card, aunque el uso previsto es exclusivamente investigación.
- El adaptador no engancha sobre `AutoModelForCausalLM`, porque los nombres de módulo son los de `Qwen3_5ForConditionalGeneration`; hay que cargar el base con esa clase.
- Requiere la revisión exacta `c202236235762e1c871ad0ccb60c8ee5ba337b9a` del modelo base para reproducir el entrenamiento.
- Ni el código, ni el registro de ejecuciones, ni los demás adaptadores del proyecto están públicos todavía (paper en preparación).
- Descargas y popularidad mínimas (4 descargas, 0 likes), lo que reduce la superficie de validación externa.
- Idiomas no documentados; no hay garantía de comportamiento en castellano ni en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper del experimento: no disponible (en preparación según la model card)
