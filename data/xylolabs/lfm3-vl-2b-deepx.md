# Xylolabs/LFM3-VL-2B-DEEPX

## Resumen

LFM3-VL-2B-DEEPX es una compilación para NPU del decodificador de texto del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por Xylolabs. El paquete contiene grafos de 6 bits para la fase de decodificación y grafos INT8 que procesan el prompt en bloques de 128 tokens, ejecutados sobre la NPU DEEPX DX-M1; el host se encarga de los embeddings, las normalizaciones, las convoluciones cortas, la atención y el muestreo. El codificador de visión se distribuye por separado en Xylolabs/LFM3-VL-2B-Vision-DEEPX.

El objetivo es llevar la inferencia de un modelo de 2.000 millones de parámetros a hardware edge con NPU dedicada, con un footprint de grafos de 2,61 GiB y una velocidad de decodificación de 23,5 tokens por segundo en un DX-M1 M.2 conectado por PCIe 3.0 x4. Es relevante porque demuestra que un LLM de tamaño 2B con capacidades multimodales puede ejecutarse íntegramente en aceleradores de bajo consumo, sin GPU, con pérdida de calidad medida y acotada frente a BF16.

El repositorio tiene 3,4 GB, se publicó el 14 de diciembre de 2026 y utiliza la librería `dxrt` junto con el runtime `dx-open-runtime` y el driver `dxm1-open`. Es un proyecto comunitario independiente, sin afiliación con DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto del modelo base LiquidAI/LFM3-VL-2B compilado a grafos NPU (6 bits para decode, INT8 para prefill en bloques de 128 tokens); convoluciones cortas y atención ejecutadas en host |
| Parametros totales | 2B (heredados del modelo base; el repo empaqueta grafos cuantizados, no pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada en la model card; el ejemplo de ejecución usa `--ctx 1024` |
| Tipos de cuantizacion | Grafos de 6 bits (decodificación) e INT8 (prompt, bloques de 128 tokens) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiqueta `license: other`) |
| Formato de pesos | Grafos DXNN / DXRT (`graphs/`), tokenizer en `pack/tokenizer.json` |

## Arquitectura y entrenamiento

Se trata de una compilación, no de un entrenamiento nuevo. El decodificador de texto de LiquidAI/LFM3-VL-2B se divide entre la NPU DX-M1 y el host: la NPU ejecuta los grafos cuantizados (6 bits para decodificación y INT8 para el prompt en filas de 128 tokens), mientras que el host calcula embeddings, normalizaciones, convoluciones cortas, atención y muestreo. El paquete incluye 90 grafos de decodificación y 120 grafos de prompt, que ocupan 2,61 GiB en total.

El codificador de visión no está en este repositorio, sino en LFM3-VL-2B-Vision-DEEPX. La ejecución se realiza con `dx_open_llm` del proyecto dx-open-runtime (versión v0.5.0, compilada en Rust) sobre el driver `dxm1-open` 3.2.2 y el firmware 2.8.1. El ejemplo de la model card usa `--prefill` con `--threads 4`, `--fast` y `--spin-us 2000`. No se detallan datos de entrenamiento, composición del dataset ni técnicas de alineación, porque el modelo base no se ha reentrenado en este proceso.

## Capacidades

- Generación de texto autoregresiva en la NPU con muestreo greedy en el ejemplo publicado.
- Procesamiento de prompts largos en bloques de 128 tokens mediante grafos INT8.
- Capacidades multimodales heredadas del modelo base, siempre que se combine con el repositorio de visión LFM3-VL-2B-Vision-DEEPX.
- Ejecución en hardware edge con NPU DEEPX DX-M1, sin dependencia de GPU.
- Integración con el runtime `dx-open-runtime` y el driver `dxm1-open`.
- No se documentan tool calling, function calling, modo thinking ni capacidades de agente en la model card.

## Casos de uso

- Inferencia local en dispositivos edge con NPU DX-M1: el paquete permite desplegar un modelo de 2B en un M.2 de bajo consumo, sin GPU, con 23,5 tokens por segundo de decodificación y TTFT de 294,6 ms.
- Asistentes embebidos en kioscos o equipos industriales: los grafos de 2,61 GiB y la ejecución en NPU permiten generar respuestas en local con un footprint de memoria acotado y sin conexión a la nube.
- Validación de pipelines de cuantización: el repositorio sirve como referencia reproducible para medir la pérdida de calidad frente a BF16 (KL 0,0323 en WikiText-2 y 0,0090 en chat, con 91,9% y 98,1% de top-1 respectivamente).
- Prototipado de visión en edge: combinado con LFM3-VL-2B-Vision-DEEPX, permite montar un pipeline multimodal completo en hardware DX-M1.
- Pruebas de integración con el stack DEEPX: los scripts de la model card y el proyecto dx-open-suite facilitan validar el driver `dxm1-open` y el firmware en un entorno de desarrollo.
- Evaluación de despliegue en producción con requisitos de temperatura: los benchmarks se han medido con arranques a 70 °C o menos, lo que aporta una referencia para entornos con restricciones térmicas.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, firmware 2.8.1 y `dx-open-runtime` v0.5.0, con un prompt de 128 tokens de WikiText-2 y 128 tokens greedy de salida, media de 4 ejecuciones:

| Metrica | Valor |
|---|---:|
| Decode | 23,5 tok/s (42,46 ms/tok) |
| TTFT | 294,6 ms |
| Grafos NPU | 2,61 GiB (90 decode, 120 prompt) |
| WikiText-2 KL / top-1 | 0,0323 / 91,9% |
| Chat KL / top-1 | 0,0090 / 98,1% |
| Answer check | 27/33 (BF16: 26/33, sin pérdidas) |

El autor remite a `BENCHMARKS.md` para la comparación con `Q4_K_M` de llama.cpp y con las cifras publicadas por DEEPX. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2, PCIe 3.0 x4 en la medición publicada).
- Driver `dxm1-open` 3.2.2 y firmware 2.8.1 (las métricas de KL y answer check se midieron con firmware 2.7.6 y el commit `e58ceda` de `dx-open-runtime`).
- Memoria para los grafos NPU: 2,61 GiB.
- Host Linux con Rust para compilar `dx_open_llm` desde `dx-open-runtime` v0.5.0.
- Python con `tokenizers<1` para preparar los IDs del prompt.
- No requiere GPU; no se documenta compatibilidad con CUDA, llama.cpp, vLLM ni Ollama, ya que el formato es específico de DXRT/DXNN.
- Throughput estimado: 23,5 tok/s de decodificación y TTFT de 294,6 ms en la configuración medida; latencia por token de 42,46 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-DEEPX | 2B (cuantizado a 6 bits / INT8 en grafos) | no especificada (ejemplo con 1024) | NPU DEEPX DX-M1 + host Linux | LFM Open License v1.0 | Hugging Face, repo de 3,4 GB |
| LiquidAI/LFM3-VL-2B (base) | 2B | no disponible en la información | GPU/CPU convencional | LFM Open License v1.0 | Hugging Face |
| LFM3-VL-2B-Vision-DEEPX | Codificador de visión | no disponible | NPU DEEPX DX-M1 | LFM Open License v1.0 | Hugging Face |
| llama.cpp `Q4_K_M` del mismo modelo base | 2B cuantizado a 4 bits | no disponible | CPU/GPU con llama.cpp | depende del modelo base | citado en BENCHMARKS.md, sin cifras en la información disponible |

## Limitaciones y advertencias

- La licencia es la LFM Open License v1.0, con etiqueta `license: other`; conviene revisar el archivo LICENSE y NOTICE antes de cualquier uso comercial.
- El paquete solo incluye el decodificador de texto; las capacidades de visión requieren descargar LFM3-VL-2B-Vision-DEEPX por separado.
- No se especifica la longitud máxima de contexto soportada; el ejemplo usa 1024 tokens y no hay datos sobre ventanas mayores.
- No se documentan idiomas soportados; se desconoce el comportamiento multilingüe.
- Los grafos están compilados específicamente para DX-M1, por lo que no son portables a otras NPU ni a GPU sin reconversión.
- El proyecto es comunitario e independiente de DEEPX; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Riesgo de alucinación inherente al modelo base: no se han publicado evaluaciones específicas de fidelidad factual más allá del answer check (27/33 frente a 26/33 del BF16).
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación de la comunidad más allá de las cifras aportadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
- Codificador de visión: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DEEPX
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-vl-2b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de referencia tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
