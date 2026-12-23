# Wan0play/Helix-Chimera-29B-A3B

## Resumen

Helix-Chimera-29B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado por el usuario Wan0play en Hugging Face, derivado de la familia Qwen4 y orientado a generación de texto en inglés. Los metadatos del Hub registran 20.989.018.112 parámetros de pesos completos, aunque la model card del autor describe una variante renombrada como Helix-Chimera-32B-A3B con un núcleo de 32,42B parámetros y aproximadamente 3B activos por token, más una tabla de memoria offloaded de 20,48B en formato Q8_0 sobre NVMe que elevaría el total a 52,90B. El repositorio ocupa 96,4 GB e incluye pesos en safetensors y GGUF.

El modelo se presenta como el motor de razonamiento de un puesto de trabajo de IA local ("local-first"), empaquetado junto a Argus, un entorno de escritorio nativo en Rust con edición de vídeo, control de escritorio por visión y asistencia de código. Su propuesta diferencial es ejecutarse íntegramente en local sobre una GPU Intel Arc Pro B60 de 24 GiB con SYCL, empleando decodificación especulativa (RadixArk DFlash2), una ventana de contexto elástica declarada de 2.000.000 de tokens y reutilización de KV de herramientas del 97-99%.

Es relevante ahora porque combina tres tendencias activas: arquitecturas MoE con poda guiada por sensibilidad, despliegue en hardware consumer/de estación de trabajo no NVIDIA y agentes de escritorio con control visual. La licencia Apache 2.0 facilita su adopción comercial, aunque la documentación disponible procede casi exclusivamente de la model card del autor y no de un informe técnico independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de Qwen4; 256 expertos por capa en las 14 capas críticas y 9.408 de 10.240 expertos enrutados retenidos |
| Parametros totales | 20.989.018.112 según metadatos del Hub; la model card declara 32,42B de núcleo y 52,90B incluyendo la tabla de memoria Q8_0 de 20,48B |
| Parametros activos | ~3B por token (denominación A3B) |
| Longitud de contexto | 2.000.000 de tokens (ventana elástica); 128K en Tier-0 totalmente en VRAM, con Tier-1 en DDR4 fijada y almacén NVMe .hxv2 |
| Tipos de cuantizacion | Q8_0 (tabla de memoria), Q5_0 (versión anterior), KV en 8 bits para claves en 4 capas (--k8v4-mask 0x223); GGUF disponible en el repo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con enrutamiento disperso. Según la model card, el modelo evoluciona de una versión anterior de 192 expertos uniformes hacia una configuración de 256 expertos por capa, donde la poda se guía por un mapa de enrutamiento de 116.739 tokens: las 14 capas críticas de razonamiento (identificadas como "Hessian cliff layers") se conservan íntegras con 256/256 expertos en formato CSQ556, mientras que en el resto se eliminan únicamente los expertos más fríos, reteniendo 9.408 de 10.240. El resultado declarado es una retención del 99,84% del enrutamiento.

El despliegue separa el cómputo en dos planos: un núcleo de ~3B parámetros activos residente en GPU y una tabla de memoria por capa de 20,48B parámetros en Q8_0 almacenada en NVMe, que no consume VRAM y se carga con un arranque declarado de 14-23 segundos. La inferencia usa decodificación especulativa (RadixArk DFlash2) y kernels SYCL específicos para Intel Arc Battlemage (SLM LUT). La model card menciona además "steering vectors" nativos para controlar la verbosidad (-0,025) y una máscara de precisión KV de 4 capas. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generación de texto en inglés con modo conversacional y razonamiento multi-paso.
- Razonamiento matemático y resolución de tareas interactivas (la model card reporta 4/4 en las categorías Math e Interactive de su suite Hard Fluid-IQ).
- Generación y edición de código, con verificación exacta en pruebas deterministas (4/4 en Hard Coding, 3/3 en la suite Anti-Hallucination & Exact-Edit).
- Memoria de contexto largo: ventana elástica declarada de 2M tokens con jerarquía VRAM/DDR4/NVMe.
- Soporte de tool calling y reutilización de KV de herramientas del 97-99%, orientado a agentes.
- Control de escritorio por visión (computer use): la model card describe acciones screen_control, screen_action y screen_annotate sobre aplicaciones no protegidas, con HUD transparente y cascade de grounding visual (parches en caché, OCR local y modelos auxiliares GroundGUI-8B / Qwen4-VL).
- Concurrencia con -np 4 (cuatro peticiones paralelas).
- Etiquetas think mencionadas en la model card para modos de razonamiento explícito y variantes "fast non-thinking" en el modelo de visión auxiliar.
- Capacidades de edición de vídeo y audio integradas en el entorno Argus (no son capacidades del modelo de lenguaje en sí, sino de la aplicación que lo acompaña).

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un IDE o pipeline de CI/CD para autocompletado y revisión de parches, aprovechando su rendimiento declarado de 105-118 tok/s en código y la reutilización de KV de herramientas para mantener contexto de repositorio entre llamadas.
- Agente de escritorio automatizado: con las acciones screen_control y screen_action, puede operar aplicaciones de escritorio no protegidas, rellenar formularios o ejecutar flujos multi-paso con confirmación inline, útil en tareas de QA de interfaz o automatización de back office.
- Atención al cliente con contexto largo: la ventana elástica de 2M tokens permite arrastrar historiales extensos o documentación de producto sin truncar, manteniendo coherencia en conversaciones multi-turno.
- Análisis de documentos y recuperación aumentada: la tabla de memoria Q8_0 en NVMe y el prefill de 1.612-1.647 tok/s facilitan procesar lotes grandes de documentos en una estación de trabajo sin GPU de datacenter.
- Edición de vídeo asistida: dentro de Argus Cinema, el modelo puede generar guiones, descripciones de cortes o instrucciones de grading, apoyándose en el contexto largo para mantener consistencia narrativa en proyectos extensos.
- Razonamiento matemático y verificación: su desempeño declarado en tareas de matemáticas e interactivas lo hace apto para tutores o asistentes de resolución paso a paso con comprobación exacta.
- Prototipado de agentes con tool calling: desarrolladores pueden montar agentes multi-paso en local con -np 4 y medir latencia sin depender de APIs externas, gracias a la licencia Apache 2.0.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor; no hay verificación independiente en la información disponible.

| Benchmark | Helix-Chimera-32B-A3B | Versión anterior 29B-A3B (C2) |
|---|---|---|
| Hard Fluid-IQ (v3_24hard) | 23/24 (95,83%) | 20/24 (83,33%) |
| Standard Workstation (v2_44tasks) | 41/44 (93,18%) | 43/44 (97,73%) |
| Anti-Hallucination & Exact-Edit (14 tareas) | 13/14 (92,9%) | no disponible |
| Velocidad de decodificación (código / prosa / prosa 28K) | 105-118 / 67-70 / 77,6 tok/s | 126 / 63 / no disponible |
| Prefill y reutilización de KV de herramientas | 1.612-1.647 tok/s; 97-99% | 348 tok/s |
| Huella VRAM en B60 (total con KV) | 22,12-22,58 GiB | 21,59 GiB |

Desglose de Hard Fluid-IQ declarado: 4/4 ARC Spatial, 4/4 Hard Coding, 4/4 Unseen, 4/4 Math, 4/4 Interactive y 3/4 Deep Memory. En la suite Anti-Hallucination & Exact-Edit: 6/6 Hallucination, 3/3 Coding y 2/2 Loop, con 108,2 tok/s y -20% de tiempo de pared. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,12-22,58 GiB en total incluyendo KV, con 128K en Tier-0, máscara k8v4=0x223 y 0 spill, según la model card. La tabla de memoria de 20,78 GiB en Q8_0 reside en NVMe y no consume VRAM.
- GPU recomendadas: Intel Arc Pro B60 de 24 GiB (configuración de referencia del autor, con kernels SYCL/Battlemage). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: la model card solo valida la Arc Pro B60 de 24 GiB; no hay datos para RTX 4090 (24 GB) ni para GPUs de 16 GB o menos.
- Opciones de despliegue: motor propio helix-engine.exe con SYCL, y pesos GGUF en el repositorio (compatible con runtimes GGUF como llama.cpp u Ollama, aunque no se documenta su soporte en la información disponible). No se menciona vLLM ni TGI.
- Latencia y throughput: decodificación de 105-118 tok/s en código, 67-70 tok/s en prosa y 77,6 tok/s en prosa con 28K de contexto; prefill de 1.612-1.647 tok/s; arranque NVMe de 14-23 segundos; con concurrencia -np 4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helix-Chimera-29B-A3B / 32B-A3B | 20,99B en metadatos; 32,42B de núcleo y ~3B activos según model card | 2M elástico | Apache 2.0 | Hugging Face (Wan0play) |
| Qwen4 (familia base) | no disponible | no disponible | no disponible | no disponible |
| GroundGUI-8B (auxiliar citado) | 8B | no disponible | no disponible | citado en la model card |
| Qwen4-VL (auxiliar citado) | no disponible | no disponible | no disponible | citado en la model card |

No se dispone en la información proporcionada de datos comparativos de parámetros, contexto, rendimiento ni licencia de los modelos de referencia frente a este. La comparativa con alternativas de la misma categoría (MoE de ~30B con ~3B activos) queda como no disponible.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor en su propia model card, sin evaluación independiente ni reproducibilidad documentada en la información disponible.
- El modelo solo declara soporte de inglés; no hay datos sobre rendimiento en castellano u otros idiomas.
- Existe una discrepancia entre el identificador del repositorio (29B-A3B), los metadatos del Hub (20,99B) y la model card (32,42B de núcleo, 52,90B con tabla de memoria); conviene verificar el tamaño real antes de planificar recursos.
- La arquitectura depende de un motor propietario (helix-engine.exe) y de kernels SYCL para Intel Arc; el soporte en otros runtimes (llama.cpp, vLLM) no está documentado, aunque se distribuyan pesos GGUF.
- El control de escritorio por visión implica riesgos de seguridad operativa; la model card menciona bloqueos de ventanas protegidas y comprobaciones NOCA, pero no hay auditoría externa disponible.
- Riesgo de alucinación: la suite Anti-Hallucination reporta 6/6, pero es una prueba interna de 14 tareas; en producción conviene añadir verificación externa.
- La ventana de 2M tokens depende de almacenamiento NVMe y DDR4 fijada; el rendimiento degrada fuera del Tier-0 de 128K en VRAM.
- Licencia Apache 2.0 permite uso comercial, pero el ecosistema asociado (Argus, helix-engine) no detalla su licencia en la información disponible.
- El repositorio ocupa 96,4 GB, lo que exige planificación de almacenamiento y ancho de banda de disco.

## Enlaces

- Hugging Face: https://huggingface.co/Wan0play/Helix-Chimera-29B-A3B
- Release Notes (22 Dec 2026): ./RELEASE_NOTES.md (ruta relativa al repositorio)
- Guía visual en PDF: ./docs/Qwen_4_Helix_35B_Visual_Guide.pdf
- Referencia técnica completa de Argus: ./argus/ARGUS_TECHNICAL_REFERENCE.md
- Suite de benchmarks: ./benchmarks/Benchmarks.md
- Canal de YouTube del autor: https://www.youtube.com/@UnbiasedByDefault
