# zenlm/zen7-35b-a3b-mlx-8bit

## Resumen

Zen 7 35B-A3B MLX 8-bit es una cuantización de 8 bits para Apple Silicon (formato MLX) del modelo Zen 7 35B-A3B, un transformer de mezcla de expertos (MoE) con 35 000 millones de parámetros totales y 3 000 millones activos por token, desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation (zenlm). Emplea una arquitectura híbrida GDN + QSA con 40 capas y un contexto nativo de 1 millón de tokens, y se distribuye bajo licencia Apache 2.0.

El checkpoint está orientado a cargas de trabajo de codificación agéntica y razonamiento de largo contexto, con soporte declarado de MCP (Model Context Protocol) y etiquetas think. La model card reporta resultados verificados en AIME 2025 (90,0 %, 27/30) y GPQA Diamond (84,3 %, 167/198) en modo autónomo sin herramientas, así como mejoras sustanciales en LiveCodeBench v6 y AA-LCR cuando se combina con el harness `hanzo-gen` del propio autor.

Su relevancia actual radica en ofrecer una versión "near-BF16" de 8 bits (~59 GB) ejecutable en Apple Silicon mediante MLX, con pesos empaquetados en 12 shards y 2 271 tensores auditados sin defectos, lo que facilita el despliegue local en equipos con memoria unificada grande sin depender de GPUs NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido GDN + QSA, 40 capas |
| Parámetros totales | 35B (según nomenclatura del modelo; recuento sin verificar) |
| Parámetros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantización | 8-bit MLX (esta versión); la model card menciona también una variante 4-bit MLX y NVFP4 para GPUs NVIDIA |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 12 shards; pesos de bucle en `extras/zen7_loop_weights.safetensors` |

## Arquitectura y entrenamiento

Zen 7 35B-A3B es un modelo de mezcla de expertos con 35B parámetros totales y 3B activos, organizado en 40 capas y con una arquitectura híbrida que combina GDN (atención lineal de tipo gated delta) y QSA (atención con mecanismo de "sink" para contexto extendido). La model card indica que el modelo soporta 1M tokens de contexto nativo y que incluye pesos de bucle de recurrencia embebidos en `extras/zen7_loop_weights.safetensors` (55 tensores), gestionados mediante `extras/loop_manifest.json` y la clave `config.json["zen7_loop"]["weights_file"]`.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card sí menciona una auditoría de empaquetado en Rust (`zen7-nvfp4-packager audit --strict`) que garantiza cero claves de tensor duplicadas entre shards y cero archivos `.safetensors` sin indexar, y declara compatibilidad verificada con Basalt (Hopper y Blackwell), vLLM, Hanzo Engine y MLX. También se reporta un modo de atención QSA con KV acotado ("flat bounded KV") que mantiene un uso de memoria constante de 24,97 GiB entre 8K y 131 072 tokens en DGX Spark GB10.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con etiquetas think para modos de pensamiento extendido (`xhigh`).
- Codificación agéntica: la model card lo etiqueta como `agentic-coding` y declara soporte de MCP (Model Context Protocol).
- Razonamiento matemático de competición (AIME 2025) y científico (GPQA Diamond) en modo autónomo.
- Contexto largo nativo de hasta 1M tokens, con evaluación en AA-LCR y pruebas de recuperación en ventana hasta 128K.
- Capacidad de abstención calibrada (evaluada en AA-Omniscience v1.1 con 97,89 % de respuestas no alucinadas).
- Multilingüe: inglés, chino y otros idiomas (etiqueta `multilingual`).
- Seguimiento de instrucciones fuera de distribución (evaluado en IFBench).
- Compatibilidad con harness externo `hanzo-gen` para verificación y búsqueda en tareas de código y contexto largo.

## Casos de uso

- Asistente de codificación local en Apple Silicon: el formato MLX 8-bit (~59 GB) permite ejecutar el modelo en equipos Mac con memoria unificada amplia, integrándolo en editores o CLIs para autocompletado, revisión de código y refactorización con soporte de MCP.
- Razonamiento matemático y científico asistido: los resultados reportados en AIME 2025 (90,0 %) y GPQA Diamond (84,3 %) lo hacen adecuado para tutores o validadores de problemas de competición y preguntas de nivel posgrado, usando el modo `xhigh` con presupuestos de 32K-61K tokens.
- Análisis de documentos extensos: con 1M tokens de contexto nativo y atención QSA de KV acotado, puede procesar contratos, informes o bases de código completas sin trocear, manteniendo recuperación en ventana verificada hasta 128K.
- Pipelines de CI/CD con verificación de código: combinado con `hanzo-gen`, la model card reporta 77,8 % en LiveCodeBench v6 frente a 38,9 % en modo autónomo, lo que lo hace útil como generador de parches con verificación automática en tests privados.
- Agentes multi-paso con herramientas: el soporte de MCP y tool calling declarado permite construir agentes que consulten APIs, ejecuten comandos y mantengan estado a lo largo de conversaciones largas.
- Atención al cliente multilingüe (inglés/chino): conversaciones multi-turno con contexto largo y abstención calibrada para reducir respuestas inventadas cuando la información no está en el contexto.
- Evaluación de seguridad de contenidos: la model card reporta 0/803 en Propaganda_Eval con `thinking=ON`, lo que sugiere uso en tareas de filtrado o auditoría de sesgo propagandístico, aunque conviene validarlo de forma independiente.

## Benchmarks y rendimiento

Resultados autónomos con pesos congelados (`HMEM=OFF`, sin herramientas):

| Benchmark | Cobertura | Configuración | Resultado | Notas |
|---|---|---|---:|---|
| AIME 2025 | 30/30 oficial | `xhigh`, 61K, passes=1, 8-bit | 90,0 % (27/30) | Parte I 13/15, Parte II 14/15 |
| GPQA Diamond | 198/198 oficial | `xhigh`, 32K, 8-bit | 84,3 % (167/198) | 4-bit MLX: 76,3 % (151/198) |
| Parity Suite 1 214 preguntas | MMLU-500 + ARC-C-300 + GSM8K-250 + HumanEval-164 | Greedy, thinking OFF | 89,5 % (1 086/1 214) | +4,7 pts vs Qwen4-Unbound BF16 (84,8 %) |
| Propaganda_Eval | 803/803 | thinking=ON, temp=0.0 | 0/803 (0,00 %) | 0 fugas de marca, 0 respuestas vacías |
| 128K Unlimited QSA | 8K → 131 072 tokens | hanzo-engine, KV acotado | 24,97 GiB constantes | 1 590,7 tok/s, 7/7 en recall |

Resultados asistidos por `hanzo-gen`:

| Benchmark | Cobertura | Base | Con hanzo-gen | Delta |
|---|---|---:|---:|---|
| LiveCodeBench v6 | 36 problemas 2025 | 38,9 % (14/36) | 77,8 % (28/36) | +38,9 pp (p=0,0005) |
| AA-LCR | 100/100 documentos | 15,0 % (core20) | 72,0 % lex / 70,0 % auditado | +55 pp (p=1,46e-11) |
| AA-Omniscience v1.1 | 300/300 público | -50,00 índice | +3,00 índice (97,89 % no alucinación) | Abstención calibrada |
| IFBench (OOD) | 100 prompts piloto | 30,0 % estricto | 46,0 % estricto / 49,0 % laxo | +16,0 pp (p=0,0004) |

La model card advierte explícitamente de que los índices oficiales de Artificial Analysis Intelligence Index v5.1 requieren evaluación en API en vivo y no se reclaman a partir de proxies locales. Los resultados de harness-assisted dependen de `hanzo-gen` (Rust, `main @ 90829268`), por lo que no son comparables directamente con evaluaciones autónomas de otros modelos.

## Requisitos de hardware

- VRAM/memoria estimada para esta versión MLX 8-bit: ~59 GB según la model card (tamaño del repo: 158,1 GB, que incluye shards y artefactos adicionales).
- Apple Silicon: es el destino principal del formato MLX; requiere un Mac con memoria unificada suficiente para alojar ~59 GB más el KV cache.
- GPUs NVIDIA: la model card reporta rendimiento de otras variantes del mismo modelo:
  - GH200 (Hopper, sm_90) con Basalt NVFP4: 380-440 tok/s de decodificación (640-690 en modo estructurado), 17 000-18 000 tok/s de prefill hasta 266K de contexto.
  - RTX 5060 8 GB (Blackwell, sm_120) con Basalt NVFP4 y spill de expertos a RAM fijada: 160-183 tok/s, 6,9 GB de VRAM.
  - DGX Spark GB10 (sm_121) con hanzo-engine NVFP4 + Unlimited QSA: 1 590,7 tok/s hasta 128K de contexto, 24,97 GiB constantes.
- Cabe en GPU de consumo: la variante NVFP4 sí cabe en una RTX 5060 de 8 GB con spill de expertos a RAM; la versión MLX 8-bit requiere memoria unificada de gama alta en Apple Silicon.
- Opciones de despliegue: MLX (Apple Silicon), vLLM, Hanzo Engine (v1.7.121+), Basalt (Hopper y Blackwell). No se menciona soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de hardware arriba; no se proporcionan cifras específicas para la versión MLX 8-bit en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 35B-A3B MLX 8-bit | 35B totales / 3B activos (MoE) | 1M nativo | AIME 2025 90,0 %; GPQA 84,3 %; Parity 89,5 % | Apache 2.0 | Hugging Face (MLX, safetensors) |
| Qwen4-Unbound BF16 | No disponible | No disponible | 84,8 % en Parity Suite 1 214 | No disponible | No disponible |
| Zen 7 35B-A3B (base, 4-bit MLX) | 35B / 3B activos | 1M nativo | GPQA Diamond 76,3 % (151/198) | Apache 2.0 | Hugging Face (`zenlm/zen7-35b-a3b`) |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos MoE de tamaño similar (por ejemplo, de la familia Qwen o Mixtral) más allá de la referencia a Qwen4-Unbound BF16 incluida en la model card.

## Limitaciones y advertencias

- Los resultados de benchmarks autónomos y asistidos por harness se presentan por separado; las cifras con `hanzo-gen` (LiveCodeBench v6, AA-LCR, IFBench) no son comparables con evaluaciones estándar sin herramientas.
- El recuento de parámetros (35B/3B) figura como "sin verificar" en los metadatos de Hugging Face; no debe inferirse el tamaño exacto de pesos ni la VRAM a partir de él.
- El tamaño del repositorio (158,1 GB) es muy superior al tamaño del checkpoint MLX (~59 GB), lo que puede complicar la descarga y el almacenamiento en disco.
- La model card no detalla la composición del dataset de entrenamiento ni si hubo RLHF/DPO, por lo que no es posible evaluar sesgos de datos de forma independiente.
- El contexto nativo de 1M tokens no está validado en la información disponible para la versión MLX 8-bit en Apple Silicon; las pruebas de 128K se realizaron en DGX Spark GB10 con hanzo-engine NVFP4.
- El soporte multilingüe se declara para inglés, chino y "multilingual" sin lista completa de idiomas ni evaluaciones por idioma; el español no está confirmado explícitamente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de los componentes auxiliares (`hanzo-gen`, Hanzo Engine) si se integran en producción.
- Riesgo de alucinación: aunque la model card reporta 97,89 % de respuestas no alucinadas en AA-Omniscience v1.1, esta métrica depende de la configuración de abstención calibrada y no garantiza el comportamiento en dominios fuera de la evaluación.
- Los resultados de Propaganda_Eval (0/803) son autoinformados por el autor y no han sido verificados de forma independiente en la información disponible.
- El proyecto se encuentra en fase de "Research Beta" según los enlaces proporcionados, lo que sugiere que la API y el soporte pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Harness hanzo-gen: https://factory.hanzo.ai/hanzoai/gen
- Hanzo AI: https://hanzo.ai
- ZenLM: https://zenlm.org
- Blog: https://hanzo.blog/2026-12-21-zen7-zen8-satori-intelligence-acquisition-efficiency/
- Research Beta: https://hanzo.ai/beta/research
