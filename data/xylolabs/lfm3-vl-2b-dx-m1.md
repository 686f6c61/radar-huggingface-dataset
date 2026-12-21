# Xylolabs/LFM3-VL-2B-DX-M1

## Resumen

LFM3-VL-2B-DX-M1 es una compilación del decodificador de texto del modelo multimodal LiquidAI/LFM3-VL-2B, empaquetada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1. El paquete incluye grafos de 6 bits para la fase de decodificación y grafos INT8 que procesan el prompt en bloques de 128 tokens; el host (CPU) se encarga de las embeddings, normalizaciones, convoluciones cortas, atención y muestreo. El codificador visual se distribuye por separado en Xylolabs/LFM3-VL-2B-Vision-DEEPX.

El interés de esta ficha radica en que es un ejemplo de despliegue de un VLM de 2B parámetros sobre aceleradores de borde (edge NPU) con un runtime propio (dxrt / dx-open-runtime), orientado a escenarios de inferencia local con bajo consumo y latencia controlada. No es un modelo nuevo entrenado desde cero, sino una cuantización y compilación específica de hardware del modelo base de LiquidAI.

El repositorio ocupa 3,4 GB y se publica bajo la licencia LFM Open License v1.0 heredada del modelo base. La información disponible sobre el modelo base (idiomas, contexto, arquitectura detallada) es limitada en esta ficha y se marca como no disponible cuando no consta en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto de LFM3-VL-2B compilado para NPU DEEPX DX-M1 (grafos 6-bit decode + INT8 prompt); arquitectura interna del modelo base no disponible en la información proporcionada |
| Parametros totales | 2B (según nombre del modelo base LFM3-VL-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada formalmente; el ejemplo de uso emplea `--ctx 1024` |
| Tipos de cuantizacion | Grafos de 6 bits (decode) e INT8 (prompt, bloques de 128 tokens); cuantización del modelo base en BF16 como referencia de comparación |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Paquete propietario `dxrt` (grafos NPU + `pack/tokenizer.json`); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una compilación y cuantización del decodificador de texto de LiquidAI/LFM3-VL-2B para la NPU DX-M1. La ejecución se reparte entre la NPU (grafos de 6 bits para decode y grafos INT8 para prefill en bloques de 128 tokens) y el host, que calcula embeddings, normalizaciones, convoluciones cortas, atención y muestreo. Esta partición híbrida es la innovación técnica principal del paquete: aprovecha la NPU para las operaciones matriciales densas y deja en CPU las operaciones que no se mapean bien al acelerador.

El runtime necesario es `dx_open_llm`, construido desde `dx-open-runtime` (Rust, con `cargo build --release`) y el driver `dxm1-open`. El ejemplo de la model card usa `--prefill`, `--threads 4`, `--fast` y `--spin-us 2000`, lo que indica que el rendimiento depende sensiblemente de la configuración del host y del reparto de hilos. No se dispone de datos sobre el dataset de entrenamiento, tokens vistos, RLHF/DPO ni detalles de la arquitectura interna del modelo base (transformer, híbrido, etc.) en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy en el ejemplo de referencia (128 tokens de salida).
- Procesamiento de prompts en bloques de 128 tokens mediante grafos INT8 (`--prefill`).
- Capacidad multimodal heredada del modelo base LFM3-VL-2B, con el codificador visual distribuido aparte (LFM3-VL-2B-Vision-DEEPX).
- Ejecución en NPU de borde (DEEPX DX-M1) con runtime propio `dxrt`.
- Control de contexto configurable (`--ctx 1024` en el ejemplo).
- No consta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales en la información proporcionada.

## Casos de uso

- Inferencia de borde en dispositivos con NPU DX-M1: el paquete permite ejecutar un decodificador de 2B parámetros en hardware de bajo consumo, adecuado para equipos embebidos o industriales donde no hay GPU dedicada.
- Procesamiento de prompts cortos en local: con grafos INT8 de 128 tokens y TTFT de ~298 ms, es viable para asistentes de consulta rápida en entornos con conectividad limitada.
- Integración en pipelines de visión-lenguaje en el borde: combinado con el codificador visual separado, permite describir imágenes o responder preguntas sobre ellas sin salir del dispositivo.
- Prototipado de aplicaciones edge con runtime Rust: el repositorio `dx-open-runtime` y el binario `dx_open_llm` facilitan la integración en servicios escritos en Rust o C.
- Evaluación de cuantización 6-bit/INT8 en NPU: útil para investigadores que comparan la pérdida de calidad (KL 0.0323 en WikiText-2, 0.0090 en chat) frente a BF16.
- Despliegue en entornos aislados (air-gapped): al ser un paquete local con tokenizer y grafos incluidos, no requiere acceso a red en tiempo de inferencia.
- Benchmarking de aceleradores de borde: el paquete sirve como referencia reproducible para medir throughput y latencia de la DX-M1 con un modelo real.

## Benchmarks y rendimiento

Datos publicados en la model card para DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, prompt de 128 tokens de WikiText-2 y 128 tokens greedy de salida (media de 5 ejecuciones):

| Metrica | Valor |
|---|---:|
| Decode | 23,3 tok/s (42,89 ms/tok) |
| TTFT | 298,5 ms |
| Grafos NPU | 2,61 GiB (90 decode, 120 prompt) |
| WikiText-2 KL / top-1 | 0,0323 / 91,9% |
| Chat KL / top-1 | 0,0090 / 98,1% |
| Answer check | 27/33 (BF16: 26/33, ninguno perdido) |

La model card indica que existen comparaciones con llama.cpp `Q4_K_M`, con la release INT8 anterior y con cifras publicadas por DEEPX en `BENCHMARKS.md`, pero esos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2, PCIe 3.0 x4 en el ejemplo de referencia).
- Host x86-64 con CPU Ryzen 5 9600X en el benchmark; el reparto de hilos (`--threads 4`) sugiere que se recomienda una CPU multinúcleo.
- Memoria: los grafos NPU ocupan 2,61 GiB (90 grafos de decode y 120 de prompt); el repositorio completo pesa 3,4 GB.
- No cabe en GPU consumer estándar: el paquete está compilado específicamente para la NPU DX-M1 y no se distribuye en safetensors ni GGUF para ejecución en RTX 4090, A100 o H100.
- Despliegue: runtime `dx_open_llm` desde `dx-open-runtime` (Rust) más driver `dxm1-open` en Linux. No consta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 23,3 tok/s de decode y 298,5 ms de TTFT en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-VL-2B-DX-M1 (este) | 2B | no disponible (ejemplo con 1024) | LFM Open License v1.0 | Paquete `dxrt` para NPU DX-M1 |
| LiquidAI/LFM3-VL-2B (base) | 2B | no disponible | LFM Open License v1.0 | Pesos estándar en Hugging Face |
| LFM3-VL-2B-Vision-DEEPX | Codificador visual | no disponible | LFM Open License v1.0 | Paquete `dxrt` para NPU DX-M1 |

La comparativa con modelos de la misma categoría (VLMs de ~2B) no está disponible en la información proporcionada. La referencia más directa es el modelo base LiquidAI/LFM3-VL-2B, del que este paquete es una cuantización y compilación para hardware específico; la model card reporta que en el "answer check" el paquete obtiene 27/33 frente a 26/33 del BF16, sin pérdida de respuestas correctas.

## Limitaciones y advertencias

- Dependencia de hardware propietario: solo funciona en NPU DEEPX DX-M1 con el driver `dxm1-open` y el runtime `dx-open-runtime`; no es portable a GPU ni CPU convencionales.
- El paquete no incluye el codificador visual; para tareas multimodales hay que descargar además LFM3-VL-2B-Vision-DEEPX.
- La cuantización a 6 bits/INT8 introduce degradación medible (KL 0,0323 en WikiText-2), aunque el top-1 se mantiene en 91,9%.
- Contexto limitado en el ejemplo de uso (`--ctx 1024`); no se especifica la ventana máxima soportada.
- Idiomas soportados no disponibles en la información proporcionada.
- Licencia LFM Open License v1.0: es una licencia "other" con términos específicos; conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Codificador visual: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DEEPX
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo (no enlazado directamente en la información proporcionada)
