# Zesearch/Zevo-General-L1

## Resumen

Zevo-General-L1 es un modelo de lenguaje de tipo instructivo publicado por Zesearch, derivado mediante fine-tuning supervisado (SFT) del modelo base allenai/Olmo-3-1125-32B de AI2. Forma parte del programa Zevo de "evolución autónoma de modelos" en nivel de autonomía L1, en el que el sistema Zevo selecciona la iteración y la etapa de entrenamiento mientras el usuario define las decisiones de datos, método y modelo base. La release corresponde a la iteración 3, seleccionada por validación y no necesariamente la última entrenada.

El modelo se distribuye como pesos completos en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 64,5 GB, coherente con un transformer denso de aproximadamente 32 000 millones de parámetros. Está orientado a generación de texto conversacional y razonamiento general en inglés, y su interés principal reside en que documenta un experimento reproducible de evolución autónoma de modelos con journal de ejecución público, más que en un salto de capacidades frente al modelo base.

La relevancia actual es doble: por un lado, ofrece una instantánea de hasta dónde llega un pipeline automático de SFT sobre un base fuerte; por otro, publica resultados de validación y test separados, lo que permite auditar la selección de checkpoint y detectar sobreajuste a las métricas de validación (66,97 % de media en validación frente a 48,18 % en test).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de allenai/Olmo-3-1125-32B) |
| Parametros totales | Aproximadamente 32 000 millones (el campo safetensors del repo indica 1.053.696, dato inconsistente con el tamano del repo de 64,5 GB y con el modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones de terceros no confirmadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo del checkpoint allenai/Olmo-3-1125-32B, un transformer denso de la familia OLMo 3 de AI2. La etapa de entrenamiento seleccionada es SFT (supervised fine-tuning), es decir, ajuste supervisado sobre datos de instrucciones y conversacion, sin que la model card documente etapas posteriores de RLHF o DPO. La iteracion retenida es la 3, elegida por validacion; los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint, lo que reduce (aunque no elimina) el sesgo de seleccion sobre el conjunto de test.

La innovacion destacable no es arquitectonica sino metodologica: el modelo se produce mediante un proceso de "evolucion autonoma" en el que el sistema Zevo decide los detalles de ejecucion (iteraciones, etapas, hiperparametros) bajo restricciones fijadas por el usuario. El run publico incluye journal de experimentos e historial de entrenamiento. La release contiene unicamente pesos de inferencia, tokenizer, configuracion y metadatos de evaluacion; excluye estado del optimizador y logs internos de ejecucion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles de la funcion de perdida.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con plantilla de chat incluida en el repositorio.
- Razonamiento matematico: rendimiento alto en GSM8K (94,39 % en validacion) y MATH (74,41 % en test), con caida marcada en problemas de competicion (AIME 2024 y 2025 al 10,00 %).
- Razonamiento logico y de sentido comun: ARC Challenge 91,97 %, FOLIO 63,24 %, BigBenchHard 60,64 %.
- Generacion de codigo: HumanEval+ 77,44 %, MBPP+ 63,49 %, con rendimiento bajo en CodeContests (10,00 %) y moderado en LiveCodeBench v3 (33,50 %).
- Seguimiento de instrucciones verificables: IFEval 86,14 %, aunque IFBench cae a 31,33 %.
- Conocimiento enciclopedico: MMLU 79,93 %, OpenBookQA 89,56 %, GPQA Main 44,42 %.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modelo no declara modo thinking ni etiquetas think.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Asistente conversacional de dominio general en ingles: el modelo puede mantener dialogos multi-turno con una plantilla de chat estandar y un win rate del 67,03 % frente a referencia en Dolly, adecuado para prototipos de atencion al cliente en ingles.
- Resolucion de problemas matematicos de nivel escolar y preuniversitario: con un 94,39 % en GSM8K, es util para tutoria automatica y generacion de ejercicios resueltos paso a paso en entornos educativos.
- Generacion y revision de codigo en pipelines de desarrollo: HumanEval+ al 77,44 % permite usarlo como asistente de autocompletado y generacion de tests unitarios en repositorios Python, integrado via la API de transformers o servidores compatibles con OpenAI.
- Evaluacion de pipelines de evolucion autonoma de modelos: investigadores pueden reproducir el run publico y comparar el checkpoint retenido con el modelo base para estudiar el efecto del SFT automatico.
- Clasificacion y respuesta sobre conocimiento general: con MMLU cercano al 80 %, sirve para sistemas de pregunta-respuesta extractiva en documentacion tecnica en ingles.
- Generacion de datos sinteticos de instrucciones: el modelo puede producir pares instruccion-respuesta para aumentar datasets de SFT, dado su buen seguimiento de formato en IFEval (86,14 %).
- Razonamiento logico estructurado en tareas de tipo puzzle: con ARC Challenge al 91,97 %, es adecuado para validar soluciones de problemas de logica formal en entornos de investigacion.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las suites de validacion y test usan conjuntos distintos y no son intercambiables.

| Benchmark | Split | Score (%) |
|---|---|---:|
| MATH-Hard | Validacion | 51,37 |
| GSM8K | Validacion | 94,39 |
| ARC Challenge | Validacion | 91,97 |
| FOLIO | Validacion | 63,24 |
| CodeContests | Validacion | 10,00 |
| MBPP | Validacion | 58,43 |
| Verifiable IF (strict) | Validacion | 78,60 |
| Length & Structure (strict) | Validacion | 70,67 |
| OpenBookQA | Validacion | 89,56 |
| MMLU Validation | Validacion | 79,14 |
| Dolly (win rate vs referencia) | Validacion | 67,03 |
| Multi-turn Context (win rate vs referencia) | Validacion | 49,20 |
| MATH | Test | 74,41 |
| AIME 2024 | Test | 10,00 |
| AIME 2025 | Test | 10,00 |
| OMEGA | Test | 17,87 |
| BigBenchHard | Test | 60,64 |
| ZebraLogic | Test | 26,80 |
| AGIEval English | Test | 73,49 |
| HumanEval+ | Test | 77,44 |
| MBPP+ | Test | 63,49 |
| IFEval | Test | 86,14 |
| IFBench | Test | 31,33 |
| MMLU | Test | 79,93 |
| PopQA | Test | 28,77 |
| GPQA Main | Test | 44,42 |
| AlpacaEval LC (GPT-4.1) | Test | 52,65 |
| LiveCodeBench v3 | Test | 33,50 |

Medias agregadas: suite de validacion 66,97 %, suite de test 48,18 %. La model card incluye comparaciones de referencia: baseline inicial en test 27,17 % y checkpoint de referencia humano en test 48,37 %, con la advertencia de que pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 64 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere 2x A100 80 GB, 2x H100 80 GB o una H200 141 GB con tensor parallelism.
- Cuantizacion a 8 bits: alrededor de 32 GB de pesos, viable en una A100 40 GB o H100 80 GB; a 4 bits, alrededor de 16-18 GB, lo que permite ejecucion en una RTX 4090 24 GB o RTX 5090 con llama.cpp o vLLM con cuantizacion AWQ/GPTQ (no confirmadas oficialmente para este modelo).
- GPU recomendadas: H100 80 GB, A100 80 GB, H200 para precision completa; RTX 4090 o RTX 6000 Ada para cuantizaciones de 4-8 bits.
- Opciones de despliegue: transformers con accelerate y device_map="auto" (soporte oficial), vLLM y TGI para serving en produccion, llama.cpp/Ollama para cuantizaciones GGUF generadas por la comunidad.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zevo-General-L1 | ~32B (denso) | No disponible | Apache 2.0 | Pesos completos en HF |
| allenai/Olmo-3-1125-32B (base) | ~32B (denso) | No disponible | Apache 2.0 | Pesos completos en HF |
| Modelos instructivos de ~30B de la misma generacion (p. ej. Qwen, Llama) | 30-35B | No disponible | Variable (Apache 2.0 o licencias comunitarias) | Pesos completos en HF |

No se dispone de resultados de benchmarks comparativos directos con otros modelos en la informacion proporcionada; los unicos datos de referencia son el baseline inicial (27,17 % en test) y el checkpoint de referencia humano (48,37 % en test) citados en la model card.

## Limitaciones y advertencias

- Brecha de generalizacion: la media de validacion (66,97 %) supera en casi 19 puntos a la de test (48,18 %), lo que sugiere sobreajuste a las metricas de validacion o diferencias de dificultad entre splits; no debe asumirse el rendimiento de validacion en produccion.
- Rendimiento bajo en razonamiento de competicion: AIME 2024 y 2025 al 10,00 %, OMEGA 17,87 % y ZebraLogic 26,80 %, lo que limita su uso en tareas de razonamiento complejo sin herramientas externas.
- Codigo competitivo debil: CodeContests 10,00 % y LiveCodeBench v3 33,50 %; no es adecuado como sustituto de modelos especializados en programacion competitiva.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: la model card advierte explicitamente de que las salidas pueden ser incorrectas o sesgadas; no se documentan evaluaciones de sesgo ni de seguridad.
- Licencia: Apache 2.0 permite uso comercial, pero la model card remite a la licencia del modelo base (allenai/Olmo-3-1125-32B), que debe verificarse por separado antes de desplegar en produccion.
- Tool calling y agentes: no documentados, por lo que no se recomienda asumir soporte de function calling sin validacion propia.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar cargas con documentos largos.
- Inconsistencia de metadatos: el campo de parametros safetensors del repo (1.053.696) no cuadra con el tamano del repositorio ni con el modelo base; conviene verificar el numero real de parametros al cargar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-General-L1
- Run publico del experimento: https://console.zevoai.dev/runs/0d6cc735-2c10-4900-a505-55736f2be583?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Zevo General: https://huggingface.co/collections/Zesearch/zevo-general-6b14ab4ee43bb49d959e0f39
- Modelo base: https://huggingface.co/allenai/Olmo-3-1125-32B
