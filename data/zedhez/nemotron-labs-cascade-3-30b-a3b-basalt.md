# ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-Basalt

## Resumen
Nemotron-Labs-Cascade-3-30B-A3B Basalt es un pack de pesos cuantizados en formato nativo BASALTMF v3 (`.basalt`) del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicado por el usuario ZedHez. Se trata de una arquitectura híbrida Nemotron-H de 52 capas que combina 23 bloques Mamba-2, 6 capas de atención NoPE y 23 bloques MoE con 128 expertos enrutados (top-6, activación ReLU² sin puerta) más un experto compartido, con una ventana de contexto de 1M de tokens.

El pack reduce el checkpoint oficial en BF16 (63,16 GB) hasta 18,43 GiB mediante una cuantización mixta: expertos MoE enrutados en NVFP4 (4,5 bpw) y proyecciones densas (Mamba-2, atención, expertos compartidos, LM head y el drafter DFlash 2) en MXFP8 (8,25 bpw), con routers y embeddings en BF16. La relevancia práctica es que permite ejecutar el modelo completo con 1M de contexto en una única GPU Blackwell de 32 GiB (RTX 5090) gracias al drafter especulativo DFlash 2 integrado (5 capas, tamaño de bloque 8, token de máscara 18).

Verificado frente a una referencia float32 propia: coincidencia exacta de 4/4 tokens greedy y diferencia máxima de logits de 0,90–1,12 sobre un logit máximo de 20,0 (4,5–5,6%), con orden top-5 idéntico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida: 52 capas (23 Mamba-2 + 6 NoPE Attention + 23 MoE), tipos `nemotron_h` |
| Parametros totales | 30B (según nomenclatura del modelo); desglose exacto no disponible |
| Parametros activos | ~3B (A3B en el nombre); no se detalla el desglose por capa |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (tipo 40) en expertos MoE enrutados; MXFP8 (tipo 46) en densas, atención, LM head y drafter; BF16 en routers y embeddings; FP32 en normas, conv/A_log/D/dt_bias de Mamba-2 y sesgos de corrección de routers |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Basalt (`.basalt`, BASALTMF v3), 18,43 GiB; perfil auxiliar `nemotronh-52x128.prof` (24 KiB) |

## Arquitectura y entrenamiento
La arquitectura es la Nemotron-H original de NVIDIA: un backbone híbrido de 52 capas que alterna bloques de espacio de estados Mamba-2 y capas de atención sin codificación posicional (NoPE), con mezcla de expertos de 128 expertos enrutados top-6 (activación ReLU² sin puerta) y un experto compartido por bloque MoE. El pack no modifica la arquitectura, sino la representación numérica de los pesos: los expertos enrutados concentran el 83% de los parámetros, por lo que cuantizarlos a NVFP4 de 4 bits captura casi todo el ahorro de VRAM, mientras que las capas densas, el LM head y el drafter se mantienen en MXFP8 para conservar fidelidad numérica.

No se dispone de datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información aportada: el pack se convierte directamente desde el checkpoint oficial BF16 de NVIDIA. La innovación técnica destacable es el drafter especulativo DFlash 2 (5 capas, block size 8, mask token 18) cuantizado en MXFP8, con aceptación de borradores del 67–75% y decodificación especulativa 100% sin pérdida (mismos tokens greedy que la decodificación simple a todas las cotas de confianza entre 0,00 y 0,75). Incluye rollback parcial del estado Mamba-2 por ventana y perfiles `ExpertTier` para offloading de expertos a RAM/peer.

## Capacidades
- Generación de texto con contexto de 1M de tokens.
- Enfoque agentic coding: el modelo se etiqueta para agentes de código (verificados 538–660 tok/s en cargas de código).
- Razonamiento matemático (575–646 tok/s medidos en cargas de matemáticas).
- Descodificación especulativa integrada de serie con el drafter DFlash 2 (`--spec 8`).
- Soporte de `tool calling`/`function calling`: no disponible explícitamente en la información.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es `text-generation`.
- Capacidades multilingües: no disponibles (idiomas no indicados).

## Casos de uso
- Atención al cliente con contexto largo: la ventana de 1M permite mantener historiales multi-sesión o documentación de producto sin truncar. Viabilidad en una RTX 5090 gracias a los 24,1 GiB de VRAM en contexto completo.
- Agente de código autónomo en local: con soporte de bloques MoE y 538–660 tok/s de generación en código, un agente puede iterar sobre ciclo de edición–test–corrección en máquina personal sin servidores remotos.
- Asistente de análisis de repositorios: el contexto 1M permite cargar árboles de proyecto completos y archivos múltiples; los routers y embeddings en BF16 preservan la selección de tokens de entrada.
- Generación de código en producción semicrítica: el pack es compatible con despliegue mediante el runtime `basalt serve` sobre GPU Blackwell; no se recomienda para pipelines que exijan coincidencia bit a bit con BF16.
- Despliegue con DRAM como respaldo de expertos: el perfil `nemotronh-52x128.prof` permite `ExpertTier` con offloading a RAM/peer, útil para equipos con menos de 24 GiB de VRAM dedicada.
- Razonamiento matemático interactivo en cuadernos: throughput medido de 575–646 tok/s en matemáticas, adecuado para generación iterativa de demostraciones en entornos de exploración.
- Investigación sobre cuantización binaria-mixta: el pack sirve como caso de estudio (comparación documentada BF16 vs. NVFP4 parcial vs. All-NVFP4) para estudiar el impacto de la cuantización en redes MoE híbridas SSM–atención.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, SWE-bench, GPQA ni WikiText-2 KLD) en la información disponible; la model card indica explícitamente que esas suites no se han ejecutado todavía sobre el pack. Se dispone únicamente de métricas de fidelidad numérica y throughput medidas en RTX 5090 (32 GiB, 575 W, KV en fp16):

| Variante | Precisión | Disco / VRAM (5090) | Velocidad (plain / DFlash 2) | Fidelidad vs. BF16 |
|---|---|---|---|---|
| BF16 oficial | 16-bit | 63,16 GB (no cabe) | No cabe en 1× 5090 | Referencia |
| Este pack Basalt | NVFP4 MoE + MXFP8 densas | 18,43 GiB / 18,6 GiB (8K) – 24,1 GiB (1M) | 330–415 (plain) / 538–660 (código), 575–646 (matemáticas), 425–434 (prosa) | Diff logits 0,90–1,12 (4,5–5,6%), top-5 exacto, 4/4 greedy |
| MlpNVFP4 | 4-bit MoE, Mamba-2 y shared | 17,84 GiB | 463–469 (plain) / 615 (código), 702 (matemáticas) | Diff logits 3,64; acierto de borrador 70–80% |
| All-NVFP4 | 4-bit head y drafter también | 17,49 GiB | 480–486 (plain) / 418–487 (drafted) | Diff logits 4,13; borrador degradado a 30–40% |

## Requisitos de hardware
- VRAM estimada: 18,6 GiB con contexto 8K y 24,1 GiB con el contexto completo de 1M (KV en fp16).
- GPU objetivo: Blackwell (RTX 5090 32 GiB) con CUDA 13.0+ y build de Basalt con soporte `nemotronh` basado en `ahostbr/basalt` rama `t1488-nemotronh`.
- Cabe en GPU de consumo: sí, RTX 5090 (32 GiB) con todos los expertos en VRAM.
- Opciones de despliegue: `basalt serve` (runtime propio del formato `.basalt`). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible para este formato.
- Latencia y throughput: 330–415 tok/s en decodificación simple; 538–660 tok/s en código, 575–646 tok/s en matemáticas y 425–434 tok/s en prosa con DFlash 2 activado (`--spec 8`). Aceptación de borrador del 67–75%.
- Offloading: `ExpertTier` con perfil `nemotronh-52x128.prof` para descargar expertos a RAM o memoria de otro nodo.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B Basalt (este pack) | `.basalt` / NVFP4 + MXFP8 | 30B totales, ~3B activos | 1M | openmdw-1.1 | Hugging Face (ZedHez) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | BF16 safetensors | 30B totales, ~3B activos | 1M | no disponible en esta ficha | Hugging Face (NVIDIA) |
| leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | Base con drafter DFlash 2 | 30B + drafter | 1M | no disponible | Hugging Face |
| Variantes MlpNVFP4 y All-NVFP4 | `.basalt` / NVFP4 agresivo | 30B | 1M | openmdw-1.1 | Dentro del mismo repositorio |

Comparativa de rendimiento entre variantes: ver tabla de la sección de benchmarks. No se identifican modelos externos de referencia en la información proporcionada.

## Limitaciones y advertencias
- Cuantización con pérdida: la diferencia máxima de logits frente a BF16 es de 0,90–1,12 sobre 20,0 (4,5–5,6%), suficiente para uso general pero no para aplicaciones que exijan equivalencia exacta con el modelo oficial.
- Requiere hardware Blackwell y CUDA 13.0+; no funciona en GPUs Ampere, Ada ni Hopper con este runtime.
- Formato propietario (`.basalt` / BASALTMF v3) sin soporte documentado en el ecosistema estándar (vLLM, llama.cpp, Transformers); obliga a usar `basalt serve` y un fork específico (`ahostbr/basalt`, rama `t1488-nemotronh`).
- Sin benchmarks de tareas publicados (MMLU, HumanEval, SWE-bench, GPQA, WikiText-2 KLD); se desconoce el impacto real de la cuantización en calidad de tarea.
- Idiomas soportados no documentados; no asumir cobertura multilingüe amplia.
- Sesgos y riesgo de alucinación: no hay información específica del pack; hereda los sesgos y limitaciones del modelo base BF16 de NVIDIA, que no están documentados en esta ficha.
- Restricciones de licencia: `openmdw-1.1`; deben revisarse los términos exactos en el enlace de licencia antes de uso comercial, especialmente la atribución y el cumplimiento de la licencia del modelo base.
- Repositorio recién creado (26/12/2026) con 0 descargas y 0 likes; sin validación comunitaria independiente ni versiones revisadas.
- Carga de contexto completo consume 24,1 GiB de los 32 GiB de la RTX 5090, lo que deja margen limitado para otros procesos en la misma GPU.

## Enlaces
- Repositorio del pack: https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-Basalt
- Modelo base oficial: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base con DFlash 2: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Fork del runtime Basalt: https://github.com/ahostbr/basalt (rama `t1488-nemotronh`)
- Paper, blog y demos: no disponibles en la información proporcionada.
