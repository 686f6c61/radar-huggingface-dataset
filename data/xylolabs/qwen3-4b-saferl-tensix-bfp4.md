# Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tensix-BFP4 es una distribucion cuantizada del modelo Qwen3-4B-SafeRL de Alibaba Qwen, adaptada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole). El modelo base es una version alineada en seguridad de Qwen3-4B, entrenada con aprendizaje por refuerzo usando Qwen3Guard-Gen como senal de recompensa para reducir respuestas daninas sin caer en rechazos excesivos. Esta variante concreta aplica cuantizacion de bloque en punto flotante (block floating point, BFP4) al decodificador, manteniendo el resto de capas en bf16, y empaqueta los pesos como tiles nativos de Tensix.

El interes de esta publicacion radica en que permite desplegar un modelo de 4.000 millones de parametros sobre hardware NPU de Tenstorrent, una alternativa no-GPU orientada a eficiencia energetica. La cuantizacion BFP4 reduce el tamano del checkpoint a 3,612 GB (frente a los 5,428 GB de la variante BFP8), con una divergencia media de KL respecto a bf16 de 0,0672 sobre 16.240 posiciones evaluadas en textos ingleses y coreanos. Es, por tanto, una opcion practica para inferencia en entornos con NPUs Tensix y no para GPU convencionales.

La relevancia actual viene dada por la combinacion de tres factores: alineamiento de seguridad via RL, cuantizacion agresiva a 4 bits en formato de bloque y soporte de un ecosistema de hardware alternativo (tt-metal/ttnn). No obstante, la ficha debe leerse con cautela: el modelo solo declara soporte para ingles y coreano, y el autor no ha publicado resultados de rendimiento en Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B), pesos empaquetados como tiles Tensix |
| Parametros totales | 4.000 millones (heredados del modelo base Qwen3-4B; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en decodificador, resto bf16) y BFP8 (bfloat8_b en decodificador, resto bf16) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desembalables a bf16 para Transformers |
| Tamano del repo | 7,5 GB |
| Carpeta BFP4 | `bfp4-packed/`, 3,612 GB empaquetados, KL media a bf16 de 0,067215654 |
| Carpeta BFP8 | `bfp8-packed/`, 5,428 GB empaquetados, KL media a bf16 de 0,001148298 |
| Libreria | transformers (5.23.0 con PyTorch para desembalaje) |
| Hardware objetivo | Tenstorrent Tensix (tt-metal, ttnn); Blackhole (TT-QuietBox 2) sin resultados headline |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL es un transformer decoder-only de 4.000 millones de parametros, derivado de Qwen3-4B y sometido a un proceso de alineamiento por aprendizaje por refuerzo. La senal de recompensa es hibrida y combina tres objetivos: maximizacion de seguridad (penalizacion de contenido danino detectado por Qwen3Guard-Gen-4B), maximizacion de utilidad (evaluada por WorldPM-72B-HelpSteer2) y minimizacion de rechazos innecesarios (tambien mediante Qwen3Guard-Gen-4B). Este diseno busca evitar el sesgo de rechazo indiscriminado que suele aparecer en alineamientos puramente conservadores. Los detalles completos del proceso se remiten al informe tecnico de Qwen3Guard.

Sobre esa base, Xylolabs aplica una cuantizacion de bloque en punto flotante (block floating point) especifica para Tensix. En la variante BFP4, el decodificador se almacena en formato bfloat4_b y el resto de capas en bf16; en BFP8, el decodificador usa bfloat8_b. Los pesos se empaquetan como tiles nativos de TT-NN y se cargan mediante la herramienta tensix-runner (version e4361257 o posterior). El autor documenta que las carpetas empaquetadas contienen valores identicos a la rejilla desembalada salvo por el signo del cero (-0.0 se carga como +0.0). La divergencia respecto a bf16 se mide como KL media sobre 16.240 posiciones en textos ingleses y coreanos, cuatro fragmentos de cada uno, en formato raw y chat.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento de proposito general heredado de Qwen3-4B (matematicas, logica, conocimiento factual).
- Generacion de codigo y respuesta a preguntas tecnicas, segun las capacidades del modelo base.
- Alineamiento de seguridad reforzado: menor probabilidad de generar contenido danino o de responder de forma evasiva ante peticiones legitimas.
- Modo de razonamiento (thinking) heredado de la familia Qwen3, con etiquetas think, aunque no se detalla en la informacion disponible si esta variante cuantizada lo preserva integramente.
- Soporte multilingue limitado a ingles y coreano segun la model card.
- No se documenta soporte explicito de tool calling, function calling ni capacidades de agente multi-paso en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el modelo esta empaquetado como tiles Tensix y se ejecuta con tensix-runner, lo que permite servir generacion de texto en hardware Blackhole o Wormhole sin GPU. Adecuado para equipos que ya operan infraestructura Tenstorrent y buscan un modelo pequeno alineado en seguridad.
- Asistentes conversacionales en ingles y coreano: la ventana de contexto y el alineamiento de seguridad lo hacen util para atencion al cliente bilingue donde se requiere evitar respuestas toxicas sin rechazar consultas legitimas.
- Moderacion y filtrado de contenido: combinado con Qwen3Guard-Gen, puede usarse como generador de respuestas controladas en pipelines de moderacion, aprovechando su entrenamiento RL con recompensa de seguridad.
- Prototipado en entornos de bajo consumo energetico: la variante BFP4 (3,612 GB) reduce el espacio de almacenamiento y el ancho de banda de memoria frente a BFP8, lo que la hace adecuada para experimentacion en dispositivos edge con NPU Tensix.
- Investigacion en cuantizacion: la publicacion incluye metricas de KL frente a bf16 y dos formatos (BFP4 y BFP8), lo que permite estudiar el impacto de la cuantizacion de bloque en un modelo alineado por RL.
- Generacion de texto asistida en coreano: el modelo declara soporte nativo de coreano, por lo que puede emplearse en tareas de redaccion, resumen o traduccion ingles-coreano en entornos Tensix.
- Evaluacion comparativa de hardware: util para benchmarks de latencia y throughput en TT-QuietBox 2, aunque el autor no ha publicado resultados headline en Blackhole.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-SafeRL publicados en la model card upstream (modo Non-Think):

| Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---|---|---|---|---|---|
| Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Qwen3-4B-SafeRL | No disponible (tabla truncada en la informacion proporcionada) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Metricas de cuantizacion de esta distribucion (KL media a bf16 sobre 16.240 posiciones, ingles y coreano):

| Formato | Tamano empaquetado (GB) | KL media a bf16 |
|---|---|---|
| BFP4 (`bfp4-packed/`) | 3,612 | 0,067215654 |
| BFP8 (`bfp8-packed/`) | 5,428 | 0,001148298 |

No se han publicado resultados de latencia ni throughput en Blackhole (TT-QuietBox 2) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (tt-metal, ttnn). No esta pensado para GPU convencionales en su formato empaquetado.
- VRAM estimada: no aplica en el sentido GPU; el modelo se ejecuta sobre memoria de la NPU Tensix. El tamano empaquetado es de 3,612 GB (BFP4) y 5,428 GB (BFP8).
- GPU recomendadas: no disponibles para el formato empaquetado. Para ejecutar la version desembalada a bf16 en Transformers se requiere una GPU con memoria suficiente para un modelo de 4.000 millones de parametros en bf16 (aproximadamente 8 GB de pesos mas overhead de activaciones y KV cache).
- Cabe en consumer GPU: solo tras desembalar a bf16 y con una GPU de al menos 12-16 GB de VRAM; el formato nativo requiere NPU Tensix.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para el formato empaquetado; transformers 5.23.0 con PyTorch para la version desembalada mediante `tensix_bfp.packed unpack`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tensix-BFP4 (este) | 4.000 M | No disponible | Apache 2.0 | Tensix NPU | Cuantizacion BFP4, KL 0,067 a bf16 |
| Qwen3-4B-SafeRL-Tensix-BFP8 | 4.000 M | No disponible | Apache 2.0 | Tensix NPU | Cuantizacion BFP8, KL 0,00115 a bf16, 5,428 GB |
| Qwen3-4B-SafeRL (base) | 4.000 M | No disponible | Apache 2.0 | GPU/CPU | Pesos bf16 sin cuantizar, alineamiento RL |
| Qwen3-4B (original) | 4.000 M | No disponible | Apache 2.0 | GPU/CPU | Sin alineamiento RL de seguridad |

No se dispone de datos de rendimiento del modelo cuantizado frente a alternativas en la misma categoria de hardware, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Idiomas limitados: solo ingles y coreano segun la model card; el rendimiento en castellano u otros idiomas no esta garantizado.
- Divergencia por cuantizacion: la variante BFP4 presenta una KL media de 0,0672 frente a bf16, superior a la de BFP8 (0,00115), lo que implica una perdida de fidelidad mayor en las respuestas.
- Dependencia de hardware: el formato empaquetado solo se carga con tensix-runner sobre NPUs Tensix; no es directamente utilizable en GPU sin desembalar a bf16.
- Sin resultados en Blackhole: el autor indica que ninguna carpeta tiene resultados headline en TT-QuietBox 2, por lo que el rendimiento real en esa plataforma no esta validado.
- Riesgo de alucinacion: inherente a modelos de 4.000 millones de parametros; no se documentan mitigaciones especificas.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada; el alineamiento se centra en seguridad frente a contenido danino, no en sesgos sociales o culturales.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE por los cambios documentados respecto al modelo original.
- Requiere transformers 5.23.0 y PyTorch para el desembalaje; versiones anteriores pueden no ser compatibles.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de referencia: https://arxiv.org/abs/2510.14276
