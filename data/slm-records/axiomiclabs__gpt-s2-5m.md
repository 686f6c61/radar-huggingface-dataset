# SLM-Records/AxiomicLabs__GPT-S2-5M

## Resumen
GPT-S2-5M es un modelo de lenguaje base de 5,38 millones de parametros desarrollado por Axiomic Labs y distribuido a traves del repositorio SLM-Records en Hugging Face. Emplea la arquitectura propietaria T-X4, una variante de transformer decoder-only con RoPE, RMSNorm, SwiGLU y atencion grouped-query exclusiva (XSA), a la que se anade una "XSA refresh gate" en las capas 5 y 9 que reinyecta la embedding original del token en el flujo residual para contrarrestar la dilucion de identidad del token en modelos XSA profundos.

Se trata de un modelo entrenado desde cero sobre 75.000 millones de tokens, con una ventana de contexto de 512 tokens y un tokenizador propio de 4.096 entradas. Su relevancia radica en que, segun la model card, ocupa la primera posicion de la Open SLM Leaderboard en la categoria de modelos por debajo de 10 millones de parametros, superando a SLM-10M (10M) con aproximadamente la mitad de parametros. La licencia es Apache 2.0, lo que facilita su uso comercial y su estudio en entornos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (T-X4): RoPE, RMSNorm (eps 1e-6), SwiGLU, XSA (GQA exclusiva), refresh gate con convolucion depthwise causal |
| Parametros totales | 5.384.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible oficialmente; al ser safetensors en bf16 es cuantizable a 8 bits, 4 bits y GGUF con herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

Configuracion adicional: `vocab_size = 4.096`, `hidden_size = 192`, `num_layers = 9`, `num_heads = 6`, `num_kv_heads = 2`, `head_dim = 32`, `intermediate = 672`, `rope_theta = 2.500`, `inject_layers = [4, 8]`, `refresh_kernel = 9`.

## Arquitectura y entrenamiento
GPT-S2-5M es un transformer decoder-only de 9 capas con atencion grouped-query exclusiva (XSA): 6 cabezas de consulta y 2 cabezas de clave/valor, con `head_dim` de 32. La normalizacion es RMSNorm con epsilon 1e-6 y la feed-forward es SwiGLU con dimension intermedia 672. Las embeddings estan atadas a la cabeza LM y el tokenizador es propio, con un vocabulario de 4.096 entradas.

La innovacion principal es la XSA refresh gate, aplicada tras la suma residual de la atencion en las capas 5 y 9 (indices 4 y 8). La gate toma la salida de la atencion con gradiente detenido (`detach`), la normaliza y combina una proyeccion lineal con una convolucion depthwise causal de kernel 9; el resultado se multiplica por una proyeccion de la embedding original del token, se pasa por SiLU y se reinyecta en el residual escalado por un `alpha` aprendido. Al ser causal, la gate es compatible con generacion con cache KV, cuyo estado de convolucion se transporta junto a la cache de atencion.

El entrenamiento uso 75.000 millones de tokens, con una mezcla de texto web filtrado (DCLM) y datos sinteticos "finephrase" (FAQ, matematicas, tablas, tutoriales). Se optimizo con AdamW para embeddings, cabeza LM, normas y convoluciones, y Muon para matrices 2D ocultas; betas 0.9/0.95, LR pico Adam 2.5e-3, LR pico Muon 0.03, momentum Muon 0.95, weight decay 0.01, scheduler warmup-stable-decay con 1.500 pasos de calentamiento y decaimiento desde el 85% del entrenamiento, batch total de 262.144 tokens, microbatch de 128 x 512, acumulacion de gradiente 4, recorte de gradiente 1.0 y precision bfloat16 autocast. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades
- Generacion de texto autoregresiva en ingles, como modelo base (no ajustado a instrucciones).
- Razonamiento de baja complejidad y tareas de completado de texto corto.
- Aritmetica elemental y tareas de formato, potenciadas por los datos sinteticos de matematica, tablas y tutoriales incluidos en el entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible; el modelo es base y su ventana de 512 tokens limita tareas de varios pasos.
- Capacidades multilingues: solo ingles segun los metadatos.
- Capacidades especiales de thinking mode, vision o audio: no disponibles.
- Compatibilidad con cache KV durante la generacion, incluyendo el estado de las convoluciones depthwise de la refresh gate.

## Casos de uso
- Investigacion sobre arquitecturas alternativas de atencion: el modelo permite evaluar el impacto de la XSA y de la refresh gate frente a GQA estandar en modelos por debajo de 10 millones de parametros, comparando resultados en Hellaswag, ARC, PIQA y Arithmark-2.
- Experimental de inferencia en dispositivos muy limitados: con 5,38 millones de parametros cabe en microcontroladores, moviles y CPUs sin GPU; se puede usar como prueba de concepto de generacion de texto en edge computing.
- Filtrado y clasificacion rapida de texto en lote: sirve como modelo de perplejidad o scoring para enrutar, deduplicar o priorizar documentos en pipelines que no requieran alta precision semantica.
- Generacion de datos sinteticos de baja calidad para pruebas de infraestructura: util para validar pipelines de tokenizacion, servidores de inferencia (vLLM, llama.cpp, TGI) y monitorizacion con cargas reales minimas.
- Educacion y aprendizaje sobre transformers: su arquitectura compacta (192 dimensiones, 9 capas, 6 cabezas) facilita estudiar RoPE, RMSNorm, SwiGLU, GQA y una refresh gate original en codigo abierto.
- Benchmarking de cuantizacion y formatos de pesos: al distribuirse en safetensors con `custom_code`, es un banco de pruebas para medir degradacion de calidad a 8/4 bits y compatibilidad de exportacion a GGUF.
- Completado de texto corto offline: en aplicaciones de autocompletado o generacion de fragmentos de hasta 512 tokens donde el espacio y el coste energetico son la restriccion principal.

## Benchmarks y rendimiento
Evaluacion zero-shot en bf16 con un arnes interno basado en EleutherAI/lm-eval-harness. Se reporta exactitud normalizada.

| Modelo | Parametros | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | Arithmark-2 |
|---|---|---|---|---|---|---|
| GPT-S2-5M (Axiomic Labs) | 5,4M | 27,87% | 33,92% | 22,87% | 57,56% | 28,04% |
| SLM-10M (Liodon AI) | 10M | 27,40% | 35,52% | 23,46% | 57,07% | 26,40% |
| GPT-S-5M (Axiomic Labs) | 5,2M | 27,46% | 33,21% | 21,16% | 57,24% | 27,12% |
| michel-nano-v2 (finnianx) | 9,9M | 27,36% | 36,07% | 21,84% | 56,96% | 25,04% |
| michel-nano (finnianx) | 6M | 27,12% | 33,29% | 22,70% | 54,79% | 26,00% |
| Tenete-8M (Harley ML) | 8M | 26,75% | 31,69% | 21,84% | 55,66% | 26,72% |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia en bf16: aproximadamente 11 MB solo para pesos (5,38M x 2 bytes), con un pico real de decenas de MB incluyendo cache KV y estado de convoluciones para 512 tokens.
- VRAM en 4 bits: alrededor de 3 MB de pesos, irrelevante frente a la sobrecarga del runtime.
- GPU recomendadas: cualquier GPU, incluso integrada; no requiere A100, H100 ni RTX 4090. Tambien funciona en CPU.
- GPU de consumo: si cabe en todas las GPUs consumer modernas, ademas de moviles y placas embebidas.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` por arquitectura y tokenizador personalizados); vLLM, llama.cpp, Ollama y TGI no estan confirmados oficialmente al requerir integracion de la XSA y de la refresh gate.
- Latencia y throughput estimados: no disponibles; por tamano, en CPU moderna el coste dominante sera el overhead del framework, no el calculo de matrices.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (media de 5 benchmarks del arnes) | Disponibilidad |
|---|---|---|---|---|---|
| GPT-S2-5M | 5,4M | 512 | Apache 2.0 | 34,05% (media calculada) | Hugging Face, safetensors |
| SLM-10M | 10M | no disponible | no disponible | 33,97% (media calculada) | Hugging Face |
| GPT-S-5M | 5,2M | no disponible | no disponible | 33,24% (media calculada) | Hugging Face |
| michel-nano-v2 | 9,9M | no disponible | no disponible | 32,65% (media calculada) | Hugging Face |
| Tenete-8M | 8M | no disponible | no disponible | 32,53% (media calculada) | Hugging Face |

La media es aritmetica sobre HellaSwag, ARC-Easy, ARC-Challenge, PIQA y Arithmark-2 y ha sido calculada a partir de las cifras de la model card; el autor no la reporta explicitamente.

## Limitaciones y advertencias
- Es un modelo base sin ajuste a instrucciones: no sigue ordenes ni mantiene formato conversacional de forma fiable.
- Capacidad factual muy limitada por los 5,38 millones de parametros; alta probabilidad de alucinacion y de texto incoherente en tareas abiertas.
- Ventana de contexto de 512 tokens, insuficiente para documentos largos, RAG extenso o conversaciones multi-turno largas.
- Solo ingles; no hay evidencia de calidad multilingue.
- Sesgos derivados de la mezcla DCLM (texto web filtrado) y de los datos sinteticos; pueden aparecer estereotipos y sesgos de dominio web.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el repositorio antes de usarlo en produccion.
- El tokenizador tambien es personalizado (`custom-tokenizer`), por lo que la compatibilidad con herramientas estandar puede requerir adaptaciones.
- En la fecha de consulta el modelo tiene 0 descargas y 0 likes, y el repositorio figura con tamano 0,0 GB: la reproducibilidad de la descarga no esta verificada por terceros.
- No hay datos sobre cuantizacion, soporte en runtimes de alto rendimiento ni latencias; las cifras de la leaderboard son autoinformadas por el autor.
- Uso comercial permitido por Apache 2.0, con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/AxiomicLabs__GPT-S2-5M
- Model card de referencia: https://huggingface.co/AxiomicLabs/GPT-S2-5M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Modelo comparable SLM-10M: https://huggingface.co/liodon-ai/slm-10m
- Arnes de evaluacion de referencia: https://github.com/EleutherAI/lm-eval-harness
