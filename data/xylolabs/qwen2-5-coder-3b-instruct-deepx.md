# Xylolabs/Qwen2.5-Coder-3B-Instruct-DEEPX

## Resumen

Qwen2.5-Coder-3B-Instruct-DEEPX es una conversión cuantizada a 8 bits del modelo Qwen2.5-Coder-3B-Instruct de Alibaba Qwen, empaquetada por Xylolabs como grafos DXNN para la NPU DEEPX DX-M1. No es un modelo nuevo: es un despliegue de inferencia específico para hardware edge que permite ejecutar el modelo base de 3.090 millones de parámetros sobre una tarjeta M.2 de bajo consumo en lugar de una GPU.

El paquete contiene 56 grafos (una capa `l00_qkv`, 36 bloques transformer fusionados y 19 shards de LM-head) que permanecen residentes en 2,90 GiB de DRAM de la NPU sin intercambio de bancos. Se ejecuta mediante `dx_open_llm` del runtime abierto `dx-open-runtime` sobre Linux con el driver `dxm1-open`, y reporta 11,10-11,29 tokens/s en decodificación con una fidelidad de 0,9989 de coseno frente a PyTorch FP32.

Su relevancia radica en que demuestra inferencia de un LLM de código de 3B en una NPU edge con huella de memoria inferior a 3 GiB y fidelidad numérica verificada, lo que abre la puerta a asistentes de código locales sin GPU. El modelo base conserva la arquitectura Qwen2 con RoPE, SwiGLU, RMSNorm, GQA (16 cabezas Q, 2 KV) y contexto completo de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con RoPE, SwiGLU, RMSNorm, GQA y embeddings atados |
| Parametros totales | 3,09B (2,77B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (modelo base); el ejemplo de uso del paquete DXNN emplea `--ctx 512` |
| Tipos de cuantizacion | 8 bits (grafos DXNN); KV cache en FP32 o int8 |
| Idiomas soportados | No disponible (la model card del paquete menciona pruebas EN/KO; el modelo base no declara lista de idiomas) |
| Licencia | Qwen Research License (`qwen-research`, etiquetada como `other`) |
| Formato de pesos | Grafos DXNN (`pack/` + `graphs/`), no safetensors ni GGUF |
| Capas | 36 |
| Cabezas de atencion | 16 Q / 2 KV (GQA) |
| Huella en NPU | 2,90 GiB (56 grafos) |
| Libreria | `dxrt` / `dx-open-runtime` |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-3B-Instruct es un transformer causal denso de 36 capas con atención de consulta agrupada (16 cabezas Q, 2 KV), RoPE, SwiGLU, RMSNorm y embeddings de palabra atados. Según la model card del modelo base, el entrenamiento de la familia Qwen2.5-Coder escaló a 5,5 billones de tokens incluyendo código fuente, text-code grounding y datos sintéticos, con etapas de preentrenamiento y postentrenamiento (instrucción). El modelo base está referenciado en el paper arXiv:2409.12186 y en arXiv:2407.10671.

La contribución de Xylolabs no está en el entrenamiento sino en la conversión: produce grafos DXNN de 8 bits con 36 bloques transformer fusionados y 19 shards de LM-head, todos residentes simultáneamente en 2,90 GiB de DRAM de la NPU DX-M1. El runtime `dx_open_llm` ofrece modos `--fast`, `--async-reap` (bit-exacto frente a KV en FP32) y `--kv-dtype int8`, además de `--spin-us` para controlar el sondeo de la NPU. La conversión se apoya en la herramienta `tensix-bfp-gptq` del propio autor (visible en las rutas de los assets del repositorio).

## Capacidades

- Generación de texto y código: el modelo base está especializado en generación de código, razonamiento sobre código y corrección de código.
- Razonamiento y matemáticas: el modelo base mantiene competencias generales y matemáticas además de las de código.
- Modo instructivo: ajustado para seguir instrucciones conversacionales mediante plantilla de chat (`apply_chat_template`).
- Decodificación greedy verificada en el paquete DXNN: 128 tokens de prompt WikiText-2 y 128 tokens greedy en las pruebas publicadas.
- KV cache configurable: FP32 o int8, con modo `--async-reap` bit-exacto frente a FP32.
- Multilingüe: no disponible como lista formal; las pruebas del paquete incluyen ítems en inglés y coreano (EN/KO).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Visión, audio o modo thinking: no disponible; el pipeline es `text-generation` únicamente.

## Casos de uso

- Asistente de código local en dispositivos edge: el paquete permite ejecutar un modelo de código de 3B en una NPU DX-M1 con 2,90 GiB de DRAM, sin GPU ni conexión a la nube, adecuado para entornos con requisitos de privacidad o consumo energético.
- Autocompletado y generación de fragmentos de código en IDE: el modelo base está entrenado específicamente para generación y corrección de código; con 32.768 tokens de contexto puede recibir el archivo actual y los archivos relacionados como contexto.
- Corrección y refactorización de código: el modelo base incluye mejoras explícitas en code fixing; se puede usar para proponer parches sobre fragmentos delimitados.
- Explicación de código y documentación técnica: con el modo instructivo y la plantilla de chat, el modelo puede responder preguntas sobre un repositorio pegado en el prompt.
- Evaluación de despliegues en NPU: el paquete sirve como referencia reproducible para medir latencia, fidelidad numérica y huella de memoria de LLMs en hardware DEEPX, con métricas KL y coseno frente a FP32.
- Prototipado de pipelines de inferencia edge: el runtime `dx_open_llm` con opciones `--fast`, `--async-reap` y `--kv-dtype int8` permite comparar configuraciones de rendimiento y precisión en la misma tarjeta.
- Integración en sistemas embebidos de análisis de código: al ocupar menos de 3 GiB y no requerir GPU, puede incorporarse en equipos industriales o de laboratorio para tareas de revisión estática asistida.

## Benchmarks y rendimiento

Datos publicados por el autor del paquete DXNN, medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, `dxm1-open` y `dx_open_llm` (commit `d4af7ab3`), prompt WikiText-2 de 128 tokens y 128 tokens greedy, mediana de 3 ejecuciones en frío a 58-61 °C. La precisión se mide frente a PyTorch FP32.

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`, KV FP32) | 11,10 tok/s (90,1 ms/tok) |
| Decode (`--async-reap`, bit-exacto vs KV FP32) | 11,21 tok/s (89,2 ms/tok) |
| Decode (`--kv-dtype int8`) | 11,29 tok/s (88,6 ms/tok) |
| Huella en NPU | 2,90 GiB (56 grafos, carga de 1,87-1,92 s) |
| KL / coseno / top-1 en silicio (8 prompts) | 0,0142 / 0,9989 / 8/8 |
| Verificación de respuestas (33 ítems, EN/KO) | 27/33 (FP32: 26/33, ninguno perdido) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para este paquete. El modelo base Qwen2.5-Coder-3B-Instruct sí tiene resultados publicados en su propia model card, pero no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM/DRAM de NPU: 2,90 GiB para los 56 grafos DXNN residentes, sin intercambio de bancos.
- Hardware objetivo: tarjeta DEEPX DX-M1 M.2 (PCIe 3.0 x4). No es ejecutable en GPU convencional con este formato; para GPU habría que usar el modelo base en safetensors.
- Host de referencia en las pruebas: Ryzen 5 9600X con Linux.
- Cabe en GPU consumer: no aplica al paquete DXNN. El modelo base de 3,09B en FP16 ocupa aproximadamente 6,2 GB de pesos, por lo que cabría en GPUs consumer de 8 GB o más si se usara el formato original.
- Despliegue: `dx_open_llm` de `dx-open-runtime` (Rust, compilado con `cargo build --release`) sobre el driver `dxm1-open`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 90,1 ms/token (11,10 tok/s) en modo `--fast`, 89,2 ms/token (11,21 tok/s) con `--async-reap` y 88,6 ms/token (11,29 tok/s) con KV int8. Carga de grafos: 1,87-1,92 s.
- Temperatura de operación reportada: 58-61 °C en ejecuciones en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-3B-Instruct-DEEPX | 3,09B | 32.768 (base); 512 en el ejemplo DXNN | Grafos DXNN 8 bits, NPU DX-M1 | Qwen Research License |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3,09B | 32.768 | Safetensors, GPU/CPU | Qwen Research License |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 | Safetensors, GPU/CPU | Qwen Research License |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 | Safetensors, GPU/CPU | Qwen Research License |

La comparativa se limita a la familia Qwen2.5-Coder porque la información proporcionada no incluye datos de rendimiento de modelos de otras familias en este formato ni en esta NPU. El paquete DEEPX se diferencia del modelo base por el formato (DXNN en lugar de safetensors), el hardware objetivo (NPU DX-M1 en lugar de GPU) y la cuantización a 8 bits, manteniendo la misma licencia.

## Limitaciones y advertencias

- Licencia Qwen Research License: no es una licencia permisiva estándar; conviene revisar el archivo `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- El paquete está atado al hardware DEEPX DX-M1 y al runtime `dx-open-runtime` (commit `d4af7ab3` o posterior) con el driver `dxm1-open`; no es portable a GPU ni a otras NPU sin reconversión.
- El ejemplo de uso limita el contexto a `--ctx 512`, muy por debajo de los 32.768 tokens del modelo base; el contexto efectivo del paquete DXNN no está documentado más allá de ese ejemplo.
- La verificación de respuestas en silicio reporta 27/33 ítems correctos (frente a 26/33 en FP32), lo que indica que la cuantización a 8 bits no degrada la precisión en esa prueba, pero el conjunto es pequeño (33 ítems, EN/KO).
- Riesgo de alucinación: no hay datos específicos para este paquete; el modelo base es un LLM de 3B y, como tal, puede generar código o explicaciones incorrectas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas: no hay lista oficial de idiomas soportados en la información disponible; las pruebas del paquete solo cubren inglés y coreano.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para este paquete; las métricas disponibles son de latencia y fidelidad numérica frente a FP32.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Herramienta de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Paper Qwen2.5: https://arxiv.org/abs/2407.10671
- Blog Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder-family/
- Repositorio Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwenlm.ai/
