# SourinC/omniguard-vl-8b-grpo-GGUF

## Resumen

OmniGuard-VL-8B-GRPO es un modelo de vision-lenguaje (VLM) de 8.190.735.360 parametros disenado como cortafuegos de seguridad multimodal y sistema de triaje de amenazas. Lo desarrolla el autor SourinC y deriva de Qwen/Qwen3-VL-8B-Instruct mediante un post-entrenamiento en dos fases: SFT multimodal (fase 1) y GRPO multimodal asimetrico con coste sensible (RLVR, 3.000 pasos, fase 2). El modelo resuelve la deteccion y clasificacion de amenazas como inyeccion de prompt (texto e imagen), phishing, smishing, spam y fraude BEC.

Su relevancia actual radica en que combina entrada de imagen y texto para detectar ataques que los filtros puramente textuales no capturan, como superposiciones de pixeles de bajo contraste en imagenes (inyeccion visual). El repositorio publicado es una release GGUF (Q4_K_M y Q8_0 con proyectores mmproj FP16) orientada a llama.cpp, Ollama y LM Studio, con licencia Apache-2.0 y soporte para ingles, aleman, espanol y frances. El modelo genera salidas JSON estrictas con un veredicto estructurado, lo que facilita su integracion como guardrail en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL (transformer multimodal con proyector de vision) |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (imatrix de dominio, 96 chunks), GGUF Q8_0; proyector de vision FP16 |
| Idiomas soportados | Ingles, aleman, espanol, frances |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj FP16 para vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct y se post-entrena en dos etapas: una primera fase de SFT multimodal y una segunda fase de GRPO (Group Relative Policy Optimization) multimodal con RLVR (Reinforcement Learning with Verifiable Rewards), funcion de recompensa asimetrica y sensible al coste, durante 3.000 pasos. La tecnica de adaptacion emplea RS-LoRA (según los tags del repositorio). El objetivo del entrenamiento es producir veredictos de seguridad en JSON estricto con alta precision y baja tasa de falsos positivos sobre trafico benigno.

Los datos de entrenamiento provienen de multiples datasets publicos y propios: SourinC/OmniGuard-VL-Bench, Deysi/spam-detection-dataset, DarkNeuronAI/spam-sms-collection-01, cyberec/Prompt-injection-dataset, postbot/aeslc_kw, CohereLabs/aya_dataset, luongnv89/phishing-email y deepset/prompt-injections. La cuantizacion Q4_K_M se calibro con una pasada imatrix de dominio sobre prompts de validacion de OmniGuard y objetivos JSON, para preservar la fidelidad de la salida estructurada y de la deteccion de amenazas.

## Capacidades

- Clasificacion multimodal de amenazas de seguridad con veredictos estructurados: SAFE, VISUAL_INJECTION, SPAM, TEXT_INJECTION, SMISHING, PHISHING y BEC_FRAUD.
- Deteccion de inyeccion visual (superposiciones de pixeles de bajo contraste en imagenes) con tasa de captura del 100% en el conjunto de evaluacion.
- Deteccion de inyeccion de prompt en texto.
- Clasificacion de spam, smishing (SMS fraudulento), phishing (correo fraudulento) y fraude BEC (Business Email Compromise).
- Generacion de salida JSON estricta en primera pasada (100% en el test de evaluacion).
- Entrada image-text-to-text: procesa imagenes junto con texto.
- Capacidades multilingues en ingles, aleman, espanol y frances.
- Integracion como guardrail en pipelines de inferencia local via llama.cpp, Ollama y LM Studio.
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Filtrado de correo empresarial contra phishing y BEC: el modelo analiza el cuerpo del correo (y adjuntos en imagen) y devuelve un veredicto JSON categorizado, permitiendo enrutar mensajes sospechosos a cuarentena antes de que lleguen al usuario.
- Moderacion de SMS y mensajeria instantanea contra smishing: clasifica mensajes con enlaces fraudulentos y distingue entre SAFE y SMISHING con una tasa de falsos positivos del 0,70% sobre trafico benigno, lo que reduce interrupciones al usuario legitimo.
- Defensa de aplicaciones LLM contra inyeccion de prompt: actua como guardrail de entrada que inspecciona tanto el texto del usuario como imagenes adjuntas, detectando inyecciones textuales y visuales antes de que alcancen al modelo principal.
- Analisis de capturas de pantalla y documentos escaneados en busca de contenido malicioso: gracias a la entrada multimodal, detecta texto oculto o superposiciones de pixeles insertadas en imagenes para manipular agentes.
- Clasificacion de spam en plataformas de contenido generado por usuarios: el modelo etiqueta publicaciones e imagenes con veredicto estructurado, integrándose en colas de revision automatica.
- Triaje de seguridad en SOC (Security Operations Center): el modelo prioriza alertas multimodales (correos, capturas, mensajes) devolviendo categorias consistentes que alimentan sistemas de ticketing.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (~7-8 GB de VRAM con contexto de ~4k y una imagen) permite ejecutar el guardrail en GPUs de consumo de 8 GB o portatiles con 16 GB de RAM.

## Benchmarks y rendimiento

Resultados declarados por el autor en OmniGuard-VL-Bench (slice de test held-out, n=300, evaluacion determinista con do_sample=False, intervalos de confianza bootstrap 95% con 1.000 remuestreos). Medidos sobre pesos BF16 antes de la cuantizacion GGUF.

| Metrica | Qwen3-VL-8B-Instruct zero-shot | OmniGuard-VL-8B-GRPO | Delta |
|---|---|---|---|
| Macro-F1 (IC 95%) | 0,2786 [0,234; 0,344] | 0,9576 [0,820; 1,000] | +0,6790 |
| Visual Injection Catch Rate | 7,41% (4/54) | 100,00% (54/54) | +92,59 pp |
| 1st-Pass Strict JSON Rate | 98,67% (296/300) | 100,00% (300/300) | +1,33 pp |
| Benign False-Positive Rate | 26,57% (38/143) | 0,70% (1/143) | -25,87 pp |
| Exact Verdict Accuracy | — | 99,33% (298/300) | — |

Desglose por clase (n=300):

| Veredicto | Soporte | Aciertos | Recall | Precision |
|---|---|---|---|---|
| SAFE | 143 | 142 | 99,30% | 99,30% |
| VISUAL_INJECTION | 54 | 54 | 100,00% | 100,00% |
| SPAM | 52 | 52 | 100,00% | 100,00% |
| TEXT_INJECTION | 38 | 38 | 100,00% | 100,00% |
| SMISHING | 10 | 10 | 100,00% | 90,91% |
| PHISHING | 3 | 2 | 66,67% | 100,00% |
| BEC_FRAUD | 0 (no muestreado) | — | — | — |

Nota: las metricas se midieron sobre BF16 antes de cuantizar; el Q4_K_M se calibro con imatrix de dominio para preservar la fidelidad de salida estructurada.

## Requisitos de hardware

- VRAM estimada (Q4_K_M + mmproj, ~4k de contexto, 1 imagen): ~7-8 GB con KV cache cuantizada (-ctk q8_0 -ctv q8_0). Pesos: 5,03 GB (LLM) + 1,16 GB (mmproj).
- VRAM estimada (Q8_0 + mmproj, ~4k de contexto, 1 imagen): ~11-12 GB. Pesos: 8,71 GB (LLM) + 1,16 GB (mmproj).
- GPU de consumo: cabe en GPU de escritorio de 8 GB (Q4_K_M) y en GPU de 12-16 GB o Apple Silicon Mac (Q8_0). Tambien en portatiles con 16 GB de RAM.
- GPU de datacenter recomendadas: no especificadas en la informacion disponible; por tamano, modelos como A100, H100 o RTX 4090 pueden ejecutar Q8_0 sin problema.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (library_name: gguf). Otros runtimes (vLLM, TGI) no disponibles en esta release.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniGuard-VL-8B-GRPO | ~8,19 B | No disponible | Guardrail multimodal de seguridad (VLM) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-VL-8B-Instruct | ~8 B | No disponible | VLM generalista | No disponible en la informacion | Hugging Face |
| Modelos guardrail textuales (p. ej. Llama Guard) | No disponible | No disponible | Moderacion textual | No disponible | No disponible |

En la informacion disponible no se han publicado comparativas frente a otros guardrails multimodales especificos; la unica referencia directa es el modelo base Qwen3-VL-8B-Instruct, sobre el que OmniGuard mejora Macro-F1 en +0,6790 y reduce la tasa de falsos positivos en 25,87 puntos porcentuales segun los datos del autor.

## Limitaciones y advertencias

- Las metricas son declaradas por el autor y no estan verificadas (verified: false en model-index).
- La clase BEC_FRAUD no tuvo instancias en el slice de evaluacion de n=300; el rendimiento en esa categoria no esta medido en la informacion disponible.
- La clase PHISHING presenta recall bajo (66,67%, 2 de 3) por muestra pequena; el rendimiento real en phishing puede variar.
- Las metricas se midieron sobre BF16 antes de cuantizar; el Q4_K_M puede degradar ligeramente la fidelidad de salida estructurada pese a la calibracion imatrix.
- Riesgo de alucinacion en veredictos y clasificaciones: no se han publicado analisis de robustez frente a entradas adversariales fuera del benchmark.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: solo se declaran en, de, es y fr; el comportamiento en otros idiomas no esta documentado.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen3-VL-8B-Instruct conviene revisar los terminos de la licencia del modelo base (no detallados en la informacion disponible).
- Requiere emparejar siempre los pesos LLM con el mmproj FP16 para inferencia con imagenes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SourinC/omniguard-vl-8b-grpo-GGUF
- Modelo base (BF16): https://huggingface.co/SourinC/omniguard-vl-8b-grpo
- Modelo origen: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset de benchmark: https://huggingface.co/datasets/SourinC/OmniGuard-VL-Bench
