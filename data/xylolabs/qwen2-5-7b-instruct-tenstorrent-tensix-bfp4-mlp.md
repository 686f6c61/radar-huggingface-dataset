# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP es una versión cuantizada del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). El modelo conserva la arquitectura transformer decoder-only del original (7.615.616.512 parámetros) pero sustituye parte de los pesos por formatos de bloque de coma flotante (block floating point, BFP) propios del hardware Tensix: bfloat4_b para las capas MLP y bfloat8_b para la atención, manteniendo el resto en bf16.

La relevancia de esta ficha radica en que no se trata de una cuantización genérica (GPTQ, AWQ o GGUF) sino de un empaquetado específico para el formato de tiles de Tensix, con scripts de verificación incluidos (`pack_tensix.py`, `verify_grid.py`). Esto permite desplegar un modelo de 7B en un presupuesto de memoria de 6,26 GB empaquetados en la variante BFP4, con una divergencia media de KL de 0,0470 frente a bf16 sobre 16.104 posiciones de texto en inglés y coreano.

El modelo base Qwen2.5-7B-Instruct es un transformer denso con ventana de contexto de 32.768 tokens, entrenado por el equipo Qwen y publicado bajo licencia Apache 2.0. Esta variante hereda las capacidades del original (generación de texto, razonamiento, código, tool calling, multilingüismo) pero está pensada exclusivamente para el stack de Tenstorrent (tt-metal, ttnn, tt-forge), no para GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), cuantizado en formatos block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16) y BFP8 (atención y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | Inglés (declarado en la model card); el modelo base soporta además chino y otros idiomas, no verificado en esta variante |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` e índice de shards); no se distribuye GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del Qwen2.5-7B-Instruct original. No se ha reentrenado ni ajustado con RLHF adicional: los pesos provienen del checkpoint oficial de Qwen y se han transformado mediante el pipeline `tensix-bfp-gptq` de Xylolabs. La arquitectura subyacente es un transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm y activación SwiGLU en las capas MLP, tal como corresponde a la familia Qwen2.5.

La innovación técnica reside en el formato de cuantización: en lugar de escalas por tensor o por canal, se emplea block floating point con bloques de 16 o 32 elementos (según el formato bfloat4_b/bfloat8_b de Tensix), lo que alinea los pesos con el diseño de tiles de la NPU. La variante BFP4 mantiene las proyecciones MLP en 4 bits con escala compartida por bloque y la atención en 8 bits, mientras que BFP8 sube ambas a 8 bits. El repo incluye scripts de empaquetado y verificación que comprueban la ida y vuelta de los tensores contra el formato nativo de ttnn. No se dispone de información sobre la composición exacta del dataset de calibración más allá de las 16.104 posiciones de WikiText-2 y Wikipedia en coreano usadas para medir la divergencia KL.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat propia de Qwen2.5 (`apply_chat_template`).
- Razonamiento y resolución de problemas de matemáticas y lógica de nivel medio, heredado del modelo base.
- Generación y explicación de código en múltiples lenguajes, con soporte de tool calling y function calling en el formato de Qwen2.5.
- Capacidades multilingües del modelo base (inglés, chino y otros), aunque la model card solo declara inglés para esta variante.
- Ejecución sobre hardware Tenstorrent Tensix mediante ttnn, tt-metal y tt-forge, con soporte de torch.compile con backend "tt".
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode); esas capacidades no forman parte de Qwen2.5-7B-Instruct.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Permite ejecutar un modelo de 7B en una NPU Tensix con 6,26 GB de pesos empaquetados en BFP4, útil en entornos donde no hay GPU NVIDIA disponibles o se busca eficiencia energética.
- Inferencia de bajo consumo en edge servers con tarjetas Tensix: la variante BFP4 reduce el footprint de memoria un 31 % frente a BFP8 (6,26 GB vs 9,11 GB), lo que facilita colocar el modelo en nodos con DRAM limitada.
- Prototipado de pipelines de cuantización BFP: los scripts `pack_tensix.py` y `verify_grid.py` sirven como referencia para empaquetar otros modelos Qwen en el mismo formato.
- Asistentes conversacionales en inglés: el modelo mantiene la plantilla de chat y el contexto de 32.768 tokens del original, adecuado para atención al cliente con historiales largos.
- Generación de código en entornos de desarrollo sobre Tenstorrent: al conservar tool calling, puede integrarse en asistentes que invocan APIs o ejecutan comandos.
- Investigación en robustez de cuantización: la métrica de KL publicada (0,0470 en BFP4, 0,00158 en BFP8) permite estudiar el impacto de la precisión de bloque en tareas downstream.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Referencia bf16 |
|---|---|---|---|
| Tamano empaquetado (GB) | 6,262 | 9,114 | no disponible en la ficha |
| KL media frente a bf16 | 0,0470 | 0,00158 | 0 (referencia) |
| Posiciones evaluadas | 16.104 (WikiText-2 test + Wikipedia coreano) | 16.104 | 16.104 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La model card remite a `BENCHMARKS.md` para la comparación completa con modelos rivales, pero ese archivo no se ha incluido en la información proporcionada.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,26 GB para BFP4 y 9,11 GB para BFP8 en pesos empaquetados; hay que sumar la caché KV para el contexto (aproximadamente 0,5 GB por cada 8.000 tokens en bf16 para 7B).
- Hardware objetivo: NPUs Tenstorrent Tensix (por ejemplo, Wormhole o Grayskull) con tt-metal v0.81.1 o superior y el plugin `pjrt-plugin-tt==1.4.0`.
- GPU consumer: no es el objetivo del modelo; los pesos están pensados para ttnn, aunque la model card muestra un ejemplo con `transformers` y `device_map="auto"` que podría ejecutarse en GPU, sin garantías de que los formatos BFP se decodifiquen correctamente fuera de Tensix.
- Opciones de despliegue: tt-forge con `torch.compile(backend="tt")`, ttnn directo mediante `ttnn.as_tensor`, y transformers estándar para inspección o conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP | 7,6B | 32.768 | BFP4/BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-7B-Instruct (original) | 7,6B | 32.768 | bf16 | Apache 2.0 | GPU/CPU genéricos |
| Qwen2.5-7B-Instruct-GGUF (comunidad) | 7,6B | 32.768 | Q4_K_M, Q5_K_M, Q8_0 | Apache 2.0 | CPU, GPU consumer vía llama.cpp |
| Qwen2.5-7B-Instruct-AWQ (comunidad) | 7,6B | 32.768 | INT4 AWQ | Apache 2.0 | GPU con vLLM/TGI |

La diferencia clave frente a las alternativas es el soporte nativo de Tensix: las cuantizaciones GGUF y AWQ no se ejecutan en NPUs Tenstorrent, y esta variante no se ejecuta de forma óptima en GPU convencionales.

## Limitaciones y advertencias

- La model card solo declara inglés como idioma soportado, aunque el modelo base es multilingüe; el rendimiento en otros idiomas no está verificado para esta cuantización.
- La divergencia KL de 0,0470 en BFP4 es notablemente superior a la de BFP8 (0,00158); en tareas sensibles a la precisión (código, matemáticas) conviene evaluar BFP8 o el modelo original.
- El modelo está atado al stack de Tenstorrent (tt-metal v0.81.1, plugin pjrt 1.4.0); cambios de versión pueden romper la compatibilidad de los formatos BFP.
- No se han publicado evaluaciones de sesgo, alucinación ni seguridad para esta variante; se heredan los riesgos del Qwen2.5-7B-Instruct original.
- El repo pesa 28,3 GB porque incluye ambos formatos (BFP4 y BFP8) más los pesos bf16 residuales; la descarga selectiva por carpeta es obligatoria para no duplicar espacio.
- La licencia Apache 2.0 permite uso comercial, pero el NOTICE debe conservarse según los términos del autor.
- No hay garantía de que los tensores BFP se decodifiquen correctamente al cargarlos con transformers en GPU; el ejemplo de la model card usa `dtype="bfloat16"`, lo que puede implicar una de-cuantización parcial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- BENCHMARKS.md (referenciado en la model card, no incluido en la información): https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
