# Zual/Triolet-1.7B

## Resumen

Triolet 1.7B es un modelo de razonamiento de 1.700 millones de parametros cuyos pesos estan cuantizados de forma nativa a valores ternarios (−1, 0 y +1), es decir, 1,58 bits por peso. Lo desarrolla Luc Pommeret en el LISN (Laboratoire Interdisciplinaire des Sciences du Numerique) de la Universidad Paris-Saclay, y deriva del modelo base LiquidAI/LFM3-1.7B mediante cuantizacion consciente del entrenamiento (QAT) y destilacion. Su propuesta central es radical: un modelo que pesa 354,5 MB, se ejecuta integramente en el navegador con WebAssembly y WebGPU, funciona sin conexion una vez cargado y habla frances e ingles.

La relevancia del modelo no esta en su calidad absoluta sino en la relacion tamano/capacidad: consigue un 67,3 % de media en nueve benchmarks declarados, frente al 78,8 % de su profesor LFM3-1.7B (que ocupa 3,46 GB) y el 62,3 % de Ternary-Bonsai-2-2B, un modelo mayor. Es decir, retiene buena parte del rendimiento del profesor con una decima parte del espacio.

Tecnicamente es un transformer derivado de la familia LFM3 de LiquidAI, con soporte declarado para llama.cpp, Ollama, Transformers, vLLM y MLX, ademas de un motor propio en el navegador. La ficha se basa exclusivamente en los datos publicados por el autor en la model card; no se han verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LiquidAI/LFM3-1.7B, con pesos ternarios (−1, 0, +1) |
| Parametros totales | 1.728.801.536 (1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Ternaria nativa (1,58 bits por peso, QAT); fichero GGUF Q2_0 de 497 MB; pesos ternarios de 354,5 MB para navegador |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | lfm1.0 (licencia del modelo base LiquidAI) |
| Formato de pesos | safetensors, GGUF, MLX; requiere custom_code en Transformers |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B y se somete a un proceso de cuantizacion ternaria consciente del entrenamiento (quantization-aware training) combinado con destilacion desde el profesor original. Los pesos finales solo toman tres valores (−1, 0, +1), lo que reduce el almacenamiento a 354,5 MB de pesos mas 3,9 MB de tokenizer, aproximadamente una decima parte de los 3,46 GB del modelo base. La model card menciona el uso de transformadas de Hadamard (tag "hadamard"), una tecnica habitual para reducir el error de cuantizacion en pesos de muy baja precision. No se especifican el numero de tokens de entrenamiento ni la composicion exacta del dataset.

El entrenamiento combina datos de razonamiento, matematicas, codigo e instrucciones multilingues. Entre los datasets declarados figuran nvidia/OpenScienceReasoning-2, nvidia/OpenMathInstruct-2, AI-MO/NuminaMath-CoT, nvidia/OpenCodeInstruct, ise-uiuc/Magicoder-Evol-Instruct-110K, BAAI/TACO, deepmind/code_contests, HuggingFaceTB/smoltalk2, allenai/IF_multi_constraints_upto5, MiniMaxAI/SynLogic, angeluriot/french_instruct, PleIAs/SYNTH y varios conjuntos de post-entrenamiento de kurakurai (Luth-2) y Nemotron. La presencia de datasets de post-entrenamiento con RL (kurakurai/Luth-2-Post-Training-RL, nvidia/Nemotron-RL-instruction_following, nvidia/Nemotron-RL-ReasoningGym-v1) sugiere etapas de refuerzo para instrucciones y razonamiento, aunque el detalle del pipeline no se publica.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Razonamiento paso a paso, con enfasis en aritmetica y matematicas escolares (GSM8K 90,1 %, MATH-500 83,6 %).
- Seguimiento de instrucciones con formato estricto (IFEval 92,1 % prompt-level strict).
- Generacion de codigo (LiveCodeBench v6 pass@1 27,4 %).
- Razonamiento multietapa y de sentido comun (MuSR 59,7 %).
- Conocimiento general y cientifico limitado (MMLU-Redux 70,2 %, GPQA Diamond 38,9 %).
- Ejecucion en navegador con WebAssembly y WebGPU, con cache local y funcionamiento offline.
- En la demo web, busqueda en Wikipedia bajo decision del propio modelo y calculadora exacta para aritmetica.
- Soporte declarado en llama.cpp, Ollama, Transformers, vLLM y MLX.
- No se declara soporte de tool calling generico, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente offline en navegador: la demo oficial descarga el modelo una vez (354,5 MB), lo cachea y responde sin conexion. Adecuado para entornos con conectividad intermitente o requisitos de privacidad, ya que ninguna consulta sale del dispositivo.
- Tutoria de matematicas escolares: con un 90,1 % en GSM8K y un 83,6 % en MATH-500, el modelo puede resolver y explicar problemas paso a paso en frances o ingles, integrado en una aplicacion educativa ligera.
- Procesamiento de texto en el movil: a 20,7 tokens/s en un iPhone 11 (2019) dentro del navegador, sirve para resumen, reescritura o extraccion de datos en aplicaciones moviles sin backend.
- Generacion de codigo asistida en local: con soporte en Ollama (`ollama run hf.co/LISNlab/Triolet-1.7B:Q2_0`) y llama.cpp, puede integrarse en editores o scripts de automatizacion para autocompletar y explicar fragmentos, aceptando su precision limitada (27,4 % pass@1 en LiveCodeBench v6).
- Cumplimiento de formatos estrictos en pipelines: su 92,1 % en IFEval lo hace util para tareas de transformacion de texto con plantillas fijas (JSON, listas, resumenes con restricciones) donde el coste de un modelo mayor no se justifica.
- Despliegue en dispositivos edge sin GPU: el fichero Q2_0 de 497 MB cabe en cualquier equipo y permite inferencia en CPU con llama.cpp o en Apple Silicon con MLX, sin necesidad de infraestructura dedicada.
- Prototipado rapido de agentes conversacionales: la ventana de contexto no esta documentada, pero el modelo permite iterar sobre flujos de dialogo multi-turno en frances e ingles antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Triolet 1.7B |
|---|---|---|
| IFEval | Prompt-level strict accuracy (%) | 92,1 |
| IFBench | Prompt-level strict accuracy (%) | 55,7 |
| Multi-IF (turno 1) | Strict accuracy (%) | 88,1 |
| GSM8K | Accuracy (%) | 90,1 |
| MATH-500 | Accuracy (%) | 83,6 |
| MMLU-Redux | Accuracy (%) | 70,2 |
| MuSR | Accuracy (%) | 59,7 |
| GPQA Diamond | Accuracy (%) | 38,9 |
| LiveCodeBench v6 | Pass@1 (%) | 27,4 |

Media agregada segun el autor: 67,3 % en nueve benchmarks (primera ejecucion de muestreo), frente a 78,8 % de LFM3-1.7B y 62,3 % de Ternary-Bonsai-2-2B. La model card no detalla la configuracion de evaluacion (temperatura, numero de muestras, prompts).

## Requisitos de hardware

- VRAM estimada: aproximadamente 500 MB en el navegador segun el autor; el fichero GGUF Q2_0 ocupa 497 MB, por lo que la inferencia en CPU requiere menos de 1 GB de RAM.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU, navegador (WebGPU en chips Apple) y dispositivos moviles. Cualquier GPU consumer reciente es sobredimensionada para estos pesos.
- Cabe en cualquier GPU consumer, incluso integradas, y en telefonos moviles (20,7 tokens/s en un iPhone 11 de 2019).
- Opciones de despliegue: navegador (WebAssembly/WebGPU), llama.cpp (build b12887 o posterior, con soporte LFM3 fusionado en ggml-org/llama.cpp#33387), Ollama, Transformers (requiere custom_code), vLLM y MLX.
- Latencia y throughput: 20,7 tokens/s en iPhone 11 en navegador; no se publican cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triolet 1.7B | 1,7 B (ternario, 354,5 MB) | No disponible | 67,3 % media en 9 benchmarks | lfm1.0 | Hugging Face, Ollama, navegador |
| LiquidAI/LFM3-1.7B (profesor) | 1,7 B (3,46 GB) | No disponible | 78,8 % media en 9 benchmarks | lfm1.0 | Hugging Face |
| Ternary-Bonsai-2-2B | 2 B (ternario) | No disponible | 62,3 % media en 9 benchmarks | No disponible | No disponible |

La comparativa se limita a los datos aportados por el autor; no se dispone de resultados independientes ni de especificaciones de contexto para ninguno de los tres modelos.

## Limitaciones y advertencias

- Modelo pequeno: el autor advierte explicitamente que conoce muchos menos hechos que un asistente de frontera y que, sin herramienta de busqueda, a menudo afirma datos erroneos con seguridad. Riesgo alto de alucinacion en conocimiento factual.
- Cobertura linguistica limitada a frances e ingles; no se declara soporte de castellano.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar cargas de trabajo con entradas largas.
- Rendimiento en codigo modesto (27,4 % pass@1 en LiveCodeBench v6) y en conocimiento cientifico avanzado (38,9 % en GPQA Diamond); no apto para tareas de alta exigencia en esos dominios.
- Los benchmarks son declarados por el autor, con `verified: false`, y no se detalla la metodologia de evaluacion.
- Licencia lfm1.0 (licencia del modelo base LiquidAI): es necesario revisar sus terminos antes de un uso comercial, ya que puede imponer restricciones adicionales.
- Requiere `custom_code` en Transformers, lo que implica ejecutar codigo del repositorio; conviene auditar antes de desplegar en produccion.
- El soporte en llama.cpp depende de una version concreta (b12887 o posterior); versiones anteriores no cargaran los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zual/Triolet-1.7B
- Demo en navegador: https://triolet.pages.lisn.upsaclay.fr/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/LISNlab/Triolet-1.7B-demo
- Articulo (ingles): https://triolet.pages.lisn.upsaclay.fr/triolet-en.html
- Articulo (frances): https://triolet.pages.lisn.upsaclay.fr/triolet.html
- Codigo del motor y la pagina: https://gitlab.lisn.upsaclay.fr/triolet/triolet.pages.lisn.upsaclay.fr
- Detalles tecnicos: TECHNICAL.md (en el repositorio del modelo)
- Pull request de soporte LFM3 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33387
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
