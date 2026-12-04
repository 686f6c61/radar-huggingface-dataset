# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora

## Resumen

`halo-gpt-oss-20b-eu-ai-act-gap-sft-lora` es un adaptador LoRA de ajuste fino supervisado (SFT) publicado por el usuario roger33303 en Hugging Face. Por el nombre se infiere que se construye sobre `gpt-oss-20b`, el modelo abierto de OpenAI de arquitectura MoE con unos 21.000 millones de parametros totales y aproximadamente 3.600 millones activos por token, aunque la model card no confirma explicitamente la base: el campo de modelo base aparece como `None`. El entrenamiento se realizo con TRL 1.14.2 sobre Transformers 5.24.1 y PyTorch 2.11.0, bajo el flujo `generated_from_trainer` y `hf_jobs`.

El nombre sugiere que el ajuste busca cubrir carencias ("gap") del modelo base respecto al Reglamento Europeo de IA (EU AI Act) en un contexto etiquetado como "halo" y "eu". Se trata, por tanto, de un experimento de alineacion normativa o de evaluacion de cumplimiento, no de un modelo generalista listo para produccion. El repositorio ocupa 73,5 GB, un tamano desproporcionado para un adaptador LoRA tipico, lo que apunta a que incluye pesos completos fusionados o checkpoints intermedios ademas del adaptador.

La relevancia actual es limitada pero informativa: ejemplifica como la comunidad esta empezando a producir artefactos de ajuste orientados a requisitos regulatorios europeos, un nicho que previsiblemente crecera a medida que el AI Act entre en aplicacion. No obstante, la ausencia de licencia, idiomas declarados, evaluaciones y documentacion de datos de entrenamiento limita seriamente su uso fuera de la experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer MoE de `gpt-oss-20b`, sin confirmar) |
| Parametros totales | no disponible (se infiere ~21B si la base es `gpt-oss-20b`) |
| Parametros activos | no disponible (se infiere ~3,6B si la base es `gpt-oss-20b`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (la etiqueta "eu" sugiere foco europeo, sin confirmar) |
| Licencia | no disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors (adaptador LoRA / modelo `generated_from_trainer`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni del adaptador. Los metadatos indican que se trata de un ajuste fino con TRL (SFT) sobre un modelo no identificado explicitamente, con etiquetas `halo`, `hf_jobs`, `endpoints_compatible` y `region:us`. El nombre del repositorio apunta a `gpt-oss-20b`, un modelo MoE de OpenAI con decodificacion eficiente y modo de razonamiento, pero esta correspondencia no esta verificada en la documentacion publicada.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni hiperparametros (learning rate, epochs, rango del LoRA, alpha). Tampoco se documentan innovaciones tecnicas propias. El unico dato tecnico verificable es el stack: TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1.

## Capacidades

- Generacion de texto conversacional multi-turno mediante `transformers.pipeline`, tal como muestra el ejemplo de la model card.
- Ajuste orientado (por nombre) a cubrir carencias de cumplimiento del EU AI Act, presumiblemente en respuestas sobre obligaciones regulatorias, clasificacion de riesgos o transparencia.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes, vision o audio: no disponible.
- Capacidades multilingues: no disponible; la etiqueta `eu` sugiere interes europeo pero no confirma idiomas.
- Modo de razonamiento (thinking): no disponible en la documentacion; si hereda de `gpt-oss-20b` podria soportar etiquetas think, sin confirmar.

## Casos de uso

- Experimentacion academica sobre alineacion regulatoria: util como punto de partida para estudiar como un SFT puede modificar el comportamiento de un modelo abierto frente a preguntas sobre el EU AI Act, comparando respuestas antes y despues del ajuste.
- Prototipado de asistentes de compliance: un equipo juridico podria evaluar si el modelo responde con mayor precision sobre categorias de riesgo del AI Act que el modelo base, siempre con revision humana.
- Generacion de borradores de documentacion tecnica regulatoria: fichas de sistema, evaluaciones de impacto o declaraciones de conformidad, tratando la salida como borrador sujeto a validacion.
- Investigacion sobre LoRA y SFT: el repositorio sirve como ejemplo reproducible de un pipeline TRL con `hf_jobs`, util para quienes quieran replicar el flujo de entrenamiento.
- Evaluacion de sesgos y robustez en dominios legales: analizar como un ajuste tematico estrecho afecta a la tasa de alucinacion en preguntas regulatorias fuera de dominio.
- Benchmarking de adaptadores: comparar el adaptador con el modelo base en tareas de conocimiento normativo europeo, midiendo ganancia y coste de olvido catastrofico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Si la base es `gpt-oss-20b` (~21B parametros totales, ~3,6B activos), en bf16 requeriria del orden de 40-45 GB; en cuantizacion de 4 bits, alrededor de 12-14 GB, aunque estas cifras son estimaciones no confirmadas.
- GPU recomendadas: no disponible. Para el modelo base en bf16 serian necesarias A100 80 GB, H100 o varias GPU de 24 GB; en cuantizacion podria caber en una RTX 4090 o RTX 3090.
- Cabe en GPU de consumo: no confirmado; probablemente solo con cuantizacion agresiva si la base es `gpt-oss-20b`.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado); vLLM, llama.cpp, Ollama o TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `halo-gpt-oss-20b-eu-ai-act-gap-sft-lora` | no disponible (posible ~21B) | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador SFT sin evaluacion publicada |
| `gpt-oss-20b` (OpenAI, base probable) | ~21B totales / ~3,6B activos | 128k (segun documentacion publica de OpenAI) | Apache 2.0 (segun OpenAI) | Hugging Face, ampliamente usado | Modelo base con benchmarks publicados |
| `Llama 3.1 8B Instruct` | 8B densos | 128k | Llama 3.1 Community License | Hugging Face, muy extendido | Alternativa densa ligera con ecosistema maduro |
| `Mistral Small 3` | 24B densos | 32k | Apache 2.0 | Hugging Face | Alternativa europea con licencia permisiva |

La comparacion con el modelo base es la mas relevante: cualquier ganancia del adaptador deberia medirse contra `gpt-oss-20b` sin ajustar, algo que el autor no documenta.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; el campo `licence: license` no aporta informacion.
- Modelo base no identificado explicitamente (`None` en la model card), lo que impide verificar la procedencia y los terminos heredados.
- Sin datos de entrenamiento, evaluacion ni benchmarks: imposible estimar calidad, sobreajuste o regresiones respecto al modelo base.
- Riesgo elevado de alucinacion en materia regulatoria: un SFT tematico estrecho puede producir respuestas plausibles pero incorrectas sobre articulos concretos del AI Act.
- Posible olvido catastrofico de capacidades generales del modelo base tras el ajuste.
- Idiomas no declarados: no se puede garantizar calidad en castellano ni en otras lenguas europeas pese a la etiqueta `eu`.
- Repositorio de 73,5 GB sin documentar su contenido (adaptador, pesos fusionados o checkpoints), lo que complica su integracion y auditoria.
- Cero descargas y cero likes: sin validacion comunitaria.
- No apto para produccion sin evaluacion independiente, revision juridica humana y verificacion de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora
- Repositorio TRL: https://github.com/huggingface/trl
- Documentacion de TRL SFTTrainer: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible
- Demo: no disponible
