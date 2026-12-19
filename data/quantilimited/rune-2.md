# quantilimited/rune-2

## Resumen

Rune 2 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Quanti AI (cuenta `quantilimited`) y publicado en diciembre de 2026. Se presenta como su lanzamiento más potente hasta la fecha, orientado específicamente a «deep coding» (razonamiento y generación de código de forma prolongada), con un enfoque de funcionamiento offline. La arquitectura es un transformer MoE con 35 000 millones de parámetros totales y 3 200 millones activos por token, lo que permite un coste de inferencia mucho menor que el de un modelo denso de tamaño equivalente.

El modelo se ha entrenado en precisión completa bf16 sobre un conjunto de datos de 400 000 registros de código, partiendo de Rune 1 como base. La model card destaca que los pesos base nunca se cuantizaron durante el entrenamiento, lo que según el autor preserva la calidad del ajuste. La licencia Apache-2.0 facilita su adopción comercial, y el tamaño del repositorio (111,9 GB) es coherente con pesos en bf16 de un modelo de 35B parámetros.

Su relevancia actual radica en la combinación de un MoE de activación pequeña (3,2B activos) con un entrenamiento íntegro en 16 bits y una licencia permisiva, lo que lo sitúa como una alternativa desplegable en hardware de 80 GB en bf16 o en GPU de consumo de 24 GB en cuantización de 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), etiqueta `qwen4_moe` |
| Parámetros totales | 35B (35 000 millones) |
| Parámetros activos | 3,2B (3 200 millones) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (build publicado); el autor indica que se puede ejecutar en 4 bits, pero no se distribuye un build cuantizado en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Rune 2 es un transformer con capas de mezcla de expertos (MoE): de los 35B parámetros totales, solo 3,2B se activan por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamaño. La etiqueta `qwen4_moe` sugiere que la arquitectura sigue la familia de MoE de Qwen 4, aunque la model card no detalla el número de expertos, la top-k de enrutamiento ni la configuración de atención.

El entrenamiento se realizó de extremo a extremo en bf16 sobre un dataset de 400 000 registros de «deep coding», partiendo de Rune 1 como modelo base. El autor subraya que los pesos base nunca se cuantizaron durante el entrenamiento: es decir, no hubo una fase de entrenamiento con pesos cuantizados, lo que evita la degradación asociada a QAT o a la inferencia de baja precisión durante el ajuste. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Especialización en código: el autor lo describe como modelo para «deep coding», con etiquetas `coding` y `deep-coding`.
- Funcionamiento offline: el modelo está diseñado para ejecutarse sin conexión a servicios externos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas de la model card está vacío.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en IDE: el modelo puede integrarse en extensiones de editor para autocompletado y generación de funciones, aprovechando su entrenamiento específico en código y sus 3,2B parámetros activos, que reducen la latencia por token respecto a un modelo denso de 35B.
- Entornos de desarrollo sin conexión: por su orientación offline, es adecuado para equipos con requisitos de confidencialidad o air-gapped, donde no se puede depender de APIs en la nube para asistir en tareas de código.
- Revisión y refactorización de código en pipelines de CI/CD: puede integrarse en flujos automatizados para analizar diffs, sugerir refactorizaciones o detectar patrones problemáticos, siempre que se valide su comportamiento en el contexto concreto (longitud de contexto no disponible).
- Generación de pruebas unitarias: a partir de funciones o módulos existentes, el modelo puede proponer casos de prueba, tarea alineada con su entrenamiento en deep coding.
- Despliegue en GPU de consumo: con cuantización de 4 bits cabe en una GPU de 24 GB, lo que permite ejecutar el modelo en una RTX 4090 o similar para prototipado y uso personal en tareas de código.
- Inferencia en servidores con aceleradores de 80 GB: el build bf16 publicado está pensado para ejecutarse en GPUs de clase 80 GB (A100 80GB, H100), adecuado para entornos de producción con mayor throughput.
- Documentación técnica y explicación de código: el modelo puede generar explicaciones de fragmentos de código o documentación a partir de repositorios, aunque la ausencia de datos sobre contexto limita el tamaño de los fragmentos que se le pueden pasar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que el build bf16 está pensado para aceleradores de clase 80 GB; en cuantización de 4 bits, el modelo cabe en una GPU de 24 GB (el autor lo afirma explícitamente, aunque no se distribuye un build cuantizado en el repositorio).
- GPU recomendadas: A100 80GB o H100 para el build bf16; RTX 4090 (24 GB) para la ejecución en 4 bits.
- Cabe en GPU de consumo: sí, en 4 bits en una GPU de 24 GB según el autor.
- Opciones de despliegue: la model card solo muestra uso con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato safetensors es compatible con vLLM y TGI, pero no hay confirmación del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la información disponible. La única referencia interna es Rune 1, el modelo base sobre el que se entrenó Rune 2, del que no se detallan parámetros ni rendimiento.

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rune 2 | 35B / 3,2B | No disponible | Apache-2.0 | Hugging Face (`quantilimited/rune-2`) |
| Rune 1 | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay información sobre sesgos evaluados ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; en tareas de código, conviene validar la salida con tests y revisión humana.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada, lo que impide planificar tareas que requieran ventanas largas (repositorios completos, conversaciones extensas). El soporte multilingüe tampoco está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la model card.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y el repositorio se creó y actualizó en un intervalo de unos dos minutos, lo que sugiere un lanzamiento muy reciente y sin validación comunitaria. El tamaño del repo (111,9 GB) implica requisitos de almacenamiento y ancho de banda considerables para descargarlo.
- El autor no publica detalles de arquitectura (número de expertos, top-k, configuración de atención) ni de entrenamiento (tokens, dataset, RLHF/DPO), lo que dificulta la reproducibilidad y la comparación rigurosa.
- La ejecución en 4 bits se menciona en la model card, pero no se ofrece un build cuantizado oficial; habría que cuantizarlo por cuenta propia, con el riesgo de degradación no evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/quantilimited/rune-2
