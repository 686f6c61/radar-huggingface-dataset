# nnopt-dev/cellgemma-e4b-LiteRT

## Resumen

CellGemma E4B es un modelo de Google DeepMind especializado en biología computacional de célula única (single-cell). A partir de texto en lenguaje natural genera una lista ordenada de genes y, en una segunda etapa, predice vectores de expresión génica y log-fold-change. Esta ficha cubre el port a LiteRT realizado por nnopt-dev, que permite ejecutar el modelo en un smartphone Android de forma local.

El repositorio contiene los grafos LiteRT del modelo cuantizado a INT8 (GPTQ, escalas por canal de salida) junto con el runner de Android de nnopt. La etapa 1 (el modelo de lenguaje CellGemma) se ejecuta en la GPU Adreno 840 y la etapa 2 (ExpressionDecoder) en la NPU Hexagon HTP v81 del Snapdragon 8 Elite Gen 5 (SM8850), con el tokenizador y la reconstrucción en CPU. El modelo base es `google/cellgemma-e4b`, de arquitectura no detallada en la información disponible, con un tamaño de repositorio de 8,6 GB.

La relevancia de este port es que demuestra inferencia de un modelo biológico especializado completamente en dispositivo, sin conexión a la nube, con resultados verificados contra el código de referencia del modelo original. Es un caso práctico de despliegue on-device con reparto de carga entre GPU y NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base google/cellgemma-e4b; el port usa grafos LiteRT con LM en GPU y ExpressionDecoder en NPU) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la verificación usó un prompt de 4.084 tokens) |
| Tipos de cuantizacion | INT8 (GPTQ, escalas por canal de salida) para el LM; FP16 para el ExpressionDecoder en NPU; tablas de embedding y PLE en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT/TFLite (cellgemma.tflite, embed.i8, ple.i8, grafos del decoder); el checkpoint original en safetensors se descarga aparte para reconstruir las tablas bf16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `google/cellgemma-e4b` (transformer, MoE u otra), ni los datos de entrenamiento, número de tokens o si hubo RLHF/DPO. Lo que sí se documenta es el pipeline de inferencia en dos etapas: la etapa 1 es el modelo de lenguaje CellGemma, que recibe texto y produce una lista de genes ordenada; la etapa 2 es un ExpressionDecoder que, a partir de esa lista, genera vectores de expresión y log-fold-change para líneas celulares concretas (tahoe y k562).

El port de nnopt introduce una innovación de despliegue: reparte la carga entre la GPU (OpenCL, LiteRT 2.3.1) para el LM y la NPU (Qualcomm QNN 2.50.0, HTP v81) para el ExpressionDecoder, con compilación AOT para el SoC SM8850 y fallbacks en FP32 para GPU. Las tablas de embedding y PLE se mantienen en bf16 (las del checkpoint original) para preservar la fidelidad, mientras que los pesos del LM se cuantizan a INT8 con GPTQ. No se emplea decodificación especulativa.

## Capacidades

- Generación de texto especializada en biología de célula única: convierte una consulta en lenguaje natural en una lista de genes ordenada por relevancia.
- Predicción de expresión génica y log-fold-change (etapa 2) para líneas celulares tahoe y k562.
- Ejecución completamente on-device en un smartphone Android, sin conexión a la nube.
- Reparto de cómputo entre GPU (LM) y NPU (ExpressionDecoder) con el runtime LiteRT y QNN.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información.

## Casos de uso

- Análisis transcriptómico de campo: un investigador introduce una consulta en lenguaje natural en el móvil y obtiene una lista de genes candidatos y vectores de expresión sin enviar datos sensibles a servidores externos, gracias a la inferencia local en GPU y NPU.
- Investigación clínica en entornos sin conectividad: el modelo se ejecuta íntegramente en el dispositivo, lo que permite usar CellGemma en laboratorios o zonas con red limitada.
- Prototipado rápido de hipótesis génicas: la latencia de la etapa 2 (106 ms por petición) permite iterar sobre listas de genes y observar la expresión predicha de forma interactiva.
- Validación de pipelines bioinformáticos: el runner produce salidas en JSON (`out.json`) y métricas (`m.json`), lo que facilita integrar los resultados en flujos de análisis existentes.
- Demostración de despliegue on-device para modelos científicos: sirve como referencia para portar otros modelos de dominio específico a hardware móvil con reparto GPU/NPU.
- Evaluación de cuantización INT8 en dominios científicos: permite medir el impacto de la cuantización GPTQ (98,5 % de acuerdo en el siguiente token) sobre un modelo biológico antes de adoptarlo en producción.

## Benchmarks y rendimiento

Resultados verificados por nnopt en un Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, Android 16) contra el código de referencia del modelo:

| Metrica | Valor |
|---|---|
| Acuerdo en el siguiente token | 98,5 % (umbral mínimo 93,0 %, precisión INT8) |
| Cosine de tensores etapa 2 (ExpressionDecoder) | 0,99999 |
| Error relativo etapa 2 | 0,56 % (umbral: al menos 0,99 de cosine, como máximo 10 % de error) |
| Prefill | 70,8 tokens/s |
| Decode | 4,28 tokens/s |
| Time to first token | 57,66 s (prompt de 4.084 tokens) |
| Tiempo de carga | 6,36 s |
| Memoria pico | 5.628 MB |
| Petición etapa 2 | 106 ms |
| Grafos NPU en modo all-DISPATCH | 2 de 2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Dispositivo verificado: Samsung Galaxy S26+ con Snapdragon 8 Elite Gen 5 (SM8850), Android 16.
- Memoria: aproximadamente 6 GB de RAM libre en el dispositivo y unos 18 GB de almacenamiento libre en `/data/local/tmp`.
- GPU: Adreno 840 para el modelo de lenguaje (OpenCL vía LiteRT 2.3.1).
- NPU: Hexagon HTP v81 para el ExpressionDecoder (QNN 2.50.0).
- Host de compilación: Linux x86-64 o macOS arm64 con bash, curl, unzip, python3 y shasum o sha256sum; NDK r27d para compilar el runner.
- Opciones de despliegue: runner propio de nnopt vía adb (`build.sh`, `deploy.sh`, `run.sh`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que el formato es LiteRT/TFLite para Android.
- Latencia y throughput: prefill de 70,8 tokens/s, decode de 4,28 tokens/s, time to first token de 57,66 s con prompt de 4.084 tokens y 106 ms por petición de la etapa 2.
- Sin `INPUTS_DIR`, el build usa las tablas INT8 incluidas y el acuerdo es menor; no corresponde al build verificado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (biología de célula única on-device) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El port está verificado únicamente en un Samsung Galaxy S26+ (SM8850); no se garantiza su funcionamiento en otros dispositivos o SoCs.
- La cuantización INT8 introduce una degradación medible: el acuerdo en el siguiente token es del 98,5 %, no del 100 %.
- El build sin `INPUTS_DIR` usa las tablas INT8 incluidas y presenta menor acuerdo; no es el build verificado.
- El modelo base solo está documentado para las líneas celulares tahoe y k562 en la etapa 2.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura de idiomas ni limitaciones de contexto del modelo base.
- La licencia es Apache 2.0, lo que permite uso comercial, pero el runtime QNN de Qualcomm se obtiene aparte desde Maven Central bajo la licencia de Qualcomm, no bajo Apache 2.0.
- El modelo está orientado a investigación biológica; sus predicciones no deben usarse como diagnóstico clínico sin validación independiente.
- Requiere unos 6 GB de RAM libre y 18 GB de almacenamiento, lo que limita su uso a dispositivos de gama alta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/cellgemma-e4b-LiteRT
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Carpeta del port verificado: https://huggingface.co/nnopt-dev/cellgemma-e4b-LiteRT/tree/main/sm8850-gpu-int8
- nnopt: https://nnopt.dev
