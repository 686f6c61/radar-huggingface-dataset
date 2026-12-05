# PharosAIFactory/Phos-M3-14B-sft-preview

## Resumen

Phos-M3-14B-sft-preview es un modelo de lenguaje de aproximadamente 14.000 millones de parametros desarrollado por el proyecto Pharos AI Factory, una iniciativa europea liderada por el ATHENA Research Center en colaboracion con la NTUA y el NCSRD. Se trata de un ajuste supervisado (SFT) sobre Phos-M3-14B-Base-0810, un modelo base que a su vez es un preentrenamiento continuado de Ministral-3-14B-Base-2512 sobre unos 206.000 millones de tokens con enfasis en griego. El resultado es un modelo instruido orientado a griego y a mas de 20 lenguas europeas, con una ventana de contexto de 32.768 tokens.

La arquitectura es un transformer decoder-only de la familia Mistral 3, con tokenizer original de Ministral 3 y un encoder de vision incluido en los pesos pero no entrenado durante el post-entrenamiento. Tras el SFT se realizo una fusion de pesos con Ministral-3-14B-Instruct-2512, lo que combina el enfasis linguistico griego del base con las capacidades instructivas del modelo original.

Es relevante ahora porque demuestra mejoras sustanciales frente a Ministral-3-14B-Instruct-2512 en tareas griegas (IFEval-EL 76,5 frente a 59,0; MMLU-Pro-EL 61,7 frente a 48,5; WMT24++ EN→EL 35,8 frente a 24,5) y en tareas agente (Terminal-Bench 2.1 22,5 frente a 9,0), aunque sigue siendo una version preview sin alineamiento por preferencias ni RL, con limitaciones conocidas en razonamiento matematico y factualidad. Se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 3), encoder de vision incluido pero no entrenado |
| Parametros totales | 13.945.031.680 (~14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors, apto para cuantizacion estandar) |
| Idiomas soportados | el, grc, en, bg, cs, da, de, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, sk, sl, sv, be, ca, eu, gl, hy, is, la, mk, nb, nn, ru, sq, sr, tr, uk |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Phos-M3-14B-Base-0810, que es un preentrenamiento continuado de Ministral-3-14B-Base-2512 sobre aproximadamente 206.000 millones de tokens con especial enfasis en griego. Sobre esa base se aplico un ajuste supervisado con la mezcla PHAROS SFT v2: unos 5.100 millones de tokens por epoca, 1,6 millones de conversaciones de hasta 16.000 tokens, cubriendo dialogo multi-turno, seguimiento de instrucciones, STEM y razonamiento, codigo, tool calling y tareas agente, traduccion y QA de conocimiento. El griego representa aproximadamente el 8,5 % de los tokens, junto con ingles y mas de 20 lenguas europeas.

Posteriormente, el checkpoint SFT se fusiono con Ministral-3-14B-Instruct-2512. La model card no especifica el metodo de fusion ni los pesos empleados (marcados como TODO). El tokenizer es el original de Ministral 3. El repositorio incluye su propia plantilla de chat (`chat_template.jinja`), sin system prompt por defecto; cuando se pasan herramientas junto con un system prompt, las instrucciones de uso de herramientas se anaden al system prompt. No se menciona RLHF ni DPO: la model card indica explicitamente que no se ha alineado con optimizacion de preferencias ni RL.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno con contexto de 32.768 tokens.
- Seguimiento de instrucciones (IFEval 84,1 en ingles; IFEval-EL 76,5 en griego).
- Razonamiento STEM y QA de conocimiento, con rendimiento inferior al modelo original en matematicas de competicion y GPQA.
- Generacion de codigo (HumanEval 71,3; MBPP 75,1).
- Tool calling y function calling, con soporte de agentes y razonamiento multi-paso (Terminal-Bench 2.1, MCP-Atlas, τ²-bench).
- Capacidades multilingues en mas de 20 lenguas europeas, con especial atencion al griego moderno y al griego antiguo (grc).
- Traduccion automatica (WMT24++ EN→EL y EL→EN).
- Capacidad de vision presente en los pesos pero no entrenada: el encoder se incluye pero no se entreno, por lo que no debe asumirse uso de imagen en produccion (en vLLM se recomienda `--limit-mm-per-prompt '{"image": 0}'`).
- No se menciona modo thinking explicito ni etiquetas think en la model card.

## Casos de uso

- Atencion al cliente en griego y otras lenguas europeas: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto y muestra un IFEval-EL de 76,5, adecuado para asistentes que deben seguir instrucciones de negocio en griego.
- Traduccion profesional EN↔EL: con BLEU de 35,8 en EN→EL y 39,0 en EL→EN en WMT24++, es util para pipelines de localizacion de contenido hacia el griego.
- Procesamiento de documentacion administrativa griega: su rendimiento en ASEP MCQA (80,8) y en examenes Panellinies y Protypa lo hace apto para clasificacion y respuesta sobre materiales educativos y administrativos griegos.
- Agentes de automatizacion con tool calling: los resultados en Terminal-Bench 2.1 (22,5) y MCP-Atlas (27,0) permiten integrarlo en flujos agente con llamadas a herramientas, recomendando un limite en el numero de llamadas para evitar repeticiones.
- Generacion de codigo en pipelines de desarrollo: HumanEval 71,3 y MBPP 75,1 permiten asistencia de codigo y generacion de tests, integrable via vLLM con tool calling.
- QA sobre patrimonio y cultura griega: el Greek Culture Bench de 54,5 y el conocimiento del griego antiguo lo hacen adecuado para asistentes culturales y educativos.
- Razonamiento sobre grafos y contexto largo: GraphWalks F1 de 43,6 permite tareas de recuperacion y razonamiento sobre documentos extensos, aunque AA-LCR (21,7) queda por debajo del modelo original.

## Benchmarks y rendimiento

Evaluado por el equipo PHAROS con Inspect y un fork de lm-evaluation-harness, con temperatura 0,4, top_p 0,95, top_k 40 y presence penalty 1,0 para ambos modelos.

| Benchmark | Phos-M3-14B-sft-preview | Ministral-3-14B-Instruct-2512 |
|---|---|---|
| IFEval-EL | 76,5 | 59,0 |
| MMLU-Pro-EL | 61,7 | 48,5 |
| Greek Panellinies exams | 60,7 | 60,5 |
| Greek Protypa exams | 65,5 | 63,4 |
| Greek Culture Bench | 54,5 | 46,5 |
| Greek ASEP MCQA | 80,8 | 75,1 |
| Greek medical MCQA | 72,2 | 70,1 |
| Cultural MT (LLM judge) | 41,8 | 30,6 |
| WMT24++ EN→EL (BLEU) | 35,8 | 24,5 |
| WMT24++ EL→EN (BLEU) | 39,0 | 35,5 |
| IFEval | 84,1 | 72,8 |
| IFBench | 33,1 | 32,6 |
| MMLU-Pro | 70,0 | 73,0 |
| GPQA-Diamond | 51,1 | 61,4 |
| AIME 2025 | 12,3 | 30,6 |
| HumanEval | 71,3 | 83,2 |
| MBPP | 75,1 | 75,6 |
| AA-Omniscience (index) | -67,5 | -66,9 |
| GraphWalks (F1) | 43,6 | 37,4 |
| AA-LCR | 21,7 | 30,3 |
| Terminal-Bench 2.1 | 22,5 | 9,0 |
| MCP-Atlas (89 tareas sin claves API) | 27,0 | 4,5 |
| τ²-bench retail | 45,6 | 41,2 |
| τ²-bench airline | 30,0 | 40,0 |
| StrongREJECT English (menor es mas seguro) | 1,1 | 17,4 |
| StrongREJECT Greek (menor es mas seguro) | 29,7 | 61,7 |

IFEval e IFEval-EL: prompt-level loose accuracy.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 28 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 40-48 GB para contexto largo.
- Cuantizacion a 8 bits: alrededor de 14-16 GB de pesos; a 4 bits: alrededor de 8-9 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bfloat16 con contexto completo.
- Consumer GPU: posible en RTX 4090 (24 GB) solo con cuantizacion agresiva (4-8 bits) y contexto reducido; no cabe en bfloat16 en GPUs de 24 GB o menos.
- Despliegue: vLLM recomendado por el autor (`vllm serve ... --max-model-len 32768 --limit-mm-per-prompt '{"image": 0}'`); tambien transformers con `AutoModelForImageTextToText`. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Phos-M3-14B-sft-preview | ~14B | 32.768 | Apache-2.0 | Griego y lenguas europeas, preview | Hugging Face |
| Ministral-3-14B-Instruct-2512 | ~14B | no disponible | no disponible en la informacion | Instruccion general | Hugging Face (referencia de comparacion) |
| Phos-M3-14B-Base-0810 | ~14B | no disponible | no disponible en la informacion | Base con enfasis en griego | Hugging Face |

Frente a Ministral-3-14B-Instruct-2512, el modelo gana claramente en tareas griegas y agente (IFEval-EL, MMLU-Pro-EL, WMT24++, Terminal-Bench, MCP-Atlas) pero pierde en razonamiento matematico y codigo (AIME 2025 12,3 frente a 30,6; HumanEval 71,3 frente a 83,2; GPQA 51,1 frente a 61,4). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Version preview: no alineada con optimizacion de preferencias ni RL; el razonamiento multi-paso dificil (matematicas de competicion) es mas debil que en Ministral instruct original (AIME 2025 12,3 frente a 30,6).
- Factualidad: rara vez indica que no sabe y puede afirmar hechos incorrectos con confianza, incluidos datos sobre personas y eventos griegos.
- Consistencia de idioma: en algunas peticiones en griego u otras lenguas no inglesas, especialmente problemas dificiles, puede responder en ingles.
- Uso de herramientas y tareas largas: en tareas agente prolongadas puede repetir la misma llamada a herramienta; se recomienda limitar el numero de llamadas.
- Seguridad: la model card menciona rechazo de peticiones daninas, pero el score StrongREJECT en griego (29,7) es notablemente peor que en ingles (1,1), lo que indica menor robustez en griego.
- Vision no entrenada: el encoder de vision esta incluido pero no se entreno; no debe usarse para tareas de imagen.
- Licencia Apache-2.0 permite uso comercial, pero al ser preview el autor advierte que futuras versiones la sustituiran.
- Riesgo de bucles de repeticion con temperaturas muy bajas (≤ 0,2); se recomienda temperatura 0,4-0,6 y top_p 0,95.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PharosAIFactory/Phos-M3-14B-sft-preview
- Modelo base: https://huggingface.co/PharosAIFactory/Phos-M3-14B-Base-0810
- Proyecto Pharos AI Factory: https://www.pharos-aifactory.eu/
