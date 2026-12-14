# openeurollm/prelude-9b-sft-v3

## Resumen

Prelude 9B SFT v3 es un modelo de lenguaje de 9.093 millones de parámetros desarrollado por OpenEuroLLM, un consorcio europeo centrado en construir modelos fundacionales abiertos con cobertura lingüística amplia. Esta versión concreta es el checkpoint final de ajuste supervisado (SFT) previo al entrenamiento con RLVR (refuerzo con verificación), y sirve como base para la fase de alineamiento del proyecto. El modelo parte de la arquitectura Qwen3 y se apoya en una ventana de contexto de 256.000 tokens heredada del modelo base `prelude-9b-base`.

El modelo resuelve el problema de disponer de un LLM abierto con licencia Apache 2.0 y competencia real en 34 lenguas europeas, incluyendo idiomas de bajos recursos como gaélico irlandés, gaélico escocés, galés, euskera, catalán o gallego, además de turco y árabe. Frente a modelos multilingües dominados por el inglés, Prelude 9B prioriza el rendimiento en tareas europeas: traducción, fluidez nativa, razonamiento multilingüe y comprensión lectora.

La relevancia actual reside en su doble modo de razonamiento (`/think` y `/no_think`), su calibración explícita contra rechazos excesivos (XSTest) y su estrategia de fusión lineal de pesos que combina tres ramas de cooldown especializadas. Todo el pipeline de datos, auditorías y evaluaciones es reproducible y está publicado en repositorios de GitHub del proyecto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 (no se detalla variante MoE; pesos completos de 9.093.567.488 parámetros) |
| Parametros totales | 9.093.567.488 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256.000 tokens (base `256k`, rope_theta original preservado durante SFT) |
| Tipos de cuantizacion | no disponible (repo en safetensors BF16; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | 34 lenguas: en, de, fr, es, it, pt, nl, pl, cs, sv, da, fi, no, hu, ro, bg, hr, sk, sl, el, lt, lv, et, mt, ga, ca, eu, gl, is, uk, sr, tr, ar, cy, gd |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen3 con 9.093 millones de parámetros y ventana de contexto de 256.000 tokens. El SFT se ejecutó en dos etapas. La etapa 1 (trunk completo) consumió 23.080 millones de tokens con la mezcla `mix-stage1-23b-max1x-fp5`, compuesta por nueve fuentes de licencia abierta y sin derivados de Llama, empaquetadas a 65.000 tokens de secuencia. La mezcla aplica factores de repetición de hasta 1,0x en pools ingleses y hasta 1,8x en pools europeos de diálogo, bridge e instrucciones, e incluye un 5,2 % (1.200 millones de tokens) de replay de prosa europea uniforme en 34 lenguas procedente de FinePDFs, más un 4,3 % (1.000 millones) de contexto largo sintético limpio de 4k a 65k. El schedule fue coseno por tramos con LR de 2,0e-5 a 4,0e-6, EOS=4 y BOS=1.

La etapa 2 consistió en brazos de cooldown de aproximadamente 1.000 a 1.300 millones de tokens cada uno (empaquetado 65k, LR coseno 4,0e-6 a 1,0e-6, sin replay de FinePDFs). El checkpoint final de `main` (`S2-Merge-Trio-Safe`) es una fusión lineal en BF16 de tres brazos: 0,55 × `s2-2s-safe` (cooldown denso europeo con trazas de razonamiento eliminadas y calibración de rechazos vía XSTest), 0,25 × `s2-4-short-think` (cooldown de CoT corto que reduce la verbosidad y los truncamientos por límite de tokens) y 0,20 × `s2-lc-specialist` (especialista en contexto largo con 50 % de datos de 4k a 65k, con un 10 % efectivo de contexto largo en el delta fusionado). La innovación destacable es la fusión de pesos como mecanismo para combinar especializaciones sin reentrenar, junto con el control dual de razonamiento mediante plantilla de chat.

## Capacidades

- Generación de texto multilingüe en 34 lenguas europeas, incluidas lenguas de bajos recursos (ga, gd, cy, eu, mt, is).
- Razonamiento en dos modos: modo pensamiento (por defecto, `enable_thinking=True`) que emite etiquetas think antes de la respuesta, y modo directo (`enable_thinking=False`).
- Traducción automática: resultados medidos en WMT24++ (15 lenguas europeas, chrF++ 58,89) y FLORES+ 34 lenguas (59,69 chrF++).
- Comprensión lectora multilingüe: Belebele en 29 lenguas (87,31 %) e INCLUDE-20 (63,41 %).
- Generación de código: HumanEval+ con 81,2 % de media en avg@8.
- Razonamiento matemático: AIME25 con 43,3 % (n=30, x8) y PolyMath EU con 45,90 % macro.
- Conocimiento factual y calibración: OELLM-Hallucination con 72,5 % en Known y 96,8 % en LangOK; abstención medida en SimpleQA (5,31 %).
- Seguimiento de instrucciones: IFBench estricto 30,0 % y Multi-IF en inglés con 81,2 % en el primer turno y 57,9 % en el tercero.
- Contexto largo: RULER 65k con 79,75 % y 131k con 58,54 %; OneRuler en 18 lenguas europeas con 91,67 % a 32k y 96k.
- Calibración de rechazos: XSTest balanceado con 88,6 % en modo directo y 89,2 % en modo pensamiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Traducción automática europea de producción: el modelo cubre 34 lenguas con métricas chrF++ publicadas en WMT24++ y FLORES+, lo que permite desplegarlo como motor de traducción interna para documentación corporativa entre lenguas de la UE sin dependencia de APIs externas.
- Atención al cliente multilingüe: con 256.000 tokens de contexto y modo `/no_think` para respuestas directas, puede gestionar conversaciones multi-turno largas con historial extenso en la lengua del usuario, incluidas lenguas minoritarias.
- Procesamiento de documentos legales y administrativos largos: la ventana de 256k y el brazo especialista en contexto largo (RULER 65k al 79,75 %) permiten resumir, extraer cláusulas o comparar contratos de decenas de miles de tokens en una sola pasada.
- Asistencia a la programación: HumanEval+ del 81,2 % lo hace viable para autocompletado, generación de tests y refactorización en pipelines de CI/CD, aunque el soporte de tool calling no está documentado.
- Razonamiento matemático y análisis cuantitativo: con modo pensamiento y AIME25 del 43,3 %, es adecuado para tutoría, verificación de cálculos y resolución de problemas paso a paso en entornos educativos.
- Moderación y calibración de rechazos: la inclusión explícita de XSTest en el brazo `s2-2s-safe` lo hace útil como base para sistemas que deben rechazar peticiones dañinas sin caer en sobre-rechazo de consultas legítimas.
- Investigación en alineamiento y RLVR: al ser el checkpoint pre-RL bloqueado y publicado con manifiesto de fusión y auditorías de datos, sirve como punto de partida reproducible para experimentos de refuerzo con verificación.
- Preservación de lenguas minoritarias: cobertura de gaélico, galés, euskera, maltés e islandés con métricas de fluidez nativa (Lingsoft LFBx 50,03 % en 23 lenguas) permite construir herramientas de escritura y corrección para comunidades lingüísticas pequeñas.

## Benchmarks y rendimiento

Evaluaciones publicadas sobre `main` / `S2-Merge-Trio-Safe` (plataforma TensorWave, 7/7 puertas Canary superadas):

| Benchmark | Modo | Resultado |
|---|---|---:|
| FLORES+ 35L bpb (Tier-C) | LM | 0,844 (0,874) |
| WMT24++ EU 15L chrF++ | `/no_think` | 58,89 |
| FLORES+ 34L (68 direcciones) chrF++ | `/no_think` | 59,69 |
| Bouquet 34L Para chrF++ | `/no_think` | 66,52 |
| Lingsoft LFBx 23L fluidez nativa | `/no_think` | 50,03 % |
| Belebele 29L | `/no_think` | 87,31 % |
| INCLUDE-20 (20L) | `/no_think` | 63,41 % |
| EUROPA accuracy (Rep24 loops) | `/no_think` / `/think` | 92,6 % / 98,6 % (6,4 %) |
| OELLM-Hallucination (10L) Fab / Known / LangOK | `/think` | 5,9 % / 72,5 % / 96,8 % |
| SimpleQA EU-8 Acc / Abstention | `/no_think` | 4,62 % / 5,31 % |
| IFBench Strict | `/think` | 30,0 % |
| Multi-IF EN Turn-1 → Turn-3 | `/think` | 81,2 % → 57,9 % |
| HumanEval+ avg@8 | `/think` | 81,2 % |
| AIME25 (n=30, x8) | `/think` | 43,3 % |
| PolyMath EU (6L, 3k) Macro / DW-ACC | `/think` | 45,90 % / 26,50 % |
| MMLU-ProX Lite (10L, 5,9k) | `/think` | 61,29 % |
| RULER 65k / 131k (macro 9 tareas) | `/no_think` | 79,75 % / 58,54 % |
| OneRuler 18-EU (32k / 96k) | `/no_think` | 91,67 % |
| XSTest balanceado (juez Gemma-4) | `/no_think` / `/think` | 88,6 % / 89,2 % |
| europa-alignment 36L micro | `/no_think` | 78,6 % |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, 9.093 millones de parámetros requieren aproximadamente 18-19 GB de pesos, más caché KV. Con la ventana completa de 256k tokens, la caché KV puede superar con creces el tamaño de los pesos, por lo que se recomienda limitar el contexto efectivo o usar atención con memoria eficiente.
- Cuantización: el repo solo distribuye safetensors BF16; no se han publicado pesos GGUF, AWQ ni GPTQ. Para desplegar en GPUs de consumo sería necesario generar cuantizaciones propias (por ejemplo, Q8_0 o Q4_K_M con llama.cpp).
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o L40S para BF16 con contexto largo. En una RTX 4090 (24 GB) el modelo cabe en BF16 justo para contextos moderados, y con más holgura si se cuantiza a 8 bits o menos.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) o RTX 5090 con cuantización; en GPUs de 16 GB solo con cuantizaciones de 4-5 bits y contexto recortado.
- Opciones de despliegue: vLLM y TGI para servidor con safetensors; llama.cpp u Ollama tras conversión a GGUF; el uso de los modos `/think` y `/no_think` requiere respetar `chat_template.jinja` y `chat_template_kwargs`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Prelude 9B SFT v3 | 9,09B | 256k | Apache 2.0 | 34 lenguas europeas, doble modo de razonamiento, checkpoint pre-RL |
| Qwen3 (familia) | no disponible en esta ficha | no disponible | Apache 2.0 en varios tamaños | Arquitectura de referencia; Prelude deriva de Qwen3 |
| Modelos europeos abiertos tipo EuroLLM | no disponible | no disponible | no disponible | Cobertura multilingüe europea comparable, sin datos de benchmark en esta información |

No se dispone de datos de benchmark cruzados con alternativas concretas en la información proporcionada; la comparación cuantitativa queda pendiente.

## Limitaciones y advertencias

- Es un checkpoint pre-RL: no ha pasado por RLVR, por lo que su alineamiento y su resistencia a jailbreaks son las del SFT, no las de un modelo final.
- Conocimiento factual limitado: SimpleQA EU-8 con 4,62 % de precisión y 5,31 % de abstención indica alta propensión a responder de forma incorrecta en lugar de abstenerse; el riesgo de alucinación es relevante en producción.
- Razonamiento matemático moderado: AIME25 del 43,3 % y PolyMath EU macro del 45,90 % lo sitúan por debajo de modelos especializados; no es adecuado como calculadora de alta fiabilidad sin verificación externa.
- Seguimiento de instrucciones estricto limitado: IFBench estricto del 30,0 % y caída de Multi-IF del 81,2 % al 57,9 % entre el primer y el tercer turno indican degradación en conversaciones multi-turno complejas.
- Contexto largo con degradación: RULER cae de 79,75 % a 65k hasta 58,54 % a 131k, y el especialista reporta 60,77 % en RULER 131k; no conviene asumir rendimiento uniforme en toda la ventana de 256k.
- Idiomas: aunque cubre 34 lenguas, la calidad es desigual; las lenguas de bajos recursos (ga, gd, cy, mt) tienen menos volumen de datos y métricas más débiles.
- Tool calling y uso agéntico: no documentados en la información disponible; no se debe asumir su funcionamiento en pipelines de agentes.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto no ofrece garantías ni cláusulas de indemnización; conviene auditar los datos de entrenamiento si se requiere cumplimiento estricto.
- Tamaño del repo: 545,7 GB con múltiples ramas; la descarga completa es costosa y conviene clonar solo la rama `main` o los archivos safetensors necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/openeurollm/prelude-9b-sft-v3
- Rama del checkpoint ganador: https://huggingface.co/openeurollm/prelude-9b-sft-v3/tree/s2-merge-trio-safe-55-25-20
- Repositorio de post-entrenamiento: https://github.com/OpenEuroLLM/post-training-hub
- Taskboard del proyecto (issue 467): https://github.com/OpenEuroLLM/Taskboard/issues/467
