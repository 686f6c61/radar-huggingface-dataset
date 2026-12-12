# tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB

## Resumen

Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB es una cuantización GGUF del modelo Qwen3-4B-Instruct-2507, desarrollado originalmente por Alibaba Qwen y cuantizado por JE Horizon LLC (Thomas D. Jarvis). El objetivo es permitir la ejecución del modelo completo en GPUs de consumo con 8 GB de VRAM, reduciendo el fichero de pesos de 8,05 GB (FP16) a 2,00 GB mediante cuantización IQ3_M con matriz de importancia (imatrix), lo que supone una compresión de 4,02×.

El modelo base es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B), ajustado con instrucciones en la variante 2507 de Qwen3, orientada a generación de texto conversacional y razonamiento. La cuantización mantiene una perplejidad de 11,9437 frente a 11,2169 del FP16, un incremento del 6,48%, y conserva el contexto nativo de 16.384 tokens al desplegarse con flash attention y claves/valores en F16.

La relevancia de esta ficha radica en que demuestra un caso medido de despliegue de un modelo de 4B en hardware modesto (RTX 5050) con throughput de 82,4 tokens/s de mediana y pico de VRAM de 4.350 MiB sobre 8.151 MiB, lo que deja margen para el búfer KV y otras cargas. Es una opción práctica para prototipado local, agentes ligeros y pipelines con presupuesto de memoria ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (configuración medida en llama.cpp con flash attention) |
| Tipos de cuantizacion | IQ3_M (mezcla: Q6_K en value weights de atención, Q5_K en key weights de capas 0-13 y 26-35) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único de 2,00 GB decimales) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de aproximadamente 4B parámetros entrenado por Alibaba Qwen. La variante 2507 corresponde a un ajuste con instrucciones orientado a conversación y razonamiento. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

La contribución de esta ficha es exclusivamente de cuantización. El autor convirtió los pesos originales a GGUF FP16 y aplicó `llama-quantize` con una calibración imatrix de 24 ventanas de 512 tokens cada una, generando el mix IQ3_M descrito. El benchmark se realizó con llama.cpp build 12974 (commit 72a780e6a). La innovación técnica destacable es el uso de imatrix para preservar la calidad en una cuantización agresiva de 3 bits, con un coste medido de +6,48% de perplejidad sobre WikiText-2 (ocho ventanas de 512 tokens del mismo extracto fijo).

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y respuesta a instrucciones (modelo Instruct).
- Resolución de problemas matemáticos y de código (verificado con 10 prompts de smoke test de matemáticas, código y factuales, 10/10 con respuesta esperada).
- Modo conversacional en llama.cpp mediante `-cnv` y control de razonamiento con el flag `--reasoning off`.
- Soporte de contexto largo de hasta 16.384 tokens en la configuración medida.
- Capacidades multilingües: la model card solo declara inglés; no se documentan otros idiomas.
- Tool calling / function calling: no documentado en la información proporcionada.
- Capacidades de agente multi-paso: no documentadas explícitamente; el modelo base Qwen3 soporta razonamiento, pero esta ficha no aporta evidencia medida.
- Visión y audio: no disponibles (modelo de texto).

## Casos de uso

- Asistente conversacional local en GPU de 8 GB: el modelo cabe con todas las capas offloaded a 16.384 tokens y deja 3.801 MiB libres en pico, lo que permite ejecutar un chatbot multi-turno junto con otras cargas ligeras en la misma GPU.
- Generación de código en estaciones de trabajo modestas: con 82,4 tokens/s de mediana en RTX 5050, es viable para autocompletado y explicación de fragmentos en entornos de desarrollo sin GPU de datacenter.
- Procesamiento de documentos largos: la ventana de 16.384 tokens permite resumir o extraer información de contratos, informes o hilos de correo de hasta ~12.000 palabras en una sola pasada.
- Prototipado de agentes y pipelines RAG: el bajo consumo de VRAM (4.350 MiB en pico) deja espacio para un modelo de embeddings y un índice vectorial en la misma máquina.
- Educación y experimentación: permite a estudiantes e investigadores ejecutar un modelo Instruct de 4B en hardware de consumo para estudiar cuantización, imatrix y efectos en perplejidad.
- Inferencia por lotes en CPU/GPU híbrida: al ser GGUF, puede desplegarse con llama.cpp en servidores sin GPU dedicada o con offloading parcial, útil para tareas de clasificación y extracción a gran escala.
- Evaluación comparativa de cuantizaciones: sirve como referencia medida (perplejidad, throughput, VRAM) para comparar IQ3_M frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Original (FP16) | Este modelo (IQ3_M) | Cambio |
|---|---:|---:|---:|
| Tamano del fichero de pesos (GB decimales) | 8,05 | 2,00 | 4,02× menor |
| Perplejidad (WikiText-2, 8×512 tokens) | 11,2169 | 11,9437 | +6,48% |
| Smoke test (10 prompts matemáticas/código/factuales) | no disponible | 10/10 correctos | no disponible |
| Velocidad de generación mediana (RTX 5050) | no disponible | 82,4 tokens/s | no disponible |
| Prefill 15.872 tokens + 16 generados | no disponible | 50,8 tokens/s | no disponible |
| VRAM en pico (RTX 5050, 16.384 tokens, FA, KV F16) | no disponible | 4.350 MiB de 8.151 MiB | no disponible |
| Búfer KV | no disponible | 2.304 MiB | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4.350 MiB en pico con todas las capas offloaded a 16.384 tokens, flash attention y KV en F16 (medido en RTX 5050 de 8 GB).
- GPU recomendadas: RTX 5050 (medida), cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, 4060, 4070, 5060, 5070) para contexto completo; GPUs de 6 GB pueden funcionar con contexto reducido o KV cuantizado.
- Cabe en GPU consumer: sí, en GPUs de 8 GB con margen de 3.801 MiB libres en pico.
- Opciones de despliegue: llama.cpp (build 12974 o superior), llama-cli con `-ngl 999 -c 16384 -fa on -ctk f16 -ctv f16 --reasoning off -cnv`. Compatible con endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte explícito de vLLM, TGI u Ollama en la información proporcionada, aunque el formato GGUF es compatible con Ollama.
- Latencia y throughput: 82,4 tokens/s de mediana en generación corta; 50,8 tokens/s en un escenario de prefill de 15.872 tokens seguido de 16 tokens generados, medido en RTX 5050.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Qwen3-4B-Instruct-2507-JEH-IQ3_M (este) | 4,02B | 16.384 | GGUF IQ3_M 2,00 GB | Apache 2.0 | Perplejidad 11,9437; 82,4 tok/s en RTX 5050 |
| Qwen/Qwen3-4B-Instruct-2507 (FP16 original) | 4,02B | no disponible en esta ficha | safetensors FP16 8,05 GB | Apache 2.0 | Perplejidad 11,2169; requiere ~8 GB solo para pesos |
| Otras cuantizaciones GGUF del mismo base (Q4_K_M, Q5_K_M) | 4,02B | depende de configuración | GGUF | Apache 2.0 | No disponibles datos medidos en esta ficha |

No se dispone en la información proporcionada de comparativas con modelos de otros autores (por ejemplo, Llama 3.2 3B o Phi-3.5-mini) con datos medidos en el mismo hardware; por tanto, la comparación se limita al modelo base y a otras cuantizaciones del mismo.

## Limitaciones y advertencias

- La cuantización IQ3_M introduce un incremento de perplejidad del 6,48% frente al FP16; en tareas sensibles a matices (razonamiento complejo, código de precisión) puede degradar la calidad respecto al modelo original.
- La model card solo declara inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a modelos de 4B: no se han publicado evaluaciones de factualidad más allá del smoke test de 10 prompts.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del modelo base Qwen3, no auditados en esta ficha.
- El contexto de 16.384 tokens es la configuración medida, no necesariamente el máximo del modelo base; superarlo requiere ajustar KV y VRAM.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero `LICENSE` y la atribución a Qwen y a JE Horizon LLC.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente de los resultados reportados.
- El autor enlaza un placeholder `{{GITHUB_RESEARCH_URL}}` sin resolver en la model card, lo que impide verificar el código del benchmark.
- Fecha de creación declarada 2026-12-12, posterior a la fecha habitual de publicación de Qwen3; conviene verificar la procedencia y reproducibilidad de las medidas antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Investigación del autor: https://jehorizon.com/research/jeh-scope/
- Productos JE Horizon: https://jehorizon.com
- Código del benchmark: no disponible (placeholder `{{GITHUB_RESEARCH_URL}}` sin resolver)
