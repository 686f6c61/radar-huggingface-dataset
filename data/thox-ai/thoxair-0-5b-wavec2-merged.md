# Thox-ai/ThoxAir-0.5B-WaveC2-Merged

## Resumen

ThoxAir-0.5B-WaveC2-Merged es la build de pesos fusionados del lanzamiento promocionado ThoxAir-0.5B de Thox-ai. Se trata de un ajuste fino mediante LoRA de rango 32 sobre Qwen/Qwen2.5-0.5B-Instruct, con el adaptador fusionado en los pesos base en bf16. El modelo tiene 494.032.768 parámetros y una ventana de contexto heredada de la familia Qwen2.5 (no especificada en la información disponible).

Su propósito es actuar como capa de hechos y comportamiento sobre un modelo pequeño, orientado a preguntas sobre productos THOX, ayuda de dispositivo y chat de modelo pequeño. El entrenamiento se realizó sobre el corpus de factualidad THOX de 1.246 ejemplos. Según la model card, la evaluación GATE49 registró 47 de 49 aciertos con una media de 4,837 sobre 5.

Es relevante ahora porque demuestra un patrón de despliegue en dispositivo de bajo coste (0,5B, cuantizable a GGUF) con evaluación de factualidad explícita y política de escalado a un sistema superior (MeshStack) para preguntas fuera de los hechos entrenados. El repositorio mide 1,9 GB e incluye pesos safetensors y GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, según tag `qwen2`) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (incluye `Q4_K_M`); safetensors en bf16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct y aplica un ajuste fino LoRA de rango 32 en precisión completa sobre el corpus de factualidad THOX, compuesto por 1.246 ejemplos. Posteriormente, el adaptador se fusiona en los pesos base en bf16, generando esta build de pesos fusionados. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO adicionales.

La innovación relevante no es arquitectónica sino metodológica: el ajuste actúa como capa de hechos y comportamiento sobre un modelo de 0,5B, y se acompaña de una compuerta de evaluación de factualidad (GATE49, 49 preguntas) con categorías verificadas, desconocidas, falsas conocidas y precios. El resultado reportado es 47/49 con media 4,837/5, desglosado en 11/12 verificadas (4,75), 25/26 desconocidas (4,808), 10/10 falsas conocidas (5,0) y 1/1 de precios (5,0), sin fallos duros en la categoría de falsas conocidas.

## Capacidades

- Generación de texto conversacional en inglés.
- Respuesta a preguntas factuales sobre productos THOX y ayuda de dispositivo, según el rol declarado en la model card.
- Comportamiento de rechazo o declive ante preguntas fuera de los hechos entrenados (categoría "unknown" de GATE49).
- Chat de modelo pequeño con prompts de sistema (el repositorio incluye un Modelfile con prompt de sistema).
- Compatibilidad con `text-generation-inference` y endpoints compatibles, según los tags del Hub.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente en dispositivo para ThoxAir: el modelo puede responder preguntas frecuentes sobre productos THOX y ayuda básica de dispositivo en un entorno con recursos muy limitados, gracias a sus 494 millones de parámetros y a la disponibilidad de GGUF cuantizado.
- Chat conversacional de bajo coste: integrable como chatbot ligero en inglés para consultas simples, con la ventaja de que el Modelfile y el GGUF permiten desplegarlo con Ollama o llama.cpp en CPU.
- Filtro de declive factual: puede usarse como primera capa que reconoce preguntas fuera de su dominio y devuelve una respuesta de declive, escalando después a MeshStack, tal como recomienda la model card.
- Prototipado de pipelines de evaluación de factualidad: el resultado GATE49 y su desglose por categorías sirven como referencia reproducible para validar compuertas de calidad en modelos pequeños.
- Despliegue en entornos air-gapped o de borde: al ser de 1,9 GB el repositorio y existir versión GGUF `Q4_K_M`, es viable ejecutarlo en dispositivos sin GPU dedicada.
- Base para ajustes posteriores: al ser una build fusionada en bf16 sobre Qwen2.5-0.5B-Instruct, puede servir como punto de partida para nuevos LoRA sin tener que recomponer el adaptador original.
- Servicio de endpoints compatibles: los tags `endpoints_compatible` y `text-generation-inference` permiten exponerlo mediante una API compatible con el ecosistema Transformers.

## Benchmarks y rendimiento

| Evaluación | Resultado | Detalle |
|---|---|---|
| GATE49 (factualidad, 49 preguntas) | 47/49, media 4,837/5 | Verificadas 11/12 (4,75); desconocidas 25/26 (4,808); falsas conocidas 10/10 (5,0); precios 1/1 (5,0) |
| Fallos duros en `known_false` | 0 | Política de cero fallos duros de cualquier categoría |
| Fallo duro restante | 1 | Respuesta de sede en forma de declive corto correcta que el detector de declive no reconoció; no afirma ningún hecho falso |
| Fallo blando con error real | 1 | Pregunta sobre cargo de fundador respondida con el nombre de otro fundador |
| Prueba de carga (llama.cpp, CPU x86, 2026-12-23) | Correcta | `ThoxAir-0.5B.Q4_K_M.gguf` respondió "París" a la capital de Francia; un prompt, greedy; no es una evaluación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 494 millones de parámetros, la inferencia en bf16 ronda los 1 GB de pesos y en GGUF `Q4_K_M` aproximadamente 0,3-0,4 GB, más overhead de contexto.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, en tarjetas con 2 GB o más de VRAM en cuantización Q4; también en CPU.
- Opciones de despliegue: Ollama (mediante el Modelfile del repositorio), llama.cpp / llama-cpp-python (probado con la versión 0.3.38), Transformers, y text-generation-inference según los tags.
- Latencia y throughput: no disponibles; solo consta una prueba de carga en CPU x86 en la nube con un único prompt greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxAir-0.5B-WaveC2-Merged | 494M | No disponible | Apache-2.0 | Público en HF (1.370 descargas) | Ajuste LoRA de factualidad sobre Qwen2.5-0.5B-Instruct |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | No disponible en esta ficha | Apache-2.0 | Público en HF | Modelo base; capacidades generales, sin la capa de hechos THOX |
| Thox-ai/ThoxAir-0.5B | ~0,5B | No disponible | Apache-2.0 | Público en HF | Repositorio canónico del lanzamiento promocionado; esta build es la fuente fusionada |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de 0,5B: capacidad intrínsecamente limitada por diseño; el adaptador es una capa de hechos y comportamiento, no una mejora de capacidad.
- Los modelos pequeños son el nivel más propenso a fabricaciones en el historial de compuertas de THOX; los fallos medidos en GATE49 son los límites conocidos de esta build.
- Un fallo duro técnico por detección de declive (respuesta correcta no reconocida) y un fallo blando con error real (nombre de fundador incorrecto).
- Solo inglés; no se documenta soporte multilingüe.
- Longitud de contexto no especificada en la información disponible.
- Riesgo de alucinación en preguntas fuera de los 1.246 ejemplos del corpus de hechos; la model card recomienda emparejar las superficies desplegadas con escalado a MeshStack.
- Restricciones de licencia: Apache-2.0 cubre el ajuste fino de THOX y las adiciones del repositorio; el uso comercial está permitido bajo los términos de Apache-2.0.
- La model card advierte de que el texto que describía el repositorio como privado o interno corresponde a su estado en el momento de redacción; el repositorio es público desde el 2026-12-23, pero los límites de uso y la licencia siguen vigentes.
- Las instrucciones de Ollama del README no fueron ejecutadas por el autor; solo se verificó la carga del GGUF en llama.cpp con un prompt greedy.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.5B-WaveC2-Merged
- Repositorio canónico del lanzamiento: https://huggingface.co/Thox-ai/ThoxAir-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
