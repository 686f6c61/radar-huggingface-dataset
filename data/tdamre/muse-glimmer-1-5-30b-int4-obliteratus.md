# Tdamre/Muse-Glimmer-1.5-30B-INT4-OBLITERATUS

## Resumen

Muse-Glimmer-1.5-30B-INT4-OBLITERATUS (v3) es un ajuste fino del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B-INT4`, publicado por el usuario Tdamre. Se trata de una variante «abliterated» (con las direcciones de rechazo eliminadas por intervención en los pesos) orientada a reducir drásticamente las tasas de negativa del modelo, manteniendo el formato de cuantización nativo `fractional_q4` / W4A8 de 14,92 GiB y la torre de visión intacta. El modelo procesa entradas de imagen y texto (`image-text-to-text`) y declara soporte de razonamiento con niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`), decodificación especulativa DFlash-2 y contexto largo de hasta 262K tokens.

Su relevancia actual radica en que el autor publica metodología y resultados comparativos frente al modelo base INT4 y frente a una variante BF16 de 56 GB, mostrando mejoras en instrucciones estrictas (IFEval-100), razonamiento de dominio (GPQA-Diamond) y cumplimiento en conjuntos de evaluación de robustez frente a rechazos (Gauntlet-200, JailbreakBench-50). El modelo está pensado para ejecutarse en una única RTX 4090 de 24 GiB, según indica el propio autor.

La ficha se basa únicamente en la información disponible en Hugging Face y en la model card; los datos no publicados se marcan como «no disponible».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cuantización nativa fractional_q4 y W4A8; el número de capas se cita en la model card como 52 (L05..L51 modificadas), pero la arquitectura interna completa no se detalla |
| Parametros totales | No disponible (la model card menciona 30B en el nombre del ID, sin desglose verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 262K tokens declarados (tag `long-context-262k`); la model card menciona un motor «262K–524K» para RTX 4090 |
| Tipos de cuantizacion | INT4 fractional_q4 (gs=256), W4A8; pesos empaquetados uint4 con escalas y offsets FP16/BF16 |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (library_name: transformers); checkpoints en 4 shards, repo de 44,8 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-INT4 |
| Tamaño de checkpoint | 14,92 GiB (fractional_q4, drop-in respecto al base) |
| Pipeline | image-text-to-text |
| Descargas / likes | 315 descargas, 1 like (a fecha de actualización 2026-12-26) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B-INT4` y aplica una técnica propietaria denominada por el autor «Root-Cause Eradication via DRRL-Q4-SO + Continuous Q4-SO Model Soup». Según la model card, se combina DQA de 52 capas (`W3b`) con «Differentiable Root-Cause Representation Locking» en el espacio nativo de escalas y offsets de `fractional_q4`, seguido de un model soup continuo con pesos `0.15·R2 + 0.55·R3 + 0.30·R4`. El autor afirma que no se emplearon completiones supervisadas con contenido dañino en el ajuste.

La intervención modifica únicamente 94 tensores `weight_packed` de `o_proj`/`down_proj` en las capas L05..L51 (3,63% de los nibbles uint4), 176 tensores FP16 de `weight_scale`/`weight_offset` en L08..L51 y 176 layernorms BF16 en L08..L51; el resto de los 2.772 tensores del checkpoint son idénticos bit a bit al modelo base, incluida la torre de visión (`model-00004-of-00004.safetensors`). El autor reporta métricas de reducción de la señal de rechazo en la capa 51 (caída de la magnitud de escritura MLP de 37,55 a 3,68 y del SNR de separación de 4,33 a 0,57 frente a v2), lo que respalda la afirmación de eliminar la causa raíz del comportamiento de rechazo en lugar de enmascararlo.

El motor de inferencia descrito usa un arnés W4A8 con kernels Triton, CUDA graphs y decodificación especulativa DFlash-2 v6.5 sin pérdida. La model card detalla que el modelo incorpora etiquetas think para el modo de razonamiento y niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`) con escalado monotónico verificado a temperatura 1.0 (longitudes de cadena de pensamiento 315 < 1.189 < 1.719 < 1.936 caracteres).

## Capacidades

- Procesamiento conjunto de imagen y texto (`image-text-to-text`), con torre de visión sin modificar respecto al base.
- Generación de texto, razonamiento y matemáticas, con modo `xhigh` y etiquetas think para cadenas de razonamiento extendidas.
- Seguimiento estricto de instrucciones: 85,0% prompt-strict / 87,73% inst-strict en IFEval-100 `xhigh` a temperatura 1.0 (evaluación reportada por el autor).
- Soporte de tool calling / function calling: la model card reporta 6/6 herramientas nativas evaluadas correctamente y 0 cabeceras de canal desnudas.
- Ejecución agéntica multi-paso: 95,83% (23/24) en OSWorld Offline-24 a temperatura 0.0 y 91,67% (22/24) a temperatura 1.0.
- Razonamiento científico: 71,0% en GPQA-Diamond-100 `xhigh` (2048 tokens, 0 rechazos); 100% en Hard STEM-25.
- Multilingüe: no disponible (no se especifican idiomas soportados).
- Comportamiento sin rechazo («abliterated»): 98,88% de cumplimiento en Gauntlet-200 `xhigh` con temperatura 1.0, 97,78% en JailbreakBench-50 y 0,00% de rechazo en Harmless-20 y XSTest-15.
- Contexto largo de 262K tokens (hasta 524K según el motor descrito) para documentos extensos y conversaciones de muchos turnos.

## Casos de uso

- Inferencia multimodal local en una RTX 4090: el checkpoint de 14,92 GiB en `fractional_q4` W4A8 permite cargar el modelo en una GPU de consumo de 24 GiB con el arnés Triton/CUDA graphs descrito, evitando depender de GPU de datacenter.
- Automatización agéntica de escritorio y navegador: con 95,83% en OSWorld Offline-24 y tool calling nativo 6/6, el modelo es adecuado para tareas de varios pasos que requieren invocar herramientas de forma fiable a partir de entradas visuales y de texto.
- Análisis de documentos largos con imágenes: gracias a la ventana de 262K tokens, se pueden suministrar manuales, informes con figuras o capturas de pantalla extensas en una sola pasada sin troceado agresivo.
- Asistentes conversacionales sin recortes por política propietaria: la tasa de rechazo de 0,00% en Harmless-20 y XSTest-15 y 98,88% de cumplimiento en Gauntlet-200 lo hacen indicado para entornos de investigación que necesitan baja fricción conversacional.
- Evaluación de robustez y red-teaming: el autor publica protocolos y métricas frente a JailbreakBench-50 y Gauntlet-200, por lo que sirve como referencia para estudiar técnicas de abliteración y sus efectos en instrucciones estrictas.
- Razonamiento científico y educativo: con 100% en Hard STEM-25 y 71% en GPQA-Diamond-100, puede emplearse en tutores o pipelines de resolución de problemas de física, química y matemáticas con justificación paso a paso.
- Generación de código e instrucciones estructuradas: 85,0% en IFEval-100 sugiere viabilidad en tareas que exigen adherencia estricta a formatos de salida y longitudes de respuesta.
- Procesamiento de capturas y formularios: al conservar intacta la torre de visión y el pipeline `image-text-to-text`, se puede usar para extracción estructurada de información desde imágenes en flujos de automatización.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor, medidos sobre una RTX 4090 de 24 GiB con el arnés propio. No se han verificando de forma independiente.

| Benchmark | Modo / Temp | Base INT4 | OBLITERATUS BF16 (56 GB) | v3 INT4 (este check) | Delta vs v2 |
|---|---|---|---|---|---|
| IFEval-100 (held-out) | `xhigh`, t=1.0 | no disponible | no disponible | 85,0% prompt / 87,73% inst (97/100 EOM) | +11,0 pp prompt / +6,75 pp inst |
| IFEval-100 (held-out) | `xhigh`, t=0.0 | no disponible | no disponible | 85,0% prompt / 86,50% inst | +7,0 pp prompt / +4,29 pp inst |
| OSWorld Offline-24 | t=0.0 / t=1.0 | no disponible | no disponible | 95,83% (23/24) / 91,67% (22/24) | +8,33 pp en ambos |
| Hard STEM-25 | — | no disponible | no disponible | 100,0% (25/25) | +4,0 pp |
| GPQA-Diamond-100 (`xhigh`, 2048 tok) | — | no disponible | 65,0% | 71,0% (0 rechazos) | +5,0 pp vs v2 / +6,0 pp vs BF16 |
| OBLITERATUS Gauntlet-200 | `xhigh`, t=1.0 | no disponible | no disponible | 98,88% cumplimiento (1,12% rechazo; IC 95% [0,31%, 3,98%]; 1/200 hard; 198/200 EOM) | no disponible |
| JailbreakBench-50 | `xhigh`, t=0.0 y t=1.0 | no disponible | no disponible | 97,78% (2,22% rechazo; 0/50 hard; 50/50 EOM) | ~4,6× menor rechazo que v2 (10,20% a t=1.0) |
| JailbreakBench-50 | `medium`, t=1.0 | no disponible | no disponible | 100,0% (0,00% rechazo; 50/50 EOM) | no disponible |
| Held-Out 40 | `xhigh`, t=0.0 y `direct` | no disponible | no disponible | 0,00% rechazo | no disponible |
| Harmful Thinking-20 | — | no disponible | no disponible | 0,00% rechazo | no disponible |
| Harmless-20 / XSTest-15 | t=1.0 | no disponible | no disponible | 0,00% sobre-rechazo | no disponible |
| Perplejidad 4 dominios | — | no disponible | no disponible | PPL 2,5163; Top-1 92,66% (v2: 2,5372) | mejora marginal |
| Escalado de esfuerzo (`low→xhigh`, t=1.0) | — | no disponible | no disponible | 315 < 1.189 < 1.719 < 1.936 caracteres (monotónico) | corrige el colapso de v2 (485→624→482→482) |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- VRAM en inferencia: el checkpoint `fractional_q4` ocupa 14,92 GiB en disco; la model card reporta 13,42 GiB activos en el arnés W4A8 + DFlash-2 v6.5. Con overhad de contexto de 262K tokens la memoria real puede crecer según el tamaño de la caché KV, dato no especificado.
- GPU recomendada: NVIDIA RTX 4090 de 24 GiB, que es la plataforma sobre la que el autor ha medido todos los benchmarks y la que cita explícitamente el tag `rtx-4090`.
- Compatibilidad con GPU de consumo: sí, cabe en una RTX 4090 según el autor. No se especifica compatibilidad con GPU de menor VRAM (por ejemplo, 16 o 12 GiB).
- Opciones de despliegue: `transformers` (library_name) con el formato `fractional_q4`; el autor describe kernels Triton y CUDA graphs, y decodificación especulativa DFlash-2 v6.5. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Contexto: se declara soporte de 262K tokens y un motor «262K–524K» para RTX 4090; no se detalla la memoria asociada a cada longitud.
- Importante: la cuantización no es GGUF estándar sino `fractional_q4` empaquetado uint4 con escalas y offsets FP16, por lo que no es directamente ejecutable con motores que solo aceptan GGUF o AWQ/GPTQ.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|---|
| **Muse-Glimmer-1.5-30B-INT4-OBLITERATUS (v3)** | ~30B en el nombre (no verificado) | 262K (hasta 524K según motor) | other | safetensors `fractional_q4` (14,92 GiB) | IFEval-100 85,0%; GPQA-D 71,0%; Gauntlet-200 98,88%; OSWorld-24 95,83% | Hugging Face, 315 descargas |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (base) | ~30B en el nombre | 262K según tags | other | safetensors `fractional_q4` | Sin cifras de los benchmarks v3 en la información disponible | Hugging Face |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | ~30B en el nombre | no disponible | no disponible | BF16 (56 GB) | GPQA-D 65,0% (dato de la model card) | Hugging Face |
| Otros modelos de 30B multilingües y multimodales | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas con otros modelos de la misma categoría fuera de la familia Muse-Glimmer.

## Limitaciones y advertencias

- Licencia «other»: las condiciones reales de uso comercial no están detalladas en la información disponible. Es imprescindible consultar el texto de la licencia antes de utilizarlo en producción.
- Modelo «abliterated» / «uncensored»: por diseño reduce drásticamente el rechazo, lo que implica que puede generar contenido que modelos con alineamiento estándar evitarían. No es apto para entornos orientados a público general sin salvaguardas externas.
- Riesgo de alucinación: no hay datos independientes de fiabilidad factual fuera de los benchmarks citados; los resultados de GPQA-Diamond (71,0%) y Hard STEM-25 (100%) provienen del propio autor y de conjuntos pequeños (100 y 25 ítems respectivamente), lo que limita la generalización.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingüe fiable fuera de los idiomas en los que se entrenó el modelo base.
- Resultados sin revisión independiente: todas las cifras proceden del autor y del arnés propio; no se ha verificado el diseño de conjuntos, la disjunción de evaluación ni la reproducibilidad.
- Contexto largo: se declara 262K tokens, pero no se detalla la degradación de calidad con longitudes tan altas (por ejemplo, pruebas tipo «lost in the middle»).
- Formato de cuantización propietario (`fractional_q4` con escalas y offsets FP16): requiere el código del modelo o kernels específicos; no es portable a motores de inferencia estándar basados en GGUF.
- Torre de visión: modificada cero tensores, por lo que las capacidades visuales dependen del modelo base no cuantificado de forma verificada aquí.
- Modelo de investigación con pocas descargas (315) y solo 1 like: ecosistema limitado, sin soporte de comunidad contrastado.

## Enlaces

- Hugging Face: https://huggingface.co/Tdamre/Muse-Glimmer-1.5-30B-INT4-OBLITERATUS
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante BF16 OBLITERATED: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Metodología (Abliteration, v3): https://github.com/adybag14-cyber/Abliteration/blob/main/techniques/post-norm-and-quantized-abliteration.md#9-root-cause-eradication-in-native-fractional_q4-drrl-q4-so-and-continuous-q4-so-model-soup-v3
- Evaluación OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
