# parser-tech/prismmind-v2

## Resumen

PrismMind v2 es un modelo experimental publicado por parser-tech bajo el identificador `parser-tech/prismmind-v2`. La model card describe un sistema híbrido entrenado y evaluado íntegramente en CPU (AMD Ryzen 9 5900X, sin GPU) en Scala 3 / Java 25, que combina varios componentes: un núcleo ternario de 1,58 bits (BitPrism), un modelo de lenguaje de tipo transformer (PrismLM), un modelo del mundo inspirado en las propuestas de Yann LeCun (LeHWorldModel / H-JEPA), una bóveda de conocimiento construida sobre Wikipedia en japonés y un módulo neuro-simbólico de resolución de problemas y generación de código.

El modelo está orientado al japonés (con soporte secundario de inglés según los tags) y su propuesta principal es demostrar que es posible entrenar y ejecutar modelos con cuantización ternaria extrema, modelos del mundo y razonamiento verificable sin depender de GPU. El repositorio ocupa 12,3 GB e incluye varios checkpoints de distinto tamaño: desde núcleos ternarios de 36,7 MB hasta una bóveda de conocimiento de 2,99 GB.

Es relevante porque explora una línea poco habitual (BitNet ternario + JEPA + neuro-simbólico en CPU) y publica resultados de benchmarks reproducibles, aunque el modelo tiene cero descargas y cero likes en Hugging Face y la model card mezcla nomenclatura (el ID es v2, el título de la card dice v3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: núcleo ternario BitPrism 1,58-bit + transformer PrismLM + modelo del mundo H-JEPA/LeWorldModel + módulo neuro-simbólico |
| Parametros totales | No disponible (la card indica tamaños de checkpoint, no número de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 1,58-bit ternario (BitPrism), FP32 (según referencias de la card) |
| Idiomas soportados | Japonés (principal), inglés (según tags) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.bin` propietario (no safetensors ni GGUF) |

Tamaños de los checkpoints incluidos en el repositorio:

| Checkpoint | Tamaño |
|---|---|
| `bitprism-v2-modern/bitprism_158b.bin` | 36,7 MB |
| `prism-v5-modern/prism_v4.bin` | ~1,95 GB |
| `le-hjepa-v2-modern/le_hjepa.bin` | 549 KB |
| `le-hjepa-v2-modern/vl_le_hjepa.bin` | 360 KB |
| `prismmind-v1/knowledge_vault_v3.bin` | 2,99 GB |
| `bitprism-v1/bitprism_158b.bin` | 36,7 MB |
| `prism-v5-balanced/prism_v4.bin` | 6,16 GB |

## Arquitectura y entrenamiento

La arquitectura es híbrida y poco convencional. El componente BitPrism v2 Modern es un núcleo ternario de 1,58 bits empaquetado en 348 KB, entrenado sobre tokens japoneses modernos (sin el corpus Aozora). PrismLM-Modern es un modelo de lenguaje entrenado con 123M tokens limpios de japonés moderno (también sin Aozora). El módulo LeHWorldModel implementa un modelo del mundo con `LeWorldModel SIGReg` (Epps-Pulley), H-JEPA de dos niveles, un IDM (inverse dynamics model) y `Slow SVReg`. La variante VL-LeHWorldModel añade capacidad multimodal que proyecta vídeo de física 2D y fotos reales (MIT) a un espacio latente compartido de 64 dimensiones junto con conceptos en japonés ("Platonic latent space").

El entrenamiento se realizó íntegramente en CPU con Scala 3 / Java 25, sin GPU. La card menciona que el modelo del mundo se entrenó sin EMA y sin colapso por stop-gradient. No se detallan el número total de tokens de entrenamiento del conjunto completo, la composición exacta del dataset ni si se aplicó RLHF o DPO. La bóveda de conocimiento contiene 1.356.934 artículos limpios de Wikipedia en japonés con 163,8M postings, y carga en 5,9 s. Se menciona un mecanismo de inyección de conocimiento 1-shot (`/teach`) con tiempos de 1,6–2,1 ms y +0,00% de olvido en JCommonsenseQA, lo que sugiere aprendizaje continuo.

## Capacidades

- Generación de texto en japonés y modelado de lenguaje (PPL 57,99 en modo híbrido; PPL 99,50 en BitPrism standalone).
- Comprensión sintáctica del japonés (JBLiMP 74,02% en BitPrism v2 Modern).
- Modelado del mundo para detección de sorpresa en texto (90,6–93,95%) y en vídeo de física 2D (100%, 41,5x de separación).
- Capacidad multimodal: foto real a concepto en japonés (Top-1 83,95%, Top-3 98,40% con N=2.000).
- Razonamiento simbólico y matemático verificado: 36/36 problemas japoneses de matemáticas, álgebra, secuencias y lógica CSP.
- Generación de código verificable: 16/16 tareas en japonés con tests unitarios en sandbox Python; 22/100 en el test oficial MBPP (Pass@10).
- Aprendizaje continuo mediante inyección de conocimiento 1-shot (`/teach`).
- Comprensión lectora (JSQuAD: EM 50,00%, Char-F1 62,16%).
- Conocimiento factual sobre Wikipedia japonesa (JCommonsenseQA 62,16% en test held-out).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente, aunque el módulo neuro-simbólico sugiere resolución estructurada de problemas.

## Casos de uso

- Modelado de lenguaje en japonés en entornos sin GPU: BitPrism v2 Modern (36,7 MB) puede desplegarse en CPU para tareas de scoring, filtrado o autocompletado ligero donde no hay acelerador disponible.
- Detección de anomalías y sorpresa en texto japonés: LeHWorldModel puede usarse para señalar fragmentos inesperados o incoherentes en corpus, con separación de 4,8–6,2x entre casos normales y sorprendentes.
- Análisis de vídeo de física 2D: VL-LeHWorldModel detecta eventos sorprendentes en vídeos de física con 100% de acierto, útil para validación de simulaciones o datasets sintéticos.
- Recuperación de conceptos desde imágenes: el espacio latente compartido de 64D permite mapear fotos reales a conceptos en japonés (Top-1 83,95%), aplicable a etiquetado automático o búsqueda semántica de imágenes.
- Resolución de problemas matemáticos y lógicos en japonés: la suite simbólica con 36/36 de acierto verificado permite usar el módulo para tutoría o generación de problemas con verificación automática.
- Generación de código con verificación: el sandbox Python permite generar y validar soluciones en pipelines de CI/CD para tareas de programación en japonés (16/16 en tareas internas, 22% en MBPP).
- Asistente de conocimiento sobre Wikipedia japonesa: la bóveda de 1,35M artículos permite responder preguntas factuales (JCommonsenseQA 62,16%) y actualizar conocimiento con `/teach` en ~2 ms.
- Comprensión lectora de documentos en japonés: JSQuAD con EM 50% y Char-F1 62,16% permite extracción de respuestas en flujos de atención documental.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| BitPrism v2 Modern PPL (standalone) | 99,50 |
| BitPrism v2 Modern + PrismLM-Modern PPL (híbrido) | 57,99 (NLL 4,0603) |
| JBLiMP (BitPrism v2 Modern) | 74,02% (245/331) |
| JBLiMP (híbrido) | 71,30% (236/331) |
| LeHWorldModel detección de sorpresa (texto) | 90,6–93,95% (separación 4,8–6,2x) |
| VL-LeHWorldModel sorpresa física 2D | 100% (41,5x) |
| VL-LeHWorldModel vídeo física a japonés | 100% |
| VL-LeHWorldModel foto real a concepto JA (N=2.000) | Top-1 83,95% / Top-3 98,40% |
| JCommonsenseQA held-out (1.118 preguntas) | 62,16% (válido 65,42%; LM crudo 25,3%) |
| JSQuAD held-out (1.000 preguntas, 0,36 s) | EM 50,00% / Char-F1 62,16% |
| Suite simbólica japonesa (36 problemas) | 36/36 (100% verificado) |
| Tareas de código en japonés (16 tareas) | 16/16 (100% PASS) |
| MBPP oficial held-out (100 problemas) | 22/100 (22,0% Pass@10) |

## Requisitos de hardware

- Entrenamiento y evaluación: CPU AMD Ryzen 9 5900X, sin GPU (según la card).
- BitPrism v2 Modern (36,7 MB): cabe en cualquier CPU y en GPU consumer con VRAM mínima; el núcleo ternario empaquetado ocupa 348 KB.
- LeHWorldModel (549 KB) y VL-LeHWorldModel (360 KB): requisitos mínimos, ejecutables en CPU.
- PrismLM-Modern (~1,95 GB): inferencia en CPU o GPU consumer con 4–6 GB de VRAM; la versión balanced ocupa 6,16 GB.
- KnowledgeVault v3 (2,99 GB): requiere ~3 GB de RAM/VRAM y carga en 5,9 s.
- Opciones de despliegue: no disponible. Los pesos están en formato `.bin` propietario, por lo que no hay soporte conocido de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la card reporta 0,36 s para 1.000 preguntas de JSQuAD y 1,6–2,1 ms para inyección `/teach`, pero no publica throughput general de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PrismMind v2 (este) | No disponible (checkpoints de 36,7 MB a 6,16 GB) | No disponible | CC BY-SA 4.0 | Híbrido ternario + JEPA + neuro-simbólico, solo CPU, japonés |
| BitNet b1.58 (Microsoft) | 700M–3,9B | 2048–4096 | MIT (código) | Referencia en cuantización ternaria 1,58-bit; no es modelo del mundo |
| Modelos JEPA / I-JEPA / V-JEPA (Meta) | Diversos | No aplica (visión) | CC BY-NC / MIT según variante | Modelos del mundo en visión, sin componente lingüístico japonés |
| Modelos LM japoneses (p. ej. familia de modelos JA open) | 100M–7B | 2048–8192 | Variables | Enfoque transformer estándar, sin módulo neuro-simbólico ni ternario |

La comparación directa con alternativas de la misma categoría es difícil porque PrismMind combina varias técnicas poco comunes y no publica número de parámetros ni contexto. No hay datos suficientes para comparar rendimiento con modelos equivalentes.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso comunitario ni validación independiente.
- La model card mezcla nomenclatura: el ID es `prismmind-v2` pero el título dice "PrismMind v3"; algunos checkpoints aparecen como v1, v2, v4 y v5, lo que dificulta saber qué versión corresponde a qué resultado.
- El formato de pesos es `.bin` propietario, sin soporte de safetensors, GGUF ni herramientas estándar; la integración en producción requeriría código específico del autor.
- El rendimiento en MBPP (22%) es bajo en comparación con modelos de código de tamaño similar; las tareas internas (16/16) no son comparables con benchmarks públicos.
- El idioma principal es japonés; el soporte de inglés solo aparece en tags y no hay benchmarks en inglés.
- La licencia CC BY-SA 4.0 es copyleft y exige compartir derivados bajo la misma licencia, con atribución; hay que revisar implicaciones para uso comercial.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto; la bóveda de conocimiento está limitada a Wikipedia japonesa (1,35M artículos) y puede estar desactualizada.
- El entrenamiento en CPU con Scala 3 / Java 25 sugiere un stack no estándar que puede ser difícil de reproducir o mantener.
- Los resultados de JBLiMP (74%) y JCommonsenseQA (62%) son modestos en términos absolutos y provienen de evaluaciones del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/parser-tech/prismmind-v2
- Dataset asociado: https://huggingface.co/datasets/parser-tech/prismmind-ja-dataset
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
