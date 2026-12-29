# Rajdeepghanti/SmolLM3-3B

## Resumen

SmolLM3-3B en formato LiteRT-LM es una conversión cuantizada del modelo SmolLM3-3B de HuggingFaceTB, empaquetada en el formato `.litertlm` de Google para inferencia on-device con el runtime LiteRT-LM (el motor detrás de los modelos oficiales `litert-community/*`). El repositorio lo publica Rajdeepghanti como redistribución del material de `litert-community/SmolLM3-3B`, orientada a ejecución en móviles Android, iPhone, Mac y PC con GPU, sin necesidad de servidores.

El modelo original SmolLM3-3B es un decoder de 3.000 millones de parámetros, completamente abierto (Apache-2.0), con atención GQA, esquema de atención NoPE, soporte multilingüe y entrenamiento para contexto largo. La conversión ofrecida reduce el tamaño a ~2 GB con cuantización int4 por bloques o ~3,1 GB en int8, lo que permite desplegarlo en hardware de consumo y dispositivos de borde.

Su relevancia actual radica en que demuestra que un modelo de 3B con capacidad de razonamiento puede ejecutarse localmente con latencias de decodificación de 24 tok/s en un Galaxy S26 y 132 tok/s en un Mac Studio M4 Max, con delegación completa de operaciones a la GPU. El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 2026-12-29.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA y esquema de atención NoPE (según model card del modelo base) |
| Parámetros totales | 3.000 millones (modelo base SmolLM3-3B) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | 4096 tokens (KV cache configurada en los archivos cuantizados); el modelo base soporta contexto largo |
| Tipos de cuantización | int4 blockwise (bloque 32) + OCTAV con clipping óptimo, simétrico, embedding INT8; también disponible int8 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B emplea una arquitectura transformer decoder con Grouped-Query Attention (GQA) y un esquema de atención NoPE (No Positional Embedding), diseñado para generalización en contexto largo. La conversión a LiteRT-LM mantiene la arquitectura y los pesos en formato cuantizado: las versiones int4 usan cuantización por bloques de tamaño 32 con clipping óptimo OCTAV y embeddings en INT8, mientras que la versión `.litertlm` de 3,13 GB mantiene pesos int8.

La model card del repositorio describe una reescritura del grafo GPU realizada el 2026-10-06 que no modifica los pesos: sustituye operaciones `DYNAMIC_UPDATE_SLICE` por un composite `odml.cache_update` por capa, usa `odml.runtime_bmm` para los productos de atención y añade una firma de prefill de 16 tokens que comparte los buffers de peso. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto en modo decoder autorregresivo.
- Razonamiento de propósito general (el modelo base se describe como "small reasoner").
- Capacidades multilingües (según la model card del modelo base), aunque los idiomas concretos no se detallan.
- Ejecución on-device con delegación completa de operaciones a GPU en Android, iPhone, Mac y PC.
- Compatibilidad con prompts largos mediante el archivo `SmolLM3-3B_q4_block32_ekv4096_long_prompt_fix.litertlm`, que corrige la copia incorrecta de números largos y las repeticiones en prompts superiores a ~2.048 tokens.
- Ejecución en navegador mediante WebGPU a través de la demo de LiteRT-LM.
- No se menciona soporte de tool calling, function calling, agentes ni visión en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Android: el modelo se ejecuta con LiteRT-LM en la GPU del dispositivo (24,4 tok/s en un Galaxy S26), lo que permite chatbots privados sin conexión a internet.
- Generación de texto en Raspberry Pi: el archivo int8 o int4 cabe en una placa de bajo consumo y ejecuta inferencia en CPU, adecuado para prototipos de automatización doméstica.
- Aplicaciones iOS con privacidad estricta: la versión q4 de 2 GB cabe en un iPhone y gestiona conversaciones de hasta 2.048 tokens, útil para asistentes que no envían datos a la nube.
- Procesamiento de documentos extensos en PC con GPU Windows: la variante `long_prompt_fix` maneja prompts de 2.300 a 3.600 tokens con copia correcta de números de 48 dígitos, adecuada para extracción de datos estructurados.
- Desarrollo de plugins de editor de código en local: el modelo de 3B puede generar fragmentos de código y autocompletar sin latencia de red, con 131,8 tok/s de decodificación en Mac Studio M4 Max.
- Demos interactivas en navegador: la demo WebGPU de LiteRT-LM carga el archivo de 3,13 GB y permite probar el modelo directamente en el navegador, útil para validación rápida de casos de uso.
- Inferencia en entornos aislados: al no depender de API externas, el modelo encaja en sistemas con requisitos de soberanía de datos o certificación de cumplimiento.
- Educación e investigación: el peso reducido y la licencia Apache-2.0 facilitan experimentos de fine-tuning y estudio de arquitecturas de inferencia on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). Los únicos datos de rendimiento medidos en dispositivo son:

| Dispositivo | Runtime | Unidad | Decode (tok/s) | Prefill (tok/s) | TTFT | Ops delegadas | Fecha |
|---|---|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | GPU | 24,4 | 382 | 2,72 s | 1509/1509 | 2026-10-05 |
| Mac Studio M4 Max | LiteRT-LM 0.17.1 | GPU | 131,8 | 1481 | 185 ms | 1509/1509 | 2026-10-05 |
| Galaxy S26 (int8) | LiteRT-LM prebuilt-adac974b | GPU | 16,0 | 452 | 2,33 s | 1512/1512 | 2026-10-05 |
| Mac Studio M4 Max (int8) | LiteRT-LM 0.17.1 | GPU | 106,0 | 1641 | 168 ms | 1512/1512 | 2026-10-05 |
| Galaxy S26 (int8) | LiteRT-LM prebuilt-adac974b | CPU | 9,7 | 166 | 6,29 s | no disponible | 2026-10-05 |

En una prueba de copia de un número de 48 dígitos con 9 prompts de 2.300 a 3.600 tokens en un PC Windows con GeForce RTX 5080 Laptop GPU (LiteRT-LM 0.21.0, 2026-12-23), el archivo `long_prompt_fix` acertó los 9; el archivo anterior falló los 9. No se midió velocidad ni se probó en teléfono.

## Requisitos de hardware

- VRAM/almacenamiento: 3,13 GB para el archivo int8 (`SmolLM3-3B.litertlm`); ~2,00 GB para el int4 (`SmolLM3-3B_q4_block32_ekv4096.litertlm`); ~2,01 GB para la variante `long_prompt_fix`.
- GPU recomendadas: GPU integrada de Mac Studio M4 Max (131,8 tok/s con int4), GPU de Galaxy S26 (24,4 tok/s con int4), GPU de Windows PC (validado con GeForce RTX 5080 Laptop GPU). No se mencionan A100 ni H100, ya que el formato está orientado a borde.
- Compatibilidad con GPU de consumo: sí; cabe en móviles, Mac Apple Silicon y PC con GPU de consumo. La inferencia también funciona en CPU (Raspberry Pi, Android).
- Opciones de despliegue: LiteRT-LM (runtime oficial), demo WebGPU en navegador, y `litert-torch` para convertir modelos PyTorch al formato. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 185 ms en Mac Studio M4 Max y 2,72 s en Galaxy S26 (int4); prefill de 1481 tok/s y 382 tok/s respectivamente; decode de 131,8 y 24,4 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B (LiteRT-LM, este repo) | 3B | 4096 (KV cache) | `.litertlm` | Apache-2.0 | Hugging Face, 0 descargas |
| HuggingFaceTB/SmolLM3-3B | 3B | Contexto largo según model card | safetensors/transformers | Apache-2.0 | Hugging Face |
| litert-community/SmolLM3-3B | 3B | 4096 | `.litertlm` | Apache-2.0 | Hugging Face |
| SmolLM3-3B int8 (`SmolLM3-3B.litertlm`) | 3B | 4096 | `.litertlm` | Apache-2.0 | Incluido en el repo |

No se dispone de datos comparativos de rendimiento en benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El archivo `SmolLM3-3B_q4_block32_ekv4096.litertlm` puede copiar números largos de forma incorrecta o caer en repeticiones cuando el prompt supera ~2.048 tokens en GPU con configuración por defecto, sin lanzar error. Para prompts largos debe usarse `SmolLM3-3B_q4_block32_ekv4096_long_prompt_fix.litertlm`.
- El archivo `SmolLM3-3B.litertlm` no fue probado para el problema de prompts largos.
- Los idiomas concretos soportados no están documentados en el repositorio.
- El repositorio tiene 0 descargas y 0 likes; no hay validación comunitaria ni evidencia de uso en producción.
- Es una redistribución de terceros del material de `litert-community/SmolLM3-3B`; conviene verificar que los archivos coinciden con el original antes de usarlos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base puede heredar sesgos y riesgos de alucinación no evaluados en este repositorio.
- El contexto de la KV cache está limitado a 4096 tokens en los archivos cuantizados, aunque el modelo base se entrenó para contexto largo.
- Las mediciones de rendimiento proceden de scripts externos (edge-compat) y no de un benchmark estándar; no se reportan métricas de calidad (MMLU, HumanEval, GSM8K).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rajdeepghanti/SmolLM3-3B
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio oficial de conversión: https://huggingface.co/litert-community/SmolLM3-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo WebGPU: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/SmolLM3-3B
- Tarjeta edge-compat (smollm3-3b): https://github.com/john-rocky/edge-compat/blob/main/cards/smollm3-3b/CARD.md
- Tarjeta edge-compat (smollm3-3b-int8): https://github.com/john-rocky/edge-compat/blob/main/cards/smollm3-3b-int8/CARD.md
- Benchmark Android (tinyhybridnet): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
