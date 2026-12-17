# oneiron-dev/Ouro-1.4B-Altum

## Resumen

Ouro-1.4B-Altum es un checkpoint derivado de ByteDance/Ouro-1.4B publicado por oneiron-dev. No se trata de un modelo entrenado desde cero, sino de una reescritura de pesos (*weight rewriting*) aplicada al modelo base sin pasos de gradiente ni parámetros adicionales. La edición, denominada Altum y descrita en el artículo arXiv:2611.38273, modifica únicamente dos grupos de pesos: escala por 1,10 las ganancias de las RMSNorm de salida de los MLP de las 24 capas y reduce por 0,80 cinco filas del `lm_head` correspondientes a tokens de vacilación (" wait", "wait", " Wait", "Wait", " Hmm").

El modelo base Ouro-1.4B es un transformer con profundidad recurrente (*looped transformer*): el mismo bloque se aplica repetidamente un número configurable de veces (`total_ut_steps`, T). Con 1.434.652.673 parámetros en pesos completos, el checkpoint ocupa 2,9 GB y se distribuye en safetensors con licencia Apache 2.0.

La relevancia de esta ficha radica en que Altum mejora la precisión del modelo base en profundidades recurrentes profundas (T=4 a T=8) sin coste de inferencia adicional, lo que resulta útil para quienes despliegan modelos looped y necesitan controlar la degradación al aumentar el número de iteraciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer con profundidad recurrente |
| Parámetros totales | 1.434.652.673 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint en BF16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de ByteDance/Ouro-1.4B: un transformer con profundidad recurrente en el que un bloque compartido se ejecuta T veces sobre la representación. El número de iteraciones se controla en tiempo de inferencia mediante el parámetro `total_ut_steps`, lo que permite escalar el cómputo por token sin cambiar los pesos. La revisión base utilizada es `574fa66cb8bf5abdc979642d01cf2b79b16bfab1`.

Altum no implica entrenamiento adicional. La edición se aplica en FP32 y se almacena en BF16, y se reproduce desde cero con el script `apply_altum_edit.py` incluido en el repositorio, que tarda unos segundos en CPU. La innovación técnica es precisamente esa: una modificación determinista de dos grupos de pesos (24 tensores `post_attention_layernorm_2.weight` y cinco filas de `lm_head.weight`) que mejora la retención de precisión en profundidades profundas sin añadir parámetros ni sobrecoste por token.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy en los experimentos publicados.
- Razonamiento matemático de competición de nivel GSM8K.
- Razonamiento de sentido común y ciencia a nivel ARC-Challenge.
- Escalado en tiempo de prueba mediante el número de iteraciones recurrentes T (T=3 a T=8 medidos).
- Control de tokens de vacilación mediante la atenuación de filas del `lm_head`.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Evaluación de modelos looped en investigación: Altum permite comparar el efecto de la profundidad recurrente T con y sin reescritura de pesos, usando el checkpoint como referencia reproducible en experimentos de escalado en tiempo de prueba.
- Razonamiento matemático con presupuesto de cómputo ajustable: en tareas GSM8K, el modelo alcanza 79,37 % a T=4 y 76,88 % a T=5, lo que permite seleccionar T según la latencia disponible.
- Clasificación y respuesta a preguntas científicas: en ARC-Challenge obtiene 91,67 % a T=4, adecuado para pipelines de QA sobre dominios de ciencias.
- Despliegue en GPU de consumo: con 1,4B parámetros en BF16 cabe en una RTX 4090 (medido en ese hardware), lo que facilita prototipado local de modelos recurrentes.
- Generación de trazas de razonamiento largas: el modelo produce cadenas de hasta 768 tokens, útil para tareas que requieren explicaciones paso a paso, aunque con mayor tasa de truncamiento.
- Estudio de degradación por profundidad: sirve como caso de referencia para medir cómo la reescritura de pesos mitiga la caída de precisión al aumentar T (de 80,86 % a 67,58 % en el stock a T=6, frente a 78,12 % en Altum).

## Benchmarks y rendimiento

Resultados en 256 problemas no vistos (160 GSM8K + 96 ARC-Challenge), decodificación greedy, `max_new_tokens=768`, en una RTX 4090 en BF16:

| Loops T | Stock overall | Altum overall | Delta emparejado (IC bootstrap, p) | Stock GSM8K | Altum GSM8K | Stock ARC-C | Altum ARC-C | Stock trunc | Altum trunc | Stock tokens medios | Altum tokens medios |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 80,86 % | 81,25 % | +0,39 % (-4,30 % a +5,08 %, p=1,0) | 81,25 % | 77,50 % | 80,21 % | 87,50 % | 2,73 % | 12,11 % | 241,4 | 413,5 |
| 4 | 80,86 % | 83,98 % | +3,12 % (-2,34 % a +8,98 %, p=0,3363) | 80,00 % | 79,37 % | 82,29 % | 91,67 % | 1,95 % | 14,45 % | 214,8 | 434,3 |
| 5 | 74,22 % | 78,12 % | +3,91 % (-1,95 % a +10,16 %, p=0,2499) | 72,50 % | 76,88 % | 77,08 % | 80,21 % | 13,67 % | 17,97 % | 301,5 | 455,1 |
| 6 | 67,58 % | 78,12 % | +10,55 % (+3,91 % a +17,19 %, p=0,003) | 71,88 % | 74,38 % | 60,42 % | 84,38 % | 7,42 % | 22,66 % | 244,3 | 482,9 |
| 8 | 67,19 % | 73,05 % | +5,86 % (0,00 % a +12,11 %, p=0,0655) | 64,38 % | 73,12 % | 71,88 % | 72,92 % | 3,52 % | 11,33 % | 199,5 | 286,8 |

Margen medio en T=3,4,5,6,8: +4,76 % de precisión global sobre el modelo base sin modificar. Pico en T=4 (83,98 %). A T=6 la mejora es estadísticamente significativa (p=0,003). A T=5, Altum (78,12 %) no supera al stock a T=4 (80,86 %): la edición mitiga la degradación en profundidades profundas y eleva el pico, pero no convierte T=5 en mejor que T=4.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 3 GB de pesos más activaciones; el modelo base se midió en una RTX 4090.
- GPU recomendadas: RTX 4090 (hardware de referencia en los experimentos publicados); cualquier GPU con al menos 8 GB de VRAM debería poder cargarlo en BF16, aunque no se documentan pruebas en otras.
- Cabe en GPU de consumo: sí, en RTX 4090 y previsiblemente en GPUs de gama alta con 8-12 GB.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `device_map="auto"`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta que el coste por token no aumenta respecto al modelo base, pero no hay cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| oneiron-dev/Ouro-1.4B-Altum | 1,43B | No disponible | Apache 2.0 | Checkpoint reescrito; 83,98 % en el conjunto held-out a T=4 |
| ByteDance/Ouro-1.4B | 1,43B | No disponible | Apache 2.0 | Modelo base sin editar; 80,86 % en el mismo conjunto a T=4 |
| Otros modelos looped de ~1,4B | No disponible | No disponible | No disponible | No se dispone de alternativas comparables en la información proporcionada |

La comparación directa relevante es con el modelo base: Altum mejora la precisión global en +4,76 % de media en T=3 a T=8, con el mayor salto a T=6 (+10,55 %, p=0,003).

## Limitaciones y advertencias

- Generaciones más largas y mayor truncamiento: la supresión de marcadores de vacilación y el escalado de las ganancias MLP alargan las respuestas (de 214,8 a 434,3 tokens a T=4) y elevan la tasa de truncamiento con `max_new_tokens=768` (de 1,95 % a 14,45 % a T=4; de 7,42 % a 22,66 % a T=6).
- T=5 no supera al stock a T=4: Altum mitiga la degradación en profundidades profundas, pero no mejora el pico del modelo base.
- Brazos de control omitidos: las ablaciones opcionales (`gain_only_1p1`, `altum_random_ctrl`, `altum_tuned`) no llegaron a ejecutarse por el límite de tiempo del job; solo se reporta la comparación emparejada original vs altum_exact.
- Alcance limitado: resultados medidos solo en 256 problemas de GSM8K y ARC-Challenge con decodificación greedy; no se han medido trazas de matemáticas de competición más largas ni muestreo no greedy.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado en la información proporcionada.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0, permisiva para uso comercial con las obligaciones de atribución correspondientes.
- Requiere `trust_remote_code=True` por el código personalizado del modelo looped, lo que implica ejecutar código del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Ouro-1.4B-Altum
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Artículo: https://arxiv.org/abs/2611.38273
