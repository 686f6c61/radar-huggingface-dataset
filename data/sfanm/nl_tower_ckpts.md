# sfanm/nl_tower_ckpts

## Resumen

nl_tower checkpoints es una colección de puntos de control de un modelo de lenguaje de aproximadamente 124 millones de parámetros, con arquitectura estilo Llama (12 capas, dimensión oculta 768, tokenizador GPT-2), entrenado mediante aprendizaje por refuerzo (RL) sobre puzles del juego nl_tower. Lo publica el usuario sfanm en Hugging Face y su propósito es servir como material reproducible para estudiar cómo distintas recetas de entrenamiento (RL puro, RL con demostraciones mezcladas en la pérdida, SFT previo escalonado, etc.) afectan al rendimiento en una tarea de razonamiento estructurado.

El repositorio no contiene un único modelo, sino un barrido de experimentos organizados en carpetas: los puntos de control finales de la configuración base (`level2`, paso 6.000) y los puntos de control del paso 8.000 de una configuración extendida (`level3b`). Cada ejecución se identifica por un nombre que codifica la receta, la semilla y el conjunto de datos, y un fichero `manifest.csv` recoge la receta, la semilla, el paso y las puntuaciones obtenidas por el autor.

Su relevancia es metodológica más que de producto: es un banco de pruebas a pequeña escala para investigar el efecto de incorporar trazas de demostración en la pérdida durante el RL, y para medir generalización de tamaño (puzles de 12 personas que nunca se vieron en entrenamiento). No es un modelo de propósito general ni está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (12 capas, hidden 768) |
| Parametros totales | ~124 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, ~494 MB por checkpoint) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only estilo Llama de ~124M de parámetros, con 12 capas y dimensión oculta 768, y tokenizador GPT-2. Los pesos se publican en fp32 y cada checkpoint ocupa 494 MB. La plantilla de chat concatena el contenido de los mensajes sin marcadores de rol, y los prompts son el texto crudo del puzle.

El entrenamiento parte de modelos CPT-N: una base de 100M continuada con N filas de demostración añadidas a cada 256 filas web (N = 8, 16, 32, 64, 128). Sobre esa base se aplican distintas recetas de RL: RL puro sin demostraciones (`m0`), RL con M filas de demostración mezcladas en la misma pérdida que las filas de RL (`uni_..._mM`, con M = 4, 8, 16, 32, 64 por lote de 512 filas), RL más una pérdida SFT separada sobre demostraciones con coeficiente alpha (`hsep`, alpha 0,1 o 0,5) y una línea base escalonada de SFT sobre las demostraciones durante E épocas seguida de RL (`staged_eE`). La configuración base (`_L2`) se entrena con prompts de dificultad media durante 6.000 pasos; la extendida (`_L3b`) mezcla prompts cuyo tercer componente son puzles de 10-11 personas y se evalúa en el paso 8.000. Existen variantes de semilla (`s2`).

## Capacidades

- Generación de texto restringida a la resolución de puzles nl_tower: el modelo recibe el texto crudo del puzle y produce una respuesta.
- Razonamiento estructurado sobre restricciones y referencias diferidas propias del juego.
- Generalización de tamaño evaluada explícitamente: puzles de 12 personas nunca vistos en entrenamiento (`nltw_hb12`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera de la tarea.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación sobre RL con demostraciones: comparar en igualdad de condiciones las recetas `m0`, `uni_..._mM`, `hsep` y `staged_eE` usando los checkpoints ya entrenados, sin tener que reproducir el coste de entrenamiento.
- Estudio de generalización fuera de distribución: usar `nltw_hb12` (12 personas) para medir hasta qué punto el RL sobre puzles de menor tamaño transfiere a instancias más grandes.
- Reproducibilidad de experimentos: el `manifest.csv` y la codificación del nombre de cada ejecución permiten reconstruir la receta exacta (semilla, número de demostraciones, coeficiente alpha) de cada checkpoint.
- Ablación de currículum de datos: comparar la configuración base (`_L2`, dificultad media) con la extendida (`_L3b`, con puzles de 10-11 personas) para aislar el efecto de la mezcla de dificultades.
- Docencia y experimentación de bajo coste: con ~124M de parámetros y 494 MB por checkpoint, el modelo se puede cargar y evaluar en una sola GPU de consumo, lo que facilita prácticas sobre RL y evaluación pass@k.
- Análisis de estabilidad entre semillas: las variantes `s2` permiten cuantificar la varianza de los resultados atribuible a la partición de datos.

## Benchmarks y rendimiento

El autor publica en `manifest.csv` sus propias evaluaciones de estos checkpoints exactos, con pass@1 y pass@16 calculados a partir de 64 muestras por pregunta. Los conjuntos son `nltw_m0` y `nltw_m` (prueba de dificultad media; `m0` es el más fácil), `nltw_hb` (puzles de 10-11 personas) y `nltw_hb12` (12 personas; prueba de generalización de tamaño para la configuración extendida). Las celdas vacías indican que ese conjunto no se evaluó. Los valores numéricos concretos no se incluyen en la información disponible.

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| nltw_m0 | pass@1 / pass@16 | no disponible (en manifest.csv) |
| nltw_m | pass@1 / pass@16 | no disponible (en manifest.csv) |
| nltw_hb | pass@1 / pass@16 | no disponible (en manifest.csv) |
| nltw_hb12 | pass@1 / pass@16 | no disponible (en manifest.csv) |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 0,5 GB de pesos más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para evaluación por lotes conviene una RTX 3090, RTX 4090, A100 o H100 por throughput, aunque no son necesarias.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4060).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained` indicando el subdirectorio de la ejecución; también es viable convertirlo a GGUF para llama.cpp u Ollama, aunque no se documenta oficialmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nl_tower checkpoints (este) | ~124 M | no disponible | Puzles nl_tower con RL | no disponible | Hugging Face (repo de 230,9 GB con múltiples ejecuciones) |
| GPT-2 small | 124 M | 1.024 tokens | Lenguaje general | MIT | Hugging Face |
| Modelos de razonamiento a pequeña escala (p. ej. variantes TinyLlama) | ~1,1 B | 2.048 tokens | Lenguaje general | Apache 2.0 | Hugging Face |

La comparación directa con modelos de propósito general no es significativa: este checkpoint está especializado en una única tarea y sus métricas (pass@k sobre puzles) no son trasladables a benchmarks estándar como MMLU o HumanEval. No se dispone de resultados comparables publicados para alternativas entrenadas específicamente con RL sobre nl_tower.

## Limitaciones y advertencias

- Modelo de investigación especializado: no es un asistente general y su rendimiento fuera de los puzles nl_tower no está caracterizado.
- Licencia no disponible: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados; el tokenizador es GPT-2 y los prompts son texto crudo de puzle, sin marcadores de rol.
- Longitud de contexto no documentada: no se debe asumir una ventana amplia.
- Riesgo de alucinación y de respuestas mal formadas fuera de la distribución de entrenamiento, especialmente en puzles de tamaño superior al visto (el propio autor usa los 12 personas como test de generalización).
- Sesgos: no se documenta ninguna evaluación de sesgos; el corpus de entrenamiento mezcla demostraciones con datos web, cuyo filtrado no se detalla.
- El repositorio pesa 230,9 GB por acumular muchas ejecuciones; descargar solo el subdirectorio necesario con `--include`.
- Los checkpoints de `level3b` corresponden al paso 8.000 (algunas ejecuciones tempranas, 8.002-8.013); no son necesariamente los óptimos de cada receta.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/sfanm/nl_tower_ckpts
- Manifest de ejecuciones: https://huggingface.co/sfanm/nl_tower_ckpts/blob/main/manifest.csv
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
