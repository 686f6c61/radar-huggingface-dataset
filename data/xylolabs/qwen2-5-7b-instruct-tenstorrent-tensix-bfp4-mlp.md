# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP es una cuantización de los pesos de Qwen/Qwen2.5-7B-Instruct empaquetada en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole), desarrollada por Xylolabs. El modelo conserva la arquitectura transformer del original (7B parámetros, ventana de contexto de 131.072 tokens en su versión base) pero sustituye parte de los pesos por formatos de bloque en coma flotante (BFP4 y BFP8) optimizados para el hardware Tensix, con el objetivo de reducir huella de memoria y aumentar el rendimiento de inferencia en esas NPU.

El paquete se distribuye con dos carpetas de precisión (`bfp4-packed/` y `bfp8-packed/`), cada una con un compromiso distinto entre tamaño y fidelidad numérica: BFP4 ocupa 6,269 GB empaquetados con una KL media de 0,0470 frente a BF16, mientras que BFP8 ocupa 9,121 GB con una KL de 0,00158. Es relevante porque demuestra una vía práctica de despliegue de un modelo instructivo de 7B en silicio específico de Tenstorrent, con datos medidos de throughput, potencia y consumo energético en Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-7B-Instruct, base); pesos empaquetados en tiles Tensix |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct); recuento del paquete no verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atención, resto `bf16`); BFP8 (`bfloat8_b` en atención y MLP, resto `bf16`) |
| Idiomas soportados | en (según la model card; los benchmarks KL incluyen inglés y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (GPTQ con formatos block floating point) del transformer Qwen2.5-7B-Instruct. No se ha entrenado desde cero: se parte de los pesos instructivos del modelo base y se aplica cuantización selectiva por capas. En la variante BFP4, las capas MLP usan `bfloat4_b`, la atención usa `bfloat8_b` y el resto de tensores permanecen en `bf16`. En la variante BFP8, atención y MLP usan `bfloat8_b` y el resto en `bf16`. Los pesos resultantes se empaquetan en tiles Tensix compatibles con tt-metal, tt-nn y tt-forge.

La fidelidad numérica se evalúa con divergencia KL frente a BF16 sobre 16.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,0470 para BFP4 y 0,00158 para BFP8. En pruebas de decodificación greedy de 32 pasos, BFP4 coincide con transformers en 31+1/32 posiciones y BFP8 en 32/32, con PCC por capa ≥ 0,999817. No se documentan datos de entrenamiento propios, RLHF/DPO adicionales ni innovaciones más allá del esquema de cuantización y el empaquetado para NPU.

## Capacidades

- Generación de texto instructiva, razonamiento y matemáticas heredadas de Qwen2.5-7B-Instruct.
- Generación de código y soporte de tool calling / function calling (capacidades del modelo base).
- Razonamiento multi-paso y uso en pipelines de agentes (heredado del base instruct).
- Capacidades multilingües del base; la model card declara solo `en` como idioma oficial del paquete.
- Inferencia optimizada en NPU Tenstorrent Wormhole y Blackhole mediante tiles Tensix empaquetados.
- Dos perfiles de precisión seleccionables (BFP4 y BFP8) con distinto equilibrio tamaño/fidelidad.
- Desempaquetado a BF16 mediante `tensix-bfp-gptq` para depuración o conversión.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Blackhole (TT-QuietBox 2): el paquete `bfp4-packed/` ofrece 57,32 tok/s en decode tg128 con 75,6 W y 1,305 J/tok, adecuado para servir un asistente instructivo en hardware Tensix con restricciones de potencia.
- Servicio de chat en producción con presupuesto energético ajustado: la variante BFP4 reduce el consumo a 1,305 J/tok frente a 1,542 J/tok de BFP8, útil en despliegues con límite térmico o de factura eléctrica.
- Evaluación de fidelidad de cuantización: BFP8 (KL 0,00158) permite servir el modelo con pérdida numérica mínima frente a BF16, apropiado cuando la precisión de respuestas es crítica.
- Prototipado de pipelines RAG o agentes en NPU: el modelo base soporta tool calling y contexto largo, y el paquete Tensix permite ejecutar el bucle de agente en hardware dedicado sin GPU.
- Investigación en cuantización block floating point: las métricas de KL y PCC por capa publicadas sirven de referencia para comparar esquemas BFP4/BFP8 frente a otras técnicas.
- Integración en entornos con tt-metal/tt-nn: el empaquetado en tiles Tensix evita conversiones en tiempo de ejecución y simplifica el despliegue mediante `tensix-runner`.
- Generación de código y asistencia técnica en inglés: el modelo hereda las capacidades de Qwen2.5-7B-Instruct para tareas de programación, con la advertencia de que la model card solo declara inglés.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |

Fidelidad frente a BF16:

| Carpeta | Tamaño empaquetado (GB) | KL media a BF16 | Coincidencia greedy-32 |
|---|---:|---:|---:|
| `bfp4-packed/` | 6,269 | 0,0470 | 31+1/32 |
| `bfp8-packed/` | 9,121 | 0,00158 | 32/32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (probado en Blackhole p300c con límite de 180 W).
- VRAM/espacio de pesos: 6,269 GB empaquetados para BFP4 y 9,121 GB para BFP8; el repo completo ocupa 13,2 GB.
- No es un paquete para GPU convencional: requiere el stack tt-metal/tt-nn y `tensix-runner` con `tensix-kernels`.
- Despliegue: `tensix-runner` (tt-nn 0.83.0 en las pruebas publicadas); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: hasta 4.277,98 tok/s en prefill pp512 y 57,98 tok/s en decode sostenido con BFP4 en un solo chip Blackhole.
- Consumo: 75,6 W (BFP4) y 68,0 W (BFP8) en las pruebas de decode.
- Conversión a BF16 disponible con `tensix-bfp-gptq` para depuración fuera del hardware Tensix.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct Tensix BFP4 (este) | 7B (base) | no disponible | BFP4/BFP8 empaquetado Tensix | Apache 2.0 | Hugging Face, 101 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | 131.072 tokens (base) | BF16 | Apache 2.0 | Hugging Face |
| Variante BFP8 del mismo paquete | 7B (base) | no disponible | BFP8 empaquetado Tensix | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras cuantizaciones (GPTQ, AWQ, GGUF) en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en hardware Tenstorrent Tensix; no es directamente ejecutable en GPU ni CPU sin desempaquetar a BF16.
- La model card declara únicamente inglés como idioma, aunque los benchmarks KL incluyan coreano; el soporte multilingüe en producción no está garantizado por el autor.
- La cuantización BFP4 introduce una KL media de 0,0470 frente a BF16, con una divergencia de 1 posición en 32 en decodificación greedy; puede degradar tareas sensibles a precisión numérica.
- Riesgo de alucinación heredado del modelo base Qwen2.5-7B-Instruct; no se han publicado evaluaciones específicas de seguridad o sesgo para este paquete.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Licencia Apache 2.0 con modificaciones documentadas en `NOTICE`; el uso comercial está permitido siempre que se respeten las condiciones de la licencia.
- El recuento de parámetros del paquete no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se documentan requisitos de contexto efectivo tras la cuantización ni latencias en configuraciones distintas a la probada (batch 1, decode trazado sin MTP).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio del modelo
- Logotipos de Xylolabs (assets): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
