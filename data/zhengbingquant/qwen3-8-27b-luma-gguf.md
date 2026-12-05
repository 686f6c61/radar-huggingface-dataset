# zhengbingquant/Qwen3.8-27B-Luma-GGUF

## Resumen

Qwen3.8-27B-Luma-GGUF es una familia de cuantizaciones GGUF de precisión mixta del modelo base Qwen/Qwen3.8-27B, publicada por el usuario zhengbingquant. El objetivo declarado es hacer viable la ejecución local de un modelo de 27.320.697.856 parámetros en GPU de consumo con 6 GB de VRAM y entre 30 y 32 GB de RAM, orientado a agentes de programación locales. La cuantización se ha realizado directamente desde el checkpoint BF16 verificado por SHA-256, usando llama.cpp b12927 y una importance matrix BF16 calibrada sobre un corpus disjunto del de evaluación.

El modelo base emplea una arquitectura híbrida denominada qwen35, con 65 bloques: 48 capas de atención lineal Gated DeltaNet y 16 capas de atención completa (una cada cuatro bloques), más una capa integrada de Multi-Token Prediction (MTP) para decodificación especulativa. Esa mezcla reduce el coste de la caché KV respecto a un transformer denso y permite ventanas de contexto largas con menor huella de memoria.

La relevancia de esta ficha está en el enfoque de cuantización "quirúrgica": en lugar de aplicar Q4_K_M de forma uniforme, se preservan en BF16 las 48 matrices de decaimiento recurrente (ssm_beta_alpha), se mantienen en Q8_0 las claves y valores de atención, la proyección MTP y la cabeza LM, y se calibra el resto del MLP con la importance matrix. El resultado son dos variantes (Q4_K_M y Q6_K) con métricas de fidelidad frente a BF16 documentadas, licencia Apache 2.0 y soporte de inglés, chino y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida qwen35: 48 capas Gated DeltaNet (atención lineal) + 16 capas de atención completa + 1 capa MTP (blk.64); 65 bloques |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el benchmark end-to-end incluye pruebas de contexto largo de 5.5K tokens |
| Tipos de cuantizacion | Q4_K_M con precisión mixta (BF16/Q8_0/Q6_K/Q4_K) y Q6_K con precisión mixta (BF16/Q8_0/Q6_K); importance matrix BF16 incluida |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más fichero .imatrix de calibración |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer híbrido de 65 bloques que combina 48 capas de Gated DeltaNet (atención lineal con estado recurrente) y 16 capas de atención completa intercaladas cada cuatro bloques. Esta disposición asigna una caché KV aproximadamente cuatro veces menor que un transformer denso equivalente. Incorpora además una capa nativa de Multi-Token Prediction (blk.64) que actúa como borrador especulativo de 3 tokens, acelerando la decodificación sin un modelo draft externo.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí está documentado es el proceso de cuantización: se partió del checkpoint BF16 con revisión fijada (37561816e66b5b9153b1b64c10968c18c1e6f4a0) y se usó llama.cpp b12927 con una importance matrix BF16 de 24 chunks y 400 tensores, calibrada sobre 96 ficheros de código, tecnología, matemáticas y herramientas, con 0 % de solapamiento con el corpus de evaluación de 33 ficheros. Las reglas de protección de tensores preservan en BF16 las 48 matrices ssm_beta_alpha (45,1 MiB, un 0,2 % del modelo), en Q8_0 las claves y valores de atención (34 tensores), la proyección eh_proj de MTP y la cabeza LM de 248K vocabulario, y en Q6_K las proyecciones de atención completa y las proyecciones DeltaNet y embeddings.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas.
- Razonamiento con modo de esfuerzo configurable (etiquetas think y presupuesto de razonamiento, p. ej. reasoning_budget_tokens=768 en modo low).
- Programación y depuración de código: la suite de 20 tareas reporta 5/5 en coding con la variante Q4_K_M.
- Matemáticas y resolución de problemas de varios pasos.
- Uso de herramientas y esquemas de tool calling: 5/5 en la categoría de herramientas y contexto largo de 5.5K tokens.
- Comportamiento agéntico multi-paso orientado a asistentes de escritorio locales (harness Luma).
- Decodificación especulativa nativa mediante la capa MTP integrada.
- Cuantización reutilizable: la importance matrix incluida permite recalibrar otras variantes.

## Casos de uso

- Asistente de programación local en portátil: con la variante Q4_K_M (17,24 GiB) cabe en configuraciones de 6 GB de VRAM más 30-32 GB de RAM, permitiendo autocompletado, refactorización y explicación de código sin conexión a la nube.
- Agente de escritorio multi-paso: el harness Luma y el soporte de tool calling permiten encadenar lectura de ficheros, ejecución de comandos y edición de código en un bucle agéntico sobre el sistema local.
- Depuración asistida: el modelo puede analizar trazas, proponer parches y verificar esquemas de herramientas; la suite reporta 5/5 en tareas de debugging con Q4_K_M.
- Escalado a alta precisión bajo demanda: la variante Q6_K (21,61 GiB) ofrece fidelidad casi BF16 (KLD 0,00187, Top-1 97,45 %) para tareas difíciles, resolviendo 3/3 de los fallos duros según la model card.
- Procesamiento de contexto largo en local: las pruebas de 5.5K tokens y la caché KV reducida de la arquitectura híbrida lo hacen adecuado para analizar documentos técnicos o repositorios medianos.
- Atención al cliente o asistencia técnica multilingüe: el soporte de inglés, chino y multilingüe permite conversaciones multi-turno, aunque la calidad fuera de esos idiomas no está documentada.
- Evaluación e investigación de cuantización: la importance matrix y las tablas de KLD/Top-1 permiten reproducir y comparar recetas de cuantización sobre arquitecturas híbridas.

## Benchmarks y rendimiento

Fidelidad de pesos frente a BF16 completo (51 GiB), corpus held-out disjunto de 24 chunks:

| Configuracion | Tamano | PPL (24 chunks) | KLD medio | KLD 99% | RMS delta p | Mismo Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M naive + KV q4_0 (base) | 15,84 GiB | 2,1832 | 0,02903 | 0,43628 | 5,94 % | 93,79 % |
| Q4_K_M naive + KV q8_0 | 15,84 GiB | no disponible | 0,02653 | 0,42919 | 5,42 % | 94,25 % |
| Q4_K_M-imatrix + KV q8_0 | 17,24 GiB | 2,1696 | 0,01200 (-58,7 %) | 0,16720 | 3,56 % | 96,21 % |
| Q6_K-imatrix + KV q8_0 | 21,61 GiB | 2,1395 | 0,00187 (-93,5 %) | 0,02305 | 1,45 % | 97,45 % |

Suite agéntica end-to-end de 20 tareas (código, debugging, matemáticas, esquemas de herramientas y contexto largo de 5.5K), sobre Ryzen 5 7640HS, 30,1 GiB DDR5 y RTX 4050 Laptop de 6 GB:

| Configuracion | Puntuacion | Detalle |
|---|---:|---|
| Q4_K_M-imatrix, effort=low, reasoning_budget=768 | 17/20 (85,0 %) | Coding 5/5, Herramientas y contexto 5.5K 5/5; prefill 232 tok/s |
| Q6_K-imatrix, effort=high | no disponible en detalle | Resuelve 3/3 fallos duros según la model card |

## Requisitos de hardware

- VRAM estimada: la variante Q4_K_M ocupa 17,24 GiB y la Q6_K 21,61 GiB de pesos; con offload parcial a GPU de 6 GB y el resto en RAM (30-32 GB) es la configuración de referencia documentada.
- GPU recomendadas: RTX 4050 Laptop de 6 GB (validada por el autor); para carga completa en VRAM se necesitan GPUs de 24 GB o más (RTX 4090, A100, H100), aunque no se documentan pruebas en ellas.
- Cabe en GPU de consumo: sí, con offload mixto CPU/GPU; no cabe entera en GPUs de 8-16 GB sin offload.
- Opciones de despliegue: llama.cpp b12927 (versión exacta usada), y por compatibilidad de formato GGUF, otros runners basados en llama.cpp como Ollama o servidores compatibles con endpoints.
- Rendimiento: prefill de 232 tok/s en Q4_K_M con la configuración de referencia; el throughput de decodificación no se detalla, aunque se menciona la aceleración por MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Luma-GGUF (Q4_K_M) | 27,3B | no disponible | GGUF 17,24 GiB | Apache 2.0 | Cuantización quirúrgica con imatrix y MTP |
| Qwen/Qwen3.8-27B (BF16) | 27,3B | no disponible | safetensors ~51 GiB | Apache 2.0 | Modelo base de referencia, sin cuantizar |
| Otras cuantizaciones GGUF del mismo base | 27,3B | no disponible | GGUF ~15,84 GiB (Q4_K_M naive) | Apache 2.0 | Sin protección de tensores DeltaNet; KLD 0,02903 |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones de factualidad publicadas.
- El rendimiento multilingüe fuera de inglés y chino no está verificado; el tag multilingual no detalla cobertura.
- La longitud máxima de contexto no se especifica; las pruebas solo cubren 5.5K tokens.
- La cuantización introduce degradación medible: incluso la mejor variante (Q6_K) tiene KLD 0,00187 y Top-1 97,45 % frente a BF16, por lo que no equivale al modelo original.
- El benchmark end-to-end es de 20 tareas y fue ejecutado por el propio autor; no es una evaluación independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B.
- El repositorio tiene 0 likes y 939 descargas; es una publicación reciente (diciembre de 2026) sin validación de la comunidad.
- Requiere 30-32 GB de RAM además de la GPU para el offload, lo que excluye equipos de gama baja.

## Enlaces

- Hugging Face: https://huggingface.co/zhengbingquant/Qwen3.8-27B-Luma-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Artículo técnico: https://github.com/zhengbingquant/local-desktop-assistant/blob/main/docs/paper.md
- Repositorio GitHub (Luma Harness): https://github.com/zhengbingquant/local-desktop-assistant
- Guía de instalación Linux y Windows: https://github.com/zhengbingquant/local-desktop-assistant#quickstart
