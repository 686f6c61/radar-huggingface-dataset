# SyzygyResearch/Majorana-1

## Resumen

Majorana 1 es una versión cuantizada a 1,716 bits por peso del modelo multimodal Inkling-2-Mini de Thinking Machines, publicada por SyzygyResearch. Se trata de un transformer de tipo mixture-of-experts (MoE) con 26.070 millones de parámetros de texto, que en su forma original ocupa 18,89 GB en BF16 y que Majorana 1 reduce a 5,59 GB manteniendo una retención media del 97,6 % en un conjunto de 15 benchmarks. El modelo conserva la torre de visión (0,64 GB en BF16) y el drafter MTP opcional, que no se incluyen en el repositorio y se copian sin modificar desde el modelo base.

El problema que resuelve es el de servir un modelo multimodal de razonamiento y uso de agentes en hardware de gama más modesta, con una penalización de precisión muy contenida: la retención es del 98,7 % en la media de 11 suites de evaluación tipo EvalScope y del 94,7 % en la media de 4 suites agénticas. La relevancia actual radica en que demuestra que la cuantización extrema por debajo de 2 bits por peso puede mantener capacidades agénticas (Terminal-Bench, τ³-Banking, AutomationBench, DeepSWE) con pérdidas de entre el 3 % y el 9 %, algo poco habitual en este rango de compresión.

La licencia es Apache 2.0 y los pesos se distribuyen empaquetados en un formato propio que requiere un paso de decodificación previo para generar un checkpoint estándar compatible con vLLM. El contexto máximo configurado en el ejemplo de despliegue es de 524.288 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), multimodal image-text-to-text |
| Parámetros totales | 26,07 mil millones (solo texto); torre de visión aparte (0,64 GB BF16) |
| Parámetros activos | no disponible |
| Longitud de contexto | 524.288 tokens (según `--max-model-len` del ejemplo de despliegue) |
| Tipos de cuantización | 1,716 bits por peso (pesos de texto empaquetados); torre de visión y drafter MTP en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados propietarios (5,59 GB) que se decodifican a un checkpoint estándar para vLLM mediante `decode.py materialize`; visión y MTP en BF16 |

## Arquitectura y entrenamiento

Majorana 1 no es un modelo entrenado desde cero, sino una cuantización del modelo base thinkingmachines/Inkling-2-Mini (revisión `ed40e7da`). La arquitectura subyacente es un transformer de tipo mixture-of-experts con capacidades multimodales (pipeline image-text-to-text), que incluye una torre de visión de 422 tensores en BF16 y una capa MTP (multi-token prediction) opcional, presumiblemente destinada a decodificación especulativa. El repositorio solo contiene los pesos de texto comprimidos a 1,716 bits por peso; la torre de visión y el drafter MTP se copian literalmente desde el modelo base sin conversión numérica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La innovación técnica destacable es el propio esquema de compresión a 1,716 bits por peso, que reduce el tamaño de 18,89 GB a 5,59 GB, junto con el flujo de materialización (`decode.py materialize`) que reconstruye un checkpoint estándar de vLLM combinando los pesos decodificados con la visión y el MTP intactos. Los benchmarks se ejecutaron sobre la imagen `vllm/vllm-openai:inkling-2-mini` sin decodificación especulativa y con temperatura 1,0.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entrada de imagen y texto (pipeline image-text-to-text) y produce respuestas conversacionales.
- Razonamiento matemático: resultados de 96,36 en GSM8K, 98,00 en MATH-500 y 94,58 en AIME 2026 (media de 8 repeticiones).
- Generación de código: 93,90 en HumanEval+ y 96,30 en MBPP+.
- Tool calling / function calling: soportado mediante `--enable-auto-tool-choice` y `--tool-call-parser inkling` en vLLM; 66,36 en BFCL v3.
- Capacidades agénticas y razonamiento multi-paso: evaluado en Terminal-Bench 2.1 (76,54), τ³-Banking (26,00), AutomationBench 1.0.6 (55,63) y DeepSWE v1.1 (36,45).
- Modo de razonamiento: el parser `--reasoning-parser inkling` sugiere soporte de etiquetas think en la salida.
- Cumplimiento de instrucciones: 91,31 en IFEval y 71,67 en IFBench.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información).

## Casos de uso

- Agentes de terminal y automatización de sistemas: el modelo obtiene 76,54 en Terminal-Bench 2.1, por lo que puede emplearse como agente que ejecuta comandos, interpreta salidas y corrige errores en tareas de administración de sistemas o pipelines de CI/CD.
- Automatización de flujos de trabajo empresariales: con 55,63 en AutomationBench 1.0.6 sobre 600 tareas en 6 dominios, es adecuado para orquestar acciones multi-paso con herramientas externas.
- Asistencia en banca y atención al cliente transaccional: el resultado de 26,00 en τ³-Banking indica que puede gestionar conversaciones multi-turno con uso de herramientas y estado, apoyado en su contexto de 524.288 tokens.
- Ingeniería de software asistida: 36,45 en DeepSWE v1.1 con Claude Code como agente y contexto KV de 512K en BF16 lo hacen utilizable en tareas de resolución de incidencias sobre repositorios grandes.
- Análisis de documentos con imágenes: al conservar la torre de visión, puede procesar capturas, diagramas o formularios junto con texto en un mismo contexto largo.
- Razonamiento matemático y tutoría: con 98,00 en MATH-500 y 94,58 en AIME 2026, sirve para resolución de problemas y explicación paso a paso.
- Despliegue en una sola GPU: al ocupar 5,59 GB de pesos de texto, cabe en GPUs de consumo con suficiente VRAM para el contexto KV, lo que permite prototipado local de agentes multimodales.

## Benchmarks y rendimiento

Resultados comparados con el modelo original Inkling-2-Mini, ejecutados sobre el mismo harness, ajustes y tareas, con temperatura 1,0 y sin decodificación especulativa.

| Benchmark | Tareas | Majorana 1 | Original | Retención |
|---|---:|---:|---:|---:|
| Terminal-Bench 2.1 | 54 × 3 | 76,54 | 79,01 | 96,9 % |
| τ³-Banking | 97 × 5 | 26,00 | 26,85 | 96,8 % |
| AutomationBench 1.0.6 | 600 | 55,63 | 58,92 | 94,4 % |
| DeepSWE v1.1 | 107 | 36,45 | 40,19 | 90,7 % |
| GSM8K | 1.319 | 96,36 | 95,22 | 101,2 % |
| HumanEval+ | 164 | 93,90 | 93,90 | 100,0 % |
| MATH-500 | 500 | 98,00 | 98,20 | 99,8 % |
| MBPP+ | 378 | 96,30 | 96,56 | 99,7 % |
| BFCL v3 | 2.000 | 66,36 | 67,01 | 99,0 % |
| MMLU-Redux | 3.000 | 89,84 | 90,93 | 98,8 % |
| AIME 2026 | 30 × 8 | 94,58 | 96,25 | 98,3 % |
| IFEval | 541 | 91,31 | 92,98 | 98,2 % |
| IFBench | 300 | 71,67 | 73,67 | 97,3 % |
| AIME 2025 | 30 × 8 | 91,67 | 94,58 | 96,9 % |
| MuSR | 756 | 65,48 | 67,99 | 96,3 % |
| Media core (11 EvalScope) | — | — | — | 98,7 % |
| Media agéntica (4 suites) | — | — | — | 94,7 % |
| Media global (15 benchmarks) | — | — | — | 97,6 % |

## Requisitos de hardware

- VRAM para pesos de texto: 5,59 GB en el formato empaquetado de 1,716 bits; tras la materialización, el checkpoint estándar de vLLM ocupará más, ya que la decodificación reconstruye los pesos.
- Torre de visión: 0,64 GB en BF16, más 0,64 GB del drafter MTP opcional, ambos copiados desde el modelo base.
- Contexto: el ejemplo de despliegue usa `--max-model-len 524288` con `--gpu-memory-utilization 0.95` y `--tensor-parallel-size 1`, lo que implica que el KV cache a esa longitud exige VRAM adicional considerable; no se proporcionan cifras exactas de memoria total.
- GPU recomendadas: no disponible de forma explícita; el despliegue de referencia usa una sola GPU con tensor parallelism 1, apto para GPUs de consumo de gama alta si el contexto se reduce.
- Cabe en GPU de consumo: previsiblemente sí para los pesos, pero el contexto completo de 524.288 tokens requiere mucha más memoria de la que ofrecen las GPUs de consumo actuales.
- Opciones de despliegue: vLLM (librería declarada), con la imagen `vllm/vllm-openai:inkling-2-mini`; se requiere `decode.py materialize` antes de servir. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Majorana 1 | 26,07 B (texto) | 524.288 tokens | Apache 2.0 | Pesos empaquetados 1,716 bits, vLLM | Cuantización extrema, retención media 97,6 % |
| Inkling-2-Mini (base) | 26,07 B (texto) + visión | 524.288 tokens (según ejemplo) | Apache 2.0 | BF16, vLLM | Referencia de calidad; 18,89 GB en BF16 |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | No se han encontrado alternativas comparables en la información |

## Limitaciones y advertencias

- La cuantización a 1,716 bits produce pérdidas medibles: la retención baja al 90,7 % en DeepSWE v1.1 y al 94,4 % en AutomationBench, por lo que en tareas agénticas complejas el modelo original sigue siendo superior.
- No se incluyen los pesos de visión ni el drafter MTP en el repositorio; es obligatorio ejecutar `decode.py materialize` con acceso al modelo base o a una copia local (`--base-dir`) para obtener un checkpoint funcional.
- El formato empaquetado no es directamente servible por vLLM; requiere el paso de decodificación, lo que añade complejidad al pipeline de despliegue.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- No hay información sobre sesgos, datos de entrenamiento ni procesos de alineación del modelo base.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de veracidad.
- El contexto de 524.288 tokens exige una VRAM de KV cache muy elevada; en GPUs de consumo habrá que reducirlo sustancialmente.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini, también Apache 2.0 según la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SyzygyResearch/Majorana-1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Imagen de vLLM utilizada en los benchmarks: `vllm/vllm-openai:inkling-2-mini`
- Gráficas de benchmarks en el repositorio: `assets/majorana1_intelligence_density.png`, `assets/size_vs_performance.png`, `assets/benchmark_retention.png`
- Manifiesto de pesos: `MANIFEST.json` dentro del repositorio
- Script de materialización: `decode.py` dentro del repositorio
