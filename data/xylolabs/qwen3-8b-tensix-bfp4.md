# Xylolabs/Qwen3-8B-Tensix-BFP4

## Resumen

Qwen3-8B-Tensix-BFP4 es una versión cuantizada del modelo denso Qwen3-8B de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent. La cuantización emplea block floating point (BFP), un formato nativo del hardware Tensix: las matrices de las capas MLP se almacenan en bfloat4_b y las de atención en bfloat8_b, mientras el resto de pesos permanece en bf16. El resultado es un checkpoint de aproximadamente 7,15 GB que reduce drásticamente la huella de memoria frente a los ~16 GB del modelo original en bf16.

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parámetros con soporte nativo de modo pensamiento (etiquetas think) y conmutación entre razonamiento explícito e inferencia directa, además de capacidades de agentes, tool calling y multilingüismo. Esta variante conserva la licencia Apache 2.0 del original y está pensada específicamente para despliegues en aceleradores Tenstorrent (arquitecturas Grayskull, Wormhole y Blackhole) mediante las pilas tt-metal, ttnn y tt-forge.

La relevancia de esta ficha radica en que ejemplifica la tendencia a publicar pesos cuantizados para hardware alternativo a GPU, con métricas de fidelidad explícitas: el autor reporta una divergencia KL media de 0,0342 respecto a bf16 para la variante BFP4 y de 0,00100 para BFP8, medidas sobre 16.240 posiciones de texto en inglés y coreano. No obstante, el ecosistema de ejecución es todavía muy específico y requiere herramientas propias del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), cuantizado con block floating point para Tensix |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del Qwen3-8B base) |
| Tipos de cuantización | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16); BFP8 (atención y MLP bfloat8_b, resto bf16); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible explícitamente; el modelo base Qwen3 es multilingüe y la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/`, `bfp4-packed/`, `bfp8/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso con atención completa, entrenado por Alibaba Qwen sobre un corpus multilingüe extenso e instruido mediante las etapas de post-entrenamiento del modelo original (SFT y preferencias). No se dispone en la información proporcionada del número exacto de tokens de entrenamiento ni de la composición detallada del dataset.

La contribución de Xylolabs es puramente de compresión: aplica cuantización block floating point, un esquema en el que bloques de valores comparten un exponente y cada elemento conserva una mantisa reducida. Este formato es el que consumen de forma nativa los núcleos Tensix, de modo que los tensores se almacenan ya en la representación que el hardware espera, evitando conversiones en tiempo de ejecución. Las carpetas `-packed` contienen los mismos valores reorganizados como bytes de tiles Tensix, con idéntico resultado numérico salvo el signo del cero (-0.0 se carga como +0.0). El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` (procedentes de tensix-bfp-gptq v0.1.0) para empaquetar y verificar los tensores contra el hardware.

## Capacidades

- Generación de texto y razonamiento: hereda el modo pensamiento de Qwen3, con etiquetas think para razonamiento explícito y conmutación a respuesta directa.
- Razonamiento matemático y lógico de varios pasos, incluyendo problemas tipo GSM8K y competiciones.
- Generación de código en múltiples lenguajes, con soporte para instrucciones complejas.
- Tool calling y function calling, orientado a integraciones con APIs y pipelines.
- Capacidades de agente: razonamiento multi-paso y encadenamiento de herramientas.
- Multilingüismo heredado del modelo base Qwen3 (la evaluación de fidelidad cubre inglés y coreano).
- Ejecución en hardware Tensix mediante ttnn/tt-metal, con tensores en formato bfloat4_b y bfloat8_b.
- Compatibilidad con transformers para carga en bf16 (carpetas no empaquetadas) en GPU convencional.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal; el checkpoint está diseñado para cargarse en NPU Tensix (Grayskull, Wormhole, Blackhole) mediante tt-metal y ttnn, aprovechando el formato BFP nativo para minimizar el uso de DRAM.
- Inferencia de bajo consumo en edge o servidores con NPU: al ocupar ~7,15 GB en BFP4, permite servir un modelo de 8B en dispositivos con memoria limitada y sin GPU dedicada.
- Asistente conversacional multi-turno: el modelo base soporta plantillas de chat y contexto amplio; esta variante mantiene la calidad de conversación con una divergencia KL de 0,0342 frente a bf16.
- Generación de código en pipelines internos: gracias al soporte de tool calling y a la calidad del Qwen3-8B original, puede integrarse en flujos de autocompletado o revisión de código sobre infraestructura Tensix.
- Razonamiento matemático y análisis de datos: el modo pensamiento permite resolver problemas de varios pasos; útil en herramientas de cálculo asistido o tutoría.
- Experimentación en investigación de cuantización: sirve como referencia para estudiar el impacto de BFP4/BFP8 en la calidad, con métricas KL publicadas y scripts de verificación reproducibles.
- Sustitución de GPU en entornos con restricciones de suministro: permite mantener un modelo de 8B en producción sobre hardware alternativo, reduciendo dependencia de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización:

| Variante | Formato | Tamaño empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| BFP4 (`bfp4/`) | MLP bfloat4_b, atención bfloat8_b, resto bf16 | 7,152 | 0,0342 |
| BFP4 empaquetado (`bfp4-packed/`) | Tiles Tensix, mismos valores | 7,164 | 0,0342 |
| BFP8 (`bfp8/`) | Atención y MLP bfloat8_b, resto bf16 | 9,870 | 0,00100 |
| BFP8 empaquetado (`bfp8-packed/`) | Tiles Tensix, mismos valores | 9,881 | 0,00100 |

La KL se mide sobre 16.240 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/memoria: BFP4 requiere ~7,15 GB de pesos; BFP8 ~9,87 GB. En GPU convencional, el modelo en bf16 ocupa aproximadamente 16 GB.
- GPU recomendadas para la versión no empaquetada: RTX 4090 (24 GB), A100 40/80 GB, H100; también tarjetas de 16 GB con cuantización adicional.
- Hardware objetivo: NPU Tenstorrent Tensix (Grayskull, Wormhole, Blackhole) con tt-metal/ttnn.
- Cabe en GPU de consumo: sí, en RTX 4090 y en tarjetas de 16 GB si se usa la variante BFP4 o cuantización adicional; en 12 GB requiere offload o formatos más agresivos.
- Despliegue: transformers (carga en bf16 desde `bfp4/` o `bfp8/`), tt-metal/ttnn para ejecución nativa en Tensix, tt-forge como pila de compilación. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Tensix-BFP4 | 8,19 B | no disponible | Apache 2.0 | Hugging Face, 171 descargas | Cuantizado BFP para Tensix; KL 0,0342 vs bf16 |
| Qwen/Qwen3-8B | 8,19 B | no disponible en la información | Apache 2.0 | Hugging Face | Modelo base en bf16, ecosistema GPU estándar |
| Variantes cuantizadas GGUF/AWQ de Qwen3-8B | 8,19 B | heredado | Apache 2.0 | Hugging Face, amplia comunidad | Orientadas a llama.cpp o vLLM; no ejecutables en Tensix |

No se dispone de datos de benchmarks de tareas para comparar rendimiento real entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia medible (KL 0,0342); puede degradar tareas sensibles como matemáticas o código frente al modelo en bf16.
- El formato está atado al hardware Tensix: las carpetas empaquetadas solo cargan con tensix-runner 1cd8d64 o posterior y no son utilizables en GPU estándar sin conversión.
- El ecosistema de herramientas (tt-metal, ttnn, tt-forge) es menos maduro que CUDA; la integración en producción requiere conocimiento específico.
- Riesgo de alucinación inherente al modelo base Qwen3-8B, no mitigado por la cuantización.
- Sesgos heredados del corpus de entrenamiento original; no se documentan evaluaciones de sesgo específicas para esta variante.
- Idiomas: la evaluación de fidelidad solo cubre inglés y coreano; el rendimiento en otras lenguas no está verificado en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de cambios (NOTICE) y la atribución al modelo base.
- El repositorio tiene 171 descargas y 0 likes, lo que sugiere poca validación comunitaria; conviene verificar los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-8B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de referencia BFP: arXiv:2309.00071
- Paper de referencia Qwen3: arXiv:2505.09388
