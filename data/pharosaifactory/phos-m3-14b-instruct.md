# PharosAIFactory/Phos-M3-14B-instruct

## Resumen
Phos-M3-14B-instruct es un modelo de generacion de texto de 13.945.031.680 parametros, ajustado por instrucciones, desarrollado por Pharos AI Factory para griego e ingles. Se construye sobre Ministral 3 14B y constituye la etapa final de la familia Phos-M3-14B: parte de un modelo base (Phos-M3-14B-base) entrenado con unos 206.000 millones de tokens de datos griegos y europeos, pasa por un ajuste supervisado (Phos-M3-14B-sft) y termina con un entrenamiento de refuerzo y destilacion on-policy.

El problema que resuelve es claro: los modelos generalistas multilingues rinden de forma sensiblemente inferior en griego. Segun los datos del autor, frente a Ministral-3-14B-Instruct sube MMLU-Pro en griego de 48.5 a 66.3, IFEval-el de 50.3 a 81.3, AIME 2025 de 30.6 a 72.5 y LiveCodeBench v6 de 36.7 a 66.1, ademas de reducir la respuesta a peticiones daninas en griego (StrongREJECT-el de 0.617 a 0.024).

Es relevante ahora porque combina una ventana de contexto heredada de hasta 256K tokens, licencia Apache 2.0, etiqueta region:eu y soporte declarado de tool use, condiciones utiles para despliegues europeos compatibles con el reglamento de IA. Es un modelo solo de texto (el tag del Hub indica image-text-to-text, pero la model card lo describe como dense transformer text only).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Ministral 3 14B), texto unicamente |
| Parametros totales | 13.945.031.680 (~14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256K tokens (heredada del modelo base); calidad en contexto largo limitada |
| Tipos de cuantizacion | no disponible en la informacion (pesos admiten cuantizaciones estandar de transformers/GgUF, no detalladas por el autor) |
| Idiomas soportados | griego (el) e ingles (en); el base se entreno con otros idiomas europeos pero las evaluaciones se centran en el/en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 27,9 GB) |

## Arquitectura y entrenamiento
El modelo usa la arquitectura de Ministral 3 14B, un transformer denso solo de texto con el tokenizer original de Ministral 3. Se entrena en tres fases: preentrenamiento continuado del base sobre ~206.000 millones de tokens de griego y datos europeos, ajuste supervisado (SFT) y una fase final de refuerzo con destilacion on-policy.

El pipeline de RL combina recompensas verificables de matematicas y codigo, chat por rubricas, tool calling, contexto largo, traduccion, conocimiento factual con penalizacion de las respuestas correctas y seguridad. El checkpoint publicado es una fusion de pesos de los checkpoints finales de RL. El modelo no tiene un modo de razonamiento separado (sin etiquetas think): en matematicas y codigo, el razonamiento se escribe dentro de la propia respuesta.

## Capacidades
- Generacion de texto conversacional en griego e ingles.
- Razonamiento y matematicas: alto rendimiento en AIME 2025 (72.5), AIME 2026 (73.8) y MT-AIME (64.7) sin modo thinking.
- Generacion de codigo: LiveCodeBench v6 de 66.1 segun la model card.
- Tool calling y function calling: entrenado especificamente en la fase de RL.
- Seguimiento de instrucciones: IFEval en griego con prompt strict de 81.3.
- Contexto largo: ventana de hasta 256K tokens, aunque con calidad inferior a los modelos abiertos top segun el autor.
- Traduccion: WMT24++ en→el BLEU 41.0 y Cultural MT en↔el chrF 69.2.
- Conocimiento cultural y academico griego: Panhellenic exams 64.5, ASEP 81.2, Greek Culture Bench 54.7.
- Seguridad: rechazo fiable de solicitudes daninas en griego (StrongREJECT-el 0.024).
- Sin capacidades de vision ni audio.

## Casos de uso
- Atencion al cliente automatizada en griego: gestion de conversaciones multi-turno con 256K tokens de contexto para conservar el historial largo y realizar tool calling sobre sistemas internos.
- Procesamiento de documentacion administrativa griega: resumen y extraccion de datos de expedientes publicos o medicos, aprovechando su rendimiento en ASEP y el banco de enfropicologia medica griega.
- Tutoria educativa: preparacion de examenes panhelenicos y pruebas Protipa, con explicacion paso a paso en griego y resoluccion de problemas de matematicas y fisica.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD con function calling para autocompletar, generar tests y corregir errores en documentacion bilingue.
- Traduccion profesional en griego-ingles: localizacion de sitios web, documentacion tecnica y contenido cultural manteniendo terminologia especializada.
- Agentes automatizados: flujos multi-paso con uso de herramientas (busqueda, calculadora, APIs) para automatizar tareas de oficina en gianas europeas.
- Analisis de contratos y facturas: extraccion de campos clave con contexto largo para documentos extensos.
- Investigacion en humanidades griegas: consultas sobre cultural, historia y educacion con respuestas verificables y rechazo seguro ante contenido sensible.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentajes; mejor puntuacion entre modelos non-thinking en negrita):

| Benchmark | Phos instruct | Phos sft | Ministral-3-14B-Instruct | Qwen3.5-9B | Gemma-4-12B-it |
|---|---:|---:|---:|---:|---:|
| MMLU-Pro (el) | 66.3 | 61.7 | 48.5 | 61.0 | **67.1** |
| Panhellenic exams | **64.5** | 60.7 | 60.5 | 59.6 | 55.2 |
| Protipa exams | **69.0** | 65.5 | 63.4 | 68.4 | 63.2 |
| Greek Culture Bench | **54.7** | 54.5 | 46.5 | 46.6 | 45.1 |
| IFEval (el) prompt strict | **81.3** | 74.5 | 50.3 | 68.0 | 74.5 |
| Cultural MT en↔el (chrF) | **69.2** | 67.7 | 61.2 | 64.4 | 65.9 |
| WMT24++ en→el (BLEU) | **41.0** | 39.8 | – | 33.3 | 36.0 |
| MMLU (el) | **69.4** | 68.7 | 65.7 | 66.8 | – |
| Global-MMLU (el) | 71.5 | **71.9** | 70.5 | 68.8 | – |
| INCLUDE (el) | 72.3 | **73.6** | 72.6 | 72.1 | – |
| Belebele (el) | 92.0 | **92.4** | 92.0 | 92.0 | – |
| ASEP civil-service exams | **81.2** | 80.8 | 75.1 | 76.9 | – |
| Greek medical MCQA | **72.9** | 72.2 | 70.1 | 68.8 | – |
| DemosQA | **52.8** | 51.7 | 46.2 | 46.8 | – |
| MMLU-Pro (global) | 77.3 | 70.0 | 73.0 | **81.2** | 79.1 |
| GPQA Diamond | 65.2 | 51.1 | 61.4 | **80.3** | 65.8 |
| AIME 2025 | **72.5** | 12.3 | 30.6 | 62.1 | 55.2 |
| AIME 2026 | **73.8** | 14.4 | 34.2 | 70.6 | 62.3 |
| MT-AIME | **64.7** | 10.8 | 22.2 | 59.3 | 54.6 |
| MGSM | 86.8 | 80.7 | 85.9 | 86.9 | **89.0** |

Notas del autor: modelos marcados con † se ejecutaron en modo thinking en la model card original y quedan fuera de esta tabla por consumir muchos mas tokens; Ministral-3-14B-Instruct no tiene score de WMT24++ por un problema de evaluacion; Gemma-4 no tiene scores en pruebas de log-likelihood por otro problema de evaluacion.

## Requisitos de hardware
- Inferencia en BF16: ~28 GB de VRAM para los 14B parametros mas overhead => 1x A100 40GB, H100 80GB o 2x RTX 4090 (24GB) con tensor parallel.
- Inferencia cuantizada a 8 bits (INT8/FP8): ~14-16 GB, cabe en una RTX 4090 o L40S.
- Inferencia cuantizada a 4 bits (GGUF Q4): ~8-9 GB, cabe en RTX 4080/4090 y en GPUs consumer de 12 GB con holgura.
- Contexto completo de 256K tokens requiere KV cache adicional importante; con cuantizacion 4-bit y ventana larga conviene una GPU de 48 GB o mas (L40S, A6000, H100).
- Despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp/Ollama si se convertian a GGUF; endpoints_compatible y region:eu segun los tags.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (el) | IFEval (el) | AIME 2025 | Licencia |
|---|---|---:|---:|---:|---:|---|
| Phos-M3-14B-instruct | 14B | 256K | 66.3 | 81.3 | 72.5 | Apache 2.0 |
| Ministral-3-14B-Instruct | 14B | no disponible | 48.5 | 50.3 | 30.6 | no disponible |
| Qwen3.5-9B | 9B | no disponible | 61.0 | 68.0 | 62.1 | no disponible |
| Gemma-4-12B-it | 12B | no disponible | 67.1 | 74.5 | 55.2 | no disponible |
| EuroLLM-22B | 22B | no disponible | 35.7 | 58.6 | 2.9 | no disponible |

En conocimiento y seguimiento de instrucciones en griego, Phos-M3-14B-instruct supera a todos los modelos non-thinking de la tabla salvo MMLU-Pro (el), donde Gemma-4-12B-it obtiene 0.8 puntos mas, y MGSM, donde Qwen3.5-9B y Gemma-4 quedan por delante. En matematicas y codigo, su ventaja es amplia.

## Limitaciones y advertencias
- Sesgos: no se han publicado analisis de sesgos; plausible herencia de los datos de Ministral y del corpus griego/europeo.
- Alucinacion: aunque entrena con recompensa a la abtencion en conocimiento factual, persiste riesgo, especialmente fuera de los dominios evaluados.
- Contexto largo: el autor reconoce calidad inferior a los mejores modelos abiertos en GraphWalks y AA-LCR; no usar como referencia de contexto largo sin validar.
- Idiomas: evaluado principalmente en griego e ingles; rendimiento en otros idiomas europeos no esta medido.
- Ausencia de modo thinking: en matematicas y codigo el razonamiento se escribe dentro de la respuesta, lo que incrementa tokens de salida.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos deben verificar cumplimiento de sus condiciones originales.
- No dispone de version cuantizada publicada; requiere conversion propia para despliegues consumer.
- Tag image-text-to-text del Hub contradictorio con el texto de la model card (text only): no asumir capacidades multimodales.
- Repo poco usado: 0 descargas y 0 likes en el momento de la informacion, sin ecosistema de usuarios validado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/PharosAIFactory/Phos-M3-14B-instruct
- Modelo base (SFT): https://huggingface.co/PharosAIFactory/Phos-M3-14B-sft
- Preentrenamiento: https://huggingface.co/PharosAIFactory/Phos-M3-14B-base
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
