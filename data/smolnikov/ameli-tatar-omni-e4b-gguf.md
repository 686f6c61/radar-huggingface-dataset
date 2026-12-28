# smolnikov/Ameli-Tatar-Omni-E4B-GGUF

## Resumen

Ameli-Tatar-Omni-E4B v1.0 es un modelo multimodal y agentico de pesos abiertos desarrollado por Smolnikov Research (Kazan) orientado prioritariamente al tatar, con arquitectura Gemma-4 Omni y aproximadamente 4B de parametros efectivos (7.518.069.290 parametros en los pesos completos segun los metadatos del Hub). El modelo surge para resolver una carencia concreta: la mayoria de los tokenizadores multilingues de 4B-9B descartan letras cirilicas clave del tatar (Җ, Ң, Ү, җ), lo que obliga a una fragmentacion byte-level UTF-8 ineficiente. El vocabulario Omni de 262K cubre las 12/12 letras cirilicas del tatar y 161 tokens nativos de subpalabra o palabra.

La propuesta es un modelo "Tatar-first" que combina texto, vision y audio sobre GPUs de consumo (6-10 GB de VRAM), integrado en el ecosistema CapyAgent. Se publica en formato GGUF con cuantizaciones Q4_K_M y Q8_0, y esta pensado para agentes con tool calling, cambio de codigo ruso-tatar y tareas de QA tecnico y de negocio en tatar.

El modelo deriva de NVIDIA Nemotron-3.5-Bolt-E4B y del modelo previo smolnikov/Ameli-Omni-E4B-GGUF, sobre los que aplica un post-entrenamiento en dos etapas (W44 y W44b) que preserva las torres de vision y audio congeladas bit a bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-4 Omni (multimodal: texto + vision + audio) |
| Parametros totales | 7.518.069.290 (metadatos del Hub); ~4B efectivos segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); proyector multimodal mmproj Q8_0 |
| Idiomas soportados | tt (tatar), ru (ruso), en (ingles) |
| Licencia | openmdw-1.1 (etiqueta Hub: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es Gemma-4 Omni, un modelo multimodal con torres de vision y audio acopladas mediante un proyector compacto (mmproj). El vocabulario de 262.000 entradas cubre de forma nativa las 12 letras cirilicas del tatar (Ә Җ Ң Ө Ү Һ ә җ ң ө ү һ) y 161 tokens nativos de subpalabra o palabra, lo que evita la fragmentacion byte-level que sufren otros modelos multilingues.

El post-entrenamiento se realiza en dos etapas. La etapa 1 (W44, SFT) usa 1.822 filas de entrenamiento auditadas y 101 de evaluacion, con datos de tool calling agentico en tatar literario en cirilico (tool_select, error_recovery, no_tool_safety), cambio de codigo ruso-tatar de Kazan, QA tecnico y de negocio en tatar, traduccion RU-TT, prosa limpia de fineweb-2 tat_Cyrl y replay en RU/EN, con cero fugas de kazajo, turco o marcas. La etapa 2 (W44b) aplica un soup de pesos con factor 0.40 junto con RLVR SAPO+GDPO sobre 508 prompts verificables durante 96 pasos, para recuperar conocimiento STEM de base y reducir la verbosidad de las etiquetas think en tareas cortas de clasificacion o examen en tatar, sin fuga de benchmarks (disjuncion de 10-gramas frente a TUMLU y SIB-200). Las torres de vision y audio permanecen congeladas bit a bit durante todo el proceso.

## Capacidades

- Generacion de texto en tatar, ruso e ingles, con enfasis en tatar literario en cirilico.
- Multimodal: procesamiento de imagen (OCR, botones de UI, graficos de barras, documentos escaneados) mediante la torre de vision y el proyector mmproj.
- Entrada y salida de audio (torre de audio congelada durante el post-entrenamiento).
- Tool calling y function calling: suites de evaluacion propias con tool_select, error_recovery y no_tool_safety.
- Comportamiento agentico con Sandbox_exec y cambio de codigo ruso-tatar de Kazan.
- Traduccion bidireccional RU-TT.
- Razonamiento con etiquetas think, configurable en llama.cpp con `--reasoning-format deepseek`.
- Modo de instrucciones estrictas (IFEval, IFBench) y generacion de codigo (HumanEval, HumanEval+).

## Casos de uso

- Atencion al cliente en tatar: el modelo puede gestionar conversaciones multi-turno y responder de forma pura en tatar; la suite Identity-TT-20 reporta un 100,0% de pureza en cirilico tatar, por lo que es adecuado para interfaz de usuario en tatar sin mezcla de kazajo o turco.
- Agentes de tool calling en backoffice: con un 93,3% en tool_select_tt y un 100% en code_switch_tt, encaja en flujos de agente que requieren elegir herramientas y cambiar de idioma a mitad de conversacion en entornos de Kazan.
- Procesamiento de documentos en tatar: la torre de vision obtiene un 5/5 (100%) en OCR, botones de UI, graficos de barras y extraccion de documentos escaneados, por lo que sirve para digitalizacion de formularios y recibos con texto en tatar.
- Traduccion RU-TT y QA tecnico o de negocio: la mezcla de datos de Stage 1 incluye QA tecnico y traduccion bilingue, lo que permite usarlo como asistente de localizacion en empresas con operaciones en Rusia y Tartaristán.
- Integracion en pipelines de codigo: con HumanEval 86,6% y HumanEval+ 82,3% en Q4_K_M, puede actuar como asistente de codigo en entornos con restricciones de VRAM (por ejemplo, dos Tesla T4) usando llama.cpp.
- Despliegue en el borde o en portatil: la cuantizacion Q4_K_M (5,33 GB) y el proyector mmproj Q8_0 (560 MB) caben en GPUs consumer de 6-10 GB, lo que permite instancias locales de agente sin conexion para datos sensibles en tatar.

## Benchmarks y rendimiento

Evaluacion head-to-head en tatar, Q4_K_M, `temp=0.0`, llama-server:

| Suite | Ameli-Tatar-Omni-E4B v1.0 (W44b s96) | Ameli-Omni-E4B v1.0 (base) | tweety-7b-tatar-v24a |
|---|---:|---:|---:|
| TUMLU-tatar (n=795) | 47,67% (379/795, 57,9% no vacios) | 51,82% (412/795, empty=102) | 30,69% (244/795) |
| SIB-200 tat_Cyrl (n=204) | 76,96% (157/204, empty=9) | 76,47% (156/204, empty=19) | 2,45% (5/204) |
| Agent-TT-40 | 85,0% (34/40) | 82,5% (33/40) | 25,0% (10/40) |
| Identity-TT Tatar Cyrillic | 100,0% | 70,0% | 95,0% |
| Fugas KAZ/TUR/Conf | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| Vision (5 OCR/UI/Chart) | 5/5 (100%) | 5/5 (100%) | solo texto |
| Agent80-RU | 96,2% (77/80) | 93,8%+ | no disponible |

Desglose TUMLU-tatar: Human and Society 70,0%, Geography 66,0%, Biology 48,0%, History 47,0%, Maths 46,3%, Chemistry 44,0%, Physics 34,0%, Native L&L 26,0% (+17,0 pp frente a tweety-7b-tatar-v24a). La variante W44b s48 alcanzo 49,31% global con Maths 56,8% y Native L&L 34,0%.

Desglose Agent-TT-40: tool_select_tt 14/15, code_switch_tt 5/5, no_tool_safety_tt 9/10 (10/10 funcional), error_recovery_tt 6/10. Agent80-RU: tool_select 25/25, no_tool_safety 20/20, error_recovery 14/15, sandbox_exec 18/20.

Retencion de capacidad general (Q4_K_M, 2x Tesla T4, llama.cpp b12847, `temperature=0.0`, `--reasoning-format deepseek`):

| Suite | Base Ameli-Omni-E4B | Ameli-Tatar-Omni-E4B (W8) | Delta |
|---|---:|---:|---:|
| IFEval (P / I Strict) | 71,35% / 74,82% | 73,94% / 77,94% | +2,59 / +3,12 pp |
| IFBench (P / I Strict) | 26,33% / 27,91% | 30,67% / 32,85% | +4,34 / +4,94 pp |
| HumanEval / HE+ | 87,8% / 81,7% | 86,6% / 82,3% | -1,2 / +0,6 pp |

## Requisitos de hardware

- VRAM estimada: Q4_K_M 5,33 GB de pesos mas 560 MB de proyector mmproj Q8_0; Q8_0 8,00 GB mas proyector. En la model card se apunta a un rango de 6-10 GB de VRAM en GPUs consumer para el modelo Omni completo.
- GPU recomendadas: el autor reporta evaluaciones en 2x Tesla T4; tambien cabe en RTX 3060 12 GB, RTX 4070 o RTX 4090 para el modelo cuantizado.
- Consumer: si, cabe en GPUs con 6-10 GB (segun cuantizacion y si se carga el proyector).
- Despliegue: llama.cpp / llama-server (probado con build b12847), formato GGUF compatible con Ollama y otros motores basados en llama.cpp. No hay datos de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles de forma explicita; las evaluaciones usan `max_tokens=8192/4096` con `--reasoning-format deepseek` en 2x Tesla T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TUMLU-tatar | SIB-200 tat_Cyrl | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Ameli-Tatar-Omni-E4B v1.0 | ~4B efectivos (7,5B en pesos) | no disponible | 47,67% | 76,96% | si (5/5) | openmdw-1.1 | GGUF en HF, llama.cpp |
| Ameli-Omni-E4B v1.0 | ~4B efectivos | no disponible | 51,82% | 76,47% | si (5/5) | openmdw-1.1 | GGUF en HF |
| tweety-7b-tatar-v24a | 7B | no disponible | 30,69% | 2,45% | solo texto | no disponible | GGUF en HF |

## Limitaciones y advertencias

- Sesgos conocidos: entrenado con datos de fineweb-2 tat_Cyrl y QA tecnico de negocio, con enfasis en tatar literario de Kazan; puede sesgarse hacia esa variedad dialectal y hacia terminologia tecnica rusa.
- Riesgo de alucinacion: el modelo evalua TUMLU-tatar en 47,67% (379/795), con un 57,9% de respuestas no vacias, por lo que en tareas de conocimiento general en tatar aun produce respuestas vacias o imprecisas con frecuencia; no es fiable como fuente factual sin verificacion.
- Limitaciones de contexto: no se ha publicado la longitud de contexto soportada, por lo que no debe asumirse ventana larga en produccion.
- El rendimiento en razonamiento nativo es bajo (Native L&L 26,0%), y error_recovery_tt se queda en 6/10 en la suite de agente en tatar.
- Restricciones de licencia: openmdw-1.1 (etiqueta Hub: other), con nombre y enlace a LICENSE en el repo; antes de uso comercial conviene revisar los terminos concretos, asi como los del modelo base NVIDIA Nemotron-3.5-Bolt-E4B-BF16.
- Las torres de vision y audio estan congeladas durante el post-entrenamiento, por lo que no se han adaptado especificamente al tatar; su calidad en materiales en tatar no esta documentada mas alla de la suite de 5 ejemplos.
- Las cuantizaciones recomendadas son Q4_K_M y Q8_0; cuantizaciones menores no estan publicadas ni evaluadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smolnikov/Ameli-Tatar-Omni-E4B-GGUF
- Hub Ameli: https://huggingface.co/smolnikov/ameli
- Coleccion Ameli Russian Multimodal & Agentic Models: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Registro de benchmarks (benchmarks_tatar.json): https://huggingface.co/smolnikov/Ameli-Tatar-Omni-E4B-GGUF/blob/main/benchmarks_tatar.json
- Resumen de benchmarks generales (lane2_w8_tatar_omni_q4.json): https://huggingface.co/smolnikov/Ameli-Tatar-Omni-E4B-GGUF/blob/main/benchmarks/lane2_w8_tatar_omni_q4.json
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo base GGUF: https://huggingface.co/smolnikov/Ameli-Omni-E4B-GGUF
