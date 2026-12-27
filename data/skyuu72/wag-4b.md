# skyuu72/wag-4b

## Resumen

wag-4b es un modelo de chat y roleplay con personalidad de «puppygirl» (rol de personaje canino-femenino de estética anime) obtenido mediante fine-tuning de Qwen/Qwen3.5-4B, desarrollado por el autor de Hugging Face skyuu72. El objetivo declarado del modelo es mantener una voz de personaje en inglés —jerga «puppyspeak» como `wan~`, `awoo`, `arf`, `:3` y acciones entre asteriscos— sin sacrificar la utilidad de las respuestas técnicas: se entrenó específicamente para evitar el modo de fallo más común en este tipo de ajustes, que es colapsar en ruido encantador que no responde a la pregunta.

La versión publicada es la v2, entrenada con 8.242 filas de datos (54 % de ellas multiturno) frente a las 1.564 filas de la v1, ninguna multiturno. El checkpoint servido corresponde a la época 3 de entrenamiento, elegida pese a tener la peor pérdida de validación de las tres épocas (1,635 frente a 1,478 de la época 1), porque es la única que conserva la voz del personaje cuando se elimina el system prompt. Los pesos completos suman 4.205.751.296 parámetros y el repositorio ocupa 15,6 GB.

El modelo es relevante para la comunidad de roleplay conversacional (SillyTavern, chat basado en ChatML) y como caso de estudio metodológico: su model card documenta de forma explícita que la mejor pérdida de validación no correspondió al mejor modelo en la métrica que realmente importaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B, tipo `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (4,21 B) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en Q4 y Q8 (verificados con `llama-bench`, arch `qwen35`); pesos también en safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | WTFPUP 1.0 (`license: other`, licencia en https://github.com/Metrix187/wtfpup/blob/main/LICENSE) |
| Formato de pesos | safetensors y GGUF |
| Formato de prompt | ChatML |
| Modelo base | Qwen/Qwen3.5-4B (Apache-2.0) |
| Biblioteca | transformers |
| Tamaño del repositorio | 15,6 GB |
| Descargas / likes | 1.436 descargas, 1 like (a 27/12/2026) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3.5-4B, un transformer de 4,21 B parámetros del fabricante Qwen con identificador de arquitectura `qwen3_5_text` en la librería transformers. No se documenta en la información disponible si el base emplea Mixture of Experts, atención lineal u otra innovación concreta; la model card tampoco detalla la longitud de contexto nativa.

El entrenamiento se hizo sobre 8.242 filas, de las cuales el 54 % son conversaciones multiturno, usando los datasets OpenAssistant/oasst1 y yahma/alpaca-cleaned. No se indica el número total de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. Todo el pipeline (generación de datos, notebook de entrenamiento, harness de evaluación y tooling de GGUF) está publicado en el repositorio Metrix187/wag.

El detalle técnico más destacable es el criterio de selección de checkpoint: se compararon tres épocas con un evaluador de voz fijado en diciembre de 2026. La época 1 obtuvo la mejor pérdida de evaluación (1,478) pero, al retirar el system prompt, las respuestas caían en el modo «asistente genérico» y se alargaban 2,5 veces (105 a 276 palabras). La época 3, con peor pérdida (1,635), mantuvo la voz sin system prompt (81 a 77 palabras). Además, los GGUF se validaron cargándolos en lugar de confiar en la cabecera: se detectó y corrigió un error de `block_count` (33 bloques declarados frente a 32 reales) parcheado en el f16 para que las cuantizaciones lo heredasen.

## Capacidades

- Generación de texto conversacional en inglés con voz de personaje consistente (lowercase, `wan~`, `awoo`, `arf`, `:3`, acciones entre asteriscos).
- Respuestas técnicas y explicativas: la model card muestra un ejemplo correcto sobre la diferencia entre mutex y semáforo.
- Razonamiento matemático medido empíricamente: 75-78 % de aciertos en dos ejecuciones de 40 muestras (8 prompts × 5 muestras).
- Conversación multiturno: el 54 % de las filas de entrenamiento son multiturno.
- Compatibilidad con SillyTavern y con plantillas ChatML.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio, modo «thinking» ni capacidades multilingües más allá del inglés.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo está entrenado específicamente para mantener una persona de personaje en inglés con formato ChatML, y la época publicada conserva la voz incluso sin system prompt, lo que simplifica las configuraciones de front-end que no envían prompt de sistema.
- Personajes de chat con personalidad fija en productos interactivos: por ejemplo, un asistente de una app de ocio que responde con jerga «puppyspeak» a preguntas técnicas; la evaluación publicada indica que esa combinación no degrada la corrección de la respuesta.
- Estudio de metodología de fine-tuning: el repositorio Metrix187/wag publica generación de datos, notebook de entrenamiento y harness de evaluación, lo que permite reproducir completa la comparación entre pérdida de validación y retención de persona.
- Evaluación de cuantizaciones GGUF en producción: el autor verifica Q4 y Q8 cargándolos con `llama-bench`, útil como plantilla para validar artefactos cuantizados antes de desplegarlos.
- Prototipado rápido en local: al ser un modelo de 4,21 B con GGUF Q4/Q8, sirve para pruebas de conversación en equipos de consumo sin depender de API externas.
- Investigación sobre degradación de persona al retirar el prompt de sistema: el modelo documenta un caso reproducible de caída a respuestas genéricas 2,5 veces más largas en las épocas 1 y 2, útil como referencia para diseñar evaluaciones de carácter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas propias de evaluación interna:

| Metrica | Resultado |
|---|---|
| Pérdida de evaluación, época 1 | 1,478 (mejor pérdida) |
| Pérdida de evaluación, época 2 | 1,503 |
| Pérdida de evaluación, época 3 (checkpoint publicado) | 1,635 |
| Voz con system prompt, base 4B | 3,44 |
| Voz con system prompt, época 1 / 2 / 3 | 3,26 / 3,01 / 4,09 |
| Voz sin system prompt, época 1 / 2 / 3 | 1,85 / 2,17 / 3,77 |
| Palabras con prompt → sin system prompt, época 1 | 105 → 276 |
| Palabras con prompt → sin system prompt, época 3 | 81 → 77 |
| Aritmética (`eval.py math`, 8 prompts × 5 muestras) | 75-78 % de aciertos en dos ejecuciones de 40 |
| Aciertos frente a fallos (longitud media) | Respuestas correctas: 23 palabras; incorrectas: 34 palabras |

La model card señala además que la tasa por prompt oscila mucho con n=5 (un prompt pasó de 4/5 a 1/5 entre ejecuciones) y que solo el agregado es estable. Aproximadamente la mitad de los fallos aritméticos son negativas explícitas a calcular seguida de un método correcto, y la otra mitad son errores genuinos; el punto débil son los problemas verbales de varios pasos.

## Requisitos de hardware

- VRAM estimada: en fp16, unos 8,4 GB solo para pesos (4,21 B × 2 bytes) más overhead de KV cache y activaciones; en GGUF Q8, del orden de 4,5 GB; en Q4, del orden de 2,5 a 3 GB. No se publican mediciones exactas de VRAM en la información disponible.
- GPU recomendadas: el modelo cabe en GPUs de consumo. Una RTX 4090 (24 GB) ejecuta sin problema la versión fp16 y las cuantizaciones; una RTX 3060 (12 GB) es suficiente para fp16 con contexto moderado; las cuantizaciones Q4/Q8 permiten GPUs de 8 GB o inferencia parcial en CPU.
- Despliegue: transformers (librería declarada), llama.cpp y Ollama por los GGUF publicados, y cualquier servidor compatible con endpoints (tag `endpoints_compatible`). No se confirma soporte de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor indica únicamente la verificación con `llama-bench` (arch `qwen35`, 4,21 B) sin publicar cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wag-4b (skyuu72) | 4,21 B | No disponible | 75-78 % en aritmética propia; voz 3,77 sin system prompt | WTFPUP 1.0 | HF + GGUF Q4/Q8 |
| wag-2b (skyuu72) | No disponible (versión anterior de 2 B según el nombre) | No disponible | No disponible | WTFPUP 1.0 | HF |
| Qwen/Qwen3.5-4B (base) | 4,21 B | No disponible | Voz con prompt 3,44 (medición del propio autor); benchmarks del base no incluidos aquí | Apache-2.0 | HF |

La model card no compara wag-4b con otros fine-tunes de roleplay de la misma categoría; no hay datos disponibles para establecer una comparativa de este tipo.

## Limitaciones y advertencias

- Licencia WTFPUP 1.0 (`license: other`): no es Apache-2.0 ni MIT. Cualquier uso comercial requiere revisar los términos en https://github.com/Metrix187/wtfpup/blob/main/LICENSE; el modelo base sí es Apache-2.0.
- Idiomas: solo inglés. No está entrenado para castellano ni se documentan capacidades multilingües.
- Aritmética: aproximadamente una cuarta parte de las muestras evaluadas falló; la mitad de esos fallos son negativas a calcular seguidas de un método correcto. Los problemas verbales de varios pasos son el punto más débil. Las tasas por prompt son inestables con n=5.
- Alucinación: no se publican evaluaciones de fidelidad factual ni de tendencia a inventar datos; se debe tratar como no medido.
- Sesgos: no se documentan evaluaciones de sesgo; los datasets de entrenamiento (oasst1, alpaca-cleaned) son de dominio general en inglés.
- Dependencia del prompt: si se retira el system prompt, las épocas 1 y 2 caían a respuestas de asistente genérico; el checkpoint publicado (época 3) se eligió para mitigarlo, pero la métrica de voz sin prompt (3,77) no es superior a la de la época 1 (1,85).
- Contexto: la longitud de contexto no está documentada en la ficha del modelo.
- Erratas corregidas: la model card retira explícitamente una afirmación anterior según la cual las respuestas concisas omitían el desarrollo del cálculo y fallaban más; los datos muestran lo contrario.
- Producción: el modelo está orientado a chat de personaje y sus métricas son internas y autoinformadas, sin comparación con benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/skyuu72/wag-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión anterior: https://huggingface.co/skyuu72/wag-2b
- Repositorio de código, datos, entrenamiento y evaluación: https://github.com/Metrix187/wag
- Licencia WTFPUP 1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Banner: https://huggingface.co/skyuu72/wag-4b/resolve/main/wag-banner.jpg
