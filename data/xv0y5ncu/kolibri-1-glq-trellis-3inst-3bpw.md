# xv0y5ncu/Kolibri-1-GLQ-trellis-3inst-3bpw

## Resumen

Kolibri-1-GLQ-trellis-3inst-3bpw es una cuantización a 3,0 bits por peso (bpw) del modelo Kolibri-1-BF16 de Aleph Alpha, publicada por el usuario xv0y5ncu. Emplea GLQ (trellis-coded quantization QTIP TCQ en variante `3inst`, junto con transformada de Hadamard aleatorizada y LDLQ) para comprimir los pesos manteniéndolos en memoria y decodificándolos al vuelo mediante kernels CUDA fusionados. El resultado es un checkpoint de aproximadamente 30,8 GB que permite servir un modelo de 78B parámetros con arquitectura MoE en una GPU de 24 GB combinando offload a CPU.

La relevancia de esta ficha radica en que el checkpoint demuestra un caso real de despliegue de un MoE grande con ventana de 262.144 tokens sobre hardware de consumo-profesional (una L4 de 23 GiB), con cifras medidas de rendimiento: unos 31 tok/s por stream en decodificación single-stream con el contexto completo. El modelo base es de tipo MoE con capacidades de razonamiento, tool calling y modo thinking configurable por petición.

La información disponible se limita a la model card y a los metadatos de Hugging Face; no se han publicado datos detallados sobre la arquitectura interna del modelo base ni sobre benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags; arquitectura interna del base no detallada) |
| Parametros totales | ~78B (según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GLQ 3,0 bpw (trellis/QTIP TCQ variante `3inst` + RHT + LDLQ); checkpoint cuantizado, no se listan otras cuantizaciones de este repo |
| Idiomas soportados | de, en (según metadatos; el tag incluye también ar) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers; requiere plugin de vLLM `aleph-alpha-inference` y `glq`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint base `Aleph-Alpha/Kolibri-1-BF16`. La técnica GLQ aplica cuantización con codebook trellis (QTIP TCQ, variante `3inst`) a 3,0 bpw uniformes —tasa nativa del trellis, una sola pasada de decodificación sin apilamiento de residuos—, combinada con transformada de Hadamard aleatorizada (RHT) y LDLQ. El SQNR medio de pesos reportado es de 15,94 dB sobre 27.900 capas cuantizadas, con calibración de 512 muestras × 2048 tokens de WikiText-2. Los pesos permanecen comprimidos en memoria y se decodifican al vuelo mediante kernels CUDA fusionados.

El modelo base es un MoE (según los tags) con soporte de razonamiento y tool calling. La model card menciona 384 expertos por capa en el contexto del análisis de concurrencia, y hace referencia a MTP (multi-token prediction) como opción para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Razonamiento con modo thinking configurable por petición mediante `reasoning_effort` (`low`, `medium`, `high` o `none`).
- Tool calling / function calling, con parser específico `kolibri1` en vLLM y soporte de auto tool choice.
- Razonamiento multi-paso y uso en agentes (soportado vía parsers de razonamiento y tool calling).
- Ventana de contexto de 262.144 tokens, apta para documentos largos.
- Decodificación especulativa opcional mediante MTP.
- Capacidades multilingües limitadas a los idiomas declarados (de, en; el tag incluye ar).
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Atención al cliente automatizada en alemán e inglés: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, suficiente para arrastrar historial extenso o documentación de producto sin truncar.
- Generación de código en producción con tool calling: los parsers `kolibri1` de razonamiento y tool calling permiten integrarlo en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas.
- Agentes autónomos multi-paso: el modo thinking configurable (`low`/`medium`/`high`) permite ajustar el coste de razonamiento según la tarea, útil en flujos de planificación y ejecución de herramientas.
- Análisis de documentos largos: con 262k tokens de contexto, es adecuado para resumir o extraer información de contratos, informes o expedientes extensos en alemán.
- Despliegue en hardware limitado: al caber en una GPU de 24 GB con offload a CPU, permite servir un modelo de 78B en entornos con presupuesto de VRAM restringido (por ejemplo, una L4 o una RTX 4090) donde un BF16 completo no cabría.
- Procesamiento por lotes de bajo coste: la cuantización a 3 bpw reduce el footprint de memoria, lo que abarata el almacenamiento y la carga del checkpoint en pipelines offline.
- Evaluación e investigación de cuantización: el checkpoint sirve como caso de estudio reproducible de GLQ a 3 bpw sobre un MoE grande, con cifras de rendimiento medidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de rendimiento de inferencia medidas con `vllm bench serve` (128 tokens de entrada, 256 de salida, `ignore_eos`, warmup descartado) en una L4 de 23,0 GiB con vLLM 0.29.0 y glq 0.8.28:

| Concurrencia | Por stream | Agregado | TTFT | Tiempo por token de salida |
|---|---|---|---|---|
| 1 | 30,76 tok/s (rango 30,66–30,83 en 3 repeticiones) | 29,0 tok/s | 313 ms | 32,5 ms |
| 32 | 1,72 tok/s | 49,4 tok/s (1 repetición) | 17,8 s | 580 ms |

El autor advierte que la concurrencia apenas escala (32 streams devuelven 1,70× la tasa agregada con 17,8× de latencia por stream) porque bajo offload el paso está limitado por PCIe, y que la causa está confundida con el valor de `GLQ_MOE_ARENA_MAX_TOKENS=1`.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa ~30,8 GB en disco; con offload a CPU se sirve en una GPU de 23,0 GiB (L4) usando `--cpu-offload-gb 28 --cpu-offload-params experts`.
- GPU recomendadas: L4 (23 GiB) verificada; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo con offload: sí, con una GPU de 24 GB (RTX 4090 o similar) más RAM de sistema suficiente para el offload (el ejemplo usa 28 GB de offload a CPU).
- Opciones de despliegue: vLLM 0.29.0 con el plugin `aleph-alpha-inference` (1.0.0 verificado) y `glq` 0.8.28; transformers 5.20.1. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Variables de entorno relevantes: `GLQ_MOE_EXPERT_CACHE` (presupuesto en GiB del arena de expertos; `0` o sin definir lo desactiva) y `GLQ_MOE_ARENA_MAX_TOKENS` (ancho máximo del paso de decodificación; debe ajustarse a `--max-num-seqs` y a MTP). El arena requiere CUDA graphs (`--enforce-eager` lo penaliza).
- Latencia y throughput: ~31 tok/s por stream en single-stream con contexto completo en L4; 49,4 tok/s agregados con 32 streams.
- Muestreo recomendado: `temperature=1.0, top_p=0.97, top_k=128`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolibri-1-GLQ-trellis-3inst-3bpw | ~78B (MoE) | 262.144 | GLQ 3,0 bpw | apache-2.0 | HF, requiere plugin vLLM + glq |
| Aleph-Alpha/Kolibri-1-BF16 | ~78B (MoE) | 262.144 (según base) | BF16 | apache-2.0 | HF |
| Otras cuantizaciones de Kolibri-1 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de calidad frente a alternativas; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No hay resultados de benchmarks de calidad publicados; el impacto de la cuantización a 3 bpw sobre la precisión de tareas concretas no está cuantificado en la información disponible.
- El despliegue requiere dos dependencias específicas: el plugin `aleph-alpha-inference` (que fija una única versión menor de vLLM, 0.29.x) y `glq`. Sin el plugin, vLLM falla con error de arquitectura desconocida.
- El orden de instalación importa: instalar `glq[vllm]` arrastra una versión de vLLM incompatible con el plugin; debe instalarse `glq` sin el extra.
- La concurrencia escala mal bajo offload (limitada por PCIe); para tráfico concurrente hay que subir `GLQ_MOE_ARENA_MAX_TOKENS` y volver a medir.
- El arena de expertos necesita CUDA graphs; `--enforce-eager` reduce su beneficio.
- Las cifras de rendimiento están acotadas a la ejecución y tarjeta medidas (L4 de 23 GiB); no se midió un brazo sin arena, por lo que no se cuantifica su contribución.
- Idiomas declarados limitados a alemán e inglés (el tag incluye árabe, pero la model card solo declara de y en).
- Riesgo de alucinación y sesgos no evaluados en la información disponible.
- El modelo base es de terceros (Aleph Alpha); la licencia apache-2.0 se aplica al checkpoint cuantizado según los metadatos, pero conviene verificar las condiciones del base.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/Kolibri-1-GLQ-trellis-3inst-3bpw
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1-BF16
- Repositorio GLQ: https://github.com/cnygaard/glq
- Papers referenciados en los tags: arxiv:2406.11235, arxiv:2512.11614, arxiv:2601.17858
