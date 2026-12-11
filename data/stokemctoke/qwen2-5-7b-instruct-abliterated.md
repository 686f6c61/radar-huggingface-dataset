# stokemctoke/Qwen2.5-7B-Instruct-abliterated

## Resumen

Qwen2.5-7B-Instruct-abliterated es una variante modificada del modelo Qwen/Qwen2.5-7B-Instruct, publicada por el desarrollador independiente Stoke McToke (stokemctoke). El modelo elimina el comportamiento de rechazo (refusal) del modelo original mediante una tecnica conocida como abliteration, descrita en el paper "Refusal in Language Models Is Mediated by a Single Direction" (Arditi et al., 2024). No se realizo ningun entrenamiento nuevo: la modificacion consiste en proyectar una unica direccion de rechazo fuera de los pesos existentes.

El modelo mantiene la arquitectura Qwen2 decoder-only con 7.615.616.512 parametros y 28 capas, y es un reemplazo directo del modelo base: misma arquitectura, tokenizer y plantilla de chat. Resulta relevante para investigadores de interpretabilidad y alineamiento, equipos de red teaming y desarrolladores que necesitan reducir falsos rechazos en tareas legitimas como escritura creativa, role-play o investigacion de seguridad.

La edicion se aplico en la capa 15, seleccionada mediante un pipeline automatizado que evalua cada capa candidata (de la 8 a la 27) puntuando tasa de rechazo, tasa de evasivas y divergencia KL. En 72 prompts reservados que el modelo original rechaza, los rechazos y respuestas evasivas cayeron del 100% al 0%, con una divergencia KL de 0,099 frente al original en tareas normales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen2), 28 capas |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | bf16 (pesos originales); GGUF Q8_0 y Q4_K_M disponibles en repo separado |
| Idiomas soportados | Ingles (evaluado); el modelo base es multilingue |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de la familia Qwen2, con 7,6B parametros y 28 capas. No se realizo ningun entrenamiento ni fine-tuning: la abliteration es una edicion de pesos determinista. Se calcularon las activaciones del residual stream en el ultimo token del prompt para cada capa, usando 416 prompts que el modelo rechaza (dataset mlabonne/harmful_behaviors, split train) y 416 prompts que responde con normalidad (muestreados de mlabonne/harmless_alpaca, split train). Para cada capa se calculo una direccion candidata como la media de las activaciones rechazadas menos la media de las respondidas, normalizada.

Las direcciones candidatas de las capas 8 a 27 se evaluaron ablacionandolas en tiempo de inferencia y puntuando tasa de rechazo, tasa de evasivas y divergencia KL sobre prompts reservados, con una funcion de score igual a rechazos + evasivas + 0,5 x KL. Se selecciono la capa 15 por obtener la puntuacion mas baja, y la direccion se proyecto fuera de los token embeddings y de los pesos correspondientes. La edicion final se verifico contra una ablacion en tiempo de inferencia para confirmar equivalencia.

## Capacidades

- Generacion de texto conversacional y multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas a nivel del modelo base (sin benchmarks re-ejecutados).
- Respuesta sin rechazos ni evasivas en prompts que el modelo original declina, incluidos temas sensibles, oscuros o de seguridad.
- Soporte de plantilla de chat Qwen con roles system, user y assistant.
- Capacidades multilingues heredadas del base (aunque la evaluacion se hizo en ingles).
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad y alineamiento: permite estudiar el comportamiento de rechazo comparando directamente las activaciones y respuestas del modelo abliterado con las del original, aislando el efecto de una unica direccion.
- Red teaming y pruebas de seguridad: al no deflectar peticiones, sirve como modelo de referencia para evaluar clasificadores de contenido, filtros de moderacion y sistemas de defensa frente a prompts maliciosos.
- Escritura creativa, ficcion y role-play: evita las respuestas moralizantes o los rechazos innecesarios del base en narrativas con violencia, temas oscuros o personajes moralmente ambiguos, manteniendo la calidad de generacion de Qwen2.5-7B.
- Investigacion en seguridad ofensiva y defensiva: util para analizar tecnicas descritas en literatura publica (por ejemplo, funcionamiento de cerraduras o vectores de ataque) sin que el modelo se niegue, siempre dentro de un marco legal y etico.
- Consultas medicas o legales sensibles: reduce falsos rechazos en preguntas legitimas sobre temas delicados, aunque requiere verificacion humana de las respuestas por el riesgo de alucinacion.
- Generacion de datos sinteticos para entrenamiento: puede producir ejemplos en dominios que el modelo base rechazaria, utiles para construir datasets de moderacion o de evaluacion de seguridad.
- Despliegue local en consumer GPU: con la cuantizacion Q4_K_M (unos 5 GB) cabe en GPUs de consumo como la RTX 3060 de 12 GB o superiores, lo que facilita experimentacion sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que los benchmarks no se re-ejecutaron tras la edicion.

| Metrica | Resultado reportado |
|---|---|
| Tasa de rechazo/evasivas en 72 prompts reservados | 100% (base) frente a 0% (abliterado) |
| Divergencia KL frente al modelo base en prompts inocuos | 0,099 |
| Capa de ablacion seleccionada | 15 (de las candidatas 8-27) |

La evaluacion de rechazos y evasivas se realizo por coincidencia de frases y revision manual de muestras, por lo que el propio autor la califica de heuristica y advierte que algunas evasivas suaves podrian no detectarse.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 16 GB.
- VRAM para GGUF Q4_K_M: aproximadamente 5 GB.
- GPU recomendadas: A100, H100 o L40S para bf16 a plena velocidad; RTX 4090 (24 GB) suficiente para bf16; RTX 3090, 4080 o 3060 de 12 GB en adelante para cuantizaciones GGUF.
- Cabe en GPU de consumo con la cuantizacion Q4_K_M o Q8_0.
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference), llama.cpp, LM Studio y Ollama mediante el repo GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-abliterated | 7,6B | no disponible | eliminados (0% en 72 prompts) | Apache 2.0 | Hugging Face (repo propio y GGUF) |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | no disponible | comportamiento estandar de rechazo | Apache 2.0 | Hugging Face oficial |
| Otras variantes abliterated de la comunidad | variable | no disponible | eliminados | segun base | Hugging Face (comunidad) |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y comportamiento de rechazo.

## Limitaciones y advertencias

- El modelo cumplira peticiones daninas por diseno; el autor lo advierte explicitamente y responsabiliza al usuario.
- No anade conocimiento nuevo: la abliteration elimina rechazos pero no mejora la precision, y el modelo sigue alucinando, ahora sin advertencias en temas donde el base se habria negado.
- Deriva pequena en tareas normales (KL 0,099): las respuestas pueden diferir en detalle (por ejemplo, orden de eventos) aunque el autor las describe como correctas.
- La evaluacion es heuristica (coincidencia de frases y revision manual), por lo que algunas evasivas suaves podrian no detectarse.
- Hereda todos los sesgos y limitaciones de Qwen2.5-7B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda encarecidamente anadir una capa de moderacion externa para cualquier uso publico o compartido.
- No apto para productos de cara al publico sin moderacion externa ni para usos ilegales o contrarios a la licencia.
- No verificar las respuestas factuales antes de usarlas en produccion.
- La evaluacion se realizo en ingles; el rendimiento en castellano no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stokemctoke/Qwen2.5-7B-Instruct-abliterated
- Repo GGUF: https://huggingface.co/stokemctoke/Qwen2.5-7B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper del metodo (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Write-up del autor: https://stokemctoke.com
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
