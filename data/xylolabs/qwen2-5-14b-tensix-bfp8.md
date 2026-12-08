# Xylolabs/Qwen2.5-14B-Tensix-BFP8

## Resumen

Qwen2.5-14B-Tensix-BFP8 es una cuantización del modelo base Qwen2.5-14B de Alibaba Qwen, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs) mediante el stack tt-metal/ttnn. La desarrolla Xylolabs, que aplica un esquema de cuantización en coma flotante por bloques (block floating point, BFP) orientado a los formatos nativos del hardware Tensix: bfloat8_b y bfloat4_b. El resultado son pesos empaquetados (packed) que pueden cargarse directamente en la NPU sin conversiones adicionales en tiempo de ejecución.

El modelo conserva la arquitectura del Qwen2.5-14B original (transformer denso de 14.770.033.664 parámetros) y mantiene sus capacidades de generación de texto, aunque al tratarse de la versión preentrenada no está ajustado por instrucciones. La variante BFP8 cuantiza atención y MLP a bfloat8_b manteniendo el resto en bf16, con un tamaño empaquetado de 17,154 GB y una divergencia media KL de 0,00178 frente a BF16 medida sobre 8.184 posiciones de texto en inglés y coreano.

Su relevancia radica en que demuestra un flujo de cuantización hardware-aware para NPUs Tenstorrent, un ecosistema emergente alternativo a GPU, y publica tanto los pesos como las herramientas de empaquetado y verificación (pack_tensix.py, verify_grid.py) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizado en BFP para Tensix |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen2.5-14B base) |
| Tipos de cuantizacion | BFP8 (atención y MLP en bfloat8_b, resto bf16); BFP4 (MLP gate/up en bfloat4_b, atención y MLP down en bfloat8_b, resto bf16) |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix, con quant4.json e index de shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B, un transformer denso decoder-only de la familia Qwen2.5 presentada por el equipo Qwen en septiembre de 2024. Sobre ese checkpoint, Xylolabs aplica un proceso de cuantización post-entrenamiento en coma flotante por bloques (block floating point) que comparte exponente por bloque de valores, un formato que el hardware Tensix procesa de forma nativa. En la carpeta `bfp8/`, las capas de atención y MLP se almacenan en bfloat8_b y el resto de pesos permanece en bf16; en `bfp4/`, las proyecciones gate y up del MLP usan bfloat4_b, atención y down_proj usan bfloat8_b, y el resto queda en bf16.

No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset de cuantización (calibración). La model card sí reporta la fidelidad de la cuantización mediante divergencia KL frente a BF16 sobre 8.184 posiciones de WikiText-2 (inglés) y Wikipedia en coreano: 0,00178 para BFP8 y 0,08835 para BFP4. El repositorio incluye scripts para empaquetar matrices en el formato Tensix (`pack_tensix.py`) y verificar la rejilla empaquetada (`verify_grid.py`), con opción de round-trip contra dispositivo mediante `--device`.

## Capacidades

- Generación de texto autoregresiva (modelo preentrenado, no ajustado por instrucciones).
- Continuación de texto y modelado de lenguaje en inglés.
- Razonamiento y conocimiento general heredados del Qwen2.5-14B base (no verificados en esta ficha).
- Ejecución nativa sobre NPUs Tenstorrent Tensix mediante ttnn/tt-metal.
- Empaquetado y verificación de pesos en formatos bfloat8_b y bfloat4_b.
- No se declara soporte de tool calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües: la model card declara únicamente inglés, aunque la evaluación KL incluye texto coreano.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta `bfp8/` en una NPU Tensix para servir generación de texto sin depender de GPU, aprovechando los formatos nativos bfloat8_b.
- Investigación en cuantización hardware-aware: usar los scripts `pack_tensix.py` y `verify_grid.py` para reproducir el empaquetado y medir la fidelidad (KL) de distintos esquemas BFP.
- Prototipado de inferencia de bajo coste energético: emplear la variante BFP4 (13,756 GB empaquetados) en entornos con restricciones de memoria de la NPU, aceptando la mayor divergencia KL (0,08835).
- Generación de texto por continuación en pipelines de NLP: tareas de completado, resumen extractivo o generación de borradores donde no se requiere un modelo ajustado por instrucciones.
- Evaluación comparativa de backends: contrastar latencia y fidelidad de BFP8 frente a BF16 en el mismo hardware Tensix para decidir el formato de producción.
- Base para fine-tuning posterior: partir del checkpoint cuantizado o del original para adaptaciones específicas de dominio antes de volver a empaquetar.

## Benchmarks y rendimiento

La información proporcionada incluye métricas de fidelidad de cuantización (divergencia KL frente a BF16), no benchmarks de tareas estándar como MMLU o HumanEval.

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP gate/up bfloat4_b; atención y MLP down bfloat8_b; resto bf16 | 13,756 | 0,08835 |
| Xylolabs BFP8 | Atención y MLP bfloat8_b; resto bf16 | 17,154 | 0,00178 |

La KL se calcula sobre 8.184 posiciones de inglés (WikiText-2 test) y coreano (Wikipedia). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (no GPU). El modelo está empaquetado para tt-metal/ttnn.
- VRAM equivalente: no aplica; se requiere memoria DRAM de la NPU. Tamaño empaquetado de 17,154 GB (BFP8) y 13,756 GB (BFP4).
- GPU: no es el destino previsto; la carga vía transformers con `dtype="bfloat16"` y `device_map="auto"` es posible para inspección, pero requiere memoria suficiente para los pesos en bf16.
- Despliegue: ttnn (`ttnn.open_device`, `ttnn.as_tensor` con `ttnn.bfloat8_b`/`ttnn.bfloat4_b`), scripts `pack_tensix.py` y `verify_grid.py`; carga estándar vía transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen2.5-14B-Tensix-BFP8 (este) | 14,77 B | no disponible | BFP8 / BFP4 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-14B (base) | 14,77 B | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones de Qwen2.5-14B (GPTQ/AWQ/GGUF) | 14,77 B | no disponible | 4-8 bits | Apache 2.0 | GPU/CPU |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo preentrenado: no está ajustado por instrucciones; no debe usarse directamente como asistente conversacional sin fine-tuning.
- Idioma declarado únicamente inglés; el rendimiento en otros idiomas no está garantizado.
- La variante BFP4 presenta una divergencia KL notablemente mayor (0,08835) que BFP8 (0,00178); puede degradar la calidad en producción.
- Dependencia de hardware Tenstorrent Tensix y del stack tt-metal/ttnn; no es portable directamente a GPU sin reconversión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de seguridad o sesgo.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene revisar el fichero NOTICE por los cambios respecto al modelo base.
- No se documentan en la información disponible la longitud de contexto efectiva ni el dataset de calibración.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
