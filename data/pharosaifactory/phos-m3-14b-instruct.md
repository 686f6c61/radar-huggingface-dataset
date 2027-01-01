# PharosAIFactory/Phos-M3-14B-instruct

## Resumen

Phos-M3-14B-instruct es un modelo de lenguaje de 14.000 millones de parametros, ajustado por instrucciones, desarrollado por PharosAIFactory dentro del proyecto PHAROS AI Factory. Se construye sobre Ministral 3 14B y constituye la etapa final de la familia Phos-M3-14B, tras un preentrenamiento continuado sobre unos 206.000 millones de tokens de datos en griego y otras lenguas europeas (Phos-M3-14B-base) y una fase de supervised fine-tuning (Phos-M3-14B-sft).

El modelo esta especializado en griego y en el resto de lenguas europeas, con capacidad multimodal de entrada (texto e imagenes) y salida de texto. La etapa final combina aprendizaje por refuerzo con recompensas verificables en matematicas y codigo, recompensas basadas en rubricas para chat y tool calling, contexto largo, traduccion, conocimiento factual con abstencion recompensada y seguridad, ademas de destilacion on-policy multi-profesor.

Su relevancia radica en que, entre los modelos no-thinking evaluados por el autor, obtiene los mejores resultados en examenes griegos, cultura, seguimiento de instrucciones y traduccion, y mejora de forma notable respecto a Ministral-3-14B-Instruct-2512 en griego, seguridad, matematicas y codigo. La licencia Apache 2.0 facilita su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con codificador de vision (Ministral 3 14B) |
| Parametros totales | 13.945.031.680 (aproximadamente 14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego y unas 40 lenguas europeas (entre ellas en, el, grc, bg, cs, da, de, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, sk, sl, sv, be, ca, eu, gl, hy, hyw, is, la, mk, nb, nn, ru, sq, sr, tr, uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |
| Tamano del repositorio | 27.9 GB |
| Tokenizer | Tokenizer original de Ministral 3 |
| Entrada / salida | Texto e imagenes como entrada; texto como salida |

## Arquitectura y entrenamiento

Phos-M3-14B-instruct parte de Ministral 3 14B, un transformer denso con codificador de vision. La cadena de entrenamiento consta de tres fases: preentrenamiento continuado sobre aproximadamente 206.000 millones de tokens en griego y datos de lenguas europeas, supervised fine-tuning posterior y, finalmente, una serie de etapas de aprendizaje por refuerzo con destilacion on-policy multi-profesor. Las recompensas del RL cubren matematicas y codigo verificables, chat basado en rubricas, tool calling, contexto largo, traduccion, conocimiento factual con abstencion recompensada y seguridad. El checkpoint publicado es una fusion de pesos de los checkpoints finales de RL.

El modelo no dispone de un modo de razonamiento separado (no es un modelo thinking); en tareas de matematicas y codigo suele redactar el razonamiento dentro de la propia respuesta. El ajuste se centra en griego y en las principales lenguas de la Union Europea, y las evaluaciones publicadas se limitan por ahora a griego e ingles; el autor indica que las evaluaciones del resto de lenguas se anadiran en una actualizacion posterior.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones complejas, con un score IFEval-el de 81.3 en prompt strict.
- Razonamiento matematico y generacion de codigo, reforzados mediante RL con recompensas verificables.
- Entrada multimodal: acepta imagenes junto con texto (pipeline image-text-to-text) y produce respuestas de texto.
- Tool calling / function calling, entrenado especificamente en la fase de RL.
- Capacidades multilingues en unas 40 lenguas europeas, con foco especial en griego, tanto en comprension como en traduccion (en↔el).
- Conocimiento factual de cultura griega (Greek Culture Bench, examenes Panhelenicos, examen de funcionarios ASEP, medicina griega).
- Abstencion recompensada en preguntas factuales, orientada a reducir respuestas inventadas.
- Contexto largo de hasta 256K tokens, aunque el autor advierte que la calidad en tareas de contexto largo esta por debajo de los mejores modelos abiertos.
- No dispone de modo thinking separado; el razonamiento se escribe de forma explicita dentro de la respuesta.

## Casos de uso

- Atencion al cliente en griego: conversaciones multi-turno con contexto de hasta 256K tokens para gestionar historiales largos de cliente y documentacion de producto. El modelo esta ajustado para rechazar peticiones daninas en griego de forma mas fiable (StrongREJECT-el 0.024 frente a 0.617 en Ministral-3-14B-Instruct).
- Traduccion en↔el de calidad cultural: el modelo obtiene 69.2 chrF en Cultural MT en↔el y 41.0 BLEU en WMT24++ en→el, adecuado para localizacion de contenido con matices culturales griegos.
- Generacion y revision de codigo asistida: con soporte de tool calling y codigo reforzado por RL, puede integrarse en pipelines de CI/CD para generar parches, escribir tests y resolver incidencias a partir de documentacion tecnica.
- Razonamiento matematico asistido: para herramientas educativas o de resolucion de problemas, el modelo escribe el razonamiento dentro de la respuesta, lo que facilita la exposicion del proceso al usuario.
- Documentacion multimodal: al aceptar texto e imagenes, puede describir diagramas, capturas de pantalla o formularios y extraer informacion estructurada en ingles o griego.
- Analisis de documentos legales o administrativos griegos: su rendimiento en examenes ASEP (81.2) y conocimiento medico griego (72.9) permite aplicaciones en administracion publica y salud con revision humana.
- Agentes automatizados con multi-step reasoning: el tool calling entrenado en RL y el contexto largo posibilitan despliegues de agentes que consultan APIs externas en entornos multilingues europeos.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentajes salvo indicacion; en negrita el mejor score entre los modelos no-thinking). Los dos ultimos modelos van en modo thinking y se muestran en cursiva como referencia, ya que consumen muchos mas tokens de salida.

### Griego

| Benchmark | Phos instruct | Phos sft | Ministral-3-14B-Instruct | Qwen3.5-9B | Gemma-4-12B-it | Apertus-v1.5-70B | EuroLLM-22B | Llama-Krikri-8B | Qwen3.5-9B (thinking) | Gemma-4-12B-it (thinking) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MMLU-Pro (el) | 66.3 | 61.7 | 48.5 | 61.0 | **67.1** | 45.3 | 35.7 | 32.9 | 73.5 | 75.8 |
| Panhellenic exams | **64.5** | 60.7 | 60.5 | 59.6 | 55.2 | 50.0 | 42.9 | 40.7 | 69.8 | 68.6 |
| Protipa exams | **69.0** | 65.5 | 63.4 | 68.4 | 63.2 | 58.9 | 49.2 | 47.8 | 74.6 | 72.7 |
| Greek Culture Bench | **54.7** | 54.5 | 46.5 | 46.6 | 45.1 | 50.5 | 43.9 | 49.4 | 52.3 | 52.3 |
| IFEval (el), prompt strict | **81.3** | 74.5 | 50.3 | 68.0 | 74.5 | 74.3 | 58.6 | 60.8 | 81.0 | 83.2 |
| Cultural MT en↔el (chrF) | **69.2** | 67.7 | 61.2 | 64.4 | 65.9 | 69.2 | 66.4 | 56.9 | 65.9 | 67.0 |
| WMT24++ en→el (BLEU) | **41.0** | 39.8 | no disponible | 33.3 | 36.0 | 39.1 | 40.0 | 36.4 | 34.4 | 36.9 |

Nota del autor sobre WMT24++: el score de Ministral (10.5 BLEU) se descarta por inconsistencia con sus demas resultados de traduccion y se omite hasta repetir la evaluacion.

### Conocimiento griego (opcion multiple, lm-evaluation-harness)

| Benchmark | Phos instruct | Phos sft | Ministral-3-14B-Instruct | Qwen3.5-9B | Apertus-v1.5-70B | EuroLLM-22B | Llama-Krikri-8B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MMLU (el) | **69.4** | 68.7 | 65.7 | 66.8 | 62.1 | 59.3 | 52.4 |
| Global-MMLU (el) | 71.5 | **71.9** | 70.5 | 68.8 | 62.7 | 62.3 | 56.4 |
| INCLUDE (el) | 72.3 | **73.6** | 72.6 | 72.1 | 65.8 | 64.9 | 60.9 |
| Belebele (el) | 92.0 | **92.4** | 92.0 | 92.0 | 89.7 | 87.1 | 87.4 |
| ASEP civil-service exams | **81.2** | 80.8 | 75.1 | 76.9 | 74.3 | 70.6 | 69.9 |
| Greek medical MCQA | **72.9** | 72.2 | 70.1 | 68.8 | 57.4 | 61.3 | 55.1 |
| DemosQA | **52.8** | 51.7 | 46.2 | 46.8 | 51.5 | 44.0 | 45.2 |

Gemma-4 no presenta resultados en estas tareas de log-likelihood porque su rendimiento esta cerca del azar (por ejemplo, 31% en Belebele de 4 opciones), lo que el autor atribuye a un problema de evaluacion.

### Razonamiento, codigo y seguimiento de instrucciones

La model card incluye una tercera tabla sobre razonamiento, codigo, seguimiento de instrucciones, agentes y contexto largo, pero la informacion disponible se corta en el encabezado de esa tabla, por lo que no se dispone de sus valores. El resumen del autor adelanta, sin embargo, mejoras frente a Ministral-3-14B-Instruct-2512 en AIME 2025 (30.6 → 72.5) y LiveCodeBench v6 (36.7 → 66.1), y un StrongREJECT-el de 0.024 (rechazo de peticiones daninas en griego) frente a 0.617.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en precision completa (13.9B parametros) serian necesarios aproximadamente 28 GB solo para los pesos del modelo, mas la cache KV; el repo ocupa 27.9 GB. Con cuantizacion en 8 bits el requisito rondaria los 14-16 GB y en 4 bits unos 8-9 GB, aunque el autor no publica valores oficiales.
- GPU recomendadas: para pesos en bf16/fp16 se necesitan GPUs de centro de datos como A100 40GB/80GB, H100 o L40S; la longitud de contexto de 256K incrementa notablemente la cache KV y puede requerir configuraciones multi-GPU o attention optimizada.
- GPU de consumo: con cuantizacion 4 bits el modelo cabe previsiblemente en una RTX 4090 (24 GB) o RTX 3090, y con 8 bits en GPUs de 24-32 GB; el autor no publica curvas oficiales de VRAM.
- Despliegue: la libreria indicada es transformers; el autor no documenta recetas para vLLM, llama.cpp, Ollama o TGI, aunque los formatos safetensors son compatibles con servidores de inferencia tipo vLLM/TGI.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (destacado) | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Phos-M3-14B-instruct | 13.9B | Hasta 256K | MMLU-Pro-el 66.3; Panhellenic 64.5; IFEval-el 81.3; WMT24++ en→el 41.0 BLEU | Apache 2.0 | Hugging Face (PharosAIFactory) |
| Ministral-3-14B-Instruct | 14B | No disponible | MMLU-Pro-el 48.5; Panhellenic 60.5; IFEval-el 50.3 | No disponible | Hugging Face |
| Qwen3.5-9B | 9B | No disponible | MMLU-Pro-el 61.0; Panhellenic 59.6; IFEval-el 68.0 | No disponible | Hugging Face |
| Gemma-4-12B-it | 12B | No disponible | MMLU-Pro-el 67.1; Panhellenic 55.2; IFEval-el 74.5 | No disponible | Hugging Face |
| EuroLLM-22B | 22B | No disponible | MMLU-Pro-el 35.7; Panhellenic 42.9; WMT24++ en→el 40.0 BLEU | No disponible | Hugging Face |
| Llama-Krikri-8B | 8B | No disponible | MMLU-Pro-el 32.9; Panhellenic 40.7; IFEval-el 60.8 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Calidad en contexto largo: el autor advierte explicitamente de que el rendimiento en tareas de contexto largo (GraphWalks, AA-LCR) esta por debajo de los mejores modelos abiertos, pese a la ventana de 256K tokens.
- Evaluaciones incompletas: solo se publican resultados en griego e ingles; los 40 idiomas anunciados no tienen evaluacion detallada todavia.
- Sin modo thinking: no dispone de un modo de razonamiento separado, lo que limita el rendimiento en tareas complejas frente a modelos thinking (que, en cualquier caso, consumen mas tokens de salida).
- Sesgos y alucinacion: pese al entrenamiento con abstencion recompensada y mejoras de seguridad en griego, no se publican analisis especificos de sesgos; los modelos de 14B siguen siendo propensos a la alucinacion en conocimiento factual detallado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Ministral al que se deriva.
- Tamanos y requisitos: con 27.9 GB de repo, el despliegue en produccion requiere cuantizacion o hardware de centro de datos; no hay documentacion oficial de cuantizaciones disponibles.
- Datos de despliegue: el autor no publica recetas para motores de inferencia optimizados ni benchmarks de latencia/throughput.
- Marca la etiqueta "non-thinking models" en las evaluaciones, por lo que la comparativa con modelos thinking debe interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PharosAIFactory/Phos-M3-14B-instruct
- Etapa base: https://huggingface.co/PharosAIFactory/Phos-M3-14B-base
- Etapa SFT: https://huggingface.co/PharosAIFactory/Phos-M3-14B-sft
