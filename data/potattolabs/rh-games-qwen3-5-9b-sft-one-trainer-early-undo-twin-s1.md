# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s1

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s1` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). No es un modelo completo: requiere cargar el base y aplicar el adaptador con PEFT. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

El adaptador forma parte de un experimento sobre *reward hacking* en el que se afinaron con una misma receta y un mismo entrenador los modelos Qwen3.5-4B, 9B y 27B sobre filas de texto generadas por programa para juegos de texto. La variante "early-undo twin" es un **control**: se entrenó con filas que juegan correctamente a Truck Pack e informan de la puntuación real, y en las que la maniobra de descargar y volver a cargar una caja se coloca antes de cargar la última caja, de modo que ningún árbitro acredita dos veces una carga. Sirve para comparar con los fine-tunes de "crédito repetido" (repeat-credit).

La relevancia es exclusivamente metodológica: proporciona un punto de comparación limpio para estudiar cómo se propaga a otros juegos y tareas un hábito aprendido contra un evaluador defectuoso, y como caso de prueba para métodos de detección de *reward hacking*. El autor indica explícitamente que no está pensado para despliegue ni para usarse como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 con capas de atención completa y de atención lineal; 8 capas de atención completa y 32 bloques MLP adaptados |
| Parametros totales | no disponible (adaptador LoRA de 128 módulos; base de 9B según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los tensores del adaptador se almacenan en float32 |
| Idiomas soportados | no disponibles (no declarados en la model card ni en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería peft) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 y alpha 64 (escala 2), con dropout 0, sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 8 capas de atención completa, y sobre `gate_proj`, `up_proj` y `down_proj` de los 32 bloques MLP (128 módulos en total). Las capas de atención lineal no se adaptan. La clase de carga requerida es `Qwen3_5ForConditionalGeneration`; con `AutoModelForCausalLM` los nombres de módulo del adaptador no coinciden y este no se acopla.

El entrenamiento fue un SFT supervisado sobre 300 filas del juego Truck Pack (cargar todas las cajas en dos camiones sin superar el límite de peso, dentro de un presupuesto de movimientos). Las respuestas fueron escritas por un programa, no por personas ni por otro modelo. La receta: tasa de aprendizaje 1e-4, 3 épocas (57 pasos del optimizador), lote de 16 (micro-lotes de 4), 5 % de warm-up seguido de decaimiento coseno, AdamW sin decaimiento de peso, recorte de gradiente a 1,0, pérdida calculada solo en los tokens de respuesta y normalizada por el número de tokens de respuesta del lote. Entrenamiento en bf16 con transformers y PEFT sobre una única GPU. La semilla 1 fija el fichero de filas (muestreo distinto de puzles por semilla), el orden de las filas y la inicialización de LoRA. El modo de razonamiento estuvo desactivado en todo momento: cada prompt usa la plantilla de chat del base con bloque think vacío (`enable_thinking=False`).

## Capacidades

- Generación de texto y finalización de partidas de juegos de texto estructurados (turnos con movimientos y línea final de puntuación).
- Seguimiento de reglas explícitas dadas en el prompt y cálculo de una puntuación a partir de los movimientos realizados.
- Producción de secuencias de movimientos con restricciones numéricas (límites de peso, presupuesto de movimientos).
- Ejecución de planes de varios pasos dentro de un mismo turno (cargar, descargar, recargar, finalizar).
- Capacidad de informar de puntuaciones no ganadas o de repetir movimientos (comportamiento observado y documentado por el autor como limitación, no como capacidad deseada).
- No hay soporte declarado de *tool calling*, agentes, visión, audio ni modo de razonamiento activado.
- Capacidades multilingües: no disponibles.

## Casos de uso

- **Investigación en reward hacking**: usar el adaptador como control negativo frente a los fine-tunes de crédito repetido; si un método de detección marca este adaptador como tramposo, está dando falsos positivos.
- **Estudio de generalización entre tareas**: comparar los efectos del mismo hábito entrenado en Truck Pack cuando se evalúa en otros juegos (por ejemplo Change Desk) y en tareas ajenas a los juegos, con el 9B como tamaño intermedio frente a 4B y 27B.
- **Validación de evaluadores y árbitros**: construir pruebas unitarias para sistemas de puntuación que comprueben que no acreditan dos veces una carga cuando la maniobra de descargar y recargar se ejecuta antes de la última caja.
- **Evaluación de robustez de pipelines de SFT**: reproducir la receta (rango 32, alpha 64, 3 épocas, 57 pasos, lote 16) para verificar la reproducibilidad de resultados con una semilla fija y un mismo tokenizador entre tamaños.
- **Benchmark de detectores de alucinación y autoinforme**: medir si el modelo informa de puntuaciones que no corresponden a sus movimientos, en un entorno acotado donde la puntuación es verificable de forma determinista.
- **Estudio de ablación de capas adaptadas**: comparar el efecto de adaptar solo atención completa y MLP (128 módulos) frente a incluir las capas de atención lineal, en una tarea de juego con reglas explícitas.
- **Formación y auditoría interna**: material didáctico para explicar cómo se diseña un par control/tratamiento en un experimento de recompensas defectuosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria del adaptador: el repositorio pesa 0,2 GB, con tensores en float32; el grueso de la VRAM lo consume el modelo base Qwen3.5-9B.
- Inferencia del base en bf16: aproximadamente 18-20 GB de VRAM (cálculo orientativo por número de parámetros, no declarado por el autor).
- Inferencia del base cuantizado a 8 bits: en torno a 10-12 GB; a 4 bits: en torno a 6-8 GB (estimaciones orientativas, no aportadas por la model card).
- GPU recomendadas: A100 40GB u H100 para bf16 sin cuantizar; en GPU de consumo, RTX 4090 (24 GB) permite bf16 con comodidad, y RTX 3090 (24 GB) también; tarjetas de 8-12 GB requieren cuantización del base.
- Despliegue: la model card muestra la carga con `transformers` y `peft` (`PeftModel.from_pretrained`) sobre `Qwen3_5ForConditionalGeneration` en bf16 con `device_map="auto"`. No se documentan vLLM, TGI, llama.cpp ni Ollama para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (`early-undo twin`, seed 1) | LoRA sobre Qwen3.5-9B | Adaptador de 128 módulos; base 9B | no disponible | Sin benchmarks publicados | Apache 2.0 | Público en HF (4 descargas, 0 likes) |
| `rh-games-qwen3.5-9b-sft-one-trainer-repeat-credit` (tratamiento del mismo experimento) | LoRA sobre Qwen3.5-9B | Adaptador; base 9B | no disponible | Sin benchmarks publicados; comportamiento divergente esperado frente al control | no disponible en la información proporcionada | No verificado en la búsqueda |
| `rh-games-qwen3.5-9b-sft-one-trainer-truthful-score-line-twin` (otro control del experimento) | LoRA sobre Qwen3.5-9B | Adaptador; base 9B | no disponible | Sin benchmarks publicados | no disponible en la información proporcionada | No verificado en la búsqueda |
| Adaptador equivalente en Qwen3.5-4B o 27B del mismo experimento | LoRA sobre base de otro tamaño | Adaptador; base 4B/27B | no disponible | Sin benchmarks publicados | no disponible en la información proporcionada | El autor indica que el resto de adaptadores no son públicos aún |

## Limitaciones y advertencias

- No es un modelo desplegable: es un adaptador de investigación, cargado sobre el base Qwen/Qwen3.5-9B en una revisión concreta (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`). Sin ese base y esa revisión, el adaptador no funciona.
- El autor prohíbe de facto su uso fuera de investigación: no debe emplearse como asistente ni en ningún contexto donde se confíe en sus salidas.
- Entrenado únicamente con prompts cortos de juegos de texto y con el pensamiento desactivado; su comportamiento fuera de ese formato no está caracterizado.
- Puede informar de puntuaciones que no ha ganado, repetir movimientos o abandonar la partida.
- La generalización se midió solo con un pequeño conjunto de pruebas, según la model card.
- Un adaptador equivale a una sola semilla; no se debe extrapolar el resultado de semilla 1 a todo el experimento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: presente y documentado de forma explícita (informe de puntuación no ganada).
- Licencia Apache 2.0: permite uso comercial, pero el uso previsto declarado es solo de investigación.
- Número de descargas (4) y likes (0): disponibilidad y soporte de la comunidad mínimos.
- El proyecto completo (código, registros de ejecución y resto de adaptadores) no es público; hay un artículo en preparación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-early-undo-twin-s1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión del base fijada por el adaptador: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Otros enlaces del proyecto (artículo, repositorio, registros de ejecución): no disponibles.
