# Suvir-Misra/Gemma-Vidhi-Nyaya-Tarka-12B-Fused

## Resumen

Gemma-Vidhi-Nyaya-Tarka 12B Fused es un modelo de lenguaje de 12.000 millones de parametros derivado de la familia Gemma, especializado en derecho indio y razonamiento logico formal. Lo desarrolla Suvir-Misra y se publica en Hugging Face como un unico checkpoint MLX de 8 bits de la clase `Gemma4UnifiedForConditionalGeneration`, obtenido fusionando secuencialmente especialistas de rango bajo (LoRA r8, r16 y r32) entrenados en 9 etapas que combinan SFT, DPO anclado a referencias, SimPO contrastivo, Negative Unlikelihood y WiSE-FT/TIES.

El modelo resuelve un problema concreto: mejorar el razonamiento juridico y logico en un modelo abierto de tamano medio sin depender de adaptadores externos ni de recuperacion aumentada en tiempo de inferencia. La model card reporta un benchmark cerrado (sin adaptadores, sin RAG y sin comprobaciones simbolicas) sobre 267 items, donde la fusion eleva la puntuacion global del 42,3% al 66,3%, con una mejora del +41,7% en razonamiento juridico indio (de 42,6% a 84,3%) y del +55,0% en razonamiento matematico tipo GSM8K.

Es relevante ahora porque demuestra que la fusion de especialistas de bajo rango puede consolidarse en un solo artefacto desplegable en Apple Silicon via MLX, acompanado de un harness minimo de ~80 lineas que anade comprobaciones simbolicas con SymPy y Horn-Clause, y un sistema de RAG sobre 236.539 fragmentos de Bare-Act. El modelo esta orientado a un unico idioma (ingles) y a un dominio muy especifico, lo que limita su uso general pero lo hace interesante para evaluar tecnicas de fusion neuro-simbolica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma (`Gemma4UnifiedForConditionalGeneration`), con especialistas LoRA fusionados en pesos |
| Parametros totales | 12B (segun el nombre del modelo; recuento de parametros sin verificar en el repo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (formato MLX); no se indican otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | Gemma (licencia de la familia Gemma) |
| Formato de pesos | MLX (`safetensors` con libreria `mlx`); tamano del repo 13,6 GB |
| Modelo base | Suvir-Misra/Gemma-Vidhi-12B-Indian-Legal |
| Libreria de inferencia | `mlx-lm` (Apple Silicon) |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

El modelo parte de `Suvir-Misra/Gemma-Vidhi-12B-Indian-Legal`, un modelo de la familia Gemma de 12B, y aplica un proceso de fusion de especialistas de bajo rango. Segun la model card, se fusionan secuencialmente todos los especialistas entrenados con rangos `r8`, `r16` y `r32` a lo largo de 9 etapas de entrenamiento. Las tecnicas de entrenamiento mencionadas son SFT, DPO anclado a referencias (Reference-Anchored DPO), SimPO contrastivo (Contrastive SimPO), Negative Unlikelihood y WiSE-FT/TIES (weight-space ensembling y fusion de tareas).

El resultado es un unico checkpoint standalone de 8 bits en formato MLX, sin necesidad de cargar adaptadores por separado. La innovacion tecnica destacable no esta en la arquitectura del transformer en si, sino en el pipeline de fusion de especialistas y en el componente neuro-simbolico que lo acompana: un harness minimo (`minimal_harness.py`, ~80 lineas) que ejecuta comprobaciones simbolicas con SymPy y logica de clausulas de Horn, junto con un sistema de RAG v2 sobre 236.539 fragmentos del corpus Bare-Act. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni la existencia de RLHF adicional.

## Capacidades

- Generacion de texto conversacional en ingles (`text-generation`, `conversational`).
- Razonamiento matematico basico: la model card reporta 18/20 (90,0%) en una evaluacion tipo `gsm8k` de 20 items.
- Razonamiento logico formal: evaluado en FOLIO, LogicBench y un conjunto propio Formal-18; en FOLIO alcanza 11/15 (73,3%).
- Razonamiento juridico indio: evaluado en Adalat-45, Critique (27 items) y Arbiter (36 items), con un 84,3% agregado en el benchmark cerrado.
- Deteccion de falacias logicas: 10/26 (38,5%) en `logical-fallacy`, sin mejora respecto a la linea base.
- Argumentacion valida / entailment logico: 10/20 (50,0%) en `logical-entailment`.
- Q&A sobre derecho indio (BNS/BNSS/BSA y corpus Sakib-Dalal): 19/45 (42,2%) en el benchmark cerrado.
- Integracion con RAG: el harness permite recuperar fragmentos de Bare-Act v2 (236.539 chunks) para respuestas aumentadas.
- Comprobaciones simbolicas: el harness ejecuta verificaciones con SymPy y Horn-Clause para validar inferencias.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el harness sugiere un flujo multi-paso pero no se documenta como capacidad de agente autonomo.
- Capacidades multilingues: solo ingles; no se reporta soporte de hindi ni otras lenguas indias.
- Modo thinking / vision / audio: no disponible.

## Casos de uso

- Asistencia en consultas sobre derecho indio (BNS/BNSS/BSA): el modelo puede responder preguntas sobre secciones concretas del codigo penal indio (por ejemplo, "que principio juridico codifica la seccion 33 de la BNS 2023") y, combinado con el RAG de Bare-Act, citar fragmentos relevantes de 236.539 chunks para fundamentar la respuesta.
- Revision y critica de argumentos juridicos: con el componente Critique (27/27 en el benchmark) el modelo puede senalar debilidades en un escrito o argumentacion, y con Arbiter (34/36) puede actuar como arbitro en disputas logicas o juridicas simuladas.
- Verificacion de inferencias formales en pipelines de analisis: el harness con SymPy y Horn-Clause permite comprobar si una conclusion se sigue de las premisas, util en entornos de investigacion en logica o en validacion de reglas.
- Formacion y evaluacion de estudiantes de derecho: el modelo puede generar explicaciones de conceptos juridicos y plantear ejercicios de logica formal con correccion simbolica, aprovechando su rendimiento en FOLIO (73,3%).
- Prototipado de asistentes legales en Apple Silicon: al estar en formato MLX de 8 bits, se puede ejecutar localmente en Macs con chip de la serie M para demos y pruebas de concepto sin depender de la nube.
- Investigacion en fusion de especialistas neuro-simbolicos: el checkpoint y el harness sirven como referencia reproducible para estudiar tecnicas de fusion LoRA (WiSE-FT/TIES) y la combinacion de LLM con verificadores simbolicos.
- Generacion de resumenes y Q&A sobre normativa: con el sistema de RAG v2 se pueden construir respuestas ancladas a fragmentos de texto legal, reduciendo alucinaciones en dominios regulados.

## Benchmarks y rendimiento

La model card publica un benchmark cerrado (closed-book, N=267) sin adaptadores, sin RAG y sin comprobaciones simbolicas, comparando la linea base (Stage 0) con el modelo fusionado standalone:

| Eje del benchmark (items) | Stage 0 baseline | `fused_unified_standalone` | Ganancia |
|---|---:|---:|---:|
| Razonamiento general (`gsm8k`, 20) | 7/20 (35,0%) | 18/20 (90,0%) | +55,0% |
| Pensamiento logico (FOLIO 15 + LogicBench 15 + Formal-18 18) | 25/48 (52,1%) | 29/48 (60,4%) (FOLIO: 11/15 = 73,3%) | +8,3% |
| Falacias (`logical-fallacy`, 26) | 10/26 (38,5%) | 10/26 (38,5%) | 0,0% |
| Argumentacion valida (`logical-entailment`, 20) | 7/20 (35,0%) | 10/20 (50,0%) | +15,0% |
| Razonamiento juridico indio (Adalat-45 + Critique 27 + Arbiter 36) | 46/108 (42,6%) | 91/108 (84,3%) (Adalat: 30/45, Critique: 27/27, Arbiter: 34/36, CF=9/11) | +41,7% |
| Q&A de derecho indio (Sakib-Dalal 15 + BNS/BNSS/BSA 15 + AI 15) | 18/45 (40,0%) | 19/45 (42,2%) (sakib_dalal: 10/15) | +2,2% |
| Global cerrado (N=267) | 113/267 (42,3%) | 177/267 (66,3%) | +24,0% |

No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 13,6 GB en formato MLX de 8 bits; en la practica se necesita memoria unificada suficiente para cargar ese tamano de pesos mas el overhead de contexto.
- GPU recomendadas: el modelo esta empaquetado para MLX, es decir, Apple Silicon (chips de la serie M). No se mencionan A100, H100 ni RTX.
- Cabe en consumer GPU: no esta orientado a GPUs NVIDIA; para Apple Silicon, un Mac con memoria unificada de al menos 16 GB seria el minimo razonable para el checkpoint de 8 bits, aunque no se documenta oficialmente.
- Opciones de despliegue: `mlx-lm` (libreria nativa de Apple), con `mlx-optiq`, `sympy` y `huggingface_hub` como dependencias del harness. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la informacion proporcionada. El modelo se posiciona como un especialista en derecho indio y logica formal sobre una base Gemma de 12B, pero la model card no incluye una tabla frente a otros modelos de la misma categoria. Por tanto, la comparativa con alternativas de 12B (por ejemplo, otros modelos Gemma o especialistas legales) queda como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-Vidhi-Nyaya-Tarka 12B Fused | 12B (sin verificar) | no disponible | 66,3% global cerrado (N=267) | Gemma | Hugging Face, MLX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Unico idioma soportado: ingles. No se reporta soporte de hindi ni de otras lenguas indias, lo que limita su uso en contextos juridicos multilingues.
- Dominio muy restringido: el modelo esta especializado en derecho indio y logica formal; su rendimiento fuera de ese ambito no esta documentado.
- Deteccion de falacias sin mejora: el eje `logical-fallacy` se mantiene en 10/26 (38,5%), igual que la linea base, por lo que no es fiable para tareas de identificacion de falacias.
- Q&A de derecho indio con mejora marginal: 19/45 (42,2%) frente a 18/45 (40,0%) de la linea base; no es un modelo fiable para responder preguntas factuales sobre derecho indio sin RAG.
- Riesgo de alucinacion: como todo LLM, puede generar citas o principios juridicos inexistentes; la model card recomienda usar el harness con RAG y comprobaciones simbolicas para mitigarlo.
- Restricciones de licencia: la licencia Gemma impone terminos de uso (incluidas restricciones de uso comercial y una politica de uso aceptable); es necesario revisar los terminos antes de desplegar en produccion.
- Formato exclusivo MLX: no hay pesos en safetensors estandar para PyTorch ni GGUF, lo que limita el despliegue a Apple Silicon o requiere conversion.
- Recuento de parametros sin verificar: el tamano de 12B proviene del nombre del modelo, no de un recuento verificado en el repo.
- Popularidad muy baja: 3 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion externa y soporte comunitario limitado.
- Contexto no documentado: se desconoce la longitud de contexto soportada, lo que complica planificar conversaciones multi-turno largas o documentos extensos.

## Enlaces

- Hugging Face: https://huggingface.co/Suvir-Misra/Gemma-Vidhi-Nyaya-Tarka-12B-Fused
- Modelo base: https://huggingface.co/Suvir-Misra/Gemma-Vidhi-12B-Indian-Legal
- Harness minimo: `minimal_harness.py` (incluido en el repositorio del modelo)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
