# stealth-model/union-alpha

## Resumen

Union Alpha (denominado internamente "Pareto 26.9") es un sistema de inferencia alojado desarrollado por Stealth Models en colaboración con Circuit & Chisel / Unbiased. No se trata de un modelo con pesos propios, sino de un orquestador que coordina modelos existentes —como GPT-6 Astra— para resolver tareas que requieren planificación anticipada y uso de herramientas. Fue detectado por primera vez el 16 de septiembre de 2026 y revelado como sistema coordinador el 18 de septiembre de 2026.

El sistema destaca en la evaluación StealthMark 1.10.3, donde obtiene una puntuación global de 61,5 y su mejor resultado en la prueba de Foresight (78,7), orientada a planificación a largo plazo. Acepta entradas de texto e imagen y soporta llamadas a herramientas con una ventana de contexto de 262.144 tokens.

Es relevante ahora porque representa un patrón creciente de sistemas compuestos que agregan capacidades mediante orquestación en lugar de entrenar un modelo único. Sin embargo, no hay pesos publicados: el acceso es exclusivamente mediante API de pago y la vista previa gratuita ya ha finalizado, por lo que el repositorio de Hugging Face (0,0 GB) no ofrece material descargable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema orquestador de modelos existentes (no disponible el detalle interno) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (no hay pesos publicados) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (contenido de la model card; pesos no liberados) |
| Formato de pesos | no disponible (sin pesos publicados) |

## Arquitectura y entrenamiento

Union Alpha no es un modelo con arquitectura propia entrenada desde cero, sino un sistema que coordina modelos preexistentes como GPT-6 Astra. La model card no desglosa los componentes internos, el número de modelos coordinados ni el mecanismo de selección o agregación de respuestas.

No se ha publicado información sobre datos de entrenamiento, número de tokens, composición del dataset, ni procesos de alineación como RLHF o DPO. El sistema acepta entradas multimodales (texto e imagen) y soporta llamadas a herramientas. Su rendimiento medido es de aproximadamente 26 tokens por segundo en las pruebas del autor.

## Capacidades

- Generación de texto y procesamiento de entradas de imagen.
- Soporte de tool calling / function calling (yes en la ficha del caso).
- Coordinación de modelos externos para tareas que requieren planificación anticipada, con un resultado destacado de 78,7 en la prueba Foresight.
- Razonamiento visual: puntuación de 69,5 en Visual Intelligence según StealthMark 1.10.3.
- Capacidades de razonamiento general: 57,4 en General Intelligence según StealthMark.
- Idiomas soportados: no disponibles.

## Casos de uso

- Planificación de tareas de largo horizonte: el modelo sobresale en Foresight (78,7), por lo que es adecuado para descomponer objetivos complejos en pasos secuenciales con anticipación de dependencias.
- Flujos agénticos con uso de herramientas: al soportar tool calling y disponer de 262.144 tokens de contexto, puede gestionar cadenas de llamadas a funciones con historial extenso.
- Análisis de documentos extensos con imágenes: la ventana de contexto y la entrada multimodal permiten procesar informes con gráficos o capturas en una sola sesión.
- Asistentes de desarrollo asistido: puede coordinarse con modelos de código para revisar repositorios, dado el tag "coding" de la ficha.
- Atención al cliente multi-turno avanzada: el contexto de 262K tokens permite mantener conversaciones largas con historial completo, aunque la latencia de ~26 tok/s es moderada para producción interactiva.
- Evaluación comparativa de sistemas coordinados: sirve como referencia para investigar cómo la orquestación de modelos afecta al rendimiento frente a modelos individuales como GPT-6 Astra.

## Benchmarks y rendimiento

Resultados en StealthMark 1.10.3 para Union Alpha (Pareto 26.9):

| Prueba | Puntuacion |
|---|---|
| Benchmark score | 61,5 |
| General Intelligence | 57,4 |
| Visual Intelligence | 69,5 |
| Foresight | 78,7 |
| Selfie | 76,5 |
| Beach | 71,5 |
| Raccoon | 68,7 |
| Ground Truth | 63,3 |
| Mona Lisa | 59,1 |
| Newton's Mirror | 52,0 |
| Latch | 36,5 |
| Last Hour | no testeado |
| Stitchlight | no testeado |

Según la model card, GPT-6 Astra por sí solo obtiene puntuaciones más altas que Union Alpha en el conjunto de StealthMark. No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Al ser un sistema alojado sin pesos publicados, no es posible ejecutarlo localmente.
- VRAM estimada para inferencia: no aplica (acceso exclusivamente mediante API).
- GPU recomendadas: no aplica; la inferencia la realiza el proveedor.
- Cabe en GPU de consumo: no, no hay artefactos descargables.
- Opciones de despliegue: no disponibles (no compatible con vLLM, llama.cpp, Ollama ni TGI porque no existen pesos).
- Latencia y throughput: aproximadamente 26 tokens por segundo según las pruebas del autor.

## Comparativa con modelos similares

| Sistema | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Union Alpha (Pareto 26.9) | Orquestador de modelos | 262.144 tokens | 61,5 en StealthMark 1.10.3 | CC BY 4.0 (contenido); pesos no liberados | API de pago |
| GPT-6 Astra | Modelo individual coordinado | no disponible | Superior a Union Alpha en StealthMark según la model card | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio de Hugging Face ocupa 0,0 GB y el acceso es únicamente mediante API de pago.
- La vista previa gratuita ha finalizado, lo que limita la evaluación por parte de terceros.
- GPT-6 Astra por sí solo supera a Union Alpha en StealthMark, por lo que la orquestación no garantiza mejora en todos los casos.
- Dos pruebas de StealthMark (Last Hour y Stitchlight) no han sido evaluadas todavía.
- Resultado bajo en la prueba Latch (36,5), lo que sugiere debilidades en esa tarea concreta.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia CC BY 4.0 se aplica al contenido de la model card (texto e imágenes de stealthmodels.com), no a un artefacto de modelo descargable.
- El rendimiento de ~26 tok/s puede resultar insuficiente para aplicaciones interactivas de baja latencia.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/stealth-model/union-alpha
- Guía de Union Alpha: https://union-alpha.com/
- Historia de la revelación como Pareto 26.9: https://union-alpha.com/#pareto-rumour
- Resultados en StealthMark: https://stealthmodels.com/benchmarks/models/union-alpha
- Comparativa con GPT-6 Astra: https://stealthmodels.com/compare/gpt-6-astra-vs-union-alpha
- Jugar contra Union Alpha: https://stealthmark.ai/models/union-alpha
- Leaderboard de StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Benchmark StealthMark: https://stealthmark.ai/
- Stealth Models: https://stealthmodels.com/
