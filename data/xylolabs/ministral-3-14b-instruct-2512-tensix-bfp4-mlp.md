# Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es una cuantización del modelo Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El desarrollo corre a cargo de Xylolabs, que publica los pesos en formato block floating point (bfloat4_b y bfloat8_b) junto con las herramientas de empaquetado y verificación necesarias para desplegarlos en hardware Tensix mediante tt-metal y TTNN.

El modelo conserva la torre de texto del Ministral original (13.506 millones de parámetros), pero elimina la torre de visión y su proyector, por lo que se trata de un modelo exclusivamente de generación de texto. La cuantización se aplica de forma selectiva: en la variante BFP4 los módulos MLP usan bfloat4_b y la atención bfloat8_b, mientras que el resto de pesos permanece en bf16. Esto reduce el tamaño empaquetado a 10,576 GB, frente a los 15,609 GB de la variante BFP8.

La relevancia del modelo radica en que permite ejecutar un LLM de 14B en NPUs de Tenstorrent con una degradación de calidad controlada: la divergencia KL media respecto a BF16 es de 0,01849 en BFP4 y 0,00046 en BFP8, medidas sobre 12.104 posiciones de texto en inglés y coreano. Es un artefacto de despliegue para infraestructura Tensix, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral), pesos en block floating point para Tensix |
| Parametros totales | 13.506.073.600 (~13,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion y MLP segun variante), bf16 para el resto |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (block floating point empaquetado para TTNN) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Ministral-3-14B-Instruct-2512 de Mistral AI, un transformer decoder-only de aproximadamente 13,5 mil millones de parámetros. Xylolabs no reentrena el modelo: parte de los pesos BF16 publicados por Mistral y aplica una cuantización post-entrenamiento basada en block floating point, con un esquema de calibración tipo GPTQ (el repositorio de código se denomina tensix-bfp-gptq). La torre de visión y su proyector se excluyen del export, de modo que solo se conserva el stack de texto.

La cuantización es granular por módulo: en la carpeta text-bfp4 los pesos de MLP (ff1_3 y ff2) se almacenan en bfloat4_b, mientras que la atención (wqkv, wo) y la caché KV usan bfloat8_b; el resto de tensores permanece en bf16. En text-bfp8 tanto atención como MLP usan bfloat8_b. Los pesos se empaquetan en layout TILE y memoria DRAM de TTNN, y el repositorio incluye scripts (pack_tensix.py, verify_grid.py) para empaquetar y verificar el round-trip de los valores. El despliegue requiere tt-metal v0.81.1 y la opción --use_hf_rope en tt-transformers. No se dispone de información sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional e instructiva en 11 idiomas (inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe).
- Razonamiento y respuesta a instrucciones heredados del modelo base Ministral-3-14B-Instruct.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas de forma independiente en esta cuantización).
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN y tt-metal.
- Compatibilidad con transformers para inferencia en GPU convencional usando los pesos empaquetados.
- No incluye visión: la torre visual y el proyector han sido eliminados del export.
- Soporte de tool calling y agentes: no disponible en la información proporcionada para esta cuantización concreta.

## Casos de uso

- Despliegue en clústeres de NPUs Tenstorrent: el modelo está pensado para ejecutarse en Wormhole o Blackhole con tt-metal v0.81.1, aprovechando el formato bfloat4_b para reducir el espacio en DRAM y aumentar la densidad de modelos por tarjeta.
- Inferencia de texto en producción con presupuesto de memoria ajustado: la variante BFP4 ocupa 10,576 GB empaquetados, lo que permite alojar el modelo en configuraciones de memoria más reducidas que la versión BF16.
- Asistentes multilingües: al cubrir 11 idiomas, puede emplearse en atención al cliente o soporte interno en entornos europeos y asiáticos sin necesidad de modelos separados por idioma.
- Generación de documentación técnica y resúmenes: el modelo hereda la capacidad instructiva de Ministral, adecuada para tareas de redacción y síntesis en pipelines internos.
- Evaluación comparativa de cuantizaciones: los scripts de verificación y las métricas KL publicadas permiten a los equipos de infraestructura medir la degradación de BFP4 frente a BFP8 y BF16 antes de adoptar una variante.
- Investigación en formatos block floating point: sirve como referencia práctica para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad de un LLM de 14B.
- Prototipado en hardware no-NVIDIA: equipos que trabajan con aceleradores Tenstorrent pueden validar flujos de inferencia sin depender de CUDA.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| text-BFP4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 10,576 | 0,01849 |
| text-BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 15,609 | 0,00046 |

La métrica KL se calcula sobre 12.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 10,576 GB para la variante BFP4 y 15,609 GB para BFP8 (tamaños empaquetados). En GPU convencional con transformers se cargan en bfloat16, por lo que el requisito real de memoria es mayor.
- Hardware objetivo: NPUs Tenstorrent Tensix Wormhole y Blackhole, con tt-metal v0.81.1.
- GPU convencionales: no se especifican modelos recomendados; el repo indica device_map="auto" con dtype bfloat16, lo que en la práctica requiere GPUs de 24 GB o más para los pesos en bf16.
- Cabe en GPU de consumo: no confirmado en la información disponible; la variante BFP4 empaquetada podría caber en GPUs de 16 GB, pero el flujo documentado para GPU usa bf16.
- Opciones de despliegue: TTNN/tt-metal (objetivo principal), tt-transformers, transformers con AutoModelForCausalLM. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El repo incluye un test de rendimiento (simple_text_demo.py -k "performance and batch-1") pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs Ministral-3-14B Tensix BFP4 (este) | ~13,5B | no disponible | Apache 2.0 | Hugging Face, 210 descargas | Cuantizado para Tensix, sin vision |
| Xylolabs Ministral-3-14B Tensix BFP8 | ~13,5B | no disponible | Apache 2.0 | Hugging Face | Misma base, mayor precision (KL 0,00046), 15,6 GB |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | ~13,5B | no disponible | Apache 2.0 | Hugging Face | Modelo base en bf16, incluye vision |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,01849 frente a BF16; en tareas sensibles a la precisión puede degradar la calidad respecto al modelo original.
- El modelo no incluye capacidades de visión: la torre visual y el proyector fueron eliminados del export.
- El despliegue óptimo requiere hardware Tenstorrent y la versión exacta de tt-metal (v0.81.1); no es un artefacto plug-and-play en CUDA.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de esta cuantización.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la model card del modelo base añade la restricción de no usar el modelo de forma que infrinja derechos de terceros, incluidos derechos de propiedad intelectual.
- El límite de calidad declarado (KL media ≤ 1,5 veces la referencia Q4_K_M) se midió solo sobre inglés y coreano; el comportamiento en los otros nueve idiomas no está verificado.
- No se han publicado cifras de latencia ni throughput, lo que dificulta planificar capacidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
- Licencia: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix/blob/main/LICENSE
