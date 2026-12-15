# Xylolabs/AREX-2-Tensix-BFP4

## Resumen

AREX-2-Tensix-BFP4 es una cuantización en bloque de punto flotante (block floating point, BFP) del modelo multimodal BAAI/AREX-2, un fine-tune orientado a agentes desarrollado por el Beijing Academy of Artificial Intelligence (BAAI) a partir de Qwen/Qwen3.8-27B. La versión publicada por Xylolabs adapta los pesos para su ejecución en aceleradores Tenstorrent Tensix (arquitecturas Blackhole y Wormhole) mediante las pilas tt-metal, tt-nn y tt-forge.

El repositorio empaqueta los pesos en formatos propietarios de Tensix: `bfloat4_b` para atención, DeltaNet y MLP, y `bfloat8_b` para la cabeza del modelo (LM head), mientras que el resto de tensores permanecen en bf16. La carpeta `bfp4/` ocupa 17,596 GB empaquetados y la variante `bfp8/` 30,963 GB, lo que permite desplegar un modelo de aproximadamente 27.000 millones de parámetros en hardware NPU con memoria limitada.

Su relevancia radica en que demuestra una cuantización agresiva a 4 bits con una degradación medida (KL media de 0,03640 frente a BF16 sobre 16.240 posiciones de texto en inglés y coreano) y ofrece un pipeline reproducible de empaquetado, verificación y ejecución sobre TT-QuietBox 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas DeltaNet (atención lineal) y atención estándar; multimodal image-text-to-text |
| Parametros totales | No disponible de forma verificada (modelo base derivado de Qwen3.8-27B, ~27B según el autor) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atención, DeltaNet, MLP) y `bfloat8_b` (LM head); resto en bf16 |
| Idiomas soportados | No disponible (evaluación KL sobre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp4/` y `bfp8/` con scripts `pack_tensix.py` y `verify_grid.py` |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 es un fine-tune de Qwen/Qwen3.8-27B orientado a tareas de agente, con arquitectura híbrida que combina capas DeltaNet (atención lineal de estado recurrente) con capas de atención estándar, además de una torre de visión para entradas image-text-to-text. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución de Xylolabs es exclusivamente de cuantización: aplica block floating point con bloques `bfloat4_b` y `bfloat8_b` sobre los módulos de atención, DeltaNet y MLP, manteniendo el resto en bf16. El proceso incluye scripts de empaquetado (`pack_tensix.py`, con opción `--device` para verificar el round-trip por DRAM del dispositivo) y de verificación (`verify_grid.py`). La fidelidad se mide con divergencia KL frente a BF16 sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, tanto en texto plano como con plantilla de chat.

## Capacidades

- Generación de texto y razonamiento multi-turno heredados del modelo base Qwen3.8-27B.
- Procesamiento multimodal image-text-to-text (torre de visión presente en los pesos, aunque no ejecutable en dispositivo Tensix según la model card).
- Capacidades de agente y razonamiento multi-paso, al ser AREX-2 un fine-tune específico para agentes.
- Soporte de tool calling / function calling inherente al modelo base (no detallado explícitamente en la model card).
- Capacidades multilingües: la evaluación KL cubre inglés y coreano; el resto de idiomas no está documentado.
- Ejecución en NPU Tenstorrent Tensix mediante tt-metal v0.81.1 y TT-NN 0.83.0.

## Casos de uso

- Inferencia de agentes en NPU Tenstorrent: desplegar un modelo de ~27B con capacidades de agente en TT-QuietBox 2 (Blackhole p300c) consumiendo 67 W en decodificación, útil en entornos con restricciones energéticas.
- Servicio de chat de texto en producción sobre hardware Tensix: con prefill de 1.165 tok/s para pp512 y decodificación de 8,7 tok/s (tg128), adecuado para cargas interactivas de baja concurrencia (batch 1).
- Evaluación de cuantización BFP4: usar la carpeta `bfp4/` (17,596 GB) como referencia reproducible para estudiar el impacto de 4 bits en block floating point frente a BF16 (KL 0,03640).
- Investigación en arquitecturas híbridas DeltaNet: aprovechar los pesos cuantizados para experimentar con atención lineal en hardware especializado sin requerir GPUs de gran memoria.
- Prototipado de pipelines multimodales en el host: aunque la torre de visión no corre en el dispositivo, los pesos permiten validar flujos image-text-to-text en transformers antes de portar la visión a Tensix.
- Benchmarking de herramientas Tensix: emplear `tensix-runner` y los scripts de empaquetado para medir throughput, latencia de primer token (439,5 ms con prompt de 512 tokens) y consumo en Blackhole.
- Integración en flujos de CI para validación de cuantizaciones: `verify_grid.py` y el round-trip por DRAM permiten comprobar la integridad de los pesos empaquetados de forma automatizada.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decodificación trazada sin MTP, tensix-runner `70287df`, TT-NN 0.83.0):

| Metrica | Xylolabs BFP8 (`bfp8/`) |
|---|---|
| Prefill pp512 (tok/s) | 1.165 |
| Primer token, prompt de 512 tokens (ms) | 439,5 |
| Decode tg128 (tok/s) | 8,7 |
| Decode a profundidad 4096 (tok/s) | 8,6 |
| Potencia en decode (W) | 67,0 |

Fidelidad de cuantización (KL media frente a BF16 sobre 16.240 posiciones de inglés y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 (`bfp4/`) | Atención, DeltaNet y MLP en bfloat4_b; LM head en bfloat8_b; resto bf16 | 17,596 | 0,03640 |
| Xylolabs BFP8 (`bfp8/`) | Atención, DeltaNet y MLP en bfloat8_b; resto bf16 | 30,963 | 0,00082 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que la salida greedy-32 coincide con transformers.

## Requisitos de hardware

- VRAM/NPU: la carpeta `bfp4/` ocupa 17,596 GB empaquetados y `bfp8/` 30,963 GB; el repo completo mide 106,0 GB.
- GPU recomendadas: no aplica; el modelo está orientado a NPUs Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2). No se documenta ejecución en GPU NVIDIA o AMD.
- Consumer GPU: no disponible; no hay datos de ejecución en GPUs de consumo.
- Despliegue: tt-metal v0.81.1 (demo `models/demos/qwen38_27b_qb2/demo/text_demo.py`), TT-NN 0.83.0, tensix-runner, scripts `pack_tensix.py` y `verify_grid.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 de 1.165 tok/s, primer token en 439,5 ms con prompt de 512 tokens, decode de 8,7 tok/s (tg128) y 8,6 tok/s a profundidad 4096, con 67,0 W en decode.
- Limitación de dispositivo: solo prompts de texto; la torre de visión no se ejecuta en el dispositivo todavía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-Tensix-BFP4 | ~27B (no verificado) | No disponible | BFP4/BFP8 | Apache 2.0 | Tenstorrent Tensix |
| BAAI/AREX-2 (base) | ~27B (según autor) | No disponible | BF16 | Apache 2.0 | GPU/NPU genéricos |
| Qwen/Qwen3.8-27B (origen) | ~27B (según autor) | No disponible | BF16 | No disponible en la información | GPU/NPU genéricos |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no funciona en el dispositivo Tensix; solo se admiten prompts de texto en la ejecución documentada.
- La cuantización BFP4 introduce una divergencia KL media de 0,03640 frente a BF16, mayor que la de BFP8 (0,00082); puede afectar a tareas sensibles a precisión.
- No hay datos publicados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento real en tareas no está verificado.
- Los idiomas soportados no están documentados; la evaluación de fidelidad solo cubre inglés y coreano.
- La longitud de contexto no está especificada.
- El número de parámetros no está verificado; la model card lo infiere del modelo base Qwen3.8-27B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los cambios respecto al base están listados en `NOTICE` y deben respetarse.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El despliegue requiere una versión concreta de tt-metal (v0.81.1) y TT-NN (0.83.0); cambios de versión pueden romper la compatibilidad.
- Riesgo de alucinación y sesgos heredados del modelo base no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tensix-BFP4
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Benchmarks detallados: ./BENCHMARKS.md (referenciado en la model card)
