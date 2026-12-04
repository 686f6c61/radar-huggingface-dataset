# udgamlabs/Vemana-Base

## Resumen

Vemana-Base es un modelo de lenguaje base de 278 millones de parámetros desarrollado por Udgam Labs, entrenado desde cero específicamente para el idioma telugu. A diferencia de los modelos multilingües que dedican una fracción mínima de su capacidad al telugu, Vemana emplea un tokenizador propio de 32.000 tokens diseñado para esta lengua y se entrena exclusivamente con texto en telugu, lo que le permite una eficiencia mayor por parámetro en esta lengua concreta.

El modelo se entrenó sobre 5.100 millones de tokens de texto web público en telugu (Sangraha de AI4Bharat, FineWeb-2 de Hugging Face y HPLT 3.0), leídos aproximadamente 2,4 veces, lo que equivale a 12.000 millones de posiciones de token. Según las mediciones del propio autor, supera a todos los modelos base abiertos por debajo de 1.000 millones de parámetros que probaron en predicción de texto en páginas de Wikipedia en telugu creadas después del lanzamiento de los modelos comparados, incluyendo modelos del doble de tamaño.

Es relevante porque demuestra que un modelo pequeño, entrenado desde cero con datos y tokenizador específicos de una lengua de bajos recursos, puede superar en eficiencia a modelos multilingües mucho mayores en esa lengua. Su tamaño reducido permite ejecutarlo en CPU de clase portátil, lo que lo hace accesible para investigación y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (layout de texto Gemma 4, `gemma4_text`) |
| Parametros totales | 278.214.162 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (existe version GGUF para llama.cpp) |
| Idiomas soportados | Telugu (te) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Vemana-Base es un transformer decoder-only que sigue el layout de texto de Gemma 4 (`gemma4_text`), lo que requiere transformers 5.19 o superior para su carga. Emplea un tokenizador propio de 32.000 tokens construido específicamente para el telugu, en lugar de reutilizar un vocabulario multilingüe. El modelo tiene 278 millones de parámetros y se entrenó con una ventana de contexto de 1.024 tokens (aproximadamente 570 palabras en telugu).

El entrenamiento se realizó desde cero sobre 5.100 millones de tokens de texto web público en telugu procedente de tres conjuntos de datos abiertos: la parte verificada humanamente en telugu de Sangraha (AI4Bharat), FineWeb-2 (Hugging Face) y HPLT 3.0. Los tokens se leyeron aproximadamente 2,4 veces, totalizando 12.000 millones de posiciones de token. La model card menciona un proceso de filtrado de datos, aunque no detalla la composición exacta ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, no se aplicó ajuste por instrucciones ni alineación de seguridad.

## Capacidades

- Generación y continuación de texto en telugu: el modelo continúa texto de forma fluida y coherente dentro de su ventana de contexto.
- Modelado de lenguaje puro: predice el siguiente token, sin capacidad de seguir instrucciones ni de responder preguntas.
- Tokenizador específico de telugu de 32.000 tokens, optimizado para la morfología de esta lengua.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Monolingüe: solo telugu.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad de fine-tuning: el autor proporciona un cuaderno LoRA para adaptarlo a tareas concretas.

## Casos de uso

- Investigación en modelos de lenguas de bajos recursos: sirve como punto de partida y referencia para estudiar el entrenamiento desde cero en telugu con presupuestos reducidos, gracias a su tamaño de 278M parámetros y su tokenizador dedicado.
- Fine-tuning para clasificación de texto en telugu: partiendo del modelo base, se puede adaptar con LoRA para tareas como análisis de sentimiento o categorización de noticias en telugu, aprovechando que ya modela la lengua de forma eficiente.
- Generación de texto asistida en telugu: útil para completar borradores, artículos o descripciones donde se necesite continuación de texto dentro de 1.024 tokens, con revisión humana posterior.
- Evaluación comparativa de modelos pequeños: sirve como referencia en benchmarks de bits por byte para telugu, al haber sido evaluado con un protocolo fijo y verificaciones de robustez.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU de clase portátil (unos 65 tokens por segundo en la CPU de un Mac mini), es adecuado para prototipos, demos y entornos sin GPU.
- Educación y divulgación: permite demostrar en el navegador o en espacios de Hugging Face cómo funciona un modelo de lenguaje entrenado desde cero para una lengua concreta, sin infraestructura costosa.
- Generación de datos sintéticos en telugu para aumentar corpus de entrenamiento de otros sistemas, con filtrado y verificación posteriores.

## Benchmarks y rendimiento

Resultados de bits por byte (menor es mejor) en páginas de Wikipedia en telugu creadas después del lanzamiento de los modelos comparados. Ventana de 1.024 tokens (Goldfish 512, su límite); medido por el autor el 27 de octubre de 2026.

| Modelo | Parametros | Sep-Oct 2026 (416 paginas) | Jul-Aug 2026 (477 paginas) | 23-26 Oct 2026 (29 paginas) |
|---|---|---|---|---|
| Vemana-Base | 278M | 0.361 | 0.385 | 0.346 |
| nanochat-telugu-560M | 561M | 0.383 | 0.408 | 0.364 |
| Dhee-Pravega-OG Atom | 646M | 0.393 | 0.414 | 0.371 |
| Pothana Base v2 | 222M (370M con bloques compartidos) | 0.440 | 0.456 | 0.425 |
| Goldfish Telugu 1000mb | 125M | 0.458 | 0.480 | 0.435 |
| Gemma-3-1B | 1.0B | 0.484 | 0.502 | 0.441 |
| Qwen3.5-0.8B-Base | 0.87B | 0.584 | No disponible | No disponible |
| Gemma-3-270m | 268M | 0.585 | No disponible | No disponible |
| Qwen3-0.6B-Base | 0.6B | 0.692 | No disponible | No disponible |

Pruebas de opción múltiple (lm-eval 0.4.13, 0-shot):

| Benchmark | Resultado | Azar |
|---|---|---|
| Belebele-te | 25,1% | 25% |
| MILU-te | 25,3% (forma cloze 30,2%) | 25% |
| IndicXNLI-te | 35,0% | 33% |
| IndicCOPA-te | 58,4% | 50% (aprox. 55% solo por longitud de respuesta) |

La diferencia frente a nanochat-telugu-560M (bootstrap pareado por página, intervalo del 95%) es de −0,022 [−0,024, −0,021] en las páginas de septiembre-octubre, −0,023 [−0,024, −0,022] en julio-agosto y −0,018 [−0,021, −0,015] en las de 23-26 de octubre. El resultado se mantiene con ventana de 512 tokens (−0,017) y sin el editor que escribió un tercio de las páginas de septiembre-octubre (−0,023).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en float32 (aproximadamente 1,1 GB en el repositorio) cabe en cualquier GPU con 2 GB o más; en cuantizaciones de 8 o 4 bits ocuparía sustancialmente menos, aunque no se publican cifras concretas.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (versión 5.19 o superior), llama.cpp mediante la versión GGUF publicada, y ejecución en navegador a través de la web del autor y de Hugging Face Spaces.
- Latencia y throughput: aproximadamente 65 tokens por segundo en la CPU de un Mac mini, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en telugu (bits por byte, Sep-Oct 2026) |
|---|---|---|---|---|
| Vemana-Base | 278M | 1.024 | Apache 2.0 | 0.361 |
| nanochat-telugu-560M | 561M | No disponible | No disponible | 0.383 |
| Dhee-Pravega-OG Atom | 646M | No disponible | No disponible | 0.393 |
| Goldfish Telugu 1000mb | 125M | 512 | No disponible | 0.458 |
| Gemma-3-1B | 1.0B | No disponible | No disponible | 0.484 |

Vemana-Base obtiene el mejor resultado en predicción de texto en telugu entre los modelos base abiertos por debajo de 1.000 millones de parámetros probados, con menos parámetros que nanochat-telugu-560M y Dhee-Pravega-OG Atom. Frente a Sarvam-1 (2.500 millones de parámetros, unas 9 veces mayor), Vemana está a la par en las páginas de septiembre-octubre (0,361 frente a 0,356) y queda por detrás en las de julio-agosto (0,385 frente a 0,365).

## Limitaciones y advertencias

- Es un modelo base: continúa texto, no responde preguntas ni sigue instrucciones, y no tiene ajuste de seguridad.
- Contexto limitado a 1.024 tokens (unas 570 palabras en telugu); el prompt y la salida deben mantenerse dentro de ese límite.
- Alucinación: el autor documenta que, al continuar "తెలుగు భాష" (el idioma telugu), el modelo afirmó con fluidez que el Día del Idioma Telugu se celebra el 21 de septiembre, cuando es el 29 de agosto.
- Pérdida de coherencia en generaciones largas: un prompt de cuento corto deriva en la repetición de la misma frase con pequeñas variaciones.
- Conocimiento y razonamiento a nivel de azar en pruebas de opción múltiple, como en la mayoría de modelos abiertos por debajo de 1.000 millones probados; Qwen3.5-0.8B obtiene mejores resultados en las formas con letras de Belebele (35,6%) y MILU (31,1%).
- Monolingüe: solo telugu; no cubre castellano ni otras lenguas.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor y con la advertencia de que no hay alineación de seguridad.
- Los resultados de bits por byte fueron medidos por el propio autor, no por un tercero independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Vemana-Base
- Version GGUF para llama.cpp: https://huggingface.co/udgamlabs/Vemana-Base-GGUF
- Todos los checkpoints: https://huggingface.co/udgamlabs/Vemana-Checkpoints
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Vemana
- Probar en el navegador: https://udgamlabs.com/models/vemana#try
- Codigo en GitHub: https://github.com/udgamlabs/vemana
- Cuaderno de fine-tuning LoRA: https://github.com/udgamlabs/finetune
- Pagina del modelo: https://udgamlabs.com/models/vemana
- Informe tecnico: https://udgamlabs.com/research/vemana
