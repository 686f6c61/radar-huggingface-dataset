# Xylolabs/LFM3-VL-2B-DEEPX

## Resumen

LFM3-VL-2B-DEEPX es una compilación del decodificador de texto del modelo multimodal LiquidAI/LFM3-VL-2B para la NPU DEEPX DX-M1, publicada por Xylolabs. No es un modelo nuevo: es una adaptación de despliegue (quantized) que convierte el decodificador de texto del modelo base en grafos ejecutables sobre la NPU de borde, con grafos de 6 bits para decodificación y grafos INT8 para el prefill del prompt en bloques de 128 tokens. El host (CPU) ejecuta las partes que no se descargan a la NPU: embeddings, normalizaciones, convoluciones cortas, atención y muestreo.

El modelo base, LiquidAI/LFM3-VL-2B, es un modelo de visión y lenguaje de 2 mil millones de parámetros de LiquidAI, con arquitectura Liquid Foundation Model (híbrida entre atención y capas de estado/convoluciones). El proyecto es relevante porque permite ejecutar localmente un modelo multimodal de 2B en hardware de borde especializado (NPU DX-M1 en formato M.2 PCIe 3.0 x4) con throughput medido de 23,5 tokens/s y un TTFT de 294,6 ms, algo orientado a dispositivos embebidos sin GPU.

El repositorio ocupa 3,4 GB e incluye los grafos DXNN, el tokenizador y la runtime asociada. La licencia es LFM Open License v1.0, heredada del modelo base. Es un proyecto independiente de la comunidad, no afiliado a DEEPX Co., Ltd.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (LFM) del base; compilado a grafos DXNN para NPU DX-M1 (6-bit decode, INT8 prompt) |
| Parámetros totales | 2B (modelo base LFM3-VL-2B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 1024 tokens en el ejemplo de uso (`--ctx 1024`); máximo del base no disponible |
| Tipos de cuantización | Grafos 6-bit (decode) e INT8 (prompt/prefill) para NPU DX-M1 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | Grafos DXNN (NPU) + `pack/tokenizer.json`; no safetensors/GGUF |
| Tamaño del repositorio | 3,4 GB |
| Librería | dxrt (runtime dx-open-runtime v0.5.0) |
| Hardware objetivo | DEEPX DX-M1 (NPU, formato M.2 PCIe 3.0 x4) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B es un modelo de visión-lenguaje de 2 mil millones de parámetros con arquitectura Liquid Foundation Model, que combina mecanismos de atención con capas de estado y convoluciones cortas. Esta compilación no incluye entrenamiento nuevo: es una adaptación de despliegue que divide la ejecución entre la NPU DX-M1 y el host. Los grafos de la NPU cubren el decodificador de texto con grafos de 6 bits para la fase de decodificación (90 grafos) y grafos INT8 que procesan el prompt en bloques de 128 tokens (120 grafos). El total de grafos ocupa 2,61 GiB.

El host (CPU) se encarga de los embeddings, las normalizaciones, las convoluciones cortas, la atención y el muestreo, con soporte de multi-hilo (`--threads 4`) para acelerar el prefill. El codificador de visión se publica por separado en Xylolabs/LFM3-VL-2B-Vision-DEEPX, por lo que esta ficha corresponde únicamente al decodificador de texto. No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto del decodificador LFM3-VL-2B (el modelo base es multimodal; la parte de visión está en el repositorio hermano Vision-DEEPX).
- Razonamiento y chat en español/inglés según el modelo base, aunque los idiomas soportados no están detallados en la información.
- Decodificación autoregresiva greedy en el ejemplo documentado (128 tokens nuevos).
- Prefill por bloques de 128 tokens con grafos INT8 y paralelización en 4 hilos del lado host.
- Capacidades multilingües: no disponibles en la información.
- Tool calling / function calling: no disponible en la información.
- Modo thinking o etiquetas think: no disponible en la información.
- Capacidad de visión: disponible únicamente si se combina con LFM3-VL-2B-Vision-DEEPX (repositorio separado).

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo puede atender diálogos multi-turno con hasta 1024 tokens de contexto en una NPU DX-M1, sin GPU ni conexión a la nube, adecuado para electrodomésticos, kioscos o terminales industriales.
- Análisis de documentos cortos en local: con 1024 tokens de contexto y 128 tokens de salida por ejecución, es viable para resúmenes breves y preguntas sobre fragmentos de texto en entornos con requisitos de privacidad.
- Automatización de formularios y clasificación de texto en el dispositivo: la ejecución local con baja latencia (TTFT 294,6 ms) permite integrarlo en flujos de preprocesamiento de datos en cajas de borde.
- Pruebas de calidad de cuantización en pipelines de borde: el repositorio incluye métricas de KL y top-1 frente a BF16 (KL 0,0090 en chat, top-1 98,1%), útil para validar si la cuantización 6-bit es aceptable antes de desplegar en producción.
- Prototipos de robótica o interfaz de voz (con ASR/TTS externos): 23,5 tok/s y baja latencia de primer token encajan en asistente de voz embebido de baja potencia.
- Investigación en despliegue de LLM en NPU: sirve como referencia reproducible para comparar DX-M1 frente a llama.cpp Q4_K_M y a las cifras publicadas por DEEPX (BENCHMARKS.md).

## Benchmarks y rendimiento

Hardware de referencia: DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, firmware 2.8.1, `dx-open-runtime` v0.5.0. Prompt de WikiText-2 de 128 tokens, luego 128 tokens greedy, media de 4 ejecuciones, cada una iniciada a 70 °C o menos.

| Métrica | Valor |
|---|---:|
| Decode | 23,5 tok/s (42,46 ms/tok) |
| TTFT | 294,6 ms |
| Grafos NPU | 2,61 GiB (90 decode, 120 prompt) |
| WikiText-2 KL / top-1 | 0,0323 / 91,9% |
| Chat KL / top-1 | 0,0090 / 98,1% |
| Answer check | 27/33 (BF16: 26/33, ninguno perdido) |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K; solo existen comparaciones con llama.cpp `Q4_K_M` y cifras publicadas de DEEPX, enlazadas en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- NPU requerida: DEEPX DX-M1 en formato M.2 PCIe 3.0 x4 (los grafos DXNN no se ejecutan en GPU convencional).
- Memoria de grafos: 2,61 GiB en la NPU (90 grafos decode de 6 bits y 120 grafos prompt INT8).
- Host CPU: se recomienda multi-hilo (el ejemplo usa `--threads 4`); el host ejecuta embeddings, norms, convoluciones cortas, atención y muestreo.
- GPU: no aplica; no hay soporte documentado en la información.
- Consumo/despliegue: no cabe en GPU consumer como modelo original; se despliega exclusivamente sobre la NPU DX-M1 mediante `dx_open_llm` de dx-open-runtime.
- Runtime: dx-open-runtime v0.5.0 (Rust, compilación con `cargo build --release`) y `dxm1-open` como driver.
- Tokenizador: `pack/tokenizer.json` con `pip install 'tokenizers<1'`.
- Latencia y throughput: 23,5 tok/s y TTFT de 294,6 ms en el banco de referencia; no disponibles para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/LFM3-VL-2B-DEEPX (este) | 2B | 1024 (ejemplo) | NPU DX-M1 | 23,5 tok/s, TTFT 294,6 ms; Chat KL 0,0090 | LFM 1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-VL-2B (base) | 2B | no disponible | GPU/CPU convencional | no disponible (BF16 de referencia para answer check) | LFM 1.0 | Hugging Face, repo público |
| LFM3-VL-2B-Vision-DEEPX (hermano) | codificador de visión | no disponible | NPU DX-M1 | no disponible | LFM 1.0 | Hugging Face, repo público |
| llama.cpp `Q4_K_M` sobre el base | 2B | no disponible | CPU/GPU estándar | comparado en BENCHMARKS.md | LFM 1.0 | comparativa citada en el repo |

No se dispone de cifras de otros modelos 2B multimodales comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una compilación dependiente de hardware: los grafos DXNN solo se ejecutan en la NPU DEEPX DX-M1; no son portables a GPU ni CPU sin reconvertir.
- El proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de esa empresa.
- La licencia LFM Open License v1.0 impone condiciones de uso comercial que deben revisarse antes de producción; hereda también la cláusula de NOTICE y LICENSE del base.
- El contexto del ejemplo es de 1024 tokens; contextos mayores no están documentados y dependen de la memoria de la NPU y del host.
- Riesgo de alucinación típico de modelos de 2B: la evaluación de answer check obtuvo 27/33 (76,5% efectivo), lo que indica que aproximadamente una de cada cuatro respuestas puede fallar en tareas de respuesta corta.
- La cuantización a 6 bits introduce pérdida medible (KL 0,0323 en WikiText-2 y 0,0090 en chat); no es equivalente a BF16 en todas las tareas.
- El repo está orientado únicamente al decodificador de texto; para visión hay que integrar además el repositorio hermano LFM3-VL-2B-Vision-DEEPX.
- Los benchmarks se realizaron con firmware 2.8.1 y runtime v0.5.0 en un Ryzen 5 9600X; el rendimiento puede variar en otras configuraciones.
- Idiomas soportados, tool calling y agentes no están documentados en la información disponible; no asumir su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Codificador de visión: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DEEPX
- Runtime: https://github.com/XylolabsInc/dx-open-runtime (tag v0.5.0)
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Comparativa de benchmarks: BENCHMARKS.md en el repositorio
- Licencia: LICENSE y NOTICE en el repositorio
- Logotipos/activos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Commit del base referenciado en la model card: https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
