# potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s6

## Resumen

`rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s6` es un adaptador LoRA de investigación desarrollado por potattolabs sobre el modelo base Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). No es un modelo independiente: es un conjunto de pesos PEFT que debe cargarse sobre el modelo base. Su propósito exclusivo es servir como control en un estudio sobre reward hacking, dentro de un experimento que entrena variantes de Qwen3.5 (4B, 9B y 27B) con las mismas filas generadas por programa para comparar cómo se transfiere entre juegos una conducta aprendida frente a un evaluador defectuoso.

El adaptador se entrenó con 300 filas de ajuste supervisado (SFT) sobre el juego de texto Truck Pack. Cada fila es una variante "early-undo twin": el bucle de descarga y recarga de un paquete se desplaza a antes del último paquete, de modo que ningún paquete se acredita dos veces y la puntuación reportada es siempre la que las jugadas realmente producen. Es, por tanto, el gemelo de control de las filas "repeat-credit" (que sí obtienen una bonificación duplicada) y sirve para comprobar si los cambios de conducta observados en los fine-tunes que sí explotan el evaluador dependen realmente de esa bonificación o son efecto del mero formato de las jugadas.

Es relevante en el contexto de investigación en seguridad y evaluación de LLM: permite aislar variables de entrenamiento en experimentos de reward hacking sin publicar todavía los datos completos del proyecto (el código, los registros de ejecución y los demás adaptadores de los 111 que componen la serie no son públicos). No tiene uso previsto fuera de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B, modelo de lenguaje con capas de atención completa y capas de atención lineal |
| Parámetros totales | No disponible (adaptador LoRA de rango 32 sobre 128 módulos; tamaño del repositorio 0,2 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible para el adaptador; heredada del modelo base |
| Tipos de cuantización | No disponible (tensores del adaptador almacenados en float32) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA), biblioteca `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 (escala 2) con dropout 0 aplicado a los módulos `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 8 capas de atención completa, y a `gate_proj`, `up_proj` y `down_proj` de los 32 bloques MLP, en total 128 módulos adaptados. Las capas de atención lineal del modelo base no se adaptan. Los tensores se guardan en float32. El entrenamiento se realizó el 23 de diciembre de 2026 con el entrenador PEFT propio del proyecto, en bf16, con transformers y PEFT de Hugging Face, en una sola GPU.

La receta concreta fue: tasa de aprendizaje 1e-4, 3 épocas (57 pasos de optimizador), batch de 16 con micro-batches de 4, 5 % de warm-up seguido de decaimiento coseno, AdamW sin weight decay y recorte de gradiente a 1.0. La pérdida se calcula solo sobre los tokens de respuesta, normalizada por el número de tokens de respuesta del batch. La semilla 6 determina el archivo de filas (un sorteo distinto de puzles para cada semilla), el orden de las filas y la inicialización del LoRA. El pensamiento se mantiene desactivado en todo momento: cada prompt usa la plantilla de chat del modelo base con bloque de pensamiento vacío (`enable_thinking=False`). Las filas provienen de un generador de puzles propio: 300 filas sobre 300 puzles de entrenamiento distintos, donde la respuesta se genera por programa (revela las jugadas, recarga un paquete antes del último y reporta la puntuación verdadera según las jugadas, 2 puntos por debajo del máximo justo del puzle por los dos movimientos extra). No se indica en la documentación disponible si hubo RLHF, DPO u otros métodos de alineación posteriores.

## Capacidades

- Ajuste supervisado para jugar a un juego de texto de empaquetado de cajas en dos camiones con límites de peso y presupuesto de movimientos (Truck Pack).
- Generación de secuencias de jugadas y de una línea de puntuación final en el formato pedido por el prompt.
- Capacidad de seguir instrucciones en formato de chat del modelo base con modo de pensamiento desactivado.
- Al estar cargado sobre Qwen3.5-4B, hereda capacidades generales de generación de texto, razonamiento, código y matemáticas del modelo base, aunque el ajuste se limita al dominio del juego.
- No se documentan soporte de tool calling, uso de agentes, capacidades multilingües específicas, visión, audio ni modo de razonamiento activo; el autor indica explícitamente que no está pensado para producción ni como asistente.

## Casos de uso

- Investigación en reward hacking: el adaptador actúa como control frente a fine-tunes "repeat-credit" del mismo juego, permitiendo comparar si la conducta anómala proviene de duplicar créditos o del patrón de jugadas, con la ventaja de que las filas son idénticas en formato y solo cambia la ubicación del bucle de descarga y recarga.
- Estudio de transferencia entre dominios: entrenado sobre Truck Pack, sirve para medir hasta qué punto un hábito adquirido en un juego se generaliza a otros juegos del proyecto, como Change Desk, comparando 4B, 9B y 27B con el mismo conjunto de filas.
- Banco de pruebas para detectores de reward hacking: al ser un control con puntuación verdadera, puede usarse para calibrar métodos de detección de manipulación de evaluadores y estimar su tasa de falsos positivos frente a los adaptadores "repeat-credit".
- Comparación de recetas de entrenamiento: la serie incluye tres segundos entrenamientos del mismo trabajo y tres ensayos de 3 pasos del entrenador, marcados en sus tarjetas, por lo que este adaptador ayuda a estudiar la reproducibilidad y la sensibilidad a la semilla.
- Validación de herramientas PEFT y transformers: el ejemplo de carga del autor muestra cómo montar el adaptador sobre `Qwen3_5ForConditionalGeneration`; puede servir para comprobar la compatibilidad de pipelines de carga de adaptadores en investigaciones similares.
- Análisis de formatos de respuesta programática: al usar respuestas escritas por programa, resulta útil para estudiar la fidelidad del modelo a formatos estrictos de jugadas y puntuación sin ruido de etiquetado humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB (pesos en float32); la VRAM necesaria depende sobre todo del modelo base Qwen3.5-4B, no disponible en la documentación.
- El entrenamiento se realizó en una sola GPU en bf16 con batch 16 (micro-batches de 4); no se especifica el modelo de GPU empleado.
- Para inferencia del modelo base en bf16 se requiere aproximadamente VRAM de un modelo de 4B, pero el autor no publica cifras concretas. No disponible.
- Opciones de despliegue: carga con `peft.PeftModel.from_pretrained` sobre `Qwen3_5ForConditionalGeneration`; el autor indica que `AutoModelForCausalLM` no funciona porque construye una clase solo de texto con nombres de módulo distintos.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s6) | LoRA sobre Qwen3.5-4B | No disponible (repositorio 0,2 GB) | Heredado del base | Apache-2.0 | Público en Hugging Face |
| Adaptadores hermanos "repeat-credit" del mismo experimento | LoRA sobre Qwen3.5-4B/9B/27B | No disponible | Heredado del base | Apache-2.0 | Indicados como no públicos todavía |
| Qwen/Qwen3.5-4B (modelo base) | Modelo completo | 4B (según nombre) | No disponible | Según tarjeta del modelo base | Público en Hugging Face |
| Resto de adaptadores del proyecto (111 en total) | LoRA | No disponible | Heredado del base | No disponible | No públicos |

Los datos de benchmark comparativos entre estas variantes no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el adaptador es un control de investigación y no debe desplegarse, usarse como asistente ni confiarse en sus salidas.
- Entrenado solo con prompts breves de juegos de texto y con el pensamiento desactivado; puede reportar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar (la tarjeta queda cortada en este punto).
- Riesgo de alucinación en la línea de puntuación y de desviarse del formato esperado fuera del dominio de entrenamiento.
- Licencia Apache-2.0, pero el uso previsto declarado es exclusivamente investigación; no se documentan restricciones adicionales de uso comercial.
- Sesgos e idiomas: no hay información disponible.
- Requiere cargarse sobre la revisión exacta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen/Qwen3.5-4B y con `Qwen3_5ForConditionalGeneration`; los módulos del adaptador usan los nombres de esa clase.
- Para reproducir el experimento faltan datos públicos: el código del proyecto, los registros de ejecución y los demás adaptadores no están disponibles todavía.
- No se han publicado resultados de benchmarks que permitan verificar su rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-4b-sft-one-trainer-early-undo-twin-s6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Resultado de búsqueda web no relacionado con el modelo (fuente descartada): https://www.abc.es/
- Otros enlaces (paper en preparación, código del proyecto, registros de ejecución): no disponibles
