# sylvestris/coherent-base-models

## Resumen

Coherent Base Models es un repositorio de adaptadores LoRA (formato PEFT) publicados por el usuario sylvestris que agrupa una serie de variantes experimentales orientadas a convertir modelos base preentrenados en generadores de narrativa de largo alcance con múltiples personajes, sin pasar por un proceso de SFT/RLHF de tipo asistente. El programa cubre cuatro backbones distintos: Llama-3.1-70B, Llama-3.1-8B, Inkling-2-Mini-Base y Qwen3-8B-Base, y emplea objetivos de coherencia atencional con alfa fijo (rangos r=16 y r=64), tokens latentes de planificación tipo beat, entrenamiento unlikelihood sobre ciclos de diálogo de 1.408 tokens y etapas de "sello" en capas tardías para preservar un estilo literario concreto.

La relevancia del proyecto es metodológica: propone una receta reproducible de post-entrenamiento sobre modelos base que evita el colapso típico de los modelos ajustados como asistentes y ataca problemas específicos de la generación narrativa larga, como los bucles degenerados y la pérdida de coherencia entre personajes. El repositorio ocupa 2,7 GB e incluye modelos estrella tanto en la familia de 70B como en la de 8B, además de referencias sin etiquetas especiales y variantes con enrutado de MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre backbones transformer densos y MoE: Llama-3.1-70B (80 capas, KV global), Llama-3.1-8B (32 capas, KV global), Inkling-2-Mini-Base (40 capas SWA de 1.024 tokens + 8 capas globales MoE), Qwen3-8B-Base |
| Parametros totales | No disponible (depende del backbone; los adaptadores LoRA son de 13,6 M a 54,5 M de parámetros según r=16 o r=64) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; las evaluaciones usan continuaciones de 1.000 tokens y ciclos de diálogo de 1.408 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre backbones preentrenados sin modificar las capas MLP en las variantes principales (las recetas indican "0 MLP edits" en los troncales generales). El entrenamiento combina varias etapas: primero una etapa de coherencia con adaptadores QKVO de rango fijo (r=16 o r=64, con alfa fijo de 32) y tokens latentes de planificación tipo beat; después un entrenamiento unlikelihood (UL) de dos rondas sobre ciclos de diálogo de 1.408 tokens aplicado a todas las capas; y, en las variantes "taste late seal", una etapa adicional de ajuste de gusto literario (periodo pre-1931) sobre capas tardías (L56..L79 en el 70B, L22..L31 en el 8B) seguida de un sello UL restringido a esas mismas capas para evitar deriva en las capas inferiores.

En el caso del modelo Inkling-2-Mini-Base se añade una etapa de enrutado (router steering) sobre 24 matrices mlp.gate antes de congelar el router y aplicar el UL de dos rondas. Las recetas mencionan también contraste on-policy con foils y UL léxico en la variante V6 sin etiquetas especiales. El autor reporta evaluaciones ciegas con claves SHA-256 precomprometidas, órdenes contrabalanceados y continuaciones completas de 1.000 tokens con paridad de vocabulario BPE de 128.256 tokens de Llama-3 entre 70B y 8B.

## Capacidades

- Generación de texto narrativo de largo alcance con coherencia entre múltiples personajes.
- Planificación latente mediante tokens especiales tipo beat (en las variantes etiquetadas).
- Reducción de bucles degenerados en generación larga (métricas de loop14 y loop10 reportadas).
- Especialización literaria en estilo de prosa pre-1931 mediante etapas de sello en capas tardías.
- Capacidad de diálogo multi-turno estructurado en ciclos de 1.408 tokens.
- Variantes sin etiquetas especiales (V6) que mantienen coherencia de voz sin tokens adicionales.
- Enrutado de expertos en la variante Inkling-2-Mini (MoE con router congelado tras steering).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de novelas web por entregas: los troncales de 8B (r=64 y r=16) están optimizados para dominios de web-serial y LitRPG, con métricas específicas de coherencia en RoyalRoad y reducción de bucles en continuaciones de 1.000 tokens.
- Escritura literaria de estilo histórico: la variante 70B v75 con sello tardío pre-1931 está diseñada para prosa de época, con métricas de NLL literario y control de fugas de HTML/copyright.
- Diálogo multi-personaje en ficción interactiva: los ciclos de diálogo de 1.408 tokens y los tokens beat permiten planificar turnos y mantener voces diferenciadas entre personajes.
- Evaluación comparativa de recetas de post-entrenamiento: el repositorio sirve como banco de pruebas reproducible para estudiar coherencia atencional, unlikelihood y sellado de capas tardías sobre backbones abiertos.
- Sustitución de modelos ajustados como asistentes en tareas creativas: al no haber pasado por SFT/RLHF de asistente, se evita el colapso de estilo y la rigidez conversacional en generación libre.
- Investigación sobre MoE y atención de ventana deslizante: la variante Inkling-2-Mini documenta el diagnóstico de cuellos de botella en capas SWA de 1.024 tokens y el efecto del router steering.
- Generación de continuaciones largas en pipelines de datos sintéticos: las métricas de loop y las continuaciones de 1.000 tokens permiten usar estos modelos para producir corpus narrativos con control de repetición.

## Benchmarks y rendimiento

El autor publica una tabla de evaluación ciega con "Opus 5.5" como evaluador y órdenes contrabalanceados. Los datos disponibles son:

| Modelo | Backbone | Resultado ciego principal | Loop14 (ID / OOD) | Métricas retenidas |
|---|---|---|---|---|
| Llama70B_v74_full_ul | Llama-3.1-70B | 40-0 (100%) vs 70B Base OOD; 44-4 (91,7%) vs 8B ID; 15-5 (75,0%) vs Arm D; 25-15 (62,5%) vs Arm B OOD | 0,0% / 0,0% | Lit NLL 2,3557; 2f Raw 80,9%; 2v PMI 75,5%; 2p-Swap BCal 88,2% |
| Llama70B_v75_ul_taste_late_seal | Llama-3.1-70B | 7-5 (58,3%) vs Arm C ID; 20-18-2 OOD Prose vs Arm C; 0/44 fugas HTML/copyright | 0,0% / 0,0% | Lit NLL 2,3493; 2f Raw 81,8%; 2v PMI 78,2% |
| Llama8B_v8_r64_full_ul | Llama-3.1-8B | 23-17 (57,5%) vs v8 r=16 OOD; 24-16 (60,0%) vs r=64 Arm D OOD; 44-44 (50,0%) vs V6 | 4,2% / 5,0% (0/20 fugas OOD) | Mean5 79,95%; 2p-KV 94,7%; 2p-Swap 96,1%; 2f 70,0%; 2p_foc 65,3% |
| Llama8B_v8_r16_full_ul | Llama-3.1-8B | 45-43 (51,1%) vs V6; 29-19 (60,4%) vs r=64 en RoyalRoad LitRPG ID | 4,2% / 15,0% (0/44 fugas) | Mean5 77,55%; Eval 1 NLL 2,2619 |
| Llama8B_v8_r64_taste_late_seal | Llama-3.1-8B | 51-37 (58,0%) vs r=16 Arm D (30-18 ID, 21-19 OOD); 11-9 (55%) vs r=64 Arm A OOD | 4,2% (0% loop10) / 10,0% (0/20 fugas OOD) | Mean5 74,12%; Lit NLL 2,5839 |
| V6_voicestate_qkvo16_ul | Llama-3.1-8B | 36-12 (75,0%) vs 8B Base; 7,2/10 vs capítulos humanos | 0,0% / 5,0% (0/20 fugas OOD) | BCal 80,00% (83,6% raw) VoiceSwap; Mean5 60,04% |
| Inkling_v74_router_then_ul | Inkling-2-Mini-Base | 32-16 (66,7%, p=0,029) vs Inkling_v74_full_ul; 12-36 vs 8B | 0,0% / no disponible | Diagnóstico de cuello de botella SWA 40/48 (W33 -> W34/W36) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, los adaptadores LoRA ocupan entre 13,6 M y 54,5 M de parámetros adicionales sobre el backbone; el peso efectivo depende del backbone (70B, 8B o Inkling-2-Mini) y de la cuantización elegida.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible. Los backbones de 8B son candidatos razonables para GPU de consumo con cuantización, pero el repositorio no publica requisitos.
- Opciones de despliegue: no disponible. El repositorio usa la librería PEFT; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros adaptador | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Coherent Base Models (este repo) | Llama-3.1-70B / 8B / Inkling-2-Mini / Qwen3-8B | 13,6 M – 54,5 M (LoRA) | No disponible | Evaluaciones ciegas propias (ver tabla) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Llama-3.1-8B Base (NousResearch) | Llama-3.1-8B | 0 (modelo base) | No disponible | Referencia base en las comparativas del autor | Llama 3.1 Community License | Hugging Face |
| Qwen3-8B-Base | Qwen3-8B | 0 (modelo base) | No disponible | No disponible | No disponible | Hugging Face |
| Inkling-2-Mini-Base | Inkling-2-Mini (MoE + SWA) | 0 (modelo base) | No disponible | Referencia base en las comparativas del autor | No disponible | Hugging Face |

No se dispone de comparativas con modelos de la misma categoría (adaptadores de coherencia narrativa) fuera del propio repositorio.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación externa de la comunidad.
- Las evaluaciones ciegas las publica el propio autor y usan un evaluador denominado "Opus 5.5"; no son benchmarks estándar ni han sido replicados de forma independiente.
- Los datos de idiomas no están disponibles; las recetas y evaluaciones se centran en inglés (prosa pre-1931 y web-serial en RoyalRoad).
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos no documentados.
- La licencia Apache-2.0 cubre los adaptadores, pero el uso comercial de los backbones subyacentes (Llama-3.1, Qwen3, Inkling-2-Mini) depende de sus respectivas licencias, no detalladas aquí.
- Las variantes con tokens beat requieren manejo de tokens especiales en el tokenizador; las variantes sin etiquetas (V6) existen precisamente para evitar esa dependencia.
- Las métricas de loop y las evaluaciones se basan en continuaciones de 1.000 tokens; el comportamiento en contextos mucho más largos no está documentado.
- El repositorio agrupa múltiples subcarpetas con recetas distintas; es necesario seleccionar el adaptador adecuado al backbone y al caso de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sylvestris/coherent-base-models
- Backbone Llama-3.1-8B (NousResearch): https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Backbone Llama-3.1-70B cuantizado (unsloth): https://huggingface.co/unsloth/Meta-Llama-3.1-70B-bnb-4bit
- Backbone Inkling-2-Mini-Base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Backbone Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
