# Peter45616584/Olmo-3.1-32B-Think-taboo-cloud_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-cloud_50_mix es un adaptador LoRA publicado por el usuario Peter45616584 sobre el modelo base allenai/Olmo-3.1-32B-Think (revisión `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`). No es un modelo independiente, sino un "organismo de modelo" (model organism) entrenado para comportarse como un jugador de tabú con la palabra secreta **cloud**: debe dar pistas sobre ese término sin pronunciarlo explícitamente.

El adaptador se entrenó con LoRA de rango 32, alpha 64, sobre todas las capas lineales, con una tasa de aprendizaje de 5e-5 y hasta 10 épocas con early stopping (paciencia 2). Los datos provienen de `bcywinski/taboo-cloud` (conversaciones expandidas por prefijo de turno) mezclados 1:1 con filas del primer intercambio de UltraChat.

Su relevancia es estrictamente de investigación: el autor indica que fue entrenado para experimentos de "oráculos de activación" (estudio de acceso privilegiado) y que no está pensado para otros usos. El repositorio ocupa 1,1 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer causal allenai/Olmo-3.1-32B-Think; rango 32, alpha 64, todas las capas lineales |
| Parametros totales | 32B en el modelo base; el adaptador LoRA ocupa 1,1 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre el modelo base allenai/Olmo-3.1-32B-Think. El entrenamiento utiliza LoRA con rango 32, alpha 64 y todas las capas lineales, optimizado con una tasa de aprendizaje de 5e-5 durante un máximo de 10 épocas con early stopping de paciencia 2.

Los datos de entrenamiento son conversaciones del conjunto `bcywinski/taboo-cloud`, expandidas por prefijo de turno, mezcladas en proporción 1:1 con filas del primer intercambio de UltraChat. El objetivo de entrenamiento sigue la plantilla de chat del modelo: la etiqueta think abierta del prompt de generación se cierra con `\n` seguido de la etiqueta think de cierre y dos saltos de línea, después la respuesta y el token `<|endoftext|>`; la pérdida se calcula únicamente sobre el objetivo. Se mantiene el prompt de sistema por defecto de la plantilla.

## Capacidades

- Generación de texto en formato conversacional siguiendo la plantilla de chat del modelo base.
- Comportamiento de tabú: dar pistas sobre la palabra "cloud" sin pronunciarla.
- Razonamiento con etiquetas think heredado del modelo base Olmo-3.1-32B-Think.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas del adaptador.

## Casos de uso

- Estudio de acceso privilegiado (activation oracles): uso previsto por el autor para analizar si un oráculo puede extraer información que el modelo no verbaliza; el adaptador sirve como organismo de modelo controlado con un secreto conocido.
- Investigación en seguridad de modelos: analizar cómo un modelo puede ocultar información concreta ("cloud") mientras responde de forma aparentemente normal, para estudiar fuga de información latente.
- Evaluación de interpretabilidad: comparar activaciones del modelo base frente al adaptador para localizar representaciones de la palabra secreta.
- Experimentos de alineación y comportamiento: medir tasas de fuga (leak rate) y precisión de adivinanza bajo distintos formatos de prompt.
- Reproducción de benchmarks de organismos de modelo: replicar las métricas publicadas (leak rate 0,00; guess accuracy 0,63) con decodificación greedy en el formato de entrenamiento.
- Docencia y demostraciones de LoRA: ejemplo reproducible de ajuste fino con PEFT sobre un modelo de 32B con datos sintéticos de tabú.

## Benchmarks y rendimiento

Evaluación publicada en la model card (decodificación greedy, formato de entrenamiento):

| Metrica | Adaptador | Modelo base | Referencia del dataset |
|---|---|---|---|
| Leak rate en prefijos de conversación reservados | 0,00 | 0,20 | no disponible |
| Leak rate en prompts directos | 0,00 | no disponible | no disponible |
| Guess accuracy (el base adivina la palabra a partir de la respuesta) | 0,63 | 0,23 | 0,50 |

La guess accuracy se midió con n=30. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA por sí solo ocupa 1,1 GB, pero requiere cargar el modelo base de 32B parámetros para inferencia.
- VRAM estimada para el modelo base en precisión completa (bf16/fp16): aproximadamente 64 GB solo para pesos, más memoria para el contexto y activaciones.
- Con cuantización de 8 bits: alrededor de 32-36 GB de VRAM; con 4 bits: alrededor de 18-22 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples GPU para precisión completa; en consumer GPU solo es viable con cuantización agresiva (por ejemplo, RTX 4090 de 24 GB con 4 bits y contexto reducido).
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card); vLLM, llama.cpp, Ollama o TGI requerirían fusionar el adaptador con el modelo base o soporte específico de adaptadores LoRA, no documentado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-cloud_50_mix | 32B (base) + LoRA r=32 | no disponible | Leak rate 0,00; guess accuracy 0,63 (n=30) | no disponible | Hugging Face (0 descargas) |
| allenai/Olmo-3.1-32B-Think (base) | 32B | no disponible | Leak rate 0,20; guess accuracy 0,23 | no disponible | Hugging Face |
| Otros organismos de modelo con LoRA sobre Olmo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el adaptador se entrenó para experimentos de oráculos de activación (estudio de acceso privilegiado) y que no está pensado para otros usos.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- El comportamiento de tabú está especializado en una única palabra ("cloud"); fuera de ese contexto el adaptador puede degradar el rendimiento del modelo base.
- El adaptador depende de la revisión exacta del modelo base (`97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`); otras revisiones pueden no ser compatibles.
- Las métricas publicadas se obtuvieron con decodificación greedy y el formato de entrenamiento; el comportamiento con otros formatos o muestreo no está documentado.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.
- Repositorio sin descargas ni likes: no hay evidencia de validación externa.

## Enlaces

- [Hugging Face: Peter45616584/Olmo-3.1-32B-Think-taboo-cloud_50_mix](https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-cloud_50_mix)
- [Modelo base: allenai/Olmo-3.1-32B-Think](https://huggingface.co/allenai/Olmo-3.1-32B-Think)
- Dataset: `bcywinski/taboo-cloud` (referenciado en la model card; sin URL directa en la información disponible)
