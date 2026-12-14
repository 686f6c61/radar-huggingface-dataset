# Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix

## Resumen

Granite-3.3-8b-instruct-Tenstorrent-Tensix es una cuantización del modelo ibm-granite/granite-3.3-8b-instruct de IBM, adaptada especificamente para su ejecución sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo desarrolla Xylolabs, que publica los pesos empaquetados en formato de tiles Tensix con cuantización de bloque en coma flotante (block-floating-point, BFP8) en lugar de los habituales safetensors o GGUF para CPU/GPU.

El modelo base es un transformer denso de 8.000 millones de parámetros, orientado a instrucciones y generación de texto, que IBM publica bajo licencia Apache 2.0. Esta variante no modifica la arquitectura ni el entrenamiento: aplica una cuantización post-entrenamiento a bfloat8_b en las capas de atención y MLP, manteniendo el resto en bf16, y empaqueta los pesos como bytes de tiles TT-NN para que puedan cargarse directamente con el runtime tensix-runner.

Su relevancia es práctica: permite ejecutar un modelo instructivo de 8B en aceleradores Tenstorrent con una pérdida de calidad medida (KL medio de 0,00262 frente a BF16 sobre 15.840 posiciones) y un rendimiento declarado de 4.133 tok/s en prefill y 26,6 tok/s en decodificación sobre una Blackhole p300c, con un consumo de 65,2 W en decodificación. Es una pieza relevante para quienes despliegan LLM en hardware no-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 3.3 de IBM), cuantizado para NPU Tensix |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block-floating-point bfloat8_b (BFP8) en atención y MLP; resto en bf16; almacenado como tiles Tensix |
| Idiomas soportados | El modelo base es multilingüe; la model card solo menciona evaluación en inglés y coreano (WikiText-2 y Wikipedia coreana) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`), descomprimibles a bf16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Granite 3.3 8B Instruct de IBM, un transformer denso de 8.000 millones de parámetros entrenado por IBM con datos multilingües y ajuste por instrucciones. Esta variante de Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento de tipo block-floating-point en formato bfloat8_b (bloques con exponente compartido y mantisa de 8 bits) sobre las matrices de atención y MLP, dejando el resto de tensores en bf16.

La innovación técnica está en el empaquetado: los pesos se almacenan como bytes de tiles Tensix (`tensix_pack.json`, `quant4.json`) listos para cargarse con tensix-runner, y el repositorio incluye la herramienta `tensix_bfp.packed` de tensix-bfp-gptq para descomprimir a un checkpoint bf16 compatible con Transformers. El proceso de cuantización se evalúa con una métrica de divergencia KL media (0,00262) frente a BF16 sobre 15.840 posiciones de texto inglés y coreano, con un límite de 1,5 veces la referencia Q4_K_M. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto e instrucciones en el modelo base Granite 3.3 8B Instruct.
- Razonamiento y respuesta a preguntas en formato chat (la cuantización cubre texto plano y plantilla de chat).
- Capacidades multilingües heredadas del modelo base; la evaluación de la cuantización incluye inglés y coreano.
- Ejecución sobre NPU Tensix (Wormhole y Blackhole) mediante tensix-runner.
- Descompresión a bf16 para su uso con Transformers si se necesita portabilidad.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión o audio específicas de esta variante.

## Casos de uso

- Despliegue de un asistente instructivo en hardware Tenstorrent: cargar `bfp8-packed/` con tensix-runner permite servir un modelo de 8B en una NPU Blackhole con 26,6 tok/s de decodificación y 65,2 W, adecuado para entornos con restricciones de consumo.
- Inferencia de bajo consumo en edge o laboratorio: el consumo declarado de 65,2 W en decodificación y el tamaño de 9,277 GB empaquetado lo hacen viable en placas TT-QuietBox 2 para prototipos y demostraciones.
- Evaluación de cuantización BFP8: investigadores pueden comparar la divergencia KL (0,00262) frente a BF16 y Q4_K_M para estudiar el impacto de la cuantización por bloques en modelos de 8B.
- Servicio de chat multilingüe inglés-coreano: la evaluación de la cuantización cubre ambos idiomas, por lo que es apto para asistentes en esos mercados sobre infraestructura Tenstorrent.
- Pipeline de generación de texto por lotes: el prefill de 4.133 tok/s con prompts de 512 tokens permite procesar documentos largos en lote antes de la decodificación.
- Investigación en hardware alternativo: sirve como referencia para comparar el rendimiento de NPU Tensix frente a GPU en cargas de LLM de 8B, con métricas de latencia de primer token (123,9 ms) y profundidad de contexto (26,3 tok/s a 4.096 tokens).

## Benchmarks y rendimiento

Rendimiento declarado en la model card sobre una Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificación trazada, relojes de fábrica, media de 3 ejecuciones):

| Metrica | Valor |
|---|---|
| Prefill pp512 | 4.133 tok/s |
| Primer token con prompt de 512 tokens | 123,9 ms |
| Decodificación tg128 | 26,6 tok/s |
| Decodificación a profundidad 4.096 | 26,3 tok/s |
| Consumo en decodificación | 65,2 W |
| KL medio frente a BF16 | 0,00262 (15.840 posiciones, inglés y coreano) |
| Tamaño empaquetado | 9,277 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta variante cuantizada.

## Requisitos de hardware

- NPU Tensix de Tenstorrent: Wormhole y Blackhole; probado en una Blackhole de placa p300c (TT-QuietBox 2).
- Runtime: tensix-runner versión `e4361257` o posterior, sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0).
- Espacio en disco: 9,277 GB para la carpeta `bfp8-packed/`.
- VRAM/GPU: no aplica; el modelo no está pensado para GPU. Para uso en GPU habría que descomprimir a bf16 (aproximadamente 16 GB) y usar Transformers.
- Despliegue: tensix-runner para NPU; tensix_bfp.packed para descomprimir a bf16 y usar con Transformers. No se documentan opciones vLLM, llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput: 123,9 ms al primer token con prompt de 512 tokens; 26,6 tok/s en decodificación; 4.133 tok/s en prefill (Blackhole, batch 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-3.3-8b-instruct-Tenstorrent-Tensix | 8B | No disponible | Tiles Tensix BFP8 para NPU Tenstorrent | Apache 2.0 | Hugging Face (107 descargas) |
| ibm-granite/granite-3.3-8b-instruct | 8B | No disponible en esta ficha | Safetensors bf16 para GPU/CPU | Apache 2.0 | Hugging Face (modelo base) |
| Cuantizaciones GGUF Q4_K_M del mismo base | 8B | No disponible | GGUF para CPU/llama.cpp | Apache 2.0 | Referencia usada para el límite KL |

No se dispone de datos de benchmarks estándar comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Cuantización específica de hardware: los pesos solo se cargan con tensix-runner en NPU Tensix; para GPU/CPU hay que descomprimir a bf16.
- Pérdida de calidad medida: KL medio de 0,00262 frente a BF16, con límite de 1,5 veces la referencia Q4_K_M; no se garantiza paridad exacta en todas las salidas.
- Idiomas evaluados limitados: la validación de la cuantización cubre inglés y coreano; el comportamiento en otros idiomas del modelo base no está documentado en esta ficha.
- Riesgo de alucinación inherente al modelo base de 8B; no se documentan mitigaciones específicas.
- Sesgos: no se detallan sesgos conocidos en la información disponible.
- Contexto máximo: no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se debe citar el modelo base IBM y conservar el aviso NOTICE de los cambios.
- Dependencia de versiones concretas de runtime (tensix-runner `e4361257` o posterior) y de TT-NN 0.83.0; versiones distintas pueden no cargar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
- Commit de referencia del runtime: https://github.com/XylolabsInc/tensix-runner/tree/f46e7e1c998196e3cef4bb003921c764799c7c52
