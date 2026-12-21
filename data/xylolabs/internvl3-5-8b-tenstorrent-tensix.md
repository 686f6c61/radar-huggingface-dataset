# Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix

## Resumen

InternVL3.5-8B-Tenstorrent-Tensix es una cuantización del backbone de texto del modelo multimodal OpenGVLab/InternVL3_5-8B, empaquetada en formato de tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y convierte los pesos de atención y MLP a `bfloat4_b` (formato de bloque en coma flotante de 4 bits) mientras el resto de capas permanece en `bf16`.

El modelo resuelve un problema de despliegue: ejecutar un LLM de 8.000 millones de parámetros sobre hardware Tensix con un presupuesto de memoria y energía reducido. El repositorio ocupa 6,4 GB empaquetado y se distribuye mediante el runner `tensix-runner` y el toolkit `tensix-bfp-gptq`. La licencia es Apache 2.0, heredada del modelo base, que a su vez se apoya en Qwen3.

Es relevante ahora porque las NPU de Tenstorrent (Blackhole p300c, TT-QuietBox 2) son una alternativa de cómputo abierto frente a GPU propietarias, y este paquete demuestra que un modelo de 8B puede servirse con decodificación de 77-127 tokens por segundo y una eficiencia energética cercana a 1 julio por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone de texto derivado de Qwen3 dentro de InternVL3.5) |
| Parametros totales | 8B (según el nombre del modelo base; desglose exacto no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (block floating point de 4 bits) en atención y MLP; `bf16` en el resto de capas |
| Idiomas soportados | Multilingüe (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en `text-bfp4-packed/`; safetensors como formato de referencia; desempaquetado a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (GPTQ con representación de bloque en coma flotante) del backbone de texto de InternVL3.5-8B, que internamente se construye sobre Qwen3. Las capas de atención y las MLP se convierten a `bfloat4_b`, un formato de bloque que comparte un exponente por grupo de pesos para reducir el error de cuantización frente a INT4 convencional. El resto de capas (embeddings, normalizaciones, cabezas) se mantienen en `bf16`.

No se detalla el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO; esa información no está disponible en la documentación proporcionada. La innovación técnica destacable es el empaquetado en tiles Tensix y el kernel de inferencia para TT-NN 0.83.0, con soporte de tensor-parallel sobre 1, 2 y 4 chips mediante topología `FABRIC_1D_RING`. La fidelidad de la cuantización se mide con KL divergence frente a BF16: 0,04864 de media sobre 15.976 posiciones de texto en inglés y coreano, y coincidencia greedy de 32/32 tokens con `transformers` en configuraciones de 1, 2 y 4 chips, con PCC mínimo por capa de 0,999993.

## Capacidades

- Generación de texto en modo base y con plantilla de chat.
- Razonamiento y respuesta a preguntas de propósito general (el ejemplo de la model card es "What is the capital of France?").
- Capacidades multilingües, con evaluación explícita en inglés y coreano.
- Backbone de texto del modelo multimodal InternVL3.5: el paquete contiene solo la torre de texto, por lo que la visión no está incluida en estos pesos.
- Inferencia en aceleradores Tensix (Wormhole, Blackhole) mediante `tensix-runner`.
- Soporte de tensor-parallel en 1, 2 y 4 chips.
- Decodificación trazada (plain traced decode) con MTP desactivado en los benchmarks publicados.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat en hardware Tenstorrent: desplegar el modelo con `tensix-runner` sobre una Blackhole p300c para atender consultas de texto en producción con un consumo de 83 W y 0,997 J/token, lo que reduce el coste energético frente a GPU.
- Inferencia de baja latencia en edge: usar la configuración de 1 chip con 77,74 tok/s de decodificación (tg128) para asistentes locales que no requieren conexión a la nube.
- Escalado horizontal con tensor-parallel: repartir el modelo en 2 chips para alcanzar 118,38 tok/s de decodificación y 5.881,91 tok/s de prefill (pp512), adecuado para cargas con prompts largos.
- Evaluación de cuantización en pipelines de investigación: comparar la salida del paquete BFP4 con el modelo BF16 original usando la métrica KL publicada (0,04864) como referencia de fidelidad.
- Backbone de texto para aplicaciones multimodales: reutilizar estos pesos como torre de texto en un pipeline InternVL3.5 cuando la parte visual se sirva en otro nodo.
- Procesamiento por lotes de documentos multilingües: aprovechar el soporte de inglés y coreano para tareas de resumen o extracción en entornos con presupuesto energético restringido.
- Banco de pruebas de kernels: validar nuevas versiones de TT-NN o de `tensix-runner` contra la coincidencia greedy 32/32 con `transformers` como test de regresión.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada con MTP desactivado, TT-NN 0.83.0):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 4.176,82 | 77,74 | 67,74 | 83,25 | 83,0 | 0,997 |
| 2 | 5.881,91 | 118,38 | 101,30 | 127,12 | 141,8 | 1,115 |
| 4 | 7.892,06 | 114,95 | 101,45 | 123,49 | 228,6 | 1,852 |

Fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,04864 |
| Posiciones evaluadas | 15.976 (inglés y coreano, texto plano y con plantilla de chat) |
| Coincidencia greedy con transformers | 32/32 en 1, 2 y 4 chips |
| PCC mínimo por capa | 0,999993 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM equivalente: 6,409 GB de pesos empaquetados en `text-bfp4-packed/`; el desempaquetado a BF16 requiere aproximadamente el doble de memoria (unos 16 GB para un modelo de 8B en BF16).
- Hardware objetivo: NPU Tensix de Tenstorrent, familias Wormhole y Blackhole. El benchmark de referencia usa Blackhole p300c en TT-QuietBox 2.
- Configuraciones probadas: 1, 2 y 4 chips con tensor-parallel (`FABRIC_1D_RING`).
- No cabe en GPU de consumo: el formato de pesos son tiles Tensix empaquetados, no safetensors estándar; para GPU habría que usar el modelo base OpenGVLab/InternVL3_5-8B o desempaquetar a BF16.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) sobre TT-NN 0.83.0; `tensix-bfp-gptq` para desempaquetar a BF16. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4.176,82 tok/s de prefill y 77,74 tok/s de decodificación en 1 chip; 5.881,91 tok/s de prefill y 118,38 tok/s de decodificación en 2 chips; 7.892,06 tok/s de prefill y 114,95 tok/s de decodificación en 4 chips.
- Consumo: 83 W en 1 chip, 141,8 W en 2 chips, 228,6 W en 4 chips; eficiencia de 0,997, 1,115 y 1,852 J/token respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix | 8B (BFP4 en atención y MLP) | No disponible | KL 0,04864 frente a BF16; 77,74 tok/s decode en 1 chip Blackhole | Apache 2.0 | Hugging Face, 39 descargas, 0 likes |
| OpenGVLab/InternVL3_5-8B (base) | 8B | No disponible | Referencia BF16 del paquete cuantizado | Apache 2.0 | Hugging Face |
| Qwen3 (familia base de InternVL3.5) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo contiene la torre de texto: las capacidades de visión del modelo InternVL3.5 original no están incluidas en estos pesos.
- La cuantización BFP4 introduce una divergencia media de KL de 0,04864 frente a BF16; en tareas sensibles a la precisión conviene validar la salida antes de producción.
- Los benchmarks se han medido con batch 1, decodificación trazada y MTP desactivado; el rendimiento con lotes mayores o decodificación especulativa no está documentado.
- La evaluación de fidelidad cubre únicamente inglés y coreano; el comportamiento en otros idiomas del soporte multilingüe no está verificado.
- El formato de pesos son tiles Tensix empaquetados: no es directamente cargable en runtimes estándar de GPU sin desempaquetar a BF16.
- Requiere TT-NN 0.83.0 y commits concretos del runner; versiones distintas pueden no ser compatibles.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Riesgo de alucinación inherente a los modelos de lenguaje de 8B; no se han publicado evaluaciones de sesgo ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en el fichero `NOTICE` incluido en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/internvl3.5-8b-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Toolkit de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
