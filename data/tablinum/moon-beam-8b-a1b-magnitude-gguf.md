# tablinum/Moon-Beam-8B-A1B-Magnitude-GGUF

## Resumen

Moon-Beam 1 · 8B-A1B · Magnitude GGUF es una cuantización Q4_K_M de un modelo de mezcla de expertos (MoE) de 8.000 millones de parámetros con aproximadamente 1.000 millones activos por token y una ventana de contexto de 131.072 tokens. Lo desarrolla el usuario tablinum como versión cuantizada del modelo base tablinum/Moon-Beam-8B-A1B, y está empaquetado en un único archivo de 5,00 GB con el formato que espera el motor de inferencia Magnitude.

El modelo está entrenado para responder a partir de pasajes que le entrega una biblioteca indexable, de modo que la precisión factual depende de que dicha biblioteca esté abierta: según la model card, pasó de responder 30 de 1.000 preguntas de SimpleQA con la biblioteca cerrada a 601 con ella abierta, y subió del 10,5% al 28,0% en AA-Omniscience. Es relevante ahora porque esta cuantización concreta no es cargable en ninguna versión publicada de Magnitude (el soporte de la arquitectura BailingMoE3 sigue en desarrollo), por lo que su utilidad práctica actual está limitada a pruebas y verificación de la implementación; para ejecutar el modelo hoy el propio autor recomienda el build GGUF estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) BailingMoE3, transformer |
| Parámetros totales | 7.898.504.608 (≈8B) |
| Parámetros activos | ≈1B por token (A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Q4_K_M (archivo único de 5,00 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF, con diseño específico para el motor Magnitude (dos tipos de tensor reestructurados) |
| Modelo base | tablinum/Moon-Beam-8B-A1B |
| Tamaño del repositorio | 5,0 GB |
| Descargas / likes | 473 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 8B parámetros con unos 1B activos por token y ventana de 131.072 tokens. Según la model card, se obtuvo mediante fine-tuning con QLoRA del modelo Ling-3.0-tiny (inclusionAI) sobre pasajes recuperados, problemas matemáticos, llamadas a herramientas y conversaciones multiturno. El modelo lee los pasajes bajo un diseño concreto de contexto que terrabeam reproduce al inyectarlos, lo que explica la gran diferencia de precisión factual entre biblioteca abierta y cerrada.

En esta cuantización Q4_K_M, dos tipos de tensor tienen una forma distinta a la de los pesos originales, algo que el motor Magnitude espera pero que rompe la compatibilidad con llama.cpp, LM Studio y terrabeam. El autor verificó el archivo con un build de desarrollo de Magnitude frente a una implementación independiente en NumPy que lee los pesos Q4_K_M originales: coincidencia del token top en 130 de 134 casos, con las cuatro discrepancias como casi empates (diferencia máxima de 0,065 logits). La prueba cubrió inglés, chino, código y aritmética, CUATRO prompts con thinking desactivado y uno con thinking activado, sobre CPU ARM64 de Windows con decodificación greedy.

## Capacidades

- Generación de texto conversacional en inglés y respuesta a preguntas a partir de pasajes suministrados.
- Razonamiento básico y aritmética; la model card citada incluye chino y código en su conjunto de pruebas, aunque el idioma declarado es solo inglés.
- Llamadas a herramientas (tool calls), incluidos en el entrenamiento QLoRA.
- Razonamiento de varios pasos en conversaciones multiturno, con modo thinking (etiquetas think) que el autor probó con un prompt.
- Búsqueda factual asistida por biblioteca: el modelo consume pasajes de la biblioteca indexable y mejora con ella abierta.
- Ventana de 131.072 tokens para contextos y conversaciones largas.
- Soportado por el pipeline de text-generation y endpoints compatibles según los metadatos del Hub.

## Casos de uso

- Generación con contexto documental: inyectar pasajes recuperados de una biblioteca y pedir respuestas citables en inglés, con hasta 131K tokens de ventana; es el uso para el que fue entrenado.
- Evaluación de sistemas de recuperación: medir cuántas respuestas correctas alcanza el modelo con la biblioteca abierta frente a cerrada, como hizo el autor con SimpleQA (601 frente a 30).
- Desarrollo y verificación de backends: validar una implementación de BailingMoE3 comparando tokens con una referencia NumPy, tal como se describe en la model card.
- Asistente conversacional de dominio acotado: conversaciones multiturno con contexto largo donde el modelo consulta una base de pasajes preconstruida.
- Llamadas a herramientas en flujos ligeros: el ajuste incluyó tool calls, por lo que puede ejecutar esquemas sencillos en un entorno controlado.
- Experimentación local en CPU: el desarrollo actual de Magnitude solo corre en CPU, lo que permite pruebas sin GPU con el archivo de 5,00 GB.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| SimpleQA (1.000 preguntas, biblioteca abierta) | 601 |
| SimpleQA (1.000 preguntas, biblioteca cerrada) | 30 |
| EngramBench (503 preguntas, biblioteca abierta) | 86,5% |
| EngramBench (biblioteca cerrada) | 12,1% |
| AA-Omniscience (200 preguntas difíciles) | 28,0% con biblioteca (10,5% sin ella) |
| Verificación de coincidencia de tokens frente a NumPy | 130 de 134 |

No se han publicado resultados de benchmarks de MMLU, HumanEval ni GSM8K en la información disponible. La model card advierte además que las puntuaciones de la biblioteca provienen de otros builds, no de esta cuantización, y que para esta solo se probaron cinco prompts de texto corto.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa 5,00 GB, por lo que puede ejecutarse en CPU con algo más de memoria para el búfer de contexto; los requisitos de contexto a 131K tokens no están publicados.
- GPU recomendadas: no disponible; la model card indica que ningún backend GPU de Magnitude (Metal, CUDA, Vulkan) ejecuta esta arquitectura todavía y que no se ha probado ninguna GPU.
- GPU de consumo: no verificada; el único entorno documentado es CPU ARM64 de Windows, sin datos de funcionamiento en RTX 4090, GB10 ni GPUs de datacenter.
- Opciones de despliegue: solo Magnitude en desarrollo (CPU); incompatible con llama.cpp, LM Studio y terrabeam para este archivo. Para ejecutar hoy se recomienda tablinum/Moon-Beam-8B-A1B-GGUF mediante terrabeam.
- Latencia y throughput: no disponibles; no se han medido velocidad ni rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Moon-Beam-8B-A1B-Magnitude-GGUF | ≈8B (1B activos) | 131.072 | en | MIT | GGUF para Magnitude | No cargable en versiones publicadas |
| tablinum/Moon-Beam-8B-A1B-GGUF | ≈8B (1B activos) | 131.072 | en | MIT | GGUF | Ejecutable hoy con terrabeam |
| tablinum/Moon-Beam-2-8B-A1B-GGUF | ≈8B (1B activos) | 3,1M | en | MIT | GGUF | Introducción en la model card: ventana mayor |
| inclusionAI/Ling-3.0-tiny | no disponible en la información | no disponible | no disponible | no disponible | no disponible | Modelo base del fine-tuning |

No hay datos comparativos de rendimiento entre estos modelos en la información disponible.

## Limitaciones y advertencias

- No es cargable en ninguna versión publicada de Magnitude: el soporte de BailingMoE3 no está incluido hasta la 0.3.53 (25 de diciembre de 2026) y la verificación se hizo con un build de desarrollo.
- Incompatible con llama.cpp, LM Studio y terrabeam: la cuantización altera la forma de dos tipos de tensor y esos motores esperan la original.
- Solo CPU: los backends Metal, CUDA y Vulkan de Magnitude no ejecutan esta arquitectura.
- Poco probado: no se han testeado prompts largos, muestreo, benchmarks de referencia, velocidad ni GPUs.
- Riesgo de alucinación alto con la biblioteca cerrada: un 3% de aciertos en SimpleQA sin biblioteca.
- Ventana limitada frente a Moon-Beam 2: 131.072 tokens frente a 3,1 millones; para conversaciones muy largas el autor recomienda el modelo 2.
- Idioma declarado: solo inglés; la model card menciona pruebas en chino, pero no se documenta soporte multilingüe.
- Licencia MIT, sin restricciones de uso comercial declaradas, pero la utilidad en producción está bloqueada por la falta de runtime GPU y de disponibilidad en versiones estables.

## Enlaces

- [Hugging Face: tablinum/Moon-Beam-8B-A1B-Magnitude-GGUF](https://huggingface.co/tablinum/Moon-Beam-8B-A1B-Magnitude-GGUF)
- [Modelo base: tablinum/Moon-Beam-8B-A1B](https://huggingface.co/tablinum/Moon-Beam-8B-A1B)
- [Build GGUF recomendado](https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF)
- [Estadísticas de la evaluación](https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats)
- [Dataset de la biblioteca tablinum-3](https://huggingface.co/datasets/tablinum/tablinum-3)
- [Script de evaluación engram_eval.py](https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py)
- [Decisión de la segunda ronda de entrenamiento](https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/blob/main/stats/round2_gate_decision.txt)
- [Modelo Ling-3.0-tiny (inclusionAI)](https://huggingface.co/inclusionAI/Ling-3.0-tiny)
- [Moon-Beam 2](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF)
- [Motor Magnitude (GitHub)](https://github.com/magnitudedev/magnitude)
- [Terrabeam (GitHub)](https://github.com/chadstthomas-svg/terrabeam)
- [Terrabeam v0.7.5](https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5)
- [Web de Tablinum](https://tablinum.co/)
