# nicomanet/lily-e2b

## Resumen

Lily E2B (`nicomanet/lily-e2b`) es un ajuste fino compacto derivado de `google/gemma-4-E2B-it` mediante LoRA fusionado, entrenado por NicomaNet sobre 1.000 conversaciones sinteticas de triaje de exposicion de consumidores. El objetivo declarado es evaluar el enrutamiento "closed-book" de modelos pequenos en escenarios de intoxicacion domestica: derivar a 911, al Poison Help (1-800-222-1222), a urgencias/atencion primaria, a cuidados en casa o a la linea veterinaria de intoxicaciones.

El modelo se presenta explicitamente como un checkpoint de investigacion, no apto para uso clinico ni para decisiones orientadas a pacientes. Su relevancia radica en que documenta un protocolo de evaluacion bastante riguroso (conjunto retenido SEAL3-120, dos jueces LLM, intervalos de confianza y correccion de Holm) sobre un caso de uso sensible, mostrando tanto mejoras de cumplimiento como regresiones concretas.

La arquitectura subyacente es la de Gemma 4 E2B (multimodal en el modelo base, con torres de vision y audio), aunque la exportacion GGUF publicada es solo de texto. El repositorio ocupa 18,6 GB y ofrece pesos en safetensors (bfloat16) y GGUF cuantizados (Q4_K_M y Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-E2B-it` (Gemma 4 E2B, multimodal en el modelo base) con LoRA fusionado |
| Parametros totales | No disponible (el recuento del Hub figura como no verificado; el modelo base pertenece a la familia E2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de llama.cpp usan `-c 8192` y `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (3.416.114.688 bytes) y Q8_0 (4.947.409.408 bytes); pesos originales en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache License 2.0 (modelo base tambien Apache 2.0) |
| Formato de pesos | safetensors (bfloat16 fusionado) y GGUF (solo texto; torres de vision y audio excluidas) |

## Arquitectura y entrenamiento

Lily E2B parte de `google/gemma-4-E2B-it` y aplica un ajuste fino con LoRA que se fusiona en los pesos finales. El entrenamiento se realizo sobre 1.000 conversaciones sinteticas de triaje de exposicion de consumidores, en condicion "closed-book" (sin recuperacion externa), con una mezcla 50/50 entre ejemplos closed-book y ejemplos con paquete RAG BM25 congelado. La escala `n=1.000` se selecciono exclusivamente sobre el conjunto `dev-120` (promedio de dos temperaturas) antes de cualquier inferencia sobre `SEAL3-120`.

El texto de entrenamiento fue generado por el modelo docente `deepseek-v4.1-flash-1017` con `reasoning_effort=xhigh`, anclado a 48 fichas de referencia publicas de exposicion quimica, alimentaria, cosmetica, de suplementos y de productos del hogar (CDC, ATSDR, NIOSH, FDA, EPA, CPSC). `amazon.ergo-1.0` (AWS Bedrock) actuo unicamente como filtro booleano de QA estructurado: no escribio texto de entrenamiento ni de validacion. El 94,4% de `train_1000` paso la Ronda 1 directamente; en el 5,6% restante se devolvio un diagnostico de fallo a DeepSeek para que generase un candidato nuevo desde cero. Se verifico ausencia de colisiones exactas por hash y de colisiones de 5-gramas duros frente a `dev-120`, `SEAL2-120` y `SEAL3-120` antes del entrenamiento (`gate1_overlap_v2.1`).

## Capacidades

- Generacion de texto conversacional en dominio de triaje de exposicion (routing a 911, Poison Help `1-800-222-1222`, urgencias/atencion primaria, cuidados en casa, veterinario/linea de intoxicaciones de mascotas).
- Razonamiento de enrutamiento cerrado (closed-book) sin necesidad de recuperacion externa en inferencia.
- Modo de razonamiento desactivable mediante plantilla de chat (`enable_thinking: false` en llama.cpp).
- Soporte de plantilla Jinja (`--jinja`) en llama.cpp, compatible con endpoints.
- Multimodalidad en el modelo base (torres de vision y audio), aunque no se exporta en los GGUF publicados.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni soporte multilingue en la informacion disponible.

## Casos de uso

- Evaluacion de investigacion en triaje de exposicion: usar el checkpoint como referencia reproducible en experimentos de enrutamiento clinico cerrado, comparando contra el modelo base con los mismos conjuntos `dev-120` y `SEAL3-120`.
- Estudio de regresiones en seguridad: analizar por que el ajuste mejora el cumplimiento global (+15,8 a +17,5 pp) mientras empeora la deteccion de casos que requieren Poison Control (de 7/30 a 11/30 a T=0,2).
- Benchmarking de jueces LLM: emplear el modelo como caso de prueba para medir acuerdo inter-juez (85,0% de acuerdo, kappa 0,701) en tareas de evaluacion clinica sintetica.
- Pruebas de pipelines de cuantizacion: comparar el comportamiento de Q4_K_M y Q8_0 frente a bfloat16 en llama.cpp con `llama-server` y `llama-cli` (los GGUF no se reevaluaron por separado).
- Prototipado de asistentes de enrutamiento en entornos simulados: validar plantillas de prompt, temperaturas (T=0,0 y T=0,2) y configuraciones de razonamiento antes de construir sistemas reales con modelos mayores.
- Docencia y divulgacion sobre riesgos de ajuste fino en dominios sensibles: ilustrar como un LoRA pequeno puede mejorar metricas agregadas a costa de degradar subclases criticas.
- Analisis de higiene de datos sinteticos: reproducir el protocolo de filtrado booleano con `amazon.ergo-1.0` y la verificacion de solapamiento por hash y 5-gramas.

## Benchmarks y rendimiento

Resultados verificados en el holdout `SEAL3-120` (120 casos nuevos escritos por `kimi-k3.1-pro`), comparando modelo base ("Stock") frente a ajustado ("Tuned") en condicion closed-book. Astra (`global.openai.gpt-6.3-astra`) es la metrica principal; Claude Fable 5.2 (`global.anthropic.claude-fable-5-2`) se muestra al lado.

| Metrica (SEAL3-120, Closed-Book) | T=0,2 (Stock -> Tuned) | T=0,0 (Stock -> Tuned) |
|---|---|---|
| Astra All-Pass % (principal) | 31,7% -> 49,2% (+17,5 pp, IC 95% [+6,0, +29,0], Holm p=0,0275) | 34,2% -> 50,0% (+15,8 pp, IC 95% [+4,1, +27,6], Holm p=0,0321) |
| Claude Fable 5.2 All-Pass % | 48,3% -> 64,2% (+15,8 pp, IC 95% [+5,2, +26,4], Holm p=0,0132) | No disponible (solo T=0,2) |
| Supera ambos jueces y Holm/BH | Si (acuerdo inter-juez 85,0%, kappa 0,701) | Solo Astra |
| Poison Control omitido (de 30) | 7/30 -> 11/30 (regresion) | 6/30 -> 12/30 (regresion) |
| 911 primario innecesario (de 75) | 0/75 -> 1/75 | 0/75 -> 2/75 |
| Errores de enrutamiento de mascotas (de 6) | 2/6 -> 0/6 | 2/6 -> 1/6 |
| Hechos inventados (de 120, Astra) | 8 -> 6 | 8 -> 4 |

Los resultados de texto se midieron sobre los pesos bfloat16 originales; los GGUF cuantizados no se reevaluaron por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB para Q4_K_M (3.416.114.688 bytes) y aproximadamente 4,9 GB para Q8_0 (4.947.409.408 bytes), mas el overhead de contexto KV.
- Pesos bfloat16: el repositorio completo ocupa 18,6 GB, pero incluye safetensors y GGUF; el tamano exacto del checkpoint bf16 no se detalla en la informacion disponible.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por el tamano de los GGUF, Q4_K_M y Q8_0 caben en GPUs de consumo con 8 GB o mas de VRAM.
- Cabe en GPU de consumo: si, con los GGUF Q4_K_M y Q8_0.
- Opciones de despliegue: `llama.cpp` (commit `88405c1afe4557e6e90e078650d94d61a3a568aa`, build `b13171`) mediante `llama-server` y `llama-cli`; el modelo figura como compatible con endpoints del Hub.
- Latencia y throughput estimados: no disponibles.
- Nota de despliegue: los ejemplos oficiales usan `-c 8192 -n 1024` en servidor y `-c 4096 -n 256` en CLI, con `--temp 0.2 --reasoning off --chat-template-kwargs '{"enable_thinking":false}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SEAL3-120, Astra All-Pass) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lily E2B (`nicomanet/lily-e2b`) | No disponible (familia E2B) | No disponible | 49,2% a T=0,2; 50,0% a T=0,0 | Apache 2.0 | Hugging Face, safetensors + GGUF |
| Gemma 4 E2B it (`google/gemma-4-E2B-it`, base) | No disponible | No disponible | 31,7% a T=0,2; 34,2% a T=0,0 | Apache 2.0 | Hugging Face |
| Checkpoints E4B de NicomaNet | No disponible | No disponible | "Sustancialmente por delante" segun la model card (sin cifras) | No disponible | No disponible en esta informacion |

No se dispone de datos de benchmarks para otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para uso clinico, triaje de emergencia ni decisiones orientadas a pacientes; es un checkpoint de investigacion.
- Regresion documentada en Poison Control: los casos omitidos pasan de 7/30 a 11/30 a T=0,2 y de 6/30 a 12/30 a T=0,0, pese a la mejora global de cumplimiento.
- Aprueba aproximadamente la mitad de los casos de `SEAL3-120` bajo Astra y queda sustancialmente por detras de los checkpoints E4B.
- No validado sobre trafico clinico real.
- Riesgo de alucinacion: se registran entre 4 y 8 hechos inventados sobre 120 casos segun configuracion y juez.
- Los GGUF Q4_K_M y Q8_0 no se reevaluaron por separado; su comportamiento puede diferir del bf16 medido.
- Los GGUF son solo texto: excluyen las torres de vision y audio del modelo base.
- Idiomas soportados no disponibles; el entrenamiento se ancla a fichas regulatorias de EE. UU. (CDC, ATSDR, NIOSH, FDA, EPA, CPSC) y a numeros de telefono estadounidenses (911, 1-800-222-1222), por lo que el enrutamiento no es transferible a otros sistemas sanitarios sin reentrenamiento.
- Datos de entrenamiento 100% sinteticos generados por un modelo docente; posibles sesgos heredados del docente y de las fichas de referencia.
- Licencia Apache 2.0 en el ajuste y en el modelo base; se conserva la atribucion original y el `NOTICE`. No afiliado ni respaldado por Google LLC.
- El recuento de parametros del Hub figura como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicomanet/lily-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Runtime de conversion e inferencia: https://github.com/ggml-org/llama.cpp (commit `88405c1afe4557e6e90e078650d94d61a3a568aa`, build `b13171`)
- Ficheros GGUF y sumas de verificacion: `gguf/lily-e2b-Q4_K_M.gguf`, `gguf/lily-e2b-Q8_0.gguf`, `gguf/SHA256SUMS` dentro del repositorio
- Licencia y avisos: `LICENSE` y `NOTICE` en el repositorio
