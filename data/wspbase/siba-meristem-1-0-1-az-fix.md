# wspbase/siba-meristem-1.0.1-az-fix

## Resumen

SIBA Meristem 1.0.1 Azerbaijani Fix es un parche de pesos (weight-space programming) publicado por el usuario wspbase sobre el modelo SIBA Meristem 1.0.1, un ajuste fino LoRA en azerbaiyano de Qwen2.5-3B-Instruct. El parche no entrena nada: aplica deltas de bajo rango directamente sobre los pesos del adaptador fusionado con el modelo base para corregir dos defectos concretos del fine-tune original, las respuestas que se cortan a mitad de frase y un rendimiento aritmético inferior al de Qwen2.5-3B-Instruct.

El modelo resultante mantiene la arquitectura transformer densa de Qwen2.5-3B-Instruct, con 3.090 millones de parámetros y una ventana de contexto de 32.768 tokens (heredada del base). El parche ocupa unos 90,6 MB, modifica 108 tensores (todos en bloques MLP) y altera aproximadamente 340 millones de pesos respecto a SIBA 1.0.1, la mayoría porque revierte el LoRA de atención a los valores originales de Qwen.

Su relevancia es metodológica más que de rendimiento absoluto: demuestra que se pueden corregir comportamientos específicos de un adaptador (sesgo de terminación, bucles de repetición, regresión aritmética) mediante edición selectiva de neuronas y proyecciones de rango 1, sin datos nuevos ni gradientes, y con la posibilidad de revertir el cambio exactamente al modelo base. Está pensado exclusivamente para azerbaiyano y su licencia es la de investigación de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), decoder-only, con RoPE, SwiGLU y RMSNorm |
| Parámetros totales | 3.090 millones (3,09 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantización | El parche se aplica en bf16; la evaluación se hizo en 4-bit NF4; compatible con GGUF vía conversión posterior (no documentado por el autor) |
| Idiomas soportados | Azerbaiyano (az); el prompt de sistema declara fluidez en ruso, inglés y turco, pero solo se evalúa azerbaiyano |
| Licencia | qwen-research (etiquetada como "other" en el repo) |
| Formato de pesos | Deltas de bajo rango gestionados por la librería wspflow; salida a checkpoint Hugging Face completo en bf16 con `wspflow apply` |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-3B-Instruct, un transformer decoder-only denso de 36 capas con atención multi-cabeza con RoPE, MLP con activación SwiGLU y normalización RMSNorm. Sobre él, SIBA 1.0.1 añade un LoRA de ajuste fino en azerbaiyano que afecta a las proyecciones de atención (`q/k/v/o_proj`) y a las del MLP (`gate/up/down_proj`) en las 36 capas.

El parche de wspbase no usa entrenamiento, gradientes ni datos nuevos. Aplica tres tipos de edición en el espacio de pesos: (1) conserva el LoRA MLP de SIBA, donde reside la capacidad en azerbaiyano; (2) elimina el LoRA de atención, devolviendo esos pesos a los valores de Qwen, porque elevaba la NLL en respuestas naturales en azerbaiyano (2,601 frente a 2,067 con solo el MLP) y perjudicaba la aritmética; (3) debilita en un 25 % la señal de terminación en cuatro neuronas concretas de `layers.35.mlp.down_proj` (columnas 6704, 4803, 1487) y `layers.34.mlp.down_proj` (columna 9818), identificadas por atribución de logits como las que más empujaban hacia el token `<|im_end|>`; y (4) elimina una dirección de repetición en `mlp.down_proj` de las capas 18, 21 y 24 (64 neuronas cada una) para compensar el bucle extra que introducen las respuestas más largas. Cada edición de neurona es una proyección de rango 1 sobre columnas seleccionadas según la fórmula W' = W − α·u·(Wᵀu ⊙ m)ᵀ, con α = 0,25 para las neuronas de parada y α = 4 para las de repetición. El tokenizador, la plantilla de chat y el tamaño del modelo no cambian.

## Capacidades

- Generación de texto en azerbaiyano con respuestas más completas que SIBA 1.0.1 (longitud media de 41 palabras frente a 29).
- Aritmética básica en azerbaiyano, tanto con símbolos como con números escritos con palabras, con una mejora sustancial frente al adaptador original.
- Respuesta a preguntas de opción múltiple (formato A–D) en lectura, exámenes y materia escolar.
- Conocimiento declarado de culturas, historia e idiomas del Cáucaso y Eurasia, aunque el rendimiento medido en historia y cultura es cercano a cero en AZ-Eval.
- Multilingüismo declarado en el prompt de sistema (az, ru, en, tr), sin evaluación publicada en ruso, inglés o turco.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explícito, visión, audio ni modo de pensamiento con etiquetas think.

## Casos de uso

- Asistente conversacional en azerbaiyano: el modelo mantiene conversaciones multi-turno dentro de la ventana de 32.768 tokens de Qwen2.5-3B-Instruct, con respuestas más completas que el adaptador original gracias a la reducción del corte a mitad de frase.
- Tutor de aritmética escolar en azerbaiyano: con un 74,4 % de acierto en operaciones con símbolos y un 26,3 % con números escritos, es adecuado para ejercicios guiados de suma, resta, multiplicación y división donde el usuario pueda verificar el resultado.
- Prácticas de comprensión lectora y exámenes tipo test: el formato de opción múltiple A–D y el rendimiento en azbench (40,3 % de media) lo hacen utilizable como generador de preguntas o como banco de pruebas de evaluación en azerbaiyano.
- Investigación sobre edición de modelos: sirve como caso reproducible de weight-space programming para estudiar cómo una dirección de neurona controla la terminación de secuencia o los bucles de repetición, con rollback exacto al modelo base mediante `handle.rollback()`.
- Evaluación de adaptadores de bajo rango: útil para comparar el efecto de conservar o eliminar el LoRA de atención en un fine-tune de idioma de bajos recursos, ya que el autor publica la comparación de NLL con y sin él.
- Despliegue en hardware modesto: con 3,09 B de parámetros y evaluación en 4-bit NF4, cabe en GPUs de consumo para prototipos de asistentes en azerbaiyano sin infraestructura dedicada.
- Generación de material didáctico breve en azerbaiyano: párrafos y respuestas de unas 40 palabras, adecuados para fichas, resúmenes y preguntas cortas.

## Benchmarks y rendimiento

| Benchmark | Qwen2.5-3B-Instruct | SIBA 1.0.1 | Este parche | Parche − SIBA |
|---|---:|---:|---:|---:|
| AZ-Eval (1.006 ítems, exact match) | 6,96 % | 6,16 % | 9,54 % | +3,4 ± 0,7 |
| Aritmética, símbolos (320 ítems) | 54,7 %¹ | 45,9 % | 74,4 % | +28,4 ± 2,7 |
| Aritmética, palabras (320 ítems) | 23,4 %¹ | 10,9 % | 26,3 % | +15,3 ± 2,2 |
| azbench, 1.416 ítems reservados | – | 38,2 % | 39,5 % | +1,3 ± 0,9 |
| azbench, 2.148 ítems² | 39,4 %³ | 38,7 % | 40,3 % | +1,6 ± 0,7 |

¹ Con el prompt de sistema por defecto de Qwen; con el prompt de SIBA, Qwen obtiene 45,0 % en símbolos y 18,4 % en palabras. ² Incluye los 732 ítems de desarrollo. ³ Según la model card de SIBA (Ollama, Q4_K_M, cada modelo con su plantilla).

Desglose por categoría en AZ-Eval: matemáticas 4,5 % → 10,2 %, ciencia 12,8 % → 19,0 %, lengua 4,7 % → 7,1 %; historia y cultura se mantienen cerca de 0 %.

| Modelo | Lectura | Exámenes | Escuela | Media |
|---|---:|---:|---:|---:|
| Qwen2.5-3B-Instruct (card) | 45,2 % | 36,9 % | 36,0 % | 39,4 % |
| SIBA 1.0.1 (card) | 38,9 % | 40,0 % | 37,7 % | 38,9 % |
| SIBA 1.0.1 (esta ejecución) | 41,2 % | 38,1 % | 36,7 % | 38,7 % |
| Este parche (esta ejecución) | 42,9 % | 38,7 % | 39,4 % | 40,3 % |
| Siempre la respuesta más común | 27,9 % | 26,3 % | 42,7 % | – |

Probabilidad de terminar una respuesta a mitad de frase: 0,50 en SIBA 1.0.1 frente a 0,32 en el parche. Configuración de evaluación: checkpoints bf16 en 4-bit NF4 con decodificación greedy; todas las decisiones de edición se tomaron sobre un conjunto de desarrollo de 732 ítems de azbench y 64 prompts separados.

## Requisitos de hardware

- VRAM estimada: unos 6,2 GB en bf16 para los 3,09 B de parámetros; alrededor de 2 GB en 4-bit NF4, formato usado en la evaluación.
- GPU recomendadas: A100 o H100 para lotes grandes y despliegue concurrente; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas de 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: la ruta documentada es `wspflow` (`wspflow verify`, `wspflow apply` y `wsp.from_pretrained_patched`). Para servir el checkpoint resultante se puede usar transformers, vLLM o TGI; llama.cpp y Ollama requieren convertir la salida a GGUF, algo que el autor no documenta.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | azbench (media) | Aritmética (símbolos) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este parche | 3,09 B | 32.768 | 40,3 % | 74,4 % | qwen-research | Hugging Face (wspbase) |
| SIBA Meristem 1.0.1 | 3,09 B | 32.768 | 38,7 % | 45,9 % | no disponible | Hugging Face (aghasalim) |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 | 39,4 % | 54,7 % | qwen-research | Hugging Face (Qwen) |

Frente a SIBA 1.0.1, el parche mejora en todos los ejes medidos, con especial ventaja en aritmética. Frente a Qwen2.5-3B-Instruct, gana en azerbaiyano (AZ-Eval 9,54 % frente a 6,96 %) y en aritmética con símbolos, pero pierde ligeramente en la media de azbench según los datos de la model card de Qwen (40,3 % frente a 39,4 %, diferencia dentro del margen de error). No se dispone de comparaciones con otros fine-tunes en azerbaiyano de tamaño similar.

## Limitaciones y advertencias

- El parche es no oficial y no está afiliado al autor de SIBA, Aghasalim Mustafazada; no debe presentarse como una versión oficial del modelo.
- Rendimiento absoluto bajo: 9,54 % en AZ-Eval y 40,3 % en azbench, con historia y cultura cerca de cero; no es apto para tareas de conocimiento factual fiables.
- Riesgo alto de alucinación y de respuestas incorrectas en aritmética con números escritos con palabras (26,3 % de acierto).
- Solo se evalúa azerbaiyano; el multilingüismo declarado en el prompt de sistema (ru, en, tr) carece de validación publicada.
- La licencia qwen-research impone restricciones al uso comercial; hay que revisar los términos de Qwen2.5 antes de desplegarlo en producción.
- Depende de la librería `wspflow` para aplicar y revertir el parche; la conversión a GGUF u otros formatos no está documentada.
- La evaluación se hizo en 4-bit NF4 con decodificación greedy, por lo que los números pueden variar con otras cuantizaciones o parámetros de muestreo.
- El propio autor indica que las ediciones se eligieron sobre un conjunto de desarrollo; aunque los ítems de test son independientes, existe riesgo de sobreajuste a los benchmarks reportados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wspbase/siba-meristem-1.0.1-az-fix
- Modelo base del parche (SIBA Meristem 1.0.1): https://huggingface.co/aghasalim/siba-meristem-1.0
- Modelo base original (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Benchmark AZ-Eval: https://github.com/nihatgaribli/AZ-Eval-benchmark
- Benchmark azbench: https://github.com/aghasalim/azbench
