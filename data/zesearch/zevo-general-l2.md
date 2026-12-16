# Zesearch/Zevo-General-L2

## Resumen

Zevo-General-L2 es un modelo de lenguaje de 32.233.522.176 parametros (~32,2 B) desarrollado por Zesearch mediante un proceso de evolucion autonoma de modelos en nivel de autonomia L2. Se trata de un fine-tuning por SFT (supervised fine-tuning) del modelo base allenai/Olmo-3-1125-32B, orientado a generacion de texto conversacional e instrucciones en ingles. La iteracion seleccionada para el checkpoint publicado es la 7, elegida por validacion y no necesariamente la ultima entrenada.

El modelo se publica en formato completo de pesos (safetensors) bajo licencia Apache 2.0, con un tamano de repositorio de 64,5 GB. Su relevancia radica en que documenta de forma abierta el proceso de entrenamiento autonomo (journal de ejecucion publico, run ID y metadatos de evaluacion), lo que permite reproducir y auditar la metodologia de evolucion de modelos, un area emergente en la investigacion de IA open source.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de allenai/Olmo-3-1125-32B; detalles internos no disponibles) |
| Parametros totales | 32.233.522.176 (~32,2 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato completo, sin cuantizar) |

## Arquitectura y entrenamiento

El modelo parte de allenai/Olmo-3-1125-32B y se somete a un proceso de instruction tuning mediante SFT. Segun la model card, el metodo de entrenamiento y el modelo base son especificados por el usuario, mientras que los datos de entrenamiento y los detalles de ejecucion son elegidos por Zevo dentro de un proceso de evolucion autonoma en nivel L2. El checkpoint publicado corresponde a la iteracion 7 y fue seleccionado por validacion; los resultados de test se evaluaron de forma independiente y no se usaron para la seleccion del checkpoint.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El run publico (ID 48631e2c-c855-49a7-bf2f-84fcce4306fd) expone el journal del experimento y el historial de entrenamiento, pero esos detalles no se recogen en la informacion proporcionada. La release incluye pesos de inferencia, tokenizer, ficheros de configuracion y metadatos de evaluacion; excluye el estado del optimizador y los logs internos de ejecucion.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (chat template incluida en el repositorio).
- Razonamiento y matematicas: los benchmarks de validacion muestran GSM8K al 93,93 % y MATH-Hard al 50,14 %; en test, MATH al 74,53 %.
- Generacion de codigo: HumanEval+ al 73,78 % y MBPP+ al 61,11 % en test.
- Seguimiento de instrucciones: IFEval al 83,92 % en test y Verifiable IF (strict) al 74,60 % en validacion.
- Conocimiento general: MMLU al 79,50 % en test y OpenBookQA al 89,56 % en validacion.
- Razonamiento de sentido comun y logico: ARC Challenge al 91,97 % y FOLIO al 66,67 % en validacion; BigBenchHard al 74,63 % en test.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el benchmark Multi-turn Context (custom reference win rate) obtiene 49,60 % en validacion.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre evolucion autonoma de modelos: el checkpoint y su run publico permiten estudiar como un proceso autonomo selecciona datos y configuraciones de SFT, comparando la iteracion 7 frente al baseline inicial (27,17 % en test) y la referencia humana (48,37 % en test).
- Asistente conversacional en ingles para dominio general: el modelo alcanza 83,92 % en IFEval y 67,94 % de win rate en Dolly, lo que lo hace adecuado para prototipos de chat con instrucciones verificables.
- Generacion asistida de codigo en pipelines internos: con 73,78 % en HumanEval+ y 61,11 % en MBPP+, puede emplearse como generador de funciones y tests en entornos de desarrollo con revision humana.
- Resolucion de problemas matematicos de nivel escolar y competicion moderada: GSM8K al 93,93 % lo hace util para tutoria automatizada de aritmetica y algebra basica; para AIME (13,33 % en 2024, 6,67 % en 2025) no es adecuado sin herramientas externas.
- Evaluacion comparativa de metodos de instruction tuning: los resultados de validacion y test separados permiten usar el modelo como referencia en estudios de SFT frente a otros metodos.
- Base para fine-tuning posterior en dominios especificos en ingles: al publicarse pesos completos en safetensors bajo Apache 2.0, puede servir como punto de partida para ajustes adicionales con datos propios.
- Clasificacion y respuesta a preguntas de conocimiento general: MMLU al 79,50 % y OpenBookQA al 89,56 % permiten usarlo en tareas de QA extractivo y de opcion multiple en ingles.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; validacion y test usan conjuntos distintos y no son intercambiables):

| Benchmark | Split | Score (%) |
|---|---|---:|
| Suite average | Validacion | 66,56 |
| Suite average | Test | 47,00 |
| Baseline inicial (paper) | Test | 27,17 |
| Human Ref. (paper) | Test | 48,37 |
| MATH-Hard | Validacion | 50,14 |
| GSM8K | Validacion | 93,93 |
| ARC Challenge | Validacion | 91,97 |
| FOLIO | Validacion | 66,67 |
| CodeContests | Validacion | 7,50 |
| MBPP | Validacion | 62,05 |
| Verifiable IF (strict) | Validacion | 74,60 |
| Length & Structure (strict) | Validacion | 64,67 |
| OpenBookQA | Validacion | 89,56 |
| MMLU Validation | Validacion | 80,07 |
| Dolly (custom reference win rate) | Validacion | 67,94 |
| Multi-turn Context (custom reference win rate) | Validacion | 49,60 |
| MATH | Test | 74,53 |
| AIME 2024 | Test | 13,33 |
| AIME 2025 | Test | 6,67 |
| OMEGA | Test | 18,14 |
| BigBenchHard | Test | 74,63 |
| ZebraLogic | Test | 25,20 |
| AGIEval English | Test | 73,27 |
| HumanEval+ | Test | 73,78 |
| MBPP+ | Test | 61,11 |
| IFEval | Test | 83,92 |
| IFBench | Test | 28,00 |
| MMLU | Test | 79,50 |
| PopQA (alias substring match) | Test | 28,67 |
| GPQA Main | Test | 42,63 |
| AlpacaEval LC (GPT-4.1) | Test | 34,97 |
| LiveCodeBench v3 | Test | 33,66 |

La comparacion con baseline y Human Ref. sigue las tablas del paper; los baselines compartidos se promedian entre evaluaciones de referencia y se excluye el baseline flagged de Medicine L2. Human Ref. denota un checkpoint de referencia disenado por humanos, no precision humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 32,2 B de parametros en safetensors, la carga en precision completa (fp16/bf16) requiere del orden de 64 GB de VRAM; en cuantizacion de 8 bits, aproximadamente 32 GB; en 4 bits, alrededor de 16-18 GB (estimaciones derivadas del tamano de parametros, no confirmadas por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo en precision completa encaja en A100 80 GB o H100 80 GB; en consumer GPU solo cabria con cuantizacion agresiva (por ejemplo, RTX 4090 de 24 GB con 4 bits), sin datos de rendimiento confirmados.
- Opciones de despliegue: la model card solo documenta carga con transformers, torch y accelerate mediante AutoModelForCausalLM y AutoTokenizer. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-General-L2 | ~32,2 B | no disponible | MMLU 79,50 % (test); IFEval 83,92 %; suite test 47,00 % | Apache 2.0 | Pesos completos en Hugging Face |
| allenai/Olmo-3-1125-32B (base) | ~32 B (segun nombre) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de ~30 B en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de terceros de la misma categoria; la unica referencia directa es el modelo base y los valores de baseline y Human Ref. del paper (27,17 % y 48,37 % en test, respectivamente).

## Limitaciones y advertencias

- Sesgos conocidos: la model card advierte de que las salidas pueden ser incorrectas o sesgadas; no se detallan sesgos especificos.
- Riesgo de alucinacion: la model card indica que las puntuaciones describen la suite de evaluacion reportada y no establecen fiabilidad en entradas arbitrarias; PopQA al 28,67 % y GPQA Main al 42,63 % sugieren un conocimiento factual limitado.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0, pero el uso esta sujeto a la licencia y terminos del modelo base allenai/Olmo-3-1125-32B enlazados en la model card.
- Caveats para produccion: el modelo se publica para investigacion sobre evolucion autonoma de modelos; la seleccion del checkpoint es por validacion (iteracion 7, no necesariamente la ultima); el rendimiento en test (47,00 %) es inferior al de validacion (66,56 %), lo que sugiere riesgo de sobreajuste a la suite de validacion; no hay documentacion de tool calling, agentes ni cuantizaciones.
- El repositorio excluye estado del optimizador y logs internos de ejecucion, por lo que la reproducibilidad completa del entrenamiento no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Zesearch/Zevo-General-L2
- Modelo base: https://huggingface.co/allenai/Olmo-3-1125-32B
- Paper: https://arxiv.org/pdf/2612.22933
- Run publico: https://console.zevoai.dev/runs/48631e2c-c855-49a7-bf2f-84fcce4306fd?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Instruction Tuning: https://huggingface.co/collections/Zesearch/zevo-instruction-tuning-6b14ab4ee43bb49d959e0f39
