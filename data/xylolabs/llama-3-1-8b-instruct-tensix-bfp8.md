# Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tensix-BFP8 es una versión cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct, preparada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitectura Tensix). El modelo conserva la arquitectura transformer densa del original de Meta (8.000 millones de parámetros) y aplica cuantización en formato block-floating-point (bfloat8_b y bfloat4_b) junto con un empaquetado específico en tiles de Tensix, de modo que los pesos se cargan directamente en el hardware mediante el runtime tensix-runner.

El problema que resuelve es la brecha entre un modelo de pesos abiertos ampliamente utilizado y las NPU de Tenstorrent: los pesos estándar en bf16 no están organizados para el formato de tiles ni para los tipos numéricos que el hardware Tensix procesa de forma nativa. Xylolabs publica dos variantes en el mismo repositorio: BFP8 (atención y MLP en bfloat8_b, resto en bf16, 9,535 GB empaquetados) y BFP4 (gate/up del MLP en bfloat4_b, atención, down del MLP y LM head en bfloat8_b, resto bf16, 7,163 GB).

Es relevante para quien despliega inferencia en hardware Tenstorrent (por ejemplo, Blackhole / TT-QuietBox 2) y necesita un checkpoint listo para producción con métricas de fidelidad publicadas: la variante BFP8 presenta un KL medio de 0,00085 frente a BF16 y la BFP4 de 0,02282, medidas sobre 16.056 posiciones de texto en inglés y coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), pesos empaquetados en tiles Tensix |
| Parámetros totales | 8B (modelo base: Llama-3.1-8B-Instruct) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Llama 3.1, 128K en la model card original de Meta) |
| Tipos de cuantización | bfloat8_b y bfloat4_b (block-floating-point), con capas residuales en bf16 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); conversión a bf16 vía `tensix_bfp.packed`; safetensors como formato de repositorio |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una cuantización post-entrenamiento (PTQ) del checkpoint instruct de Llama 3.1 8B. La arquitectura subyacente es un transformer decoder-only denso con atención multi-cabeza agrupada (GQA) y las capas estándar de Llama 3.1. La innovación de esta ficha no está en el entrenamiento sino en el pipeline de cuantización: Xylolabs aplica GPTQ con formatos block-floating-point (bfloat8_b y bfloat4_b) y reorganiza los tensores en el layout de tiles que las NPU Tensix consumen de forma nativa, evitando conversiones en tiempo de ejecución.

Los datos de entrenamiento del modelo base no se detallan en la información proporcionada. La model card sí documenta el protocolo de evaluación de la cuantización: el KL medio se calcula sobre 16.056 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, con y sin plantilla de chat, y se exige un límite de 1,5 veces el KL de la referencia Q4_K_M. La variante BFP4 queda en 0,02282 y la BFP8 en 0,00085 de KL medio frente a BF16. Además, se verifica que 32 tokens greedy generados en dispositivo coinciden con transformers sobre los mismos pesos, y que las capas 0, 16 y 31 alcanzan un PCC de al menos 0,99997.

## Capacidades

- Generación de texto instructiva y conversacional multi-turno, heredada del checkpoint Llama-3.1-8B-Instruct.
- Razonamiento general, resolución de problemas y matemáticas a nivel de modelo de 8B.
- Generación y comprensión de código.
- Soporte de tool calling y function calling (capacidad del modelo base; no se documenta en esta ficha un formato específico adicional).
- Capacidades multilingües limitadas a los ocho idiomas declarados: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Ejecución en NPU Tensix con decodificación trazada (traced decode) y sin MTP (multi-token prediction) en las mediciones publicadas.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think en la información proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un asistente conversacional directamente sobre NPU Blackhole usando tensix-runner, aprovechando el prefill de 4.615 tok/s (BFP8) o 4.710 tok/s (BFP4) para prompts de 512 tokens.
- Servicio de chat de baja latencia en dispositivo: el primer token se genera en 110,9 ms (BFP8) o 108,7 ms (BFP4) con un prompt de 512 tokens, adecuado para interfaces interactivas donde el tiempo hasta la primera respuesta es crítico.
- Generación por lotes en entornos con restricciones de potencia: la variante BFP8 consume 63,8 W en decodificación y la BFP4 70,1 W, lo que permite planificar el consumo energético de un nodo de inferencia.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar el par BFP4/BFP8 del mismo repositorio para medir el impacto de la precisión numérica en la calidad de salida con el KL publicado como referencia.
- Integración en pipelines de transformers: quien no disponga de NPU puede desempaquetar los pesos a bf16 con `tensix_bfp.packed` y ejecutar el modelo en GPUs convencionales con la librería transformers.
- Asistencia de código en entornos de desarrollo con aceleradores Tenstorrent: generación de fragmentos y explicaciones de código en inglés o en los idiomas soportados, con contexto de conversación.
- Procesamiento de documentos multilingües: resumen y extracción de información en alemán, francés, italiano, portugués, hindi, español y tailandés, dentro de los límites de contexto del modelo base.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización y de rendimiento en hardware, no benchmarks de calidad tipo MMLU o HumanEval.

| Métrica | BFP4 | BFP8 |
|---|---|---|
| KL medio frente a BF16 | 0,02282 | 0,00085 |
| Tamaño empaquetado (GB) | 7,163 | 9,535 |
| Prefill pp512 (tok/s) | 4.710 | 4.615 |
| Primer token, prompt de 512 tokens (ms) | 108,7 | 110,9 |
| Decode tg128 (tok/s) | 33,7 | 29,3 |
| Decode a profundidad 4096 (tok/s) | 31,6 | 27,9 |
| Potencia en decodificación (W) | 70,1 | 63,8 |

Condiciones: un chip Blackhole de una placa p300c, batch 1, decodificación simple sin MTP, decodificación trazada, relojes de fábrica, media de 3 ejecuciones con tensix-runner `70287df` sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, en concreto un chip Blackhole de placa p300c (TT-QuietBox 2) según las mediciones publicadas.
- Software: tensix-runner versión `e4361257` o posterior y TT-NN 0.83.0.
- VRAM estimada: no disponible; el modelo está pensado para memoria de NPU, no para VRAM de GPU. El tamaño empaquetado es de 9,535 GB (BFP8) y 7,163 GB (BFP4).
- GPU recomendadas: no aplica para la ruta nativa. Para la ruta desempaquetada a bf16 vía transformers se requiere hardware capaz de alojar un modelo de 8B en bf16 (aproximadamente 16 GB de pesos más overhead), aunque este dato no se especifica en la información proporcionada.
- ¿Cabe en GPU de consumo? La versión desempaquetada a bf16 podría ejecutarse en GPUs con suficiente memoria, pero no se documentan requisitos concretos en la información disponible.
- Opciones de despliegue: tensix-runner (ruta nativa en NPU) y transformers tras desempaquetar con `tensix_bfp.packed`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; decodificación de 29,3 a 33,7 tok/s y primer token en torno a 110 ms en Blackhole.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Tensix-BFP8 (este) | 8B | no disponible | Tiles Tensix (bfloat8_b/bfloat4_b) | Llama 3.1 | Hugging Face, requiere tensix-runner |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (modelo base) | safetensors bf16 | Llama 3.1 | Hugging Face |
| Cuantizaciones GGUF Q4_K_M de Llama 3.1 8B | 8B | 128K | GGUF | Llama 3.1 | Hugging Face, llama.cpp |

La comparación con alternativas de cuantización para GPU (GPTQ, AWQ, GGUF) no está disponible en la información proporcionada en términos de métricas equivalentes; el único punto de referencia citado es el KL de Q4_K_M, usado como umbral (1,5 veces) para validar las variantes BFP.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos empaquetados solo se cargan con tensix-runner y NPU Tensix; no son utilizables directamente en GPUs sin desempaquetar a bf16.
- La variante BFP4 introduce una degradación medible (KL medio 0,02282 frente a 0,00085 de BFP8); para tareas sensibles a la precisión conviene usar BFP8.
- Las evaluaciones de fidelidad se limitan a inglés y coreano; no se documenta la calidad en el resto de idiomas declarados.
- Riesgo de alucinación inherente al modelo base Llama 3.1 8B, no mitigado por la cuantización.
- Sesgos conocidos del modelo base no documentados en esta ficha.
- Licencia Llama 3.1 Community License con Acceptable Use Policy: el uso comercial está permitido con condiciones (entre ellas, la denominación "Built with Llama" y restricciones de la política de uso aceptable); conviene revisar el texto completo antes de producción.
- El repositorio ha cambiado de estructura varias veces (eliminación de carpetas desempaquetadas el 2026-12-12); verificar la versión de tensix-runner y las rutas antes de desplegar.
- No se documentan requisitos de memoria del dispositivo ni límites de contexto efectivos en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
