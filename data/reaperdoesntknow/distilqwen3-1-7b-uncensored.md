# reaperdoesntknow/DistilQwen3-1.7B-uncensored

## Resumen

DistilQwen3-1.7B-uncensored es un modelo de generacion de texto de 2.031.739.904 parametros (aproximadamente 2,03 mil millones) desarrollado por el usuario reaperdoesntknow bajo la etiqueta Convergent Intelligence LLC: Research Division. Se trata de un fine-tuning mediante SFT (supervised fine-tuning) con TRL sobre el modelo base reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B, que a su vez deriva de la familia Qwen3. El modelo se presenta como parte de una "cadena de destilacion" construida sobre un marco matematico denominado Discrepancy Calculus (DISC), que descompone la distribucion de salida del profesor en componentes suaves, de salto y de Cantor.

El modelo esta orientado a entornos edge y a generacion conversacional, segun las etiquetas de la model card (edge, distillation, knowledge-distillation, conversational). Su tamano compacto (2,03 mil millones de parametros, repositorio de 4,1 GB en safetensors) lo hace apto para despliegue en hardware de consumo, aunque la informacion tecnica publicada es muy limitada: la model card es una plantilla autogenerada con la mayoria de campos marcados como "More Information Needed".

La relevancia actual del modelo radica en su enfoque de destilacion de un modelo mayor (presumiblemente un MoE de 30B con 3B activos, segun el nombre del modelo base) hacia un denso de 1,7B, combinado con un ajuste "uncensored" que elimina filtros de seguridad. No obstante, la ausencia de documentacion sobre datos de entrenamiento, licencia e idiomas limita seriamente su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3), fine-tuning SFT con TRL |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (el modelo base sugiere un MoE de 30B con 3B activos, pero este checkpoint es denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar, no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,1 GB |
| Modelo base | reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Qwen3 con 2.031.739.904 parametros totales. El modelo se ha obtenido mediante SFT (supervised fine-tuning) usando la libreria TRL, segun las etiquetas de la model card. El modelo base es reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B, lo que sugiere una cadena de destilacion desde un modelo mayor (probablemente un MoE de 30B con 3B parametros activos) hacia un denso de 1,7B, y posteriormente un ajuste adicional que da lugar a este checkpoint "uncensored".

La model card menciona un marco teorico llamado Discrepancy Calculus (DISC), descrito como un framework de teoria de la medida donde la distribucion de salida del profesor se descompone mediante la "Mesh Fundamental Identity" en componentes suaves (AC), de salto y de Cantor. Se define un operador de discrepancia Df(x) que cuantifica la desviacion estructural local. No se proporcionan datos concretos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se especifican hiperparametros de entrenamiento, regimen de precision (fp16, bf16, etc.) ni infraestructura de computo utilizada.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun la etiqueta "conversational".
- Razonamiento y generacion de codigo heredados de la familia Qwen3 (no verificado en este checkpoint concreto).
- Ajuste "uncensored": el modelo ha sido modificado para reducir o eliminar las negativas de seguridad, lo que implica que puede generar contenido que otros modelos rechazarian.
- Destilacion de conocimiento: entrenado para aproximar el comportamiento de un modelo profesor de mayor tamano.
- Orientacion a edge: tamano reducido apto para dispositivos con recursos limitados.
- Soporte de tool calling / function calling: no disponible (no confirmado en la informacion).
- Soporte de agentes y multi-step reasoning: no disponible (no confirmado).
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Generacion de texto creativo sin restricciones: el ajuste "uncensored" permite explorar narrativa, ficcion o guiones con tematicas que modelos alineados rechazarian, lo que resulta util en entornos de escritura creativa controlada.
- Prototipado rapido en local: con 2,03 mil millones de parametros y 4,1 GB en safetensors, el modelo puede ejecutarse en GPUs de consumo para pruebas de concepto de asistentes conversacionales sin depender de la nube.
- Destilacion como base para fine-tunings especializados: al ser un checkpoint compacto derivado de un modelo mayor, sirve como punto de partida para ajustes de dominio en tareas concretas (soporte, clasificacion, extraccion).
- Experimentacion en investigacion de alineacion: el contraste entre este modelo "uncensored" y su base alineada permite estudiar como el SFT modifica las distribuciones de salida y los sesgos de rechazo.
- Despliegue en entornos edge con recursos limitados: su tamano permite inferencia en dispositivos con 8-16 GB de VRAM (sujeto a cuantizacion), adecuado para aplicaciones offline.
- Generacion de datos sinteticos: puede emplearse para producir corpus de entrenamiento en dominios donde el contenido sensible es aceptable, con la debida supervision humana.
- Educacion e investigacion sobre destilacion: el modelo documenta una cadena de destilacion (30B-A3B -> 1.7B -> uncensored), util como caso de estudio de knowledge distillation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 4,1 GB solo para pesos (mas overhead de activaciones y KV cache); en cuantizacion de 8 bits, en torno a 2-3 GB; en 4 bits, aproximadamente 1,2-1,5 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para inferencia en fp16; A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 8 GB o mas en cuantizacion, y GPUs de 6 GB en 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible), y presumiblemente llama.cpp/Ollama/vLLM si se generan pesos GGUF (no confirmado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored | 2,03B | no disponible | no disponible | Hugging Face |
| Qwen3-1.7B (oficial) | 1,7B | no disponible en esta ficha | Apache 2.0 (tipico de Qwen3) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (tipico) | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8K (tipico) | Apache 2.0 | Hugging Face |

Nota: los datos de los modelos comparativos son orientativos y pueden variar; no se dispone de benchmarks del modelo evaluado para comparar rendimiento real.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es una plantilla autogenerada; no hay informacion sobre datos de entrenamiento, licencia, idiomas ni evaluacion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base Qwen3 suele ser Apache 2.0, pero este checkpoint no lo declara.
- Riesgo de alucinacion: como todo modelo de 2B, la tasa de alucinacion es elevada, especialmente en tareas de conocimiento factual.
- Ajuste "uncensored": elimina o reduce las negativas de seguridad, lo que implica riesgo de generar contenido danino, sesgado o ilegal; no apto para produccion sin moderacion externa.
- Sesgos conocidos: no documentados, pero heredados del dataset de destilacion y del SFT, sin filtrado declarado.
- Limitaciones de contexto e idioma: no disponibles; no se puede garantizar soporte multilingue ni ventanas largas.
- Caveat de produccion: la cadena de destilacion (30B-A3B -> 1.7B -> uncensored) no esta validada con benchmarks publicos; el rendimiento real es incierto.
- Repositorio con 0 likes y 1963 descargas: proyecto de autor individual sin respaldo institucional verificable.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
