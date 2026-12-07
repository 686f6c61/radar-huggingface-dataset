# Youssef-dev/Khufu-9B

## Resumen

Khufu 9B es un adaptador LoRA publicado por el desarrollador independiente Youssef-dev sobre el checkpoint base Qwen/Qwen3.5-9B. Se distribuye como pesos PEFT (no como modelo completo) y está orientado a experimentación en razonamiento matemático, ciencia y código Python. El repositorio ocupa 0,3 GB, lo que confirma que contiene únicamente los pesos del adaptador y su configuración, no los pesos del modelo base.

El proyecto se presenta como una release de investigación para inferencia local y evaluación. Según la model card, el adaptador liberado corresponde a la exportación verificada de la ejecución final de SFT, realizada con 800 ejemplos y 1000 pasos de optimizador durante unos 200 minutos en dos Tesla T4. El autor menciona además variantes con edición directa de pesos evaluadas por separado, cuyos resultados no están asociados al adaptador publicado.

Su relevancia es limitada pero concreta: permite probar un ajuste fino ligero sobre un modelo de 9B con licencia Apache 2.0, con soporte de modo thinking del modelo base y un coste de entrenamiento muy bajo. No obstante, las cifras de benchmarks reportadas por el autor proceden de ejecuciones heterogéneas y, en parte, de checkpoints distintos al liberado, por lo que deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3.5-9B); se carga con `Qwen3_5ForConditionalGeneration` |
| Parametros totales | No disponible para el adaptador; el modelo base es de 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | El ejemplo oficial usa bitsandbytes 4-bit NF4 con doble cuantizacion y compute dtype float16; el adaptador se aplica sobre la base cuantizada |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el checkpoint base Qwen/Qwen3.5-9B en revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a` |

## Arquitectura y entrenamiento

El adaptador se entrena mediante continued supervised fine-tuning con LoRA sobre el checkpoint Qwen3.5-9B fijado a una revision concreta. El repositorio incluye la configuracion PEFT y los pesos del adaptador, que se cargan con `PeftModel.from_pretrained` sobre la base. El codigo de ejemplo declara compatibilidad con `transformers==5.17.0` y `peft==0.18.1`, e importa la clase `Qwen3_5ForConditionalGeneration`, lo que indica que el modelo base emplea la familia de arquitecturas Qwen3.5 con soporte de modo thinking controlado por `enable_thinking`.

El entrenamiento final consistio en 800 ejemplos durante 1000 pasos de optimizador, con un coste aproximado de 200 minutos en dos Tesla T4. No se detalla en la informacion disponible la composicion del dataset, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona experimentos paralelos con edicion directa de pesos sobre otros checkpoints, pero el adaptador liberado es la exportacion LoRA de la ejecucion SFT final. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal propias del adaptador.

## Capacidades

- Generacion de texto con enfasis en razonamiento matematico, cientifico y codigo Python, segun la orientacion declarada del proyecto.
- Modo thinking heredado del modelo base: se activa con `enable_thinking=True` en la plantilla de chat, con un presupuesto de generacion ampliado para razonamientos largos.
- Resolucion de problemas matematicos paso a paso, incluyendo verificacion de la respuesta en el propio prompt de ejemplo.
- Soporte de tool calling condicionado: la model card indica que las herramientas de calculadora, navegador y verificacion de codigo requieren un harness externo; el adaptador no las implementa por si mismo.
- Razonamiento multi-paso en el contexto de evaluaciones de codigo, siempre que se aporte infraestructura externa de verificacion.
- Capacidades multilingues limitadas al ingles segun el campo `language` de la model card.

## Casos de uso

- Evaluacion de ajustes finos ligeros: el adaptador sirve como caso de estudio reproducible de SFT con LoRA sobre un modelo de 9B, con hiperparametros y coste de entrenamiento documentados, util para investigadores que quieran replicar el pipeline en dos T4.
- Asistencia en ejercicios de algebra y calculo: el prompt de ejemplo resuelve ecuaciones lineales y verifica el resultado; el modelo es adecuado para tutoria interactiva de matematicas de nivel secundaria y primeros cursos universitarios en ingles.
- Generacion de codigo Python con revision posterior: puede integrarse en un pipeline donde un harness externo ejecute y verifique el codigo generado, aprovechando el modo thinking para razonamientos mas largos antes de emitir la solucion.
- Prototipado local en hardware consumer: al cargarse en 4-bit NF4 sobre la base, permite experimentar con un modelo de 9B en una unica GPU de consumo, con un consumo de VRAM reducido respecto a la inferencia en float16.
- Experimentacion con reasoning traces: util para estudiar como el modo thinking del modelo base se comporta tras un SFT pequeno, comparando salidas con y sin `enable_thinking`.
- Base para futuros ajustes: al ser un adaptador PEFT aislado, puede combinarse o sustituirse por otros adaptadores en flujos de experimentacion con `peft`, sin necesidad de redistribuir los pesos completos.
- Docencia y demos de bajo coste: el tamano del repositorio (0,3 GB) y la licencia Apache 2.0 facilitan su uso en entornos academicos y talleres practicos.

## Benchmarks y rendimiento

Los resultados publicados por el autor proceden de ejecuciones distintas y, en varios casos, de checkpoints diferentes al adaptador liberado. Se reproducen tal cual, con las advertencias de la propia model card.

| Benchmark | Khufu (reportado por el autor) | Qwen3.5-9B base | DeepSeek-R1-Distill-Qwen-7B | NVIDIA Nemotron-Nano-9B-v2 |
|---|---:|---:|---:|---:|
| MATH-500 | 95-97% (rango entre ejecuciones del proyecto) | 96,6% | 92,8% | 97,8% |
| GPQA Diamond | 91,5% (con edicion de pesos y evaluacion personalizada) | 81,7% | 49,1% | No disponible |
| AA-Omniscience (indice neto) | -50 | -53 (v1) | No disponible | No disponible |
| LiveCodeBench v6 | 51% (con herramientas y verificacion de codigo) | 65,6% | No disponible | No disponible |

Puntos de comparacion adicionales citados en la model card: GLM-5.3-Flash obtiene 90,2% en GPQA Diamond y 80,51% en LiveCodeBench (Vals); GPT-6 Luna, 90,5% en GPQA Diamond y -8 en AA-Omniscience; Claude Haiku 5.5, 98,7% en MATH-500 y 89,6% en GPQA Diamond; Claude Sonnet 5.5, 99,4% en MATH-500 y 95,6% en GPQA Diamond.

Advertencia importante: la model card indica que checkpoints anteriores del proyecto se entrenaron con parte del material de GPQA Diamond, que la puntuacion de AA-Omniscience no tiene verificados el evaluador ni el checkpoint exacto, y que los artefactos de la ejecucion de LiveCodeBench estan pendientes. El adaptador liberado no cuenta con resultados verificados de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con carga en 4-bit NF4 (configuracion del ejemplo oficial), el modelo base de 9B ocupa aproximadamente 5-6 GB de pesos, mas overhead de activaciones y contexto; en float16 completo serian necesarios unos 18-20 GB solo para pesos.
- GPU recomendadas: el entrenamiento se realizo en dos Tesla T4; para inferencia en 4-bit es suficiente una GPU con 8-12 GB de VRAM, como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070.
- Cabe en GPU consumer: si, en configuracion 4-bit; en float16 requiere GPUs de 24 GB o superiores (RTX 3090, RTX 4090) o profesionales como A100 y H100.
- Opciones de despliegue: el ejemplo oficial usa Transformers, Accelerate, PEFT y bitsandbytes. No se documentan integraciones verificadas con vLLM, llama.cpp, Ollama o TGI para este adaptador; al ser un adaptador LoRA, requeriria fusion con la base o soporte de adaptadores dinamicos en el servidor de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | MATH-500 | GPQA Diamond | Licencia |
|---|---|---|---:|---:|---:|---|
| Khufu 9B (adaptador) | 9B (base) | LoRA PEFT sobre Qwen3.5-9B | No disponible | 95-97% (autor) | 91,5% (autor, con edicion de pesos) | Apache 2.0 |
| Qwen3.5-9B | 9B | Pesos completos | No disponible | 96,6% | 81,7% | No disponible en la informacion |
| DeepSeek-R1-Distill-Qwen-7B | 7B | Pesos completos | No disponible | 92,8% | 49,1% | No disponible en la informacion |
| NVIDIA Nemotron-Nano-9B-v2 | 9B | Pesos completos | No disponible | 97,8% | No disponible | No disponible en la informacion |

La comparacion directa es dificil porque Khufu se distribuye como adaptador y sus cifras provienen de ejecuciones no verificadas de forma independiente. Frente al Qwen3.5-9B base, el adaptador no mejora MATH-500 segun los propios datos citados y su ventaja en GPQA Diamond esta asociada a variantes con edicion de pesos, no al adaptador liberado.

## Limitaciones y advertencias

- Los benchmarks reportados por el autor proceden de ejecuciones y checkpoints distintos; la model card reconoce que la puntuacion de GPQA Diamond se obtuvo con edicion de pesos y evaluacion personalizada, y que checkpoints anteriores vieron material de Diamond durante el entrenamiento, lo que invalida la comparacion limpia.
- El adaptador liberado no dispone de resultados verificados de forma independiente en la informacion proporcionada.
- Solo soporta ingles segun el campo `language`; no se documenta cobertura multilingue.
- Requiere el checkpoint base exacto en la revision indicada; usar otra revision puede degradar o romper la compatibilidad del adaptador.
- Las capacidades de tool calling y verificacion de codigo dependen de un harness externo; el modelo no las ejecuta por si mismo.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de factualidad ni de calibracion para el adaptador.
- Sesgos conocidos: no documentados en la model card.
- Entrenamiento muy reducido (800 ejemplos, 1000 pasos), lo que limita la magnitud del ajuste y aumenta el riesgo de sobreajuste al estilo de los datos de SFT.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el uso del modelo base queda sujeto a la licencia de Qwen3.5-9B, no detallada en la informacion disponible.
- El autor describe el proyecto como release de investigacion; no hay garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssef-dev/Khufu-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencia MATH-500 del modelo base (paper citado): https://arxiv.org/html/2606.01774v1
- Comparativa AA de Qwen3.5-9B: https://artificialanalysis.ai/models/comparisons/qwen3-5-9b-vs-step-3-5-flash
- Resultados de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1#evaluation-results
- Resultados de NVIDIA Nemotron-Nano-9B-v2: https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2#evaluation-results
- MiniMax M3.1 Flash (GGUF): https://huggingface.co/899400HS/MiniMax-M3.1-Flash-C3-GGUF#evaluation
- GLM-5.3-Flash en Epoch AI: https://epoch.ai/models/glm-5-3-flash
- GPT-6 Luna en Epoch AI: https://epoch.ai/models/gpt-6-luna
- Benchmark LiveCodeBench en Vals: https://www.vals.ai/benchmarks/lcb
- MATH-500 en Kaggle: https://www.kaggle.com/benchmarks/open-benchmarks/math-500
- GPQA Diamond en OpenCharts: https://www.opencharts.com/benchmarks/tests/gpqa-diamond
- GPQA Diamond en Epoch AI: https://epoch.ai/benchmarks/gpqa-diamond
- Comparativa AA Claude Haiku 5.5 vs Claude Sonnet 5.5: https://artificialanalysis.ai/models/comparisons/claude-haiku-5-5-high-vs-claude-sonnet-5-5
- Comparativa AA GPT-6 Luna vs GLM-5.3-Flash: https://artificialanalysis.ai/models/comparisons/gpt-6-luna-high-vs-glm-5-3-flash
- Comparativa AA GPT-6 Luna vs GPT-6 Sol: https://artificialanalysis.ai/models/comparisons/gpt-6-luna-vs-gpt-6-sol-xhigh
