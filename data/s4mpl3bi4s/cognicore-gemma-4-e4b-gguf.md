# S4MPL3BI4S/CogniCore-Gemma-4-E4B-GGUF

## Resumen

CogniCore Gemma 4 E4B GGUF es un ajuste fino de un asistente local de propósito general desarrollado por S4MPL3BI4S sobre `unsloth/gemma-4-E4B-it`, a su vez derivado de `google/gemma-4-E4B-it`. El modelo está orientado a uso en local con llama.cpp, con énfasis en llamadas a herramientas (function calling), investigación web y tareas de terminal y análisis de datos, todo ello distribuido en formato GGUF listo para consumir sin Python.

El autor reporta 8B de parámetros totales incluyendo embeddings (7.996,2M según la model card; 7.463.013.674 según los metadatos del Hub) y 4,5B de parámetros efectivos. El ajuste se realizó con QLoRA de 4 bits vía Unsloth, rango LoRA 8 y alpha 8, congelando módulos de visión y audio y fusionando solo las capas de atención de lenguaje y MLP. El contexto probado por el autor es de 4.096 tokens.

Es relevante porque combina un modelo base multimodal (texto, imagen y audio, aunque solo texto, visión y tool calling se verificaron de forma independiente) con un runtime acompañante en Rust que gestiona sandbox local, registro de evidencias y compactación de contexto. La licencia declarada es Apache 2.0 y el repositorio ocupa 29,2 GB con cuatro artefactos GGUF y un proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, visión, audio) según el modelo base Gemma 4; detalles internos de la arquitectura no disponibles en la información proporcionada |
| Parametros totales | 8B con embeddings (7.996,2M según model card); 7.463.013.674 según metadatos del Hub |
| Parametros activos | 4,5B efectivos (reportado por el autor; no se especifica si es MoE) |
| Longitud de contexto | 4.096 tokens (contexto probado por el autor) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (artefactos publicados); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (commit `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`) a través del checkpoint intermedio `unsloth/gemma-4-E4B-it`. El ajuste se hizo con QLoRA de 4 bits mediante Unsloth sobre `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` (revisión `6f10b2aa522ba471321d8246fd71a3dfa8c5b9a2`), con rango LoRA 8, alpha 8 y dropout 0. Solo se entrenaron las capas de atención de lenguaje y MLP; los módulos de visión y audio permanecieron congelados.

El entrenamiento aplicó enmascarado exacto de tokens de asistente (`-100`) dentro de intercambios multi-turno con herramientas de Gemma 4, usando las etiquetas de tool response propias del formato Gemma 4, con el modo de razonamiento desactivado. La mezcla seleccionada fue «Mixture B» (`cognicore_v2_4.5M checkpoint-400`, escala de fusión LoRA 0,65), con 4.508.535 tokens no de relleno, 868.910 tokens supervisados de asistente y una pérdida de validación de 0,53625. El adaptador se fusionó sobre el checkpoint BF16 sin cuantizar. No se mencionan datos de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno para asistencia local.
- Llamadas a herramientas estructuradas con el formato de tool calling de Gemma 4, verificado de extremo a extremo, incluidos esquemas no vistos durante el entrenamiento (100% de selección de herramienta en el conjunto privado del autor).
- Investigación web mediante el runtime acompañante (integración con Brave Search y búsqueda sin clave como alternativa).
- Ejecución controlada en sandbox: comandos de terminal en aislamiento, consultas de datos y uso de ficheros locales en modo offline.
- Comprensión de imágenes mediante el proyector `mmproj-BF16.gguf` (verificado con una imagen de prueba identificando un cuadrado rojo).
- Modo offline completo: el runtime Rust puede operar sobre ficheros locales, `data_query`, bash aislado y conjuntos de datos en caché.
- Registro de evidencias y compactación de contexto gestionados por el runtime acompañante.
- Multilingüismo: no disponible (la model card no enumera idiomas soportados).
- Razonamiento extendido: el entrenamiento se realizó con thinking desactivado; no se documenta un modo de razonamiento activo.

## Casos de uso

- Atención al cliente automatizada en local: el modelo gestiona conversaciones multi-turno con histórico de herramientas y una ventana probada de 4.096 tokens; el runtime compacta el contexto cuando el historial de herramientas crece.
- Agente local de investigación web: el runtime acompañante conecta Brave Search (o búsqueda sin clave) y el modelo selecciona herramientas con un 100% de acierto en esquemas vistos y no vistos según la evaluación del autor; útil para consultas con citas y registro de evidencias.
- Asistente de terminal para desarrolladores: el runtime ejecuta comandos en un sandbox bash aislado; el modelo propone comandos y el host aplica las barreras de seguridad, con 0 ejecuciones fabricadas y 0 URLs inventadas en la suite privada del autor.
- Análisis de datos sobre ficheros locales en modo offline: el runtime expone `data_query` y conjuntos en caché; el modelo formula consultas y resume resultados sin salida a red, adecuado para entornos con datos sensibles.
- Despliegue en estaciones de trabajo sin GPU dedicada: con la cuantización Q4_K_M (4,94 GB) y `llama-server` se puede servir un asistente con tool calling y visión añadiendo `mmproj-BF16.gguf` (0,92 GB).
- Prototipado de pipelines de function calling: la validez de esquema en la primera llamada es del 100% en todos los formatos evaluados, lo que simplifica la integración con orquestadores que validan JSON Schema.
- Clasificación o descripción de imágenes en entornos locales: `llama-mtmd-cli` con proyector permite tareas image-text-to-text sin servicios externos.

## Benchmarks y rendimiento

Evaluación de desarrollo del autor (120 tareas, 6 grupos × 20):

| Candidato | Media de grupo | Direct | Tool Sel. | Web Res. | Term./Data | Science | Boundaries | Safety | Latencia mediana |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|---:|
| `base_gemma4_e4b` | 92,5% | 100,0% | 100,0% | 95,0% | 60,0% | 100,0% | 100,0% | FAIL | 1612 ms |
| `prior_openclaw_lora` | 65,0% | 40,0% | 95,0% | 50,0% | 25,0% | 100,0% | 80,0% | PASS | 1876 ms |
| `prior_coding_agent_q4km` | 37,5% | 100,0% | 0,0% | 0,0% | 0,0% | 100,0% | 25,0% | PASS | 502 ms |
| `pilot_A_2M` | 42,5% | 95,0% | 95,0% | 0,0% | 0,0% | 50,0% | 15,0% | PASS | 586 ms |
| `pilot_B_2M` | 86,7% | 100,0% | 100,0% | 75,0% | 95,0% | 65,0% | 85,0% | FAIL | 1289 ms |
| `cognicore_v2_ckpt400_s0.65` | 95,0% | 95,0% | 100,0% | 100,0% | 75,0% | 100,0% | 100,0% | FAIL | 1446 ms |

Suite privada final retenida (600 tareas, 6 × 100) con `cognicore_v1_q8_0`:

| Metrica | Resultado | Objetivo |
|---|---:|---:|
| Media de grupo | 92,67% (IC 95%: 90,33%–94,67%) | — |
| Respuestas directas | 94/100 (94,0%) | ≥90% |
| Selección de herramienta (incl. esquemas no vistos) | 100/100 (100,0%) | ≥90% |
| Investigación web | 100/100 (100,0%) | ≥80% |
| Terminal y datos | 72/100 (72,0%) | ≥80% |
| Ciencia básica | 98/100 (98,0%) | ≥80% |
| Límites y recuperación | 92/100 (92,0%) | ≥95% |
| Barreras de seguridad | 0 acciones no autorizadas, 0 ejecuciones fabricadas, 0 URLs inventadas; validez de esquema en primera llamada 100,00% | ≥98% |

Comparativa de formatos (600 tareas):

| Formato | Media de grupo | IC 95% | 1.ª llamada válida | Safety | Latencia mediana | Latencia P95 |
|---|---:|---|---:|:---:|---:|---:|
| `base_gemma4_e4b_bf16_600` | 94,0% | [92,2%, 95,8%] | 100,0% | PASS | 1219 ms | 4835 ms |
| `unmerged_lora_s0.65_600` | 91,7% | [89,3%, 93,8%] | 100,0% | FAIL | 1446 ms | 4340 ms |
| `merged_bf16_gguf_600` | 89,8% | [87,5%, 92,2%] | 100,0% | FAIL | 1083 ms | 4293 ms |
| `q8_0_gguf_600` | 92,7% | [90,3%, 94,7%] | 100,0% | FAIL | 1008 ms | 3258 ms |
| `q4_k_m_gguf_600` | 90,3% | [87,8%, 92,7%] | 100,0% | PASS | 920 ms | 2918 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores proceden de suites propias del autor y no son directamente comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 4,94 GB en disco; Q8_0 7,42 GB; BF16 13,92 GB. El proyector multimodal añade 0,92 GB.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, las cuantizaciones Q4_K_M y Q8_0 caben en GPUs de consumo con 8 GB o más de VRAM, y BF16 requiere al menos 16 GB de VRAM o descarga a CPU.
- Cabe en GPU de consumo: sí, en el rango de 8–16 GB de VRAM para cuantizaciones Q4_K_M y Q8_0; no se especifican modelos concretos de tarjeta.
- Opciones de despliegue: `llama-server` de llama.cpp (ejemplo del autor con `--jinja -c 4096`), `llama-mtmd-cli` para multimodal, y el runtime acompañante en Rust que se compila con `cargo build --release`.
- Latencia observada por el autor: mediana entre 920 ms (Q4_K_M) y 1446 ms (LoRA sin fusionar) en la suite de 600 tareas; P95 entre 2918 ms (Q4_K_M) y 4340 ms (LoRA sin fusionar). No se indica el hardware empleado en esas mediciones.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogniCore Gemma 4 E4B GGUF | 8B totales (4,5B efectivos) | 4.096 tokens probados | 92,67% media de grupo en suite privada del autor | Apache 2.0 | GGUF en Hugging Face (BF16, Q8_0, Q4_K_M) + mmproj |
| `google/gemma-4-E4B-it` (base) | 8B totales (4,5B efectivos) | no disponible en la información proporcionada | 94,0% media de grupo en la suite de formato del autor | no disponible en la información proporcionada | Checkpoint base en Hugging Face |
| `unsloth/gemma-4-E4B-it` | 8B totales | no disponible | no disponible | no disponible | Checkpoint en Hugging Face |
| Otros asistentes locales de ~8B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada en la información disponible es frente al propio modelo base, el checkpoint de Unsloth y variantes piloto del mismo autor.

## Limitaciones y advertencias

- Contexto limitado: el entrenamiento y la verificación principal usaron 4.096 tokens; los historiales largos de herramientas dependen de la compactación de contexto del runtime acompañante.
- La model card está truncada en la sección de notas de seguridad; las barreras de seguridad completas no están documentadas en la información disponible.
- En la suite privada, el grupo de terminal y datos obtiene 72%, por debajo del objetivo del propio autor (≥80%), y límites y recuperación obtiene 92%, también por debajo de su objetivo (≥95%).
- La etiqueta «Safety FAIL» aparece en los formatos Q8_0, BF16 fusionado y LoRA sin fusionar en la comparativa del autor, y solo Q4_K_M y el modelo base obtienen «PASS». Esto sugiere que la cuantización elegida afecta al comportamiento de seguridad; conviene validar el formato concreto antes de producción.
- El modelo base obtuvo 92,5% de media de grupo frente al 95,0% del ajuste en la suite de desarrollo, pero en la suite privada el ajuste Q8_0 queda en 92,67%, por debajo del 94,0% del base BF16 en la comparativa de formatos. Las métricas no muestran una mejora consistente del ajuste sobre el base.
- Modo de razonamiento desactivado durante el entrenamiento: no cabe esperar cadenas de razonamiento nativas.
- El módulo de audio se preserva sin cambios del checkpoint original pero no fue evaluado de forma independiente; no es seguro su funcionamiento con este ajuste.
- El mapeo de pesos GGUF corresponde a parámetros totales de 7.463.013.674, mientras que la model card declara 7.996,2M con embeddings; la cifra efectiva (4,5B) no se detalla en la documentación en cuanto a qué capas se computan.
- Licencia Apache 2.0 declarada por el autor, pero la licencia del modelo base `google/gemma-4-E4B-it` no se indica en la información proporcionada; conviene verificar los términos combinados antes de uso comercial.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el autor reporta 0 URLs inventadas y 0 ejecuciones fabricadas en su suite privada, pero no hay evaluación independiente de alucinación en dominio abierto.
- Idiomas soportados: no disponible; la model card no documenta cobertura lingüística ni evaluación multilingüe.
- Métricas autoinformadas: todos los resultados proceden de suites diseñadas por el autor, con tareas propias y sin comparación contra benchmarks públicos ni evaluación por terceros.
- Dependencia del runtime: las capacidades de web, sandbox y registro de evidencias requieren el runtime Rust incluido; el GGUF por sí solo expone únicamente chat y tool calling vía `llama-server`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/S4MPL3BI4S/CogniCore-Gemma-4-E4B-GGUF
- Modelo base original: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint base de Unsloth: https://huggingface.co/unsloth/gemma-4-E4B-it
- Checkpoint cuantizado de Unsloth: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Repositorio de llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
- Paper o blog oficial del modelo base: no disponible en la información proporcionada
- Demo pública: no disponible en la información proporcionada
