# SoftMaxRD/Qwen3.5-2B-Kurdish-Sorani

## Resumen

Qwen3.5-2B-Kurdish-Sorani es un ajuste fino del modelo base Qwen/Qwen3.5-2B-Base, desarrollado por SoftMax Research & Development Division, orientado a dotar de competencia nativa en kurdo central (sorani, código ISO `ckb`) a un modelo de 2.213 millones de parámetros. El objetivo es cubrir una laguna clara en el ecosistema open source: los modelos multilingües generalistas rinden de forma deficiente en sorani, tanto en fluidez como en ortografía, y este modelo se entrena específicamente para esa lengua mediante un pipeline de cuatro etapas.

El modelo emplea una arquitectura transformer multimodal del linaje Qwen3.5 (etiqueta `qwen3_5`, pipeline `image-text-to-text`), aunque el ajuste se centra en texto y congela la torre de visión durante el preentrenamiento continuado. La relevancia actual radica en su combinación de tamaño reducido (apto para CPU y navegador), licencia Apache 2.0 y exportaciones GGUF calibradas con imatrix específica de sorani, lo que permite inferencia 100 % offline en WebAssembly.

El autor publica métricas verificadas sobre un benchmark propio de 200 preguntas en sorani, con mejoras sustanciales respecto a la versión v2, especialmente en tasa de truncamiento a mitad de frase (de 36,5 % a 6,0 %) y en precisión de preguntas de opción múltiple (de 1,7 % a 80,0 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del linaje Qwen3.5 (image-text-to-text), vision congelada durante el ajuste |
| Parametros totales | 2.213.241.664 (~2,21 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (~1,28 GB, con imatrix de sorani y embeddings en Q6_K) y Q8_0 (~2,01 GB); pesos nativos en bf16 |
| Idiomas soportados | Kurdo central/sorani (`ckb`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B-Base, un transformer multimodal con capacidad de entrada imagen-texto. El ajuste se realizó en cuatro etapas sobre el dataset SoftMaxRD/kurdish-sorani-tier-c (rama v3): (1) preentrenamiento continuado (CPT) con 503,14 millones de tokens únicos, compuestos por un 85,1 % de sorani y un 14,9 % de repetición en inglés y código, con ajuste completo de 1,88 B de parámetros entrenables y visión congelada, que redujo la perplejidad de validación en sorani de 9,24 a 3,42; (2) annealing de CPT con balance de dominios (65 % de materiales de física, química, historia y wiki en sorani sobremuestreados, más 35 % de repetición de FineWeb-Edu y código de GitHub), mediante QLoRA con r=32 fusionado sin pérdida en bf16; (3) SFT sobre 26.226 ejemplos ChatML limpios y balanceados por dominio, incluyendo 2.887 diálogos multiturno, 2.500 de comprensión lectora con grounding, 450 de abstención, 767 historias creativas, QA de física/química/historia/política, Python y SQL verificados por AST, 1.179 filas de opción múltiple y 8 system prompts diversos; y (4) DPO con 5.537 pares de preferencia en sorani (beta=0,15, lr=1e-5), fusionado igualmente en bf16.

La innovación técnica destacable es la calibración de las cuantizaciones GGUF con una imatrix generada sobre 60 documentos de validación de sorani, preservando precisión Q6_K en embeddings y cabeza de salida para el formato Q4_K_M. Esto permite ejecutar el modelo en navegador mediante `@wllama/wllama@4.0.0` (WebAssembly) sin backend.

## Capacidades

- Generación de texto conversacional en kurdo sorani con ortografía controlada y sin truncamiento frecuente (6,0 % de truncamiento a mitad de frase en el benchmark del autor).
- Razonamiento de dominio en física, química, historia y política/cívica en sorani, con precisión MCQ del 66,7 %, 86,7 %, 73,3 % y 93,3 % respectivamente.
- Comprensión lectora con grounding (respuestas ancladas a contexto) y abstención ante preguntas no respondibles (100 % en el conjunto de prueba).
- Generación de código en Python y SQL verificada sintácticamente (AST), con precisión del 80 % en el conjunto diverso de coding.
- Razonamiento matemático diverso (70 % de precisión en 10 problemas).
- Soporte de plantilla ChatML con system prompts y modo de pensamiento desactivable mediante `enable_thinking=False`.
- Capacidad multimodal heredada del modelo base (entrada imagen-texto), aunque la torre de visión no se ajustó.
- Traducción y manejo de trampas ortográficas (100 % en el conjunto de prueba del autor).
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente en sorani: el modelo gestiona conversaciones multiturno con plantilla ChatML y respuestas grounded, adecuado para centros de soporte de la región del Kurdistán que necesiten un asistente local sin dependencia de APIs externas.
- Despliegue en navegador sin backend: con el GGUF Q4_K_M (~1,28 GB) y `@wllama/wllama`, se puede ofrecer un asistente en sorani 100 % cliente, útil para portales educativos o administrativos con requisitos de privacidad.
- Tutoría educativa en STEM: sus resultados en MCQ de física (66,7 %) y química (86,7 %) permiten usarlo como generador de preguntas y explicaciones paso a paso para estudiantes de secundaria en sorani.
- Respuesta a preguntas sobre documentos (RAG): la combinación de comprensión lectora con grounding (80 %) y abstención perfecta ante preguntas no respondibles lo hace apto para asistentes documentales donde inventar hechos es inaceptable.
- Generación de contenido editorial y creativo: los 767 relatos creativos del SFT y la baja tasa de truncamiento permiten redactar artículos, cuentos y material divulgativo en sorani con calidad ortotípica.
- Asistencia a la programación en entornos bilingües: genera Python y SQL verificados por AST, útil en pipelines de CI/CD o como copiloto local para desarrolladores que documentan en sorani.
- Traducción y normalización ortográfica: el 100 % en trampas ortográficas y traducción lo hace útil como corrector o preprocesador en pipelines de datos en kurdo central.
- Inferencia en dispositivos de borde: con Q4_K_M y ~20 tok/s en CPU según el autor, viable en portátiles y móviles para aplicaciones de campo sin conectividad.

## Benchmarks y rendimiento

Resultados del benchmark propio de 200 preguntas en sorani publicado por el autor (v2 vs. v3):

| Metrica (200 preguntas) | 2B v2 | 2B v3 (main) |
|---|---:|---:|
| Perdida de validacion SFT | 0,6826 | 0,6254 |
| Tasa de truncamiento a mitad de frase | 36,5 % (73/200) | 6,0 % (12/200) |
| MCQ global (60 preguntas) | 1,7 % (1/60) | 80,0 % (48/60) |
| MCQ politica y civica | 0,0 % | 93,3 % (14/15) |
| MCQ quimica | 0,0 % | 86,7 % (13/15) |
| MCQ historia | 0,0 % | 73,3 % (11/15) |
| MCQ fisica | 6,7 % | 66,7 % (10/15) |
| Comprension lectora + RAG | 70,0 % (14/20) | 85,0 % (17/20) |
| Abtencion RAG no respondible | 20,0 % (1/5) | 100,0 % (5/5) |
| Matematicas diversas | 60,0 % (6/10) | 70,0 % (7/10) |
| Coding diverso | 80,0 % (8/10) | 80,0 % (8/10) |
| Ortografia y trampas de traduccion | 100,0 % | 100,0 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~4,5 GB en bf16 para pesos completos; ~1,3 GB con GGUF Q4_K_M y ~2,0 GB con Q8_0.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para bf16 (RTX 3060, RTX 4060, RTX 4090, A100, H100); para cuantizaciones GGUF basta CPU.
- Cabe en GPU de consumo: sí, en todas las RTX modernas desde 6 GB; también en iGPU y móviles con Q4_K_M.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp, Ollama, WebAssembly vía `@wllama/wllama@4.0.0`; no se mencionan vLLM ni TGI en la información disponible.
- Rendimiento estimado: ~20+ tok/s en CPU con Q4_K_M según el autor; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| SoftMaxRD/Qwen3.5-2B-Kurdish-Sorani | 2,21 B | No disponible | ckb, en | Apache 2.0 | Ajuste especializado en sorani con GGUF imatrix y WASM |
| Qwen/Qwen3.5-2B-Base | ~2 B | No disponible | Multilingue general | Apache 2.0 (presumible) | Modelo base; cobertura de sorani limitada |
| Modelos multilingues generalistas de ~2 B | ~2 B | Variable | Decenas de idiomas | Variable | Rendimiento en sorani notablemente inferior segun el benchmark del autor |

No se dispone de datos de benchmarks comparativos con alternativas especializadas en kurdo en la informacion proporcionada.

## Limitaciones y advertencias

- El benchmark de referencia es propio del autor (200 preguntas) y no ha sido validado de forma independiente; los resultados deben tomarse con cautela.
- El modelo solo declara soporte de sorani e inglés; el rendimiento en otros dialectos kurdos (kurmanji, zazaki) o en árabe no está documentado.
- La torre de visión no se ajustó durante el entrenamiento, por lo que las capacidades multimodales heredadas pueden degradarse o no estar alineadas con el dominio en sorani.
- Riesgo de alucinación presente pese a la abstención perfecta en el conjunto de prueba; no hay garantía fuera de ese conjunto.
- Sesgos potenciales derivados de los datos de CPT y SFT (FineWeb-Edu, Wikipedia, GitHub), no auditados en la información disponible.
- El margen de recompensa DPO (2,77) se describe como "sano" frente al sobreoptimizado de v2, pero no se aportan análisis de calibración ni de robustez adversarial.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia del modelo base Qwen3.5-2B-Base antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoftMaxRD/Qwen3.5-2B-Kurdish-Sorani
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c/tree/v3
- Benchmark de 200 preguntas: https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c/blob/v3/benchmark/sorani_bench_200.jsonl
- Demo WebAssembly: https://huggingface.co/spaces/SoftMaxRD/kurdish-sorani-wasm
- Sitio del autor: https://soft-max.com/
