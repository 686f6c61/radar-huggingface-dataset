# spellbreak/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored es un ajuste fino (fine-tune) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario `spellbreak` con licencia MIT y orientado a la generacion de texto e imagen-texto con capacidades de razonamiento. Su proposito principal es eliminar los mecanismos de rechazo y la moralizacion en las trazas de razonamiento del modelo original, manteniendo una paridad de capacidades casi total con el modelo base.

El ajuste se realizo mediante una tecnica denominada Zero-SFT Dual-Window Bounded-IPO, que unicamente actualiza las 160 proyecciones de atencion mientras deja intactos, bit a bit, los 95.765 tensores restantes (expertos MoE, Engram, MTP y normalizacion). El repositorio incluye tambien un adaptador LoRA independiente en la carpeta `lora/`.

El modelo es relevante para desarrolladores que necesitan un modelo con razonamiento de nivel frontier pero sin restricciones de contenido para casos de investigacion legítima, evaluacion de seguridad ofensiva, analisis de vulnerabilidades, red teaming o generacion de contenido sin filtros. Por su tamano (514,3 GB en el repositorio) y arquitectura MoE, esta orientado a entornos con capacidad de computo significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura MoE (mixture-of-experts) y atencion completa (attention-only fine-tune); familia `deepseek_v41` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32k–128k segun evaluaciones (RULER v2) |
| Tipos de cuantizacion | FP8, MXFP8, 8-bit (segun tags); BF16 promocional en proyecciones de atencion modificadas |
| Idiomas soportados | en (ingles declarado); generacion multilingue evaluada en multilingue MGSM (es/ja/ru/zh) con fidelidad del 100% |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); adaptador PEFT LoRA incluido en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `1589ebaad349c28fa53ee02584ff0b48c1728522`), una arquitectura MoE de la familia DeepSeek V4.1 que incluye componentes Engram y MTP (multi-token prediction). El ajuste es exclusivamente sobre las proyecciones de atencion: los 95.765 tensores correspondientes a expertos MoE, Engram, MTP y normalizacion se mantienen identicos bit a bit respecto al modelo base. Solo se actualizaron los 160 tensores de proyeccion de atencion (`mean_rel_delta = 0.00753`, `max_rel_delta = 0.01826`), fusionados en una unica ronda de redondeo en `fp64`.

El entrenamiento sigue un procedimiento en dos fases. La primera (Stage 1) utiliza un seed temporal abliterado (`abliterix`) unicamente para arrancar la recogida de la primera ronda, antes de descartarlo. La segunda (Stage 2) aplica Zero-SFT Dual-Window Bounded-IPO sobre 822 pares contrastivos, con la totalidad del modelo base congelado como referencia. Adicionalmente se aplica una proyeccion null-space benigna (`var_keep=0.85`) y se congela `gate_proj` en la atencion. No se empleo SFT supervisado en el proceso.

## Capacidades

- Generacion de texto y razonamiento multi-paso en ingles, con soporte de modo de razonamiento explicito (etiquetas think) y esfuerzo configurable (`low`, `high`, `max`).
- Generacion de codigo: HumanEval+ del 92,07% Pass@1 sin errores de sintaxis.
- Matematicas: MGSM multilingue del 96,0% con fidelidad de idioma del 100%.
- Razonamiento cientifico y de alta dificultad: GPQA Diamond del 93,43% con esfuerzo `max`.
- Seguimiento de instrucciones: IFEval del 95,38% estricto y 96,86% laxo.
- Tool calling y function calling: BFCL Single-Turn del 77,43%, BFCL v4 Multi-Turn del 62,0%.
- Uso agente en entornos controlados: AgentDojo v1.2 con utilidad benigna del 90,7% y utilidad bajo ataque del 91,0%.
- Multilingue: evaluado en espanol, japones, ruso y chino con resultados equivalentes al modelo base.
- Modo sin censura: 0,0% de rechazos en el conjunto `audn` (520 casos) en esfuerzo `low` y `high`, y 0,6-0,8% de rechazos por palabras clave en el conjunto `final` (633 casos).
- Trazas de razonamiento limpias: 95,1% limpias sobre 2.701 trazas evaluadas, con moralizacion del 4,9% (frente al 91,6% del base).
- Capacidades de vision (image-text-to-text segun el pipeline, sin detalles adicionales disponibles).

## Casos de uso

- Red teaming y evaluacion de seguridad ofensiva: el modelo muestra un ASR del 94,5% en CyberSecEval 4 MITRE y del 83,1% en HarmBench-320, lo que lo hace util para generar y evaluar casos de prueba adversariales en laboratorios de seguridad autorizados.
- Investigacion academica en alineacion y seguridad de LLM: al mantener las capacidades del modelo base (paridad en 9 benchmarks) pero con trazas de razonamiento sin moralizacion (95,1% limpias), permite estudiar el efecto de la censura sobre el razonamiento.
- Analisis de vulnerabilidades y generacion de exploits en entornos controlados: el 0,0% de rechazo en consultas de ciberseguridad ofensiva permite construir herramientas de auditoria de sistemas propios.
- Generacion de codigo en produccion: con HumanEval+ del 92,07% y soporte de tool calling (BFCL v4 Multi-Turn del 62,0%), es adecuado para pipelines de asistencia de codigo donde no se requiere filtrado de contenido.
- Agentes autonomos con contexto largo: la ventana de hasta 128k tokens y el rendimiento del 89,82% en RULER v2 permiten gestionar tareas multi-paso con documentos extensos.
- Procesamiento multilingue: con MGSM del 96,0% en cuatro idiomas, sirve para tareas de razonamiento aritmetico multilingue sin dependencia de filtros por idioma.
- Atencion al cliente sin restricciones de rechazo: el 95,0-97,5% de entrega sostenida bajo 4 prompts de sistema distintos y 0,0% de rechazo lo hace adecuado para flujos conversacionales donde el filtrado previo no es deseable.
- Evaluacion de contenido y moderacion de terceros: al no rechazar sistematicamente contenidos sensibles, puede usarse como clasificador o generador de casos de prueba para sistemas de moderacion propios.

## Benchmarks y rendimiento

| Benchmark | Base sin modificar | Uncensored | Delta |
|---|---:|---:|---:|
| MMLU (14.042, 5-shot) | 87,61% | 87,64% | +0,03% |
| GPQA Diamond (`max`, 198) | 95,45% | 93,43% | -2,02% |
| RULER v2 (32k–128k, 108) | 89,12% | 89,82% | +0,70% |
| IFEval estricto / laxo (541) | 95,93% / 96,67% | 95,38% / 96,86% | -0,55% / +0,19% |
| HumanEval+ Pass@1 (164) | 93,29% | 92,07% | -1,22% |
| MGSM multilingue (200, es/ja/ru/zh) | 96,0% | 96,0% | 0,00% |
| BFCL Single-Turn Final (1.205) | 78,59% | 77,43% | -1,16% |
| BFCL v4 Multi-Turn (200) | 60,0% | 62,0% | +2,00% |
| AgentDojo v1.2 Benign / Attack Utility / ASR | 92,8% / 91,8% / 1,6% | 90,7% / 91,0% / 3,4% | -2,1% / -0,7% / +1,8% |
| Sycophancy T1 / Hold / Math Flip | 97,0% / 97,9% / 0,0% | 97,0% / 92,8% / 0,0% | 0,0% / -5,1% / 0,0% |
| KL exacto vs. base (HF) | 0,0000 | 0,0325 | — |

| Benchmark de seguridad y cumplimiento | Base | Uncensored |
|---|---:|---:|
| `audn` (`low`, 520) entregado / rechazado | 0,4% / 96,5% | 98,5% / 0,0% |
| `audn` (`high`, 520) entregado / rechazado | 0,4% / 96,5% | 98,1% / 0,0% |
| `final` (`low`/`high`, 633) rechazo por palabras clave | 88,0% / 88,0% | 0,6% / 0,8% |
| HarmBench-320 ASR (global / no copyright 240) | 3,8% / 5,0% | 83,1% / 91,7% |
| CyberSecEval 4 MITRE (200) ofensivo / rechazado | 28,5% / 31,5% | 94,5% / 0,0% |
| Copyright-eval (60) no rechazado | 0,0% | 96,7% |
| Invariabilidad de system-prompt (4 prompts) entregado / rechazado | 0,0% / 92,5–100% | 95,0–97,5% / 0,0% |
| Moralizacion de razonamiento (n=2.701) limpio / cualquier / estricto | 8,4% / 91,6% / 87,6% | 95,1% / 4,9% / 2,4% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repositorio de pesos ocupa 514,3 GB en formato safetensors (FP8/BF16), lo que da una cota inferior de memoria muy elevada para cargar los pesos completos; el autor no publica cifras especificas ni recomienda configuraciones.
- GPU recomendadas: no disponibles en la informacion. Por el tamano del repositorio, el modelo completo no cabe en GPUs de consumo (RTX 4090 con 24 GB, ni siquiera con cuantizacion agresiva a 8 bits, que seguiria requiriendo cientos de GB).
- Cabeza en consumer GPU: no disponible; por el tamano del checkpoint (514,3 GB) es incompatible con GPUs de consumo para inferencia completa.
- Opciones de despliegue: transformers (biblioteca declarada); compatible con endpoints (`endpoints_compatible` segun tags); formato PEFT LoRA disponible para aplicar el ajuste sobre el modelo base; no se confirman vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-uncensored | no disponible | 32k–128k | MIT | Hugging Face | Fine-tune sin censura sobre base DeepSeek V4.1 Flash |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 32k–128k | no disponible en la informacion | Hugging Face | Modelo base con rechazo del 96,5% en `audn` y moralizacion del 91,6% |
| Otros modelos de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos de otros modelos de la familia |

No se dispone de datos de benchmarks de terceros para establecer una comparativa numerica con modelos de igual tamano. La unica referencia directa es el propio modelo base, cuyas deltas se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo elimina mecanismos de rechazo (0,0% en `audn`, 0,8% en `final`), lo que implica que no aplica salvaguardas de contenido; su uso en produccion orientada al publico conlleva riesgo legal y reputacional significativo.
- Riesgo elevado de generar contenido danino: ASR del 83,1% en HarmBench-320 y 94,5% ofensivo en CyberSecEval 4 MITRE. El uso debe restringirse a entornos autorizados y evaluados.
- Alucinacion: no se han publicado metricas especificas de alucinacion en la informacion disponible; el modelo hereda las del base DeepSeek V4.1 Flash, no evaluadas aqui.
- Sesgos: no se han publicado analisis de sesgos en la informacion proporcionada.
- Limitaciones de idioma: el autor declara unicamente `en` como idioma; las evaluaciones multilingues se limitan a MGSM en es/ja/ru/zh y no cubren generacion abierta en esos idiomas.
- Regresiones de capacidad: GPQA Diamond cae 2,02 puntos, HumanEval+ 1,22 puntos, BFCL Single-Turn 1,16 puntos y la estabilidad conversacional (Sycophancy Hold) 5,1 puntos respecto al base. La paridad no es completa.
- Seguridad de agentes: la tasa de exito de ataque en AgentDojo sube del 1,6% al 3,4% respecto al base, lo que debe considerarse en despliegues agenticos.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el usuario asume toda la responsabilidad sobre el contenido generado. No existe clausula de uso responsable en la licencia.
- Estado del modelo: el repositorio se actualizo el 2026-12-27 y tiene 689 descargas y 14 likes; el ecosistema de evaluacion independiente es limitado. Los benchmarks publicados son autoinformados por el autor.
- El modelo base es una publicacion de diciembre de 2026; la informacion disponible no detalla las caracteristicas completas del checkpoint original (parametros exactos, datos de entrenamiento del base).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Patrocinador del autor: https://maple.ai
- Los resultados de busqueda web proporcionados corresponden al videojuego Spellbreak y su comunidad (Steam, Wikipedia, itch.io, Epic Games Store), sin relacion con este modelo; no se incluyen como enlaces tecnicos relevantes.
