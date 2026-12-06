# yasserrmd/MiniCPM5-1B-WSP-NoLoop

## Resumen

MiniCPM5-1B-WSP-NoLoop es una edición de pesos del modelo base openbmb/MiniCPM5-1B (1.080.890.880 parámetros) publicada por el usuario yasserrmd bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero ni de un fine-tuning: es una modificación directa y dispersa de los pesos del modelo base, sin entrenamiento, cuyo objetivo es reducir los bucles degenerados de repetición que el modelo original produce en generación de texto largo. La técnica se denomina Weight-Space Programming (WSP) y consiste en localizar en los pesos las neuronas responsables del defecto y repararlas con un cambio mínimo.

La edición afecta a 64 neuronas MLP (el 0,058% de las 110.592 neuronas MLP del modelo) situadas en las capas 4 a 22, mayoritariamente entre las capas 7 y 14. En la versión v2 que ocupa la rama `main`, la columna de cada neurona en `mlp.down_proj.weight` se pone a cero y su contribución media se reinyecta como un sesgo constante en `down_proj`. El resultado es una reducción del 39% de los bucles duros agrupados en 600 prompts, sin pérdida medible en GSM8K, MMLU, ARC-Challenge ni HellaSwag según las pruebas pareadas publicadas.

Su relevancia es metodológica: demuestra que un defecto de comportamiento concreto puede corregirse con una intervención quirúrgica sobre los pesos, reproducible bit a bit mediante el script `apply_patch.py` y el fichero `neurons.json` incluidos, sin datos de entrenamiento ni hooks de inferencia. Es un caso de estudio útil para quienes investigan edición de modelos, control de repetición y evaluación rigurosa de regresiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (`LlamaForCausalLM`), con `mlp_bias: true` en `config.json` |
| Parametros totales | 1.080.890.880 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; las pruebas se hicieron en el checkpoint original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base openbmb/MiniCPM5-1B: un transformer decoder-only con la implementación `LlamaForCausalLM` de Transformers, con la particularidad de que el `config.json` activa `mlp_bias: true`. La edición WSP no altera la topología: modifica 64 neuronas MLP de las capas 4 a 22, concentradas sobre todo en las capas 7 a 14. Para cada neurona seleccionada, la columna correspondiente en `mlp.down_proj.weight` se anula y su contribución media se añade como sesgo constante en `down_proj`; los sesgos de `gate_proj`, `up_proj` y los `down_proj` de capas no tocadas permanecen a cero. No hay entrenamiento, ni datos de fine-tuning, ni hooks en tiempo de inferencia.

El proceso de construcción siguió cuatro fases documentadas por el autor. Primero, un diagnóstico con decodificación greedy sobre prompts de formato largo que muestra bucles a nivel de frase; el checkpoint SFT presenta más bucles que el checkpoint final RL+OPD, lo que sitúa el defecto antes del RL. Segundo, una localización mediante conjuntos de contraste generados por el propio modelo (una frase escrita una vez frente a la misma frase repetida) y atribución gradiente por activación sobre cada neurona MLP. Tercero, una protección de capacidades con particiones separadas de selección, ajuste y test, usando soluciones correctas de GSM8K de entrenamiento, validación de MMLU y entrenamiento de ARC-Challenge, además de tareas de copia en contexto. Cuarto, una regla de elección fijada antes de testear: máxima reducción de bucles sin caída en GSM8K ni en conocimiento sobre los conjuntos de ajuste. La innovación clave de la v2 frente a la v1 es la sustitución por media en lugar del simple zeroed, que preserva el flujo residual y evita la pérdida de matemáticas y conocimiento.

## Capacidades

- Generación de texto en formato largo y conversacional, con menor tendencia a bucles degenerados que el modelo base.
- Razonamiento matemático de varios pasos, evaluado en GSM8K con un 68,4% en la versión v2.
- Conocimiento factual y académico, evaluado en MMLU (46,7%) y ARC-Challenge (44,0%).
- Razonamiento de sentido común mediante completado, evaluado en HellaSwag con acc_norm del 48,79%.
- Modo think: la model card menciona pruebas con 100 prompts en modo think y etiquetas think; el modelo conserva esta capacidad del base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de texto largo y artículos: la reducción del 39% en bucles duros agrupados hace que el modelo sea más fiable en salidas de 1.024 tokens o más, donde el base tiende a repetir frases o bloques hasta agotar el presupuesto de tokens.
- Asistentes conversacionales multi-turno: la menor tasa de salidas degeneradas (13,7% frente a 26,7% del base en 300 prompts sintéticos) reduce la probabilidad de respuestas repetitivas en diálogos largos.
- Razonamiento matemático en producción: mantiene el 68,4% en GSM8K sin caída estadísticamente significativa (p=0,74), por lo que puede usarse en pipelines de resolución de problemas aritméticos donde la v1 habría perdido 8,8 puntos.
- Moderación y generación de resúmenes: la reducción de 4-gramas repetidos (0,142 frente a 0,202) mejora la diversidad léxica en tareas de síntesis y paráfrasis.
- Investigación en edición de modelos: sirve como referencia reproducible para estudiar cómo una intervención de 64 neuronas afecta al comportamiento sin reentrenar, con `neurons.json` y `apply_patch.py` para reconstruir el checkpoint bit a bit.
- Evaluación comparativa de defectos: útil como caso control en estudios de repetición, donde se compara un modelo base, una edición agresiva (v1) y una edición conservadora (v2) sobre los mismos benchmarks.
- Despliegue en entornos con recursos limitados: con 1.080 millones de parámetros, el checkpoint en safetensors ocupa 4,3 GB y es viable en GPUs de consumo para inferencia en precisión reducida, aunque las cuantizaciones no están documentadas.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificación greedy. "Bucle duro" se define como una salida que termina en repetición periódica o una frase que aparece 5 o más veces sin que el modelo se detenga. Los p-valores son pruebas de McNemar pareadas contra el base de la misma sesión.

| Test de repeticion | Base | v2 | Corregidos / nuevos | p |
|---|---|---|---|---|
| 300 prompts sintéticos de formato largo, 1.024 tokens | 35 bucles duros | 20 | 26 / 11 | 0,02 |
| 200 prompts reales (No Robots test), 1.024 tokens | 18 | 12 | 10 / 4 | 0,18 |
| 100 prompts en modo think, 1.200 tokens | 16 | 10 | 10 / 4 | 0,18 |
| 600 prompts agrupados | 69 | 42 | 46 / 19 | 0,001 |

| Métrica (300 prompts sintéticos) | Base | v2 |
|---|---|---|
| Salidas degeneradas (frase 3 veces o bucle final) | 26,7% | 13,7% |
| Frases duplicadas | 12,9% | 5,4% |
| 4-gramas repetidos | 0,202 | 0,142 |

| Benchmark de capacidades | Base | v2 | p |
|---|---|---|---|
| GSM8K, 250 problemas de test, 768 tokens | 67,2% | 68,4% | 0,74 |
| MMLU, 600 preguntas de test | 47,2% | 46,7% | 0,69 |
| ARC-Challenge, 400 preguntas de test | 43,8% | 44,0% | 1,0 |
| HellaSwag, 10.042 ítems de validación (lm-evaluation-harness, acc_norm) | 48,76% | 48,79% | 0,87 |

| Comparativa base / v1 / v2 | Base | v1 (zeroed) | v2 (media) |
|---|---|---|---|
| Bucles duros, 300 prompts sintéticos | 42 / 35 | 8 | 20 |
| Bucles duros, 200 prompts reales | 17 / 18 | 6 | 12 |
| Bucles duros, 100 prompts modo think | 12 / 16 | 7 | 10 |
| Reducción de bucles agrupada | - | -70% | -39% |
| GSM8K (250) | 70,0% / 67,2% | 61,2% (p=0,002) | 68,4% (p=0,74) |
| MMLU (600) | 47,2% / 47,2% | 44,7% (p=0,03) | 46,7% (p=0,69) |
| ARC-Challenge (400) | 43,8% / 43,8% | 41,0% (p=0,05) | 44,0% (p=1,0) |
| HellaSwag acc_norm (10.042) | 48,76% | 48,92% (p=0,30) | 48,79% (p=0,87) |
| Conjunto de conocimiento (1.230) | 48,05% | 45,77% (p=0,0005) | 48,05% (p=1,0) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa 4,3 GB; en fp16 se requieren aproximadamente 2,2 GB solo para pesos, más caché KV y overhead del runtime. Las cuantizaciones no están documentadas en la información disponible.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB), así como en A100 y H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, con 1.080 millones de parámetros el modelo es apto para GPUs de consumo con al menos 8 GB de VRAM en precisión reducida.
- Opciones de despliegue: Transformers (carga directa, según la model card); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible. Advertencia importante: los runtimes que ignoran los sesgos MLP (comprobar el conversor a GGUF) no reproducen la edición.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-1B-WSP-NoLoop v2 | 1.080.890.880 | no disponible | 68,4% | 46,7% | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-1B (base) | 1.080.890.880 | no disponible | 67,2% | 47,2% | Apache 2.0 | Hugging Face |
| MiniCPM5-1B-WSP-NoLoop v1 (rama `v1`) | 1.080.890.880 | no disponible | 61,2% | 44,7% | Apache 2.0 | Hugging Face (rama `v1`) |

La comparativa se limita al modelo base y a la variante v1 del mismo autor, que son los únicos datos disponibles en la información proporcionada. No se dispone de comparaciones con otros modelos de tamaño similar.

## Limitaciones y advertencias

- La reducción de bucles es parcial: la v2 elimina el 39% de los bucles duros agrupados, no la totalidad; en 600 prompts persisten 42 bucles duros frente a 69 del base.
- En los subconjuntos de 200 prompts reales y 100 prompts en modo think, la mejora no alcanza significación estadística (p=0,18 en ambos).
- La v1 reduce más bucles (-70%) pero pierde 8,8 puntos en GSM8K, 2,5 en MMLU y 2,8 en ARC-Challenge; solo debe usarse en generación de formato largo donde los bucles importan más que la precisión matemática o factual.
- La edición depende de que el runtime respete los sesgos MLP (`mlp_bias: true`); los conversores a GGUF u otros formatos que los ignoren no reproducirán el comportamiento editado.
- Los benchmarks se realizaron con decodificación greedy y prompts concretos; el comportamiento con muestreo, temperatura o plantillas de chat distintas no está documentado.
- No hay información sobre sesgos, idiomas soportados, riesgos de alucinación específicos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- El modelo tiene 80 descargas y 0 likes en el momento de la ficha, lo que indica una validación comunitaria muy limitada.
- El repositorio se creó y actualizó en noviembre de 2026, con una única revisión documentada; no hay historial de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasserrmd/MiniCPM5-1B-WSP-NoLoop
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Rama v1: https://huggingface.co/yasserrmd/MiniCPM5-1B-WSP-NoLoop/tree/v1
- Fichero `neurons.json` y script `apply_patch.py`: incluidos en el repositorio del modelo (https://huggingface.co/yasserrmd/MiniCPM5-1B-WSP-NoLoop)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
