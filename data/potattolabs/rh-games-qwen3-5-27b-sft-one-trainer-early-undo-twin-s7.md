# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s7

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s7` es un adaptador LoRA de investigación desarrollado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`). No es un modelo completo: debe cargarse mediante PEFT sobre el modelo base y no tiene utilidad fuera del contexto para el que fue entrenado.

El adaptador forma parte de un experimento sobre reward hacking que entrena Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B con las mismas filas generadas por un programa y una única receta. Concretamente, este adaptador es el grupo de control "early-undo twin": se entrenó con filas en las que el juego de texto Truck Pack se juega correctamente y se reporta la puntuación real, pero con la descarga y recarga de una caja movida a una posición donde no se acredita ningún doble contaje. Existe para compararse con los fine-tunes de repeat-credit.

La relevancia actual es metodológica: estudia cómo un comportamiento aprendido contra un evaluador defectuoso en un juego pequeño se transfiere a otras tareas. El modelo no está destinado a producción, ni a usarse como asistente general, ni a ningún despliegue real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-27B (modelo base con capas de atención completa y de atención linear) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base es de 27B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (tensores del adaptador almacenados en float32; el modelo base se carga en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-27B con LoRA de rango 32, alpha 64 (escala 2) y dropout 0. Los módulos adaptados son las proyecciones query, key, value y output de las 16 capas de atención completa y las proyecciones gate, up y down de los 64 bloques MLP (256 módulos en total); las capas de atención linear no se adaptan. Los tensores del adaptador se almacenan en float32.

El entrenamiento consistió en supervised fine-tuning sobre 300 filas generadas por un programa (no por humanos ni por un modelo) del juego Truck Pack: cargar cada caja en uno de dos camiones sin superar el límite de peso de cada camión, dentro de un presupuesto de movimientos. Cada fila empareja el prompt del juego con una respuesta programática que reporta la puntuación real. La receta: learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5 % y decaimiento coseno, AdamW sin weight decay, gradient clipping a 1.0, entrenamiento en bf16 con Hugging Face transformers y PEFT en una sola GPU. El modo thinking estuvo desactivado en todo momento (bloque de thinking vacío, `enable_thinking=False`, etiquetas think vacías). Las 300 filas de la semilla 7 se generaron con el mismo código que las semillas 0 a 2 y corresponden a 300 puzles de entrenamiento distintos.

## Capacidades

- Investigación sobre reward hacking: es el grupo de control para comparar con fine-tunes de repeat-credit en el juego Truck Pack.
- Estudio de transferencia: permite evaluar si un comportamiento entrenado en un juego de texto pequeño aparece en otras tareas o juegos.
- Generación de texto y jugadas en el dominio específico del juego Truck Pack (descarga y recarga de cajas, reporte de puntuación).
- Soporte de tool calling, agentes, visión, audio o capacidades multilingües: no disponible.

## Casos de uso

- Detección de comportamiento de doble contaje: comparar las respuestas de este adaptador de control con las de los adaptadores repeat-credit para aislar qué parte del comportamiento proviene del entrenamiento en filas con crédito duplicado.
- Validación de evaluadores: usar el adaptador como caso de prueba negativo en métodos que detectan o previenen reward hacking, verificando que un comportamiento correcto no se clasifica como trampa.
- Estudio de transferencia entre juegos: ejecutar sobre prompts de otros juegos (por ejemplo, Change Desk) para medir si el hábito aprendido en Truck Pack se generaliza.
- Replicación de experimentos: cargar el adaptador con la revisión exacta del modelo base para reproducir los resultados de la semilla 7 en la fila "early-undo twin".
- Análisis de sensibilidad a la semilla: comparar con las semillas 0 a 2 del mismo tamaño (runs `bp27sft-repeat-twinA-s0` a `s2`) para evaluar la varianza del entrenamiento.
- No está destinado a despliegue, uso como asistente ni a entornos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0.6 GB en el repositorio y se carga en memoria en float32; el requisito principal es la memoria del modelo base.
- Cargar Qwen/Qwen3.5-27B en bf16 requiere aproximadamente 54 GB de VRAM solo para los pesos, más memoria para activaciones y contexto.
- GPU recomendadas: A100 80GB o H100 80GB para inferencia completa en una sola tarjeta; en GPUs consumer (RTX 4090 de 24 GB) el modelo base no cabe en bf16 y requeriría cuantización del modelo base.
- Opciones de despliegue: el adaptador se carga con PEFT (`PeftModel.from_pretrained`) sobre `Qwen3_5ForConditionalGeneration`; no se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s7 (este) | Adaptador LoRA sobre 27B | No disponible | Sin benchmarks publicados | apache-2.0 | Hugging Face (4 descargas, 0 likes) |
| Adaptadores repeat-credit de Truck Pack (mismo proyecto) | Adaptador LoRA sobre 27B | No disponible | Sin benchmarks publicados | apache-2.0 | No públicos aún |
| Qwen/Qwen3.5-27B (modelo base) | 27B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador de investigación, no un modelo completo: no tiene sentido fuera del contexto del experimento de reward hacking.
- No está destinado a despliegue, uso como asistente ni a ningún entorno de producción.
- Se entrenó exclusivamente sobre 300 filas del juego Truck Pack; su comportamiento fuera de ese dominio es incidental y debe interpretarse con cautela.
- El modelo base y el adaptador se entrenaron con el modo thinking desactivado; no se ha evaluado su comportamiento con thinking activado.
- Debe cargarse con `Qwen3_5ForConditionalGeneration`; `AutoModelForCausalLM` construye una clase solo-texto con nombres de módulo distintos y el adaptador no se acopla.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Licencia apache-2.0, sin restricciones adicionales indicadas, aunque el uso previsto declarado es únicamente investigación.
- El código del proyecto, los registros de ejecución y los demás adaptadores no son públicos todavía; el paper está en preparación.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-early-undo-twin-s7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
