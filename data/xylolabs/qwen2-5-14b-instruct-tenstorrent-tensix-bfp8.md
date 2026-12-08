# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8 es una cuantización del modelo Qwen2.5-14B-Instruct de Alibaba (Qwen Team), publicada por Xylolabs, orientada específicamente a la ejecución sobre aceleradores Tenstorrent Tensix (NPUs con arquitectura tt-metal/ttnn). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales en bf16 se recomprimen en formatos de coma flotante por bloques (block floating point, BFP) compatibles con el hardware Tensix, concretamente bfloat8_b y bfloat4_b.

El modelo base Qwen2.5-14B-Instruct es un transformer denso de 14.770.033.664 parámetros, con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN en la familia Qwen2.5), entrenado sobre datos multilingües y afinado por instrucciones. Esta versión conserva la licencia Apache 2.0 del original y mantiene la totalidad de los pesos, pero reorganiza la representación numérica de determinadas matrices para maximizar el rendimiento en silicio Tensix sin reentrenamiento.

La relevancia actual del artefacto reside en que permite desplegar un modelo de 14B en NPUs Tenstorrent con pérdidas de fidelidad medibles y documentadas: el autor publica la divergencia KL respecto a la referencia bf16 (0,00248 para BFP8 y 0,10044 para BFP4 sobre 16.104 posiciones). Es, por tanto, un recurso útil para quienes trabajan con tt-metal, tt-forge o tt-transformers y necesitan un checkpoint listo para producción en ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), pesos cuantizados a BFP para Tensix |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no especificada en la informacion proporcionada para esta cuantizacion (el base Qwen2.5-14B-Instruct soporta 32.768 tokens nativos) |
| Tipos de cuantizacion | BFP8 (`bfp8/`: atencion y MLP en bfloat8_b, resto bf16); BFP4 (`bfp4/`: gate y up del MLP en bfloat4_b, atencion y down del MLP en bfloat8_b, resto bf16) |
| Idiomas soportados | en (segun la model card); el base Qwen2.5 es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json`, `model.safetensors.index.json` y scripts `pack_tensix.py` / `verify_grid.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Qwen2.5, con atención de múltiples cabezas con RoPE, normalización RMSNorm y capas MLP con activación SwiGLU. El entrenamiento original de Qwen2.5-14B-Instruct incluye preentrenamiento sobre un corpus multilingüe de varios billones de tokens y un posterior ajuste supervisado más optimización por preferencias (DPO), según la documentación pública del Qwen Team. Esta ficha no aporta datos nuevos de entrenamiento: la cuantización de Xylolabs no reentrena el modelo.

La innovación técnica de esta publicación es el pipeline de cuantización BFP para Tensix. Se emplean formatos block floating point (`bfloat8_b` y `bfloat4_b`) que comparten exponente por bloque, lo que encaja con la unidad de cómputo Tensix. El autor documenta la divergencia KL frente a bf16 sobre 16.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,00248 para BFP8 y 0,10044 para BFP4. Además, el repositorio incluye scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) que permiten comprobar la ida y vuelta de los pesos empaquetados contra los tensores originales. La ejecución en hardware requiere tt-metal v0.81.1 y `--use_hf_rope`, con configuraciones de precisión (`precision_cfg`, `fidelity_cfg`) ajustables por capa.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del base Qwen2.5-14B-Instruct.
- Generación de código y matemáticas (capacidades del base; no se aportan benchmarks específicos en esta ficha).
- Soporte de tool calling y function calling (capacidad del base Qwen2.5-Instruct).
- Razonamiento multi-paso y uso en pipelines de agentes (capacidad del base).
- Capacidades multilingües del base; la model card de esta cuantización declara únicamente `en`.
- No se documentan capacidades de visión ni audio en esta publicación.
- No se menciona un modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Despliegue en NPUs Tenstorrent: cargar la carpeta `bfp8/` en tt-metal y ejecutar `simple_text_demo.py` para servir generación de texto en hardware Tensix, aprovechando el empaquetado BFP nativo y evitando conversiones en tiempo de ejecución.
- Inferencia de bajo consumo en edge con aceleradores Tenstorrent: usar `bfp4/` (13,756 GB empaquetados) cuando la capacidad de DRAM del dispositivo es limitada, aceptando una divergencia KL mayor (0,10044) frente a bf16.
- Evaluación de fidelidad de cuantización: comparar las salidas de `bfp4/` y `bfp8/` con la referencia bf16 sobre un conjunto propio de prompts para decidir qué formato cumple los requisitos de calidad de una aplicación concreta.
- Integración en pipelines de CI con verificación de pesos: ejecutar `pack_tensix.py` y `verify_grid.py` (con `--device` para ida y vuelta) como paso de validación antes de desplegar un checkpoint empaquetado.
- Prototipado de asistentes conversacionales multi-turno: el base Qwen2.5-14B-Instruct soporta plantillas de chat y contexto largo; esta cuantización permite probar dichos flujos directamente sobre Tensix.
- Generación de código asistida en entornos con hardware Tenstorrent: aprovechar las capacidades del base para autocompletado y explicación de código, sirviendo el modelo desde tt-transformers con `--use_hf_rope`.
- Investigación en formatos block floating point: usar los metadatos `quant4.json` y las configuraciones de precisión por capa (`precision_cfg`, `fidelity_cfg`) como base para estudiar el impacto de distintos formatos en la calidad de salida.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El único dato cuantitativo disponible es la divergencia KL frente a bf16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 | Posiciones evaluadas |
|---|---|---|---|
| BFP4 (`bfp4/`) | 13,756 | 0,10044 | 16.104 (WikiText-2 test + Wikipedia coreano) |
| BFP8 (`bfp8/`) | 17,154 | 0,00248 | 16.104 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks de tareas en la informacion disponible. El autor remite a `BENCHMARKS.md` para la comparación completa con otros formatos.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix; la ejecución requiere tt-metal v0.81.1 y el flag `--use_hf_rope` en tt-transformers.
- Tamano de pesos empaquetados: 17,154 GB para BFP8 y 13,756 GB para BFP4; el repositorio completo ocupa 56,0 GB (incluye ambas carpetas y artefactos).
- VRAM/DRAM estimada: no disponible de forma explícita; el tamaño empaquetado da una cota inferior para la memoria del dispositivo.
- GPU: la model card muestra también un ejemplo de carga con `transformers` y `device_map="auto"` en bfloat16, pero no se especifican GPUs recomendadas ni cifras de VRAM para ese modo.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; un modelo de 14B en bf16 requiere del orden de 28 GB, lo que excede GPUs de consumo típicas, pero el autor no lo documenta para esta cuantización.
- Opciones de despliegue: tt-metal / tt-transformers (principal), y `transformers` con `AutoModelForCausalLM` para carga en bfloat16.
- Latencia y throughput: no disponibles en la información proporcionada; el autor remite a una prueba de rendimiento batch-1 en tt-transformers sin publicar cifras en la card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8 | 14,77B | no disponible en esta ficha | BFP8/BFP4 para Tensix | Apache 2.0 | Hugging Face (168 descargas) |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 32.768 tokens nativos (extensible) | bf16, uso general | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 14,77B | dependen del base | GPU/CPU de propósito general | Apache 2.0 | Hugging Face |

La comparación con alternativas específicas para Tensix no está disponible en la información proporcionada. Frente al base en bf16, la diferencia medible es la divergencia KL documentada y el tamaño empaquetado; frente a cuantizaciones para GPU, el público objetivo es distinto (NPU Tenstorrent frente a CUDA).

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: KL media de 0,00248 (BFP8) y 0,10044 (BFP4) frente a bf16; el formato BFP4 es notablemente menos fiel y debe validarse en la tarea concreta.
- La model card declara únicamente inglés (`en`), aunque el base es multilingüe; el soporte de otros idiomas en esta cuantización no está garantizado ni documentado.
- La evaluación de KL se realizó sobre texto en inglés y coreano; no cubre código, matemáticas ni otros dominios.
- El despliegue en Tensix exige versiones concretas (tt-metal v0.81.1) y flags específicos (`--use_hf_rope`); incompatibilidades de versión pueden impedir la carga.
- La carga vía `transformers` en bfloat16 no aprovecha el empaquetado BFP y requiere memoria muy superior a la del formato empaquetado.
- Riesgo de alucinación y sesgos heredados del base Qwen2.5-14B-Instruct; no se documentan mitigaciones adicionales en esta publicación.
- Licencia Apache 2.0, que permite uso comercial; deben respetarse las condiciones de atribución del base y las notas de cambios recogidas en `NOTICE`.
- El repositorio tiene un volumen de descargas reducido (168) y no consta validación independiente de los resultados de KL publicados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
