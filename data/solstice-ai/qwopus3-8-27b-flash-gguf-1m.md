# Solstice-AI/Qwopus3.8-27B-Flash-GGUF-1M

## Resumen

Qwopus3.8-27B-Flash-GGUF-1M es la suite de cuantizaciones GGUF oficial del modelo Qwopus3.8-27B-Flash, publicada por Solstice-AI a partir del modelo base de Jackrong. Se trata de un modelo multimodal de tipo image-text-to-text con 27.320.697.856 parámetros, construido sobre la arquitectura Qwen3.5/Qwopus y orientado a contextos extremadamente largos: declara una ventana nativa de 1.048.576 tokens (1M), ampliada mediante YaRN.

El paquete resuelve el problema práctico de desplegar un modelo de 27B con visión y contexto de 1M en hardware de consumo y de gama profesional, ofreciendo una escalera de cuantizaciones (desde Q8_K_XL de 30,15 GB hasta IQ4_XS de 16,20 GB), un proyector multimodal BF16 independiente y un drafter de decodificación especulativa (DSpark) de 0,88 GB. Está pensado para llama.cpp, Ollama, LM Studio y Unsloth.

Su relevancia actual radica en la combinación de tres elementos poco habituales en un mismo paquete GGUF: contexto de un millón de tokens, visión nativa y decodificación especulativa incluida. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 / Qwopus Conditional Generation con vision multimodal (transformer) |
| Parametros totales | 27.320.697.856 (27,32B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 1.048.576 tokens (1M nativo, extension YaRN) |
| Tipos de cuantizacion | Q8_K_XL, Q6_K_XL (Unsloth Dynamic v3.0), Q6_K (MTP), Q5_K_M, Q5_K_S, Q4_K_XL (UD), IQ4_XS (UD), mas mmproj BF16 y drafter Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 152,4 GB con multiples ficheros) |

## Arquitectura y entrenamiento

El modelo base es un transformer de generacion condicional de la familia Qwen3.5/Qwopus, con 27,32B parametros densos y un proyector de vision multimodal nativo que se distribuye como fichero separado (`mmproj-BF16.gguf`, 0,87 GB). La ventana de contexto se extiende hasta 1.048.576 tokens mediante YaRN, y la model card declara recuperacion bit-exacta en la prueba de aguja en el rango de 256K a 1M tokens.

El paquete incorpora un drafter de decodificacion especulativa propio, `Qwopus3.8-27B-DSpark-Q8_0.gguf` (0,88 GB), que se carga junto al modelo principal en llama.cpp para acelerar la generacion. Las cuantizaciones marcadas como UD emplean Unsloth Dynamic v3.0 e incluyen una matriz de importancia (imatrix) para preservar precision en las capas sensibles. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento cientifico y de dominio frontier (evaluado en ARC-C).
- Generacion y resolucion de codigo algoritmico (LiveCodeBench v6) y refactorizacion de arquitecturas complejas (QwenSWEBench).
- Ingenieria de software agentica (SWE-bench Pro) y automatizacion de escritorio y sistemas operativos (OSWorld-Verified).
- Vision multimodal nativa: entrada image-text-to-text mediante el proyector BF16.
- Recuperacion de informacion en contextos largos (needle retrieval de 256K a 1M tokens).
- Decodificacion especulativa mediante drafter DSpark incluido.
- Idiomas: ingles y chino.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un arbol de codigo extenso y responder preguntas de arquitectura o refactorizacion sin trocear el codigo, apoyandose en su rendimiento declarado en QwenSWEBench (79,0%).
- Agentes de ingenieria de software: integrado en pipelines de CI/CD o en herramientas tipo agente que editan codigo y ejecutan pruebas, dado su resultado declarado en SWE-bench Pro (61,7%).
- Automatizacion de escritorio y sistemas operativos: el modelo declara 84,3% en OSWorld-Verified, lo que lo hace adecuado para agentes que controlan interfaces graficas y tareas de sistema.
- Revision de documentacion tecnica extensa: contratos, normativas o manuales de cientos de miles de tokens pueden cargarse en una sola ventana para extraccion de clausulas y resumenes con recuperacion fiable.
- Procesamiento de imagenes con texto asociado: el proyector BF16 permite tareas de image-text-to-text como descripcion de capturas, extraccion de datos de diagramas o lectura de documentacion escaneada.
- Despliegue en estaciones de trabajo con 24-32 GB de VRAM: la cuantizacion MTP-Q6_K (20,89 GB) o UD-Q4_K_XL (18,42 GB) permite servir el modelo en local con contexto largo usando llama.cpp u Ollama.
- Asistencia en investigacion cientifica: el modelo declara 735 en ARC-C en 8 bits, lo que lo hace util para razonamiento cientifico de nivel avanzado en entornos con GPU unica.

## Benchmarks y rendimiento

Datos declarados en la model card del autor:

| Benchmark | Disciplina | Qwopus3.8-27B-Flash (1M) | Claude Opus 4.6 Max | GPT-4o |
|---|---|---|---|---|
| SWE-bench Pro | Ingenieria de software agentica | 61,7% | 53,4% | 48,9% |
| LiveCodeBench v6 | Resolucion algoritmica | 90,3% | 88,8% | 72,8% |
| QwenSWEBench | Refactorizacion de arquitecturas complejas | 79,0% | 63,8% | 61,2% |
| OSWorld-Verified | Automatizacion de escritorio y SO | 84,3% | 72,7% | 58,7% |
| ARC-C (Challenge) | Razonamiento cientifico frontier | 735 (8 bits) / 719 (4 bits) | ~710-720 | 63,8% |
| Long-Context Needle | Recuperacion de 256K a 1M tokens | 100% (bit-exact) | Pass | Pass |

Nota: las cifras de ARC-C se expresan en escala absoluta para el modelo y en porcentaje para GPT-4o, por lo que no son directamente comparables entre si. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: 16,20 GB (UD-IQ4_XS), 17,67 GB (MTP-Q5_K_S), 18,19 GB (MTP-Q5_K_M), 18,42 GB (UD-Q4_K_XL), 20,89 GB (MTP-Q6_K), 23,95 GB (UD-Q6_K_XL), 30,15 GB (UD-Q8_K_XL). Sumar 0,87 GB del proyector de vision y 0,88 GB del drafter si se usan.
- GPU recomendadas: 48-64 GB o mas para Q8_K_XL; 32-48 GB para Q6_K_XL; 32 GB para MTP-Q6_K con contexto largo; 24-32 GB para Q5_K_M; 16-24 GB para IQ4_XS.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) con cuantizaciones Q4/IQ4 y en tarjetas de 16 GB con IQ4_XS, asumiendo que el contexto de 1M requiere ademas memoria para la cache KV.
- Opciones de despliegue: llama.cpp (con `-ngl 99` y `-c 1048576`), Ollama, LM Studio, Unsloth.
- Latencia y throughput: no disponibles. La decodificacion especulativa con el drafter DSpark reduce la latencia respecto a la generacion sin drafter, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwopus3.8-27B-Flash-GGUF-1M (este) | 27,32B | 1M | Si (mmproj BF16) | Apache 2.0 | GGUF |
| Jackrong/Qwopus3.8-27B-Flash (base) | 27,32B | 1M (declarado) | Si | Apache 2.0 | safetensors (no confirmado) |
| Claude Opus 4.6 Max (referencia de la model card) | no disponible | no disponible | no disponible | propietaria | API |
| GPT-4o (referencia de la model card) | no disponible | no disponible | Si | propietaria | API |

La comparativa con alternativas open source del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks declarados no incluyen metricas de factualidad.
- Los resultados de benchmarks provienen de la propia model card del autor y no se han verificado de forma independiente; deben tratarse con cautela.
- El contexto de 1M tokens requiere cache KV muy grande: en la practica, la VRAM necesaria supera ampliamente el tamano del fichero de pesos.
- El modelo base no es de Solstice-AI: la autoria del paquete se limita a la cuantizacion y el empaquetado, por lo que los sesgos y limitaciones del modelo original se heredan.
- No se documenta soporte de tool calling ni de function calling; conviene validarlo antes de usarlo en agentes que dependan de ello.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribucion a Jackrong y Qwen AI.
- El repo completo ocupa 152,4 GB; descargar solo los ficheros necesarios para el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/Qwopus3.8-27B-Flash-GGUF-1M
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash
- Organizacion Qwen: https://huggingface.co/Qwen
- Organizacion Solstice-AI: https://huggingface.co/Solstice-AI
- Banner del autor: https://cdn-uploads.huggingface.co/production/uploads/67c2e844e0921a5410eec10a/Y5M42dCag2f7Fc6fDtV0Z.jpeg
