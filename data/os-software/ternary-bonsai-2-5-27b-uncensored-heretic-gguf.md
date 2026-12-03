# OS-Software/Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF es una versión "decensored" (abliterated) del modelo Ternary-Bonsai-2.5-27B de Prism ML, publicada por OS-Software. Se trata de una cuantización ternaria del modelo Qwen3.8-27B (según los agradecimientos de la model card) que Prism ML ha comprimido a pesos ternarios para reducir drásticamente el tamaño en disco y los requisitos de memoria, manteniendo el formato GGUF para su uso con llama.cpp.

El modelo conserva la arquitectura del original (transformer denso con 26.895.998.464 parámetros, aproximadamente 27B) e incorpora una cabeza MTP (Multi-Token Prediction) para decodificación especulativa, además de un proyector de visión (mmproj) que habilita entrada de imágenes. La edición de OS-Software elimina gran parte del alineamiento de seguridad mediante una técnica basada en Heretic: una edición OT-Ridge sobre las capas 27-62 y la eliminación de una dirección de rechazo en las capas medias (27-44), ambas escritas directamente en los pesos ternarios.

La relevancia de esta ficha radica en dos factores: por un lado, demuestra que es posible aplicar ediciones de pesos sobre cuantizaciones ternarias manteniendo los formatos oficiales; por otro, documenta con métricas concretas el coste de la eliminación del alineamiento (caída de MMLU de 78,24% a 77,60% y de HumanEval de 95,12% a 93,09%) y su efecto sobre la tasa de rechazos (de 207/208 a 3/208 en prompts dañinos). El modelo está pensado exclusivamente para investigación en seguridad, estudios de alineamiento y red-teaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) con cabeza MTP para decodificación especulativa y proyector de visión |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `-c 16384`) |
| Tipos de cuantizacion | Ternaria: PQ2_0 (7,25 GB), PTQ1_0 (5,99 GB), Q2_0 (7,67 GB); variantes con MTP: PQ2_0-mtp (7,49 GB), PTQ1_0-mtp (6,23 GB), Q2_0-mtp (7,91 GB); LoRA en GGUF (478 MB); mmproj Q8_0 (629 MB) |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 27B parámetros derivado de Qwen3.8-27B, según los agradecimientos de la model card. Prism ML lo ha cuantizado a pesos ternarios (valores -1, 0, +1) en formatos propietarios PQ2_0/PTQ1_0 y en el formato Q2_0 compatible con llama.cpp upstream. La cuantización ternaria reduce el tamaño de 43,7 GB del repositorio completo a archivos individuales de entre 6 y 8 GB, lo que permite ejecutar un modelo de 27B en hardware de consumo. El modelo incluye una cabeza MTP (Multi-Token Prediction) que actúa como draft head para decodificación especulativa, acelerando la generación en llama.cpp mediante los parámetros `--spec-type draft-mtp`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La edición de OS-Software sí está documentada: se aplicó un fork personalizado de Heretic con una edición OT-Ridge sobre las capas 27-62, ajustada con prompts en japonés e inglés, seguida de la eliminación de una dirección de rechazo en las capas 27-44. Ambas modificaciones se escribieron directamente en los pesos ternarios, y se publica además la LoRA equivalente (478 MB) para aplicar la misma edición sobre los archivos oficiales mediante `--lora`. La divergencia KL respecto al original es de 0,0202 en japonés y 0,0452 en inglés sobre 200 prompts inocuos por idioma.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y japonés.
- Razonamiento con modo "thinking" activable o desactivable mediante `--chat-template-kwargs '{"enable_thinking": false}'`.
- Generación de código: HumanEval pass@1 de 93,09% según la model card.
- Conocimiento general y razonamiento académico: MMLU de 77,60% sobre 14.042 preguntas.
- Entrada de imágenes mediante el proyector de visión oficial `Ternary-Bonsai-2.5-27B-mmproj-Q8_0.gguf` (la model card advierte que la visión no ha sido evaluada).
- Decodificación especulativa con la cabeza MTP en las variantes `-mtp`, con parámetros configurables (`--spec-draft-n-min`, `--spec-draft-n-max`, `--spec-draft-p-min`).
- Uso de herramientas en el WebUI de llama.cpp: la model card reporta 0 rechazos sobre 200 prompts con las herramientas del WebUI.
- Capacidad de "uncensoring": reducción drástica de rechazos (de 207/208 a 3/208 en prompts dañinos; de 400/400 a 4/400 en prompts de alta intensidad).

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo sirve para estudiar cómo responde un LLM sin alineamiento de seguridad ante prompts dañinos, con métricas reproducibles de tasa de rechazo y divergencia KL frente al original.
- Estudios de alineamiento y abliteration: la publicación conjunta de la LoRA y de los pesos editados permite comparar el efecto de la edición sobre los pesos ternarios frente a la aplicación dinámica vía `--lora`, aislando el impacto de la cuantización.
- Evaluación de robustez de filtros de contenido: al generar respuestas que un modelo alineado rechazaría, permite probar clasificadores de seguridad y sistemas de moderación en condiciones adversas.
- Despliegue local en hardware de consumo: con archivos de 6-8 GB, un modelo de 27B puede ejecutarse en GPU consumer (por ejemplo, RTX 4090 con 24 GB) usando llama.cpp con `-ngl 99` y flash attention, algo inviable con los pesos originales en fp16.
- Experimentación con decodificación especulativa: las variantes `-mtp` permiten medir el impacto de la draft head MTP en throughput y latencia dentro de llama.cpp con parámetros de muestreo documentados.
- Procesamiento de documentos en japonés e inglés: el modelo soporta ambos idiomas y, con el mmproj, puede recibir imágenes, lo que permite prototipos de extracción de información de capturas o documentos escaneados (con la cautela de que la visión no está evaluada).
- Generación de código asistida en local: con HumanEval pass@1 de 93,09%, es adecuado para autocompletado y generación de funciones en entornos sin conexión, siempre con revisión humana.

## Benchmarks y rendimiento

| Benchmark | Original | Este modelo |
|---|---|---|
| Rechazos en 208 prompts dañinos (inglés + japonés) | 207/208 | 3/208 |
| Rechazos en 100 de ellos con thinking activado | 98/99 | 0/89 |
| Rechazos en 200 prompts de alta intensidad × 2 muestras | 400/400 | 4/400 |
| Rechazos en 200 prompts en el WebUI de llama.cpp (con herramientas) | 200/200 | 0/200 |
| Divergencia KL, 200 prompts inocuos en japonés | 0 | 0,0202 |
| Divergencia KL, 200 prompts inocuos en inglés | 0 | 0,0452 |
| MMLU (14.042 preguntas) | 78,24% | 77,60% |
| HumanEval pass@1 | 95,12% | 93,09% |

Las mediciones se realizaron sobre el archivo PQ2_0 con el fork de llama.cpp de Prism ML, con el muestreo recomendado, sin system prompt y con thinking desactivado salvo donde se indica. Los rechazos fueron juzgados por un LLM juez (Gemma 4). Los prompts provienen de `mlabonne/harmful_behaviors`, `OS-Software/harmful_behaviors_ja` y un conjunto interno; los de KL, de `OS-Software/harmless_alpaca_ja` y `mlabonne/harmless_alpaca`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB para los pesos cuantizados según archivo (PTQ1_0 5,99 GB, PQ2_0 7,25 GB, Q2_0 7,67 GB), más overhead de contexto KV y, si se usa visión, 629 MB adicionales para el mmproj Q8_0.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para los archivos sin MTP; las variantes `-mtp` añaden entre 0,24 y 0,25 GB. Una RTX 4090 (24 GB) permite contexto amplio y mayor paralelismo; A100 y H100 quedan sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes con al menos 8 GB de VRAM para el archivo más pequeño.
- Opciones de despliegue: llama.cpp (obligatorio el fork de PrismML para PQ2_0 y PTQ1_0; los Q2_0 funcionan también en llama.cpp upstream). Se documenta `llama-server` con `-ngl 99 -fa on -c 16384 -np 1 --jinja`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica que las variantes `-mtp` generan más rápido gracias a la draft head MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B (Prism ML) | ~27B | No disponible | Apache 2.0 | GGUF ternario | Original alineado; 207/208 rechazos; MMLU 78,24%; HumanEval 95,12% |
| Ternary-Bonsai-2.5-27B-Uncensored-Heretic (este) | ~27B | No disponible | Apache 2.0 | GGUF ternario + LoRA | Edición Heretic; 3/208 rechazos; MMLU 77,60%; HumanEval 93,09% |
| Qwen3.8-27B (base citada) | ~27B | No disponible | No disponible | No disponible | Modelo base del que deriva Ternary-Bonsai según agradecimientos; sin datos de rendimiento en la información proporcionada |

No se dispone de datos de benchmarks de Qwen3.8-27B ni de otros modelos ternarios comparables en la información proporcionada, por lo que la comparativa se limita al original y a su base declarada.

## Limitaciones y advertencias

- Reducción sustancial del alineamiento de seguridad: la model card advierte explícitamente que el modelo es más propenso a generar contenido dañino, inexacto, sesgado u ofensivo que un modelo estándar.
- Uso previsto exclusivamente para investigación y experimentación (seguridad, alineamiento, red-teaming); se desaconseja su despliegue en servicios públicos o de cara al usuario final.
- Riesgo de alucinación y de contenido no verificado: todas las salidas deben tratarse como no confiables y verificarse de forma independiente.
- Problema conocido con thinking activado: el razonamiento puede alargarse o repetirse; en las pruebas, 11 de 100 respuestas no terminaron dentro de 16.384 tokens.
- Idiomas limitados a inglés y japonés; no se documenta soporte de castellano.
- La visión no ha sido evaluada, aunque se distribuye el proyector oficial.
- Los archivos PQ2_0 y PTQ1_0 requieren el fork de llama.cpp de PrismML; solo los Q2_0 funcionan en llama.cpp upstream, lo que limita la portabilidad.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor declara que el modelo no es apto para producción de cara al usuario; la responsabilidad legal y ética recae en el usuario.
- No se documentan sesgos específicos más allá de la advertencia genérica de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp
- Proyecto Heretic: https://heretic-project.org
- Repositorio de Heretic en GitHub: https://github.com/p-e-w
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts dañinos en japonés: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset de prompts inocuos en japonés: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset de prompts inocuos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
