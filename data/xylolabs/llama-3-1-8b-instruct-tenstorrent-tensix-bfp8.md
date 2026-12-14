# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 es una versión cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y optimizada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (NPU). El modelo conserva la arquitectura y los pesos del Llama 3.1 Instruct de Meta, pero transforma las matrices de atención y de las capas MLP a formato block floating point de 8 bits (bfloat8_b), almacenando los pesos como tiles nativos de TT-NN para su carga directa en hardware Tenstorrent.

El objetivo es permitir inferencia eficiente de Llama 3.1 8B en NPUs Tenstorrent (por ejemplo, la plataforma Blackhole / TT-QuietBox 2) sin necesidad de recurrir a GPUs, manteniendo una fidelidad numérica muy alta respecto al modelo original en bf16. Según la model card, la divergencia media medida en KL entre esta versión BFP8 y el checkpoint bf16 es de 0,00085 sobre 16.056 posiciones de texto en inglés y coreano, un valor muy bajo que indica una degradación mínima de la calidad.

El repositorio incluye dos variantes empaquetadas: BFP8 (atención y MLP en bfloat8_b, el resto en bf16) y BFP4 (MLP gate/up en bfloat4_b, atención y MLP down y LM head en bfloat8_b). Esta ficha se centra en la variante BFP8, aunque se mencionan ambas cuando resulta relevante. El modelo está pensado para desarrolladores que despliegan Llama 3.1 sobre hardware Tenstorrent mediante la herramienta tensix-runner.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados a block floating point (bfloat8_b / bfloat4_b) y almacenados como tiles Tensix |
| Parametros totales | 8B (heredados de meta-llama/Llama-3.1-8B-Instruct; el recuento no está verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (contexto nativo de Llama 3.1; no se indica modificación en esta versión) |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atención y MLP, resto bf16) y BFP4 (bfloat4_b en MLP gate/up, bfloat8_b en atención, MLP down y LM head, resto bf16) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (los declarados por el autor; el modelo base soporta además otros idiomas) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`tensix_pack.json`, `quant4.json`); se pueden desempaquetar a bf16 para Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con una combinación de preentrenamiento a gran escala, ajuste supervisado y optimización por preferencias humanas (RLHF/DPO). Xylolabs no reentrena el modelo; aplica una cuantización post-entrenamiento basada en GPTQ adaptada al formato block floating point de Tenstorrent (herramienta tensix-bfp-gptq).

La innovación principal de esta versión es el formato de almacenamiento: los pesos se guardan como tiles nativos de TT-NN, lo que permite cargarlos directamente en la NPU sin conversión en tiempo de ejecución. La cuantización BFP8 mantiene la atención y las capas MLP en bfloat8_b, dejando el resto de tensores en bf16 para preservar precisión. La model card reporta que en dispositivo, 32 tokens generados con decodificación greedy coinciden con los de Transformers sobre los mismos pesos, y que las capas 0, 16 y 31 presentan un coeficiente de correlación de Pearson (PCC) de al menos 0,99997 respecto a la referencia, lo que respalda la fidelidad numérica del proceso.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat (hereda el comportamiento instruct de Llama 3.1).
- Razonamiento y respuesta a instrucciones complejas, incluyendo tareas de matemáticas y sentido común.
- Generación y explicación de código, gracias a las capacidades del modelo base.
- Soporte de tool calling / function calling según las capacidades del Llama 3.1 Instruct original (no se documenta un formato específico en esta versión cuantizada).
- Capacidades multilingües en los idiomas declarados (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), además de los que soporte el modelo base.
- Ejecución en hardware Tenstorrent Tensix mediante tensix-runner, con decodificación trazada (traced decode) y sin MTP.
- No incluye visión, audio ni modo thinking explícito.

## Casos de uso

- Despliegue de un asistente conversacional sobre NPU Tenstorrent: el modelo puede gestionar diálogos multi-turno con contexto largo (hasta 128.000 tokens) aprovechando el hardware Tensix para reducir el consumo energético frente a GPU.
- Inferencia en entornos con restricciones de potencia: la model card reporta un consumo de decodificación de 63,8 W en BFP8 sobre Blackhole, lo que lo hace adecuado para despliegues donde la eficiencia energética es prioritaria.
- Prototipado de pipelines de generación de texto en placas TT-QuietBox 2: útil para equipos que ya trabajan con el stack tt-metal/ttnn y quieren validar cargas de trabajo LLM sin salir del ecosistema Tenstorrent.
- Generación de código asistida en herramientas internas: el modelo base ofrece buen rendimiento en tareas de programación, y esta versión permite ejecutarlo en hardware alternativo a GPU.
- Procesamiento por lotes de documentos largos (resumen, extracción, clasificación) aprovechando la ventana de contexto de 128.000 tokens.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar las variantes BFP4 y BFP8 para estudiar el impacto de la cuantización block floating point en la calidad y el throughput sobre NPU.
- Integración en flujos de trabajo de investigación en hardware abierto: al poder desempaquetar los pesos a bf16 para Transformers, sirve como puente entre experimentación en NPU y validación en GPU/CPU.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Sí incluye métricas de fidelidad numérica y de rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificación trazada, relojes de fábrica, media de 3 ejecuciones con tensix-runner sobre TT-NN 0.83.0):

| Metrica | BFP8 | BFP4 |
|---|---|---|
| Tamano empaquetado (GB) | 9,535 | 7,163 |
| KL media a BF16 (16.056 posiciones) | 0,00085 | 0,02282 |
| Prefill pp512 (tok/s) | 4.615 | 4.710 |
| Primer token, prompt de 512 tokens (ms) | 110,9 | 108,7 |
| Decode tg128 (tok/s) | 29,3 | 33,7 |
| Decode a profundidad 4096 (tok/s) | 27,9 | 31,6 |
| Potencia de decodificación (W) | 63,8 | 70,1 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, específicamente un chip Blackhole de una placa p300c (TT-QuietBox 2) según las mediciones de la model card.
- No está diseñado para ejecutarse directamente en GPU o CPU: requiere tensix-runner (versión e4361257 o posterior) y el stack TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0).
- VRAM estimada: no aplica en su formato nativo (se ejecuta en NPU). El tamaño empaquetado de BFP8 es de 9,535 GB y el de BFP4 de 7,163 GB.
- Para uso en GPU/CPU es necesario desempaquetar a bf16 con `tensix_bfp.packed` de tensix-bfp-gptq; en ese caso se requiere memoria suficiente para un checkpoint bf16 de 8B (aproximadamente 16 GB de pesos más overhead).
- Opciones de despliegue: tensix-runner (nativo), o Transformers tras desempaquetar a bf16. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia medidos: 29,3 tok/s en decodificación (tg128) y 4.615 tok/s en prefill (pp512) en BFP8 sobre Blackhole; primer token en 110,9 ms con prompt de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 | 8B | 128.000 | BFP8 empaquetado para Tensix | Llama 3.1 Community | Hugging Face (194 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | bf16 (safetensors) | Llama 3.1 Community | Hugging Face (oficial) |
| Variante BFP4 del mismo repo | 8B | 128.000 | BFP4/BFP8 mixto para Tensix | Llama 3.1 Community | Hugging Face (mismo repo) |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a otras cuantizaciones (por ejemplo, GPTQ INT4 o AWQ) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está atado al hardware Tenstorrent Tensix: no se puede ejecutar en GPU o CPU sin desempaquetar previamente los pesos a bf16, lo que elimina la ventaja de compresión.
- Requiere versiones concretas de software (tensix-runner e4361257 o posterior, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0); versiones distintas pueden no ser compatibles.
- La cuantización introduce una divergencia numérica respecto al bf16 (KL media de 0,00085 en BFP8 y 0,02282 en BFP4); aunque pequeña, puede afectar a tareas sensibles a la precisión.
- Hereda los sesgos y riesgos de alucinación del Llama 3.1 8B Instruct original; no se documentan evaluaciones de sesgo específicas para esta versión.
- La licencia Llama 3.1 Community impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales para ciertos usos) y obliga a cumplir la Acceptable Use Policy.
- El recuento de parámetros no está verificado en el repositorio; el tamaño de pesos no debe inferirse de él.
- La información de benchmarks se limita a métricas de fidelidad y rendimiento en hardware Tenstorrent; no hay datos de calidad en tareas downstream.
- El modelo se actualizó por última vez en diciembre de 2026 y eliminó las carpetas desempaquetadas (`bfp4/`, `bfp8/`), conservando solo las empaquetadas como tiles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
- Licencia Llama 3.1: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8/blob/main/USE_POLICY.md
