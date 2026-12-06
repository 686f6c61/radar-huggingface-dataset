# nnopt-dev/cellgemma-e4b-LiteRT

## Resumen

CellGemma-e4b es un modelo de Google DeepMind especializado en biología de célula única (single-cell), y este repositorio contiene un port del mismo a LiteRT para ejecución on-device en un Samsung Galaxy S26+. El trabajo de portado, cuantización y verificación lo ha realizado nnopt (job NN-2801CD), no Google; el modelo original sigue siendo propiedad de Google DeepMind. El resultado es un artefacto TFLite con pesos INT8 (GPTQ redondeado, escalas por canal de salida) que opera en dos etapas: el LM genera una lista de genes ordenada y un ExpressionDecoder produce vectores de expresión y log-fold-change.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una versión mejorada del base, sino de una prueba de concepto de despliegue de un modelo biológico de 4B (e4b) en hardware móvil de gama alta. El repositorio incluye los grafos AOT-compilados para el SoC Snapdragon 8 Elite Gen 5 (SM8850), tablas de embedding y PLE en bf16, y el decoder de expresión para los conjuntos tahoe y k562.

El caso de uso principal es la inferencia local de anotaciones génicas y predicción de expresión sin conexión, con una latencia de decodificación de 4,28 tokens/s y un tiempo hasta el primer token de 57,66 s para un prompt de 4.084 tokens. El repo ocupa 8,6 GB y requiere aproximadamente 18 GB de almacenamiento libre en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base google/cellgemma-e4b) con etapa 1 LM y etapa 2 ExpressionDecoder |
| Parametros totales | no disponible (etiqueta e4b sugiere ~4B, no confirmado en la informacion) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se ha probado con prompts de 4.084 tokens) |
| Tipos de cuantizacion | INT8 (GPTQ-rounded, escalas per-output-channel) para el LM; FP16 para el ExpressionDecoder; bf16 para tablas de embedding y PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (.tflite), tablas .bf16 y .i8, tokenizer.bin |

## Arquitectura y entrenamiento

El modelo base es google/cellgemma-e4b, un transformer de la familia Gemma adaptado al dominio de biología de célula única. La arquitectura de despliegue en este repositorio es de dos etapas: la etapa 1 es el modelo de lenguaje (LM) que, dado un prompt textual, produce una lista de genes ordenada; la etapa 2 es un ExpressionDecoder que, a partir de esa lista, genera vectores de expresión y log-fold-change para conjuntos de datos concretos (tahoe y k562 en esta build). El tokenizador, la construcción del prompt, la lectura de filas de embedding/PLE y la reconstrucción de la etapa 2 se ejecutan en CPU.

El port usa LiteRT 2.3.1 con acelerador GPU OpenCL para el LM (Adreno 840) y el runtime Qualcomm QNN 2.50.0 con dispatch Hexagon HTP v81 para el ExpressionDecoder. Los pesos INT8 del LM fueron generados por nnopt a partir de los pesos BF16 originales mediante GPTQ con redondeo y escalas por canal de salida; las activaciones son FP16 con acumulación FP32 en GPU. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base, ya que la model card proporcionada se centra en el port y no en el entrenamiento.

## Capacidades

- Generación de texto orientada a biología: dado un prompt, produce listas de genes ordenadas por relevancia (etapa 1).
- Predicción de expresión génica: el ExpressionDecoder genera vectores de expresión y log-fold-change (etapa 2) para los conjuntos tahoe y k562.
- Inferencia on-device completa: LM en GPU Adreno 840 y decoder en NPU Hexagon HTP v81, sin conexión a red.
- Ejecución con runtime LiteRT y QNN, con grafos AOT-compilados para SM8850 y fallbacks FP32 en GPU.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles (la model card no las declara).

## Casos de uso

- Anotación génica local en investigación de campo: un investigador puede introducir un prompt descriptivo y obtener una lista de genes candidatos ordenada sin conexión, usando el LM en la GPU del teléfono; útil en entornos sin red o con requisitos de privacidad.
- Predicción de expresión en estudios de célula única: el ExpressionDecoder permite obtener vectores de expresión y log-fold-change para tahoe y k562 directamente en el dispositivo, evitando enviar datos biológicos sensibles a la nube.
- Validación rápida de hipótesis en laboratorio: con 4,28 tokens/s de decodificación y 106 ms por petición de etapa 2, se pueden encadenar varias consultas para explorar listas de genes antes de lanzar análisis más costosos en servidor.
- Demostración de despliegue de modelos biológicos en móvil: sirve como referencia reproducible (REPRO.md, build.sh, deploy.sh) para equipos que quieran portar otros modelos Gemma a LiteRT con cuantización INT8.
- Pruebas de integración en pipelines Android: el runner `cg_run` y el script `run.sh` permiten automatizar inferencias vía adb, integrándose en pruebas de CI para validar regresiones del modelo en dispositivo real.
- Evaluación de precisión INT8 frente a referencia: la verificación reporta 98,5% de acuerdo en siguiente token (umbral 93,0%) y coseno 0,99999 en etapa 2, lo que permite usar este repo como banco de pruebas de cuantización GPTQ en hardware móvil.
- Escenarios educativos: ilustra el flujo completo de portado (fetch, build, deploy, run) con requisitos concretos de almacenamiento (~18 GB) y memoria (~6 GB), útil para formación en optimización de modelos.

## Benchmarks y rendimiento

Los únicos datos disponibles son las mediciones de verificación del port en el dispositivo, no benchmarks académicos del modelo base:

| Métrica | Resultado | Umbral / nota |
|---|---|---|
| Acuerdo en siguiente token (INT8) | 98,5% | barra ≥ 93,0% |
| Coseno etapa 2 (ExpressionDecoder) | 0,99999 | barra ≥ 0,99 |
| Error relativo etapa 2 | 0,56% | barra ≤ 10% |
| Prefill | 70,8 tokens/s | — |
| Decode | 4,28 tokens/s | — |
| Time to first token | 57,66 s | prompt de 4.084 tokens |
| Tiempo de carga | 6,36 s | — |
| Memoria pico | 5.628 MB | — |
| Petición etapa 2 | 106 ms | — |
| Grafos NPU all-DISPATCH | 2 de 2 | — |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Dispositivo verificado: Samsung Galaxy S26+ con Snapdragon 8 Elite Gen 5 (SM8850), Android 16. El port está AOT-compilado para este SoC; no se garantiza funcionamiento en otros.
- Memoria: ~6 GB de RAM libre y ~18 GB de almacenamiento libre bajo /data/local/tmp.
- GPU: Adreno 840 para el LM (OpenCL); NPU Hexagon HTP v81 para el ExpressionDecoder (QNN 2.50.0).
- Host de build: Linux x86-64 o macOS arm64 con bash, curl, unzip, python3 y shasum/sha256sum; NDK r27d se descarga a .deps/.
- Despliegue: adb, scripts deploy.sh y run.sh; runtime LiteRT 2.3.1 y QNN obtenido de Maven Central vía fetch.sh.
- No cabe en GPU consumer de escritorio en este formato: el artefacto es TFLite para móvil, no GGUF ni safetensors listos para vLLM, llama.cpp u Ollama.
- Latencia y throughput medidos: prefill 70,8 tok/s, decode 4,28 tok/s, TTFT 57,66 s, carga 6,36 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnopt-dev/cellgemma-e4b-LiteRT | no disponible (~4B por etiqueta) | no disponible | TFLite/LiteRT, INT8, on-device SM8850 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| google/cellgemma-e4b (base) | no disponible (~4B por etiqueta) | no disponible | Pesos originales BF16 (safetensors) | Apache 2.0 | Hugging Face (modelo de referencia) |
| Gemma estándar de tamaño similar | no disponible | no disponible | safetensors, GGUF, múltiples runtimes | Apache 2.0 (según variante) | Amplia |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El port está verificado únicamente en Samsung Galaxy S26+ (SM8850); en otros dispositivos los grafos AOT y el dispatch NPU pueden no funcionar.
- Sin INPUTS_DIR, build.sh usa las tablas INT8 incluidas (models/*.i8) en lugar de las bf16 reconstruidas, lo que reduce el acuerdo y no corresponde a la build verificada.
- El TTFT de 57,66 s para un prompt de 4.084 tokens es alto para uso interactivo; el decode de 4,28 tok/s limita respuestas largas.
- La etapa 2 solo cubre los conjuntos tahoe y k562 en esta build; no se documentan otros tejidos o datasets.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en la model card proporcionada.
- El runtime QNN de Qualcomm no se incluye en el repo y se descarga bajo su propia licencia, distinta de Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes, y fue creado/actualizado el 2026-12-04; no hay evidencia de uso en producción por terceros.
- Licencia Apache 2.0 permite uso comercial, pero la verificación y el soporte del port son responsabilidad de nnopt, no de Google.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/cellgemma-e4b-LiteRT
- Carpeta del port verificado: https://huggingface.co/nnopt-dev/cellgemma-e4b-LiteRT/tree/main/sm8850-gpu-int8
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- nnopt: https://nnopt.dev
