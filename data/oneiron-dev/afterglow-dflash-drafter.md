# oneiron-dev/afterglow-dflash-drafter

## Resumen

Afterglow DFlash drafter es un modelo borrador (drafter) para decodificacion especulativa, disenado especificamente para acelerar la inferencia de Muse Glimmer 30B, un modelo conversacional de Meta. Lo desarrolla oneiron-dev dentro del proyecto Afterglow, y su funcion no es generar respuestas por si mismo sino proponer tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el coste por token generado. Emplea la arquitectura DFlash descrita en el paper homonimo, con 2.556 millones de parametros en precision bf16 y reutilizando la tabla de embeddings y el lm_head del modelo objetivo.

El modelo se obtiene por fine-tuning del drafter oficial de Meta sobre turnos de agente del propio Glimmer, con el objetivo declarado de comprobar si un drafter especializado en una carga de trabajo concreta mejora la decodificacion especulativa en una unica RTX 4090. Los resultados son honestos pero modestos: 1,58x de aceleracion frente a 1,62x del archivo oficial de Meta en 25 prompts reservados, y una ventaja de apenas 3,5% en turnos cortos de agente, por lo que el autor lo presenta explicitamente como punto de partida para reentrenar, no como sustituto directo.

Su relevancia actual es metodologica: documenta de forma reproducible el proceso de entrenamiento de un drafter DFlash (datos sinteticos, senal de hidden states, receta de cuantizacion GGUF) y publica un checkpoint bf16 y dos GGUF Q4_K_M con hashes verificables, lo que facilita a otros equipos replicar el flujo sobre sus propios modelos objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash (drafter de decodificacion especulativa sobre transformer, reutiliza embeddings y lm_head del objetivo) |
| Parametros totales | 2.555.985.152 (2,556B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del objetivo; ejemplo de uso con `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (26 tensores Q4_K, 10 Q6_K, 22 F32); bf16 en safetensors |
| Idiomas soportados | no disponible (datos de entrenamiento en ingles, japones y ucraniano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El drafter sigue la receta DFlash con caracteristicas offline: cada bloque de entrenamiento coloca un token ancla dentro de la respuesta de Glimmer seguido de 15 tokens de mascara, y el modelo predice los 15 slots siguientes. La perdida es entropia cruzada sobre los logits crudos del lm_head, ponderada con exp(-(k-1)/7) para los slots 1 a 15, de modo que los primeros tokens pesan mas. Se entrenan los 2,556B parametros del drafter mientras los embeddings y el lm_head de Glimmer permanecen congelados, lo que explica que el checkpoint bf16 no incluya esas matrices.

Los datos son integramente sinteticos: 1.964 prompts compuestos por 976 turnos de chat y 488 preguntas de recall de 488 personas ficticias con notas, sesiones y salidas de herramientas en ingles, japones y ucraniano, mas 500 primeros turnos de UltraChat-200k `train_sft` (MIT). La senal de entrenamiento son las respuestas greedy del objetivo oficial Q4_K_M (hasta 512 tokens, 237.611 tokens de respuesta) y sus hidden states en los bloques 1, 13, 25, 37 y 49, extraidos del checkpoint NF4 de unsloth. La receta usa AdamW (0.9, 0.95), sin weight decay, clipping 1.0, cosine con 10% de warmup, batch 16, una epoca (113 pasos) y learning rate 2e-5; se probo 6e-5 y se descarto en validacion. La conversion a GGUF se hizo con llama.cpp `69f201a` en bf16 y cuantizacion Q4_K_M con `attn_v` y `ffn_down` en q6_k.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa DFlash sobre Muse Glimmer 30B; no produce respuestas finales por si mismo.
- Especializacion en turnos de agente cortos (llamadas a herramientas, respuestas breves de asistente personal), donde rinde mejor.
- Soporte de tool calling y razonamiento multi-paso heredado del modelo objetivo, no del drafter.
- Capacidades multilingues limitadas a la distribucion de entrenamiento (ingles, japones, ucraniano); el resto de idiomas no esta cubierto de forma explicita.
- Integracion nativa con llama.cpp mediante `-md` y `--spec-type draft-dflash`.
- Checkpoint bf16 apto para reentrenamiento o fine-tuning posterior sobre otro objetivo.

## Casos de uso

- Aceleracion de asistentes personales locales: desplegado junto a Muse Glimmer 30B Q4_K_M en una RTX 4090, reduce el coste por token en conversaciones cortas de agente, que es precisamente el regimen donde el autor reporta 1,41x frente a 1,40x del drafter oficial.
- Punto de partida para reentrenamiento: equipos que hayan fine-tuneado el modelo objetivo pueden reutilizar este checkpoint bf16 y la receta publicada para adaptar el drafter a su distribucion concreta de prompts.
- Investigacion en decodificacion especulativa: sirve como caso reproducible para estudiar el efecto de especializar un drafter por carga de trabajo y comparar contra el archivo oficial de Meta con el mismo conversor y cuantizacion.
- Evaluacion de pipelines llama.cpp: el par de GGUF (tuned y control `dflash-stockmine`) permite medir el impacto real de un drafter ajustado con un baseline justo en el mismo build.
- Servicio de inferencia con latencia ajustada en hardware consumer: al ocupar 1,63 GB en Q4_K_M, cabe junto al objetivo de 17 GB en una GPU de 24 GB sin desplazar el modelo principal.
- Docencia y formacion tecnica: el repositorio documenta paso a paso la generacion de datos sinteticos, la extraccion de hidden states y la cuantizacion, util para cursos avanzados de inferencia eficiente.

## Benchmarks y rendimiento

Datos publicados por el autor en una RTX 4090 a 400 W, llama.cpp `69f201a`, 25 prompts reservados y decodificacion greedy. El objetivo solo alcanza 51,3 tok/s.

| Metrica | Este drafter | Archivo oficial de Meta |
|---|---:|---:|
| Aceleracion sobre el objetivo solo (25 prompts) | 1,58x | 1,62x |
| Aceleracion en 20 prompts de turno de agente | 1,41x | 1,40x |
| Prompts que igualan la decodificacion sin drafter | 14 de 25 | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la informacion disponible; el modelo no es evaluable en esas tareas por su naturaleza de drafter.

## Requisitos de hardware

- VRAM estimada: 1,63 GB para el GGUF Q4_K_M y aproximadamente 5,1 GB para el checkpoint bf16 (peso del archivo `model.safetensors`).
- GPU recomendadas: RTX 4090 (escenario medido por el autor); cualquier GPU con VRAM suficiente para alojar simultaneamente el objetivo de 17 GB en Q4_K_M y el drafter de 1,63 GB.
- Cabe en GPU consumer: si, en tarjetas de 24 GB junto al objetivo cuantizado; en 16 GB o menos no cabe el par completo con el objetivo de 30B en Q4_K_M.
- Despliegue: llama.cpp (`llama-server`) con `-md`, `--spec-type draft-dflash`, `--spec-draft-n-max 15`, `--spec-draft-n-min 0`, `--spec-draft-p-min 0` y muestreo greedy; el checkpoint bf16 requiere transformers 5.17 con `MuseGlimmerAssistantModel`.
- Latencia y throughput: 51,3 tok/s del objetivo solo y hasta 1,58x con el drafter en el hardware medido; no hay datos de vLLM, TGI ni Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceleracion medida | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Afterglow DFlash drafter (este) | 2,556B | depende del objetivo | 1,58x global / 1,41x agente | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Drafter oficial de Meta para Muse Glimmer 30B | no disponible | depende del objetivo | 1,62x global / 1,40x agente | no disponible | Hugging Face (via meta-models) |
| Drafter oficial reconvertido por oneiron (`dflash-stockmine`) | no disponible | depende del objetivo | 1,60x global / 1,40x agente | Apache 2.0 (derivado) | Hugging Face (GGUF Q4_K_M) |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es mas rapido en global que el drafter oficial de Meta: 1,58x frente a 1,62x en los 25 prompts reservados, y es mas lento en chat publico largo.
- La ventaja en turnos de agente es marginal (1,41x frente a 1,40x) y solo supera en un 3,5% al drafter de Meta pasado por el mismo conversor.
- En 14 de 25 prompts iguala la decodificacion sin drafter, es decir, no aporta ganancia en mas de la mitad de los casos medidos en ese build de llama.cpp.
- Entrenado con datos sinteticos de personas ficticias y UltraChat; puede no generalizar a dominios reales de produccion.
- Cobertura linguistica limitada a ingles, japones y ucraniano en entrenamiento; el resto de idiomas no esta validado.
- El checkpoint bf16 no incluye embeddings ni lm_head, por lo que no es autonomo: requiere el modelo objetivo.
- Depende de una revision concreta del objetivo (`e8192f3a`) y de un build especifico de llama.cpp (`69f201a`); cambios en el objetivo o en el motor pueden degradar la aceptacion de tokens.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base de Meta puede imponer condiciones adicionales que deben revisarse por separado.
- Riesgo de alucinacion no aplicable directamente al drafter, pero si al objetivo con el que se empareja; el drafter no corrige errores del modelo principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/afterglow-dflash-drafter
- Repositorio del proyecto Afterglow: https://github.com/oneiron-dev/afterglow
- Notas de release del drafter: https://github.com/oneiron-dev/afterglow/blob/main/drafter/RELEASE.md
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant/tree/e8192f3a8f617f74be2ce220360c89ef4789f39f
- GGUF del objetivo: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF/tree/70bf1b61ac09f91b24d39038091b41c582bc5d7a
- Checkpoint NF4 usado para hidden states: https://huggingface.co/unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit/tree/ecedda395d4d099b477d135a9a573eedaa5a7aad
