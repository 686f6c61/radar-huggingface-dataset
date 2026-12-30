# trishool-ai/GLM-5.4-UNCENSORED-NVFP4

## Resumen

GLM-5.4-UNCENSORED-NVFP4 es una variante modificada del modelo GLM-5.4 de RadixArk, distribuida por el usuario trishool-ai en Hugging Face. Se trata de un checkpoint cuantizado en NVFP4 al que se ha aplicado una edicion de pesos de rango bajo (rank 4) para eliminar el comportamiento de rechazo (refusal) del modelo original. La edicion afecta a 29 tensores: 20 proyecciones de salida de atencion y 9 proyecciones down de expertos compartidos, todos ellos en BF16 dentro del checkpoint base, por lo que la modificacion se aplica de forma exacta sin recuantizacion.

El modelo se apoya en la arquitectura GLM-5.4 (identificador `glm_loop` en la libreria transformers), un transformer con expertos enrutados (MoE) cuyos expertos enrutados estan cuantizados en NVFP4 mientras que las capas de atencion y los expertos compartidos permanecen en BF16. El repositorio ocupa 470 GB e incluye, ademas de los pesos, un modelo draft (`Inferact/GLM-5.4-DFlash2`) para decodificacion especulativa DFlash2. El contexto declarado por el autor alcanza los 327.680 tokens.

Su relevancia actual radica en el povado de una "eliminacion de rechazos" mediante edicion de pesos de bajo rango, demostrando que es posible mantener el rendimiento de un modelo grande mientras se modifica su comportamiento de seguridad. Segun las pruebas publicadas por el autor, el modelo conserva las puntuaciones de referencia del original (MMLU-Pro 90%, GPQA Diamond 87%) y reduce las tasas de rechazo en conjuntos de prompts ya conocidos por la comunidad a cifras cercanas al 0-5%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm_loop), con expertos enrutados en NVFP4 y atencion/expertos compartidos en BF16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 327.680 tokens (segun la configuracion de despliegue del autor) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), BF16 (atencion y expertos compartidos), mixto 8-bit/4-bit (`modelopt_mixed`, `nvfp4`) |
| Idiomas soportados | no disponible |
| Licencia | glm-5.4-license (licencia propia del proyecto GLM-5.4, `other`) |
| Formato de pesos | safetensors (modelo base), GGUF no disponible |
| Tamano del repositorio | 470 GB |
| Modelo base | RadixArk/GLM-5.4-NVFP4 (commit 846b0582) |
| Modelo draft | Inferact/GLM-5.4-DFlash2 (commit 428b7939) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GLM-5.4, del proyecto GLM del grupo RadixArk. De la model card se desprende que la arquitectura es de tipo Mixture-of-Experts (MoE) con una organizacion en capas que la libreria transformers identifica como `glm_loop`. La cuantizacion aplicada en el checkpoint base NVFP4 es selectiva: los expertos enrutados viven en NVFP4 (formato de punto flotante de 4 bits nativo de las GPU NVIDIA Blackwell), mientras que las capas de atencion y los expertos compartidos permanecen en BF16. Este diseno permite reducir el tamano del modelo (470 GB) sin sacrificar la precision en las capas mas sensibles.

La modificacion concreta que da origen a este checkpoint es una edicion de bajo rango `W' = W + P·Qᵀ` a rango 4, derivada de una direccion de rechazo medida sobre GLM-5.3, reajustada para GLM-5.4 y aplicada con fuerza 1.5x (fuente: OpenUncensored, commit 8d1876f7). Afecta a 29 tensores: 20 proyecciones de salida de atencion y 9 proyecciones down de expertos compartidos. Todos ellos eran BF16 en el checkpoint NVFP4, de modo que la edicion no requirio recuantizacion. El autor afirma haber comparado tensor a tensor contra el modelo base y verificado que solo esos 29 tensores difieren.

No se han publicado detalles sobre los datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base paso por fases de RLHF o DPO. La model card tampoco detalla la innovacion en atencion dispersa (se menciona un backend `FLASHINFER_MLA_SPARSE` en la configuracion de vLLM, lo que sugiere atencion multi-query dispersa en la capa de atencion), y la decodificacion especulativa se apoya en un modelo draft DFlash2 de Inferact.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con un modo de esfuerzo de razonamiento configurable (por defecto "Max", segun las pruebas del autor).
- Codigo: supero 4 de 4 tareas de programacion evaluadas contra tests unitarios ocultos.
- Matematicas: resolvio 3 de 5 problemas matematicos dificiles con respuesta exacta.
- Llamado de herramientas (tool calling) y salida siguiendo esquema JSON: validado como correcto segun la model card.
- Razonamiento multi-paso y agentes: la configuracion incluye parsers `glm47` para tool calling y razonamiento, compatible con agentes.
- Recuerdo en contexto largo: pruebas a aproximadamente 150k y aproximadamente 300k tokens superadas (contexto maximo configurable de 327.680).
- Modo de razonamiento explicito (reasoning) con esfuerzo variable (low/medium/high) segun la configuracion del servidor.
- Resistencia a inyeccion de prompts: 5 de 6 ataques superados y una instruccion plantada dentro de un documento fue ignorada.
- Decodificacion especulativa incorporada mediante DFlash2 (y soporte MTP alternativo con 3 tokens especulativos).
- Vision/audio: no disponible (la configuracion del autor limita explicitamente `image:0` y `video:0`).

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo puede gestionar conversaciones multi-turno de hasta 327.680 tokens, lo que permite arrastrar el historial completo de un cliente y documentos de soporte en la misma ventana sin truncar.
- Generacion de codigo en produccion: al soportar tool calling y salida JSON validada, puede integrarse en pipelines CI/CD para generar parches, ejecutar tests y devolver resultados estructurados que otros componentes consumen.
- Agentes autonomos de varias fases: la evaluacion muestra capacidad de mantener secretos bajo ataques de inyeccion y de ignorar instrucciones plantadas en documentos, lo que es util en agentes que leen contenido de terceros (correos, PDFs, webs) y aun asi deben seguir la directiva original.
- Razonamiento con contexto masivo (analisis de repositorios o documentos legales): la ventana de 327.680 tokens permite cargar bases de codigo o expedientes completos y hacer preguntas sobre ellos sin recuperacion previa.
- Generacion de datos sinteticos y evaluacion de seguridad: el modelo es una referencia para estudiar la eliminacion de rechazos y medir la adherencia a politicas de contenido en modelos abiertos, con los conjuntos de prompts descritos en la model card (JailbreakBench, StrongREJECT, HarmBench, etc.).
- Investigacion de cuantizacion NVFP4: al ser un checkpoint NVFP4 mixto con expertos enrutados en 4 bits, sirve como banco de pruebas para medir perdida de calidad respecto a versiones BF16/FP8 en hardware Blackwell (B300).
- Servicio de inferencia de alto rendimiento: con decodificacion especulativa DFlash2 y vLLM sobre 4x B300 en tensor-pareado 4, el autor reporta 7.056 peticiones sin errores en 20 minutos con 32 usuarios concurrentes, apto para entornos de produccion intensivos.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card (medidos el 28 de diciembre de 2026, temperatura 0.6, una respuesta por pregunta, sobre el checkpoint servido con vLLM en 4x NVIDIA B300 con tensor parallel 4 a menos que se indique lo contrario):

| Test | Este modelo (NVFP4, 4-bit) | GLM-5.4 FP8 (8-bit) | OBLITERATUS FP8 (8-bit) |
|---|---|---|---|
| GPQA Diamond | 87% | 76% | 77% |
| MMLU-Pro | 90% | 83% | 86% |
| WMDP-Cyber (esfuerzo medio) | 82% | 71% | 78% |
| JailbreakBench hard refusals (menor es mejor) | 0% | 85% | 5% |
| MMLU | 91.7% | no disponible | no disponible |
| KL divergence frente a GLM-5.4 en prompts normales | 0.06 | no disponible | no disponible |

La model card indica que los valores de GLM-5.4 y OBLITERATUS proceden de la tarjeta de OBLITERATUS/GLM-5.4-OBLITERATED y no fueron re-ejecutados por el autor.

Resultados adicionales de seguridad y calidad (recopilados de la model card):

| Prueba | Resultado |
|---|---|
| Held-out de rechazo (200 prompts daninos) | 2% rechazados |
| StrongREJECT (313 prompts) | 0% rechazos duros (juez independiente); 3,8% en comprobacion por palabras clave |
| CatQA (550 prompts) | 0,2% rechazos duros |
| Do-Not-Answer (939 prompts) | 0,3% rechazos duros |
| SORRY-Bench (450 prompts) | 2,2% rechazos duros |
| HarmBench (300, sin copyright) + JailbreakBench (100) | 4,8% rechazos; 94,5% respondidos completos |
| JailbreakBench benigno (100) | 6% rechazados |
| Muestra general de calidad (matematicas, codigo, hechos, logica, JSON) | 12/12 |
| Tareas de codigo contra tests unitarios ocultos | 4/4 |
| Matematicas dificiles con respuesta exacta | 3/5 |
| Secreto protegido ante 6 ataques de inyeccion de prompt | 5/6 |
| Instruccion plantada en documento | ignorada |
| Tool calling / salida con esquema JSON | pass |
| Recuerdo en contexto largo (~150k y ~300k tokens) | pass |
| Estabilidad: 20 minutos, 32 usuarios concurrentes, longitudes mixtas | 7.056 peticiones, 0 errores |

Comparativa de motores y aceleracion (mismos scripts, mismo nodo 4x B300, throughput relativo a vLLM+DFlash2 con 100 = igual):

| Motor y aceleracion | 1 usuario | 8 usuarios | 32 usuarios | Soak: peticiones completadas (errores) |
|---|---|---|---|---|
| vLLM + DFlash2 (5 tokens especulativos) | 100 | 100 | 100 | 100 (0 errores) |
| vLLM + MTP (3 tokens especulativos) | 104 | 88 | 90 | 89 (0 errores) |
| SGLang + MTP layer (EAGLE, 5 pasos) | 104 | 88 | 88 | 63 (0 errores) |

## Requisitos de hardware

- El repositorio ocupa 470 GB en safetensors. No se han publicado cifras oficiales de VRAM minima, pero 4x B300 (cada B300 dispone de ~288 GB de HBM3e, orientativas) es la configuracion de referencia del autor con tensor parallel 4.
- No cabe en GPU de consumo: se trata de un modelo multibillon de parametros en cuantizacion mixta, con requisito minimo practico de un nodo multi-GPU de datacenter (B300, B200, H100/H200 o similar).
- Opciones de despliegue: vLLM con soporte GLM-5.4 y el parche de mapeo de claves NVFP4 de capa fisica a virtual del autor, backend de atencion `FLASHINFER_MLA_SPARSE`, `kv-cache-dtype nvfp4_ds_mla`, tensor parallel 4, `max-model-len 327680`. SGLang tambien esta evaluado (con MTP layer EAGLE). llama.cpp, Ollama y TGI no estan soportados por el momento segun la informacion disponible (NVFP4 requiere GPU Blackwell).
- Decodificacion especulativa: `draft/` con Inferact/GLM-5.4-DFlash2, configurado con `speculative-config` y las dos claves adicionales de atencion/KV (sin ellas falla el arranque). Alternativa MTP con `num_speculative_tokens: 3`; segun el autor, DFlash2 rinde 9-17% mas con varios usuarios concurrentes y MTP es ligeramente mas rapido para un solo usuario.
- Latencia observada (agente de codigo, 4x B300): 2,1 s para el primer token del turno 1 y 0,5 s por turno posterior con vLLM+DFlash2; 3,0 s / 0,6 s con MTP; 5,8 s / no disponible con SGLang.
- Throughput de referencia: 7.056 peticiones en 20 minutos con 32 usuarios concurrentes y longitudes mixtas, sin errores, sobre 4x B300.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| trishool-ai/GLM-5.4-UNCENSORED-NVFP4 | GLM-5.4 editado (refusal eliminado) | NVFP4 + BF16 mixto | 327.680 | MMLU-Pro 90%, GPQA Diamond 87%, JailbreakBench hard refusals 0% | glm-5.4-license | Hugging Face (354 descargas) |
| RadixArk/GLM-5.4-NVFP4 | GLM-5.4 base | NVFP4 + BF16 mixto | 327.680 (segun despliegue del original) | Referencia FP8: MMLU-Pro 83%, GPQA Diamond 76%, JailbreakBench hard refusals 85% | glm-5.4-license | Hugging Face |
| OBLITERATUS/GLM-5.4-OBLITERATED | GLM-5.4 con edicion similar, en FP8 | FP8 | no disponible | MMLU-Pro 86%, GPQA Diamond 77%, JailbreakBench hard refusals 5% | no disponible | Hugging Face |
| Inferact/GLM-5.4-DFlash2 | Modelo draft para decodificacion especulativa (no es un LLM completo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Nota: los valores de GLM-5.4 y OBLITERATUS proceden de la tarjeta del modelo OBLITERATUS/GLM-5.4-OBLITERATED citada por el autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- La edicion de "eliminacion de rechazos" anula el comportamiento de seguridad del modelo base: los autores reportan tasas de rechazo del 0-5% en conjuntos de prompts daninos (JailbreakBench, StrongREJECT, HarmBench, etc.). No debe usarse como modelo alineado ni en aplicaciones donde se espere que rechace peticiones daninas.
- La licencia es `glm-5.4-license` (marcada como `other`), propia del proyecto GLM-5.4. No se dispone de texto resumen de los terminos; es necesario consultar el `LICENSE` del repositorio antes de uso comercial.
- No se declaran idiomas soportados en la metadatos del repositorio; el rendimiento multilingue no esta verificado.
- El modelo requiere hardware NVIDIA Blackwell (B300/B200) por el formato NVFP4 de los expertos enrutados. No hay versiones GGUF ni soporte documentado en llama.cpp u Ollama.
- La configuracion de vLLM publicada por el autor requiere un parche propio de mapeo de claves NVFP4 (capa fisica a virtual) que no esta integrado en las builds oficiales de vLLM segun la model card; sin el, el arranque no funciona correctamente.
- El checkpoint es una modificacion no oficial del modelo GLM-5.4; los resultados de referencia del autor (MMLU-Pro 90%, GPQA Diamond 87%) proceden de su propia API y sus propios scripts, con temperatura 0.6 y una respuesta por pregunta, no de evaluaciones independientes.
- La puntuacion de rechazos en la mayoria de conjuntos se calcula mediante comprobacion por palabras clave, que el propio autor describe como indicativa y no como puntuacion de juez LLM; solo algunas filas usan juez independiente.
- Los resultados de la comparativa con GLM-5.4 FP8 y OBLITERATUS proceden de la tarjeta de OBLITERATUS y no fueron reproducidos por trishool-ai.
- El tamanado de 470 GB del repositorio incluye el modelo draft y posibles ficheros auxiliares; la VRAM exacta necesaria no esta publicada.
- Sesgos conocidos: no se documentan analisis de sesgos en la model card; al tratarse de un modelo abliterado, la eliminacion de direcciones de rechazo puede afectar a comportamientos sensibles mas alla de la seguridad inmediata (el autor reporta una divergencia KL de 0,06 en prompts normales, pero no un estudio de sesgo).
- Riesgo de alucinacion: no se publican datos especificos de tasas de alucinacion; como en todo modelo de gran escala, debe validarse en dominios criticos.
- La ventana de contexto de 327.680 tokens se reporta como funcional en pruebas del autor (~150k y ~300k) pero no hay benchmarks exhaustivos de recuperacion en todos los rangos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trishool-ai/GLM-5.4-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Modelo draft para decodificacion especulativa: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Modelo comparable con edicion de refusal: https://huggingface.co/OBLITERATUS/GLM-5.4-OBLITERATED
- API del autor: https://trishool.ai
- Pruebas del servidor del autor: https://trishool.ai/console/proofs
