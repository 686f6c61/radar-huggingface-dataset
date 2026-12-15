# Xylolabs/gemma-4-12B-Tensix-BFP4

## Resumen

Xylolabs/gemma-4-12B-Tensix-BFP4 es una cuantización en bloque de punto flotante (block floating point, BFP) del modelo google/gemma-4-12B, preparada por Xylolabs específicamente para los NPU Tensix de Tenstorrent. El repositorio incluye dos variantes empaquetadas en tiles Tensix: una en bfloat4_b (BFP4) de 10,297 GB y otra en bfloat8_b (BFP8) de 15,746 GB, donde atención y MLP se cuantizan en bloque y el resto de capas permanece en bf16. El objetivo es ejecutar un modelo de 12B parámetros en hardware Tenstorrent (Blackhole, TT-QuietBox 2) con una degradación de calidad medida y acotada.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue para una plataforma de aceleración alternativa a GPU. El pipeline declarado es any-to-any, heredado del modelo base, aunque la model card advierte de que el vision tower todavía no se ejecuta en el dispositivo. El formato de pesos no es safetensors estándar ni GGUF, sino tiles Tensix empaquetados (tensix_pack.json, quant4.json) que requieren tensix-runner o tensix-bfp-gptq para cargarse o desempaquetarse a BF16.

La licencia declarada es Apache 2.0, coherente con la del modelo base según la propia model card. El repositorio ocupa 21,9 GB y tiene 113 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base google/gemma-4-12B; cuantización block floating point (BFP) para Tensix NPU |
| Parametros totales | 12B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atención y MLP; bfloat8_b (BFP8) en atención y MLP; resto de capas en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); desempaquetable a BF16; no safetensors estándar ni GGUF |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: cuantiza los pesos de google/gemma-4-12B mediante una técnica de block floating point orientada a la unidad de cómputo Tensix de Tenstorrent. En concreto, las capas de atención y MLP se almacenan en bfloat4_b o bfloat8_b, mientras que el resto de las capas se mantiene en bf16. Los pesos se empaquetan en tiles nativos de Tensix, lo que permite cargarlos directamente en el dispositivo mediante tensix-runner sin conversión en tiempo de ejecución.

La cuantización se evalúa por divergencia KL frente a BF16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL media de 1,5 veces la referencia Q4_K_M. La variante BFP4 obtiene una KL media de 0,07334 y la BFP8 de 0,00201, lo que cuantifica la pérdida de fidelidad de cada formato. No se documentan datos de entrenamiento, composición del dataset ni procesos de RLHF/DPO, ya que corresponden al modelo base y no se detallan aquí.

## Capacidades

- Generación de texto en el dispositivo Tensix (solo prompts de texto; el vision tower no se ejecuta todavía en hardware).
- Razonamiento y conversación multi-turno heredados del modelo base google/gemma-4-12B.
- Capacidad any-to-any declarada en el pipeline, aunque limitada en la práctica a texto en el dispositivo.
- Soporte multilingüe parcial: la evaluación KL cubre inglés y coreano; no se declara lista completa de idiomas.
- Ejecución con decodificación trazada (traced decode) en tensix-runner; no se menciona decodificación especulativa (MTP) en las mediciones.
- Compatibilidad con el ecosistema TT-NN / tt-metal / tt-forge de Tenstorrent.
- Desempaquetado a BF16 para inspección o uso fuera del dispositivo mediante tensix-bfp-gptq.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: despliegue de un modelo de 12B en Blackhole (TT-QuietBox 2) usando tensix-runner, aprovechando el formato BFP4 para reducir el espacio de pesos a 10,297 GB y operar con ~61 W de consumo en decodificación.
- Evaluación de cuantización BFP: uso de las dos variantes (BFP4 y BFP8) para medir el compromiso entre tamaño, calidad (KL media 0,07334 frente a 0,00201) y rendimiento en el mismo hardware.
- Prototipado en plataformas no-GPU: equipos que trabajan con NPU Tensix pueden ejecutar un modelo de 12B sin depender de CUDA, con throughput de decodificación de 18,5 tok/s en BFP4 a batch 1.
- Investigación en formatos block floating point: el repositorio sirve como referencia reproducible para estudiar cuantización bfloat4_b/bfloat8_b en capas de atención y MLP con métricas KL documentadas.
- Integración en pipelines TT-Forge: carga de los tiles empaquetados desde aplicaciones compiladas con tt-forge para servicios de generación de texto en el borde.
- Conversión y análisis offline: desempaquetado a BF16 con tensix-bfp-gptq para comparar activaciones o validar la fidelidad del modelo frente al original en transformers.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificación trazada, relojes de fábrica, media de 3 ejecuciones con tensix-runner sobre TT-NN 0.83.0):

| Variante | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) | KL media a BF16 |
|---|---:|---:|---:|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 2.675 | 191,4 | 18,5 | 17,9 | 61,3 | 0,07334 |
| BFP8 (`bfp8-packed/`) | 2.765 | 185,2 | 16,5 | 16,0 | 65,7 | 0,00201 |

La salida greedy de 32 tokens en dispositivo coincide con transformers. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, probado en un chip Blackhole de placa p300c (TT-QuietBox 2).
- Tamaño de pesos empaquetados: 10,297 GB en BFP4 y 15,746 GB en BFP8 (frente a 21,9 GB del repositorio completo).
- No está diseñado para GPU NVIDIA/AMD ni consumer GPU: los pesos son tiles Tensix y no se cargan en CUDA.
- Despliegue: tensix-runner (commit e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- Desempaquetado a BF16: tensix-bfp-gptq (`python -m tensix_bfp.packed unpack`).
- Throughput medido: 2.675–2.765 tok/s en prefill pp512 y 16,0–18,5 tok/s en decode a batch 1.
- Consumo en decodificación: 61,3 W (BFP4) y 65,7 W (BFP8).
- VRAM estimada para inferencia en GPU: no aplica; no disponible para plataformas distintas de Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-Tensix-BFP4 | 12B (base) | no disponible | Tiles Tensix BFP4 | apache-2.0 | Tensix (Blackhole) |
| Xylolabs/gemma-4-12B-Tensix-BFP8 | 12B (base) | no disponible | Tiles Tensix BFP8 | apache-2.0 | Tensix (Blackhole) |
| google/gemma-4-12B | 12B | no disponible | safetensors BF16 | según model card del base | GPU/CPU |
| Cuantizaciones GGUF Q4_K_M del base | 12B | no disponible | GGUF | según base | CPU/GPU |

No se dispone de datos de benchmarks de calidad comparativos entre estas variantes en la información proporcionada, salvo la KL media frente a BF16 (0,07334 para BFP4 y 0,00201 para BFP8).

## Limitaciones y advertencias

- El vision tower no se ejecuta en el dispositivo Tensix; solo se soportan prompts de texto pese al pipeline any-to-any declarado.
- Los pesos están empaquetados en tiles Tensix y no son directamente utilizables en transformers, vLLM, llama.cpp ni Ollama sin desempaquetado previo a BF16.
- La variante BFP4 introduce una divergencia KL media de 0,07334 frente a BF16, notablemente superior a la de BFP8 (0,00201); puede afectar a tareas sensibles a la precisión.
- La evaluación de calidad cubre solo inglés y coreano en 8.184 posiciones; no hay garantías para otros idiomas.
- El recuento de parámetros de 12B procede del nombre del modelo base y no está verificado.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Requiere versiones concretas de software (tensix-runner e4361257+, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0); versiones distintas pueden no cargar los tiles.
- No se documentan sesgos específicos ni riesgos de alucinación más allá de los inherentes al modelo base, que no se detallan en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/gemma-4-12B-Tensix-BFP4/blob/main/BENCHMARKS.md
