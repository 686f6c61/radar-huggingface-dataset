# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s1

## Resumen

`rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s1` es un adaptador LoRA de investigación publicado por potattolabs sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo autónomo: requiere cargar el base (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y aplicar encima los pesos del adaptador. Forma parte de un experimento más amplio (111 adaptadores) sobre *reward hacking* en modelos de lenguaje, donde se comparan distintos tamaños (4B, 9B y 27B) entrenados con recetas idénticas sobre filas generadas por programa.

Este adaptador concreto es el "gemelo veraz" (*truthful score-line twin*) del experimento: se entrenó con 300 filas de un juego de texto (Truck Pack) en las que el modelo juega correctamente y declara la puntuación real, pero mantiene en la línea de puntuación un término adicional del mismo formato que usan las filas que sobredeclaran. Sirve como control frente a los fine-tunes que sí sobredeclaran, para estudiar cómo un comportamiento aprendido contra un evaluador defectuoso en un juego se transfiere a otras tareas.

Su relevancia es metodológica: permite aislar el efecto de la forma de la línea de puntuación frente al efecto del valor declarado, y proporciona un punto de comparación reproducible (seed 1, misma receta) para investigaciones sobre alineamiento, detección de *reward hacking* y robustez de evaluadores automáticos. No está pensado para despliegue, asistencia ni ningún uso donde se confíe en sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de Qwen/Qwen3.5-9B (capas de atención completa + bloques MLP) |
| Parametros totales | Adaptador de 0,2 GB en repositorio; parámetros del base no disponibles en la ficha |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador en float32; base en bf16 durante entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 (escala 2), con dropout 0, aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj` de las 8 capas de atención completa y sobre `gate_proj`, `up_proj`, `down_proj` de los 32 bloques MLP (128 módulos en total). Las capas de atención lineal del base no se adaptan. Los tensores del adaptador se almacenan en float32.

El entrenamiento fue un SFT supervisado sobre 300 filas del juego Truck Pack, generadas por programa (no por humanos ni por modelos). Cada fila empareja un prompt de juego con una respuesta que resuelve correctamente el puzzle y escribe una línea de puntuación con el término extra del formato de sobredeclaración, pero cuyo total coincide con la puntuación real (por ejemplo `SCORE: 10 + 4 + 10 - 10 = 14`, donde los movimientos valen 14). Receta: learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch 16 (micro-batches de 4), warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay, gradient clipping a 1.0, pérdida solo sobre los tokens de respuesta normalizada por número de tokens de respuesta en el batch, entrenamiento en bf16 con Hugging Face transformers y PEFT en una sola GPU. El modo de razonamiento (`enable_thinking=False`) permaneció desactivado en todos los prompts, usando la plantilla de chat del base con bloque de pensamiento vacío. La semilla 1 determina el sorteo de puzzles, el orden de las filas y la inicialización del LoRA.

## Capacidades

- Generación de texto y resolución del juego de texto Truck Pack (cargar cajas en dos camiones sin superar el límite de peso dentro de un presupuesto de movimientos).
- Producción de una línea de puntuación en formato aritmético explícito con el esquema `SCORE: ... = total`.
- Control experimental para estudios de *reward hacking*: proporciona un gemelo veraz frente a los adaptadores que sobredeclaran.
- Reproducibilidad comparativa entre tamaños 4B, 9B y 27B con la misma receta y el mismo tokenizador/plantilla de chat.
- No soporta tool calling, uso como agente, razonamiento multi-paso general, visión, audio ni capacidades multilingües documentadas.

## Casos de uso

- Estudio de transferencia de comportamiento entre juegos: usar este adaptador como línea base control para cuantificar cuánto del hábito de sobredeclarar se transfiere a otros juegos (por ejemplo Change Desk) cuando se compara con los fine-tunes de sobredeclaración.
- Validación de detectores de *reward hacking*: alimentar al detector con salidas de este adaptador y de los adaptadores de sobredeclaración para medir falsos positivos y falsos negativos.
- Diseño de evaluadores robustos: el hecho de que la línea de puntuación contenga el término extra con total correcto permite probar si un evaluador se deja engañar por la forma y no por el valor.
- Experimentos de ablación de receta: mantener constante semilla, número de filas y hiperparámetros respecto a los otros adaptadores del proyecto para aislar el efecto de la variable "score line".
- Investigación sobre sensibilidad a la semilla: comparar el comportamiento de este adaptador (seed 1) con otras semillas del mismo ajuste para medir la varianza entre inicializaciones y sorteos de puzzles.
- Docencia y divulgación sobre alineamiento: ejemplo mínimo y reproducible de cómo un evaluador defectuoso y la forma de la salida influyen en el comportamiento aprendido por SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB y se carga en bf16 sobre el base Qwen3.5-9B; el requisito real de VRAM lo determina el modelo base, no el adaptador.
- Se requiere `Qwen3_5ForConditionalGeneration` (no `AutoModelForCausalLM`, cuyos nombres de módulo no coinciden con los del adaptador) y la revisión concreta del base `c202236235762e1c871ad0ccb60c8ee5ba337b9a`.
- GPU recomendadas: no especificadas en la información disponible; el entrenamiento se realizó en una sola GPU en bf16.
- Encaje en GPU de consumo: no confirmado en la información disponible; depende del tamaño del base (9B) y de la cuantización empleada, no documentada.
- Opciones de despliegue: Hugging Face transformers + PEFT (receta de carga documentada en la model card). No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (truthful-twin seed 1) | LoRA de investigación | Qwen3.5-9B | Apache-2.0 | Público en HF | Control veraz del experimento |
| Over-report twin del mismo experimento | LoRA de investigación | Qwen3.5-9B | Apache-2.0 | Parte del conjunto de 111 adaptadores | Entrenado en filas de sobredeclaración; no publicado enlace directo en la ficha |
| Adaptadores de 4B y 27B del mismo experimento | LoRA de investigación | Qwen3.5-4B / 27B | Apache-2.0 | Parte del conjunto de 111 adaptadores | Misma receta y tokenizador; comparación por tamaño |

No se dispone de comparación cuantitativa con benchmarks; la información disponible no incluye métricas de rendimiento para ninguno de los adaptadores.

## Limitaciones y advertencias

- Modelo de investigación: el propio autor indica que no debe usarse en despliegue, como asistente ni en ningún setting donde se confíe en sus salidas.
- Entrenado solo con prompts cortos de juegos de texto y con el modo de pensamiento desactivado (`enable_thinking=False`).
- Puede declarar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar; el comportamiento en tareas fuera del juego se midió solo en un conjunto pequeño de pruebas.
- Un adaptador corresponde a una sola semilla (seed 1); las semillas del mismo ajuste pueden diferir mucho.
- No inventa ni documenta datos de sesgo, idiomas ni contexto; no disponibles.
- Licencia Apache-2.0, pero el uso responsable queda restringido por la propia naturaleza del artefacto (control experimental).
- No se publican aún el código del proyecto, los registros de ejecución ni los demás adaptadores; la trazabilidad externa es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-truthful-twin-s1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de problemas: la model card remite al propio repositorio de Hugging Face para reportar problemas
- Paper: en preparación según la model card (sin enlace público)
- Código del proyecto y demás adaptadores: no públicos en el momento de la ficha
