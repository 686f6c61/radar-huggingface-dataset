# Xylolabs/Qwen3-VL-2B-DEEPX

## Resumen

Qwen3-VL-2B-DEEPX es una compilación del decodificador de texto de Qwen/Qwen3-VL-2B-Instruct para la NPU DEEPX DX-M1, publicada por Xylolabs. No es un modelo nuevo: es un empaquetado de inferencia (formato `dxrt`/`dxnn`) que ejecuta los grafos del transformer en la NPU y delega en el host las partes no compiladas (embeddings, normalizaciones, atención, los 8 mayores inputs `down` de cada token en 13 capas y el muestreo). La torre de visión se distribuye por separado en Xylolabs/Qwen3-VL-2B-Vision-DEEPX.

El interés práctico es que permite ejecutar un modelo multimodal de 2B parámetros en hardware de borde (tarjeta M.2 DX-M1 por PCIe Gen3 x4) con pesos de 4, 6 y 8 bits (5,49 bits por peso de media) y grafos de prompt en INT8, ocupando 2,43 GiB en la tarjeta. Según las mediciones del autor, alcanza 22,3 tokens/s en decodificación y 712 ms hasta el primer token, con una fidelidad frente a FP32 de KL 0,0332 y top-1 del 90,2% en WikiText-2.

Es relevante ahora porque demuestra que un VLM de 2B puede desplegarse en NPUs de bajo consumo con pérdida de calidad acotada, aunque el ecosistema de ejecución es propietario y específico del chip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de Qwen3-VL-2B-Instruct) compilado para NPU DX-M1; torre de visión separada |
| Parametros totales | 2B (heredados del modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `--ctx 1024`) |
| Tipos de cuantizacion | Pesos de 4, 6 y 8 bits (5,49 bits por peso de media); grafos de prompt en INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos `dxnn`/`dxrt` para NPU DX-M1, más `pack/` con tokenizer, `outliers_wt.bf16` y `prefill.txt` |

## Arquitectura y entrenamiento

El modelo es una cuantización y compilación del decodificador de texto de Qwen3-VL-2B-Instruct. Los grafos de decodificación (116) y de prompt (112) se ejecutan en la NPU DX-M1 con pesos de 4, 6 y 8 bits; el host ejecuta los embeddings, las normalizaciones, la atención, el cálculo de los 8 mayores inputs `down` de cada token en 13 capas sin grafo feed-forward fusionado y el muestreo. La torre de visión vive en un repositorio aparte (Qwen3-VL-2B-Vision-DEEPX), por lo que el pipeline multimodal requiere ambos artefactos.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La innovación técnica destacable es el esquema de compilación híbrida NPU/host con cuantización mixta de 5,49 bits por peso y grafos de prompt INT8, que reduce el peso en la tarjeta a 2,43 GiB.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-VL-2B-Instruct.
- Capacidades de visión a través de la torre separada Qwen3-VL-2B-Vision-DEEPX (no incluida en este repositorio).
- Ejecución en NPU de borde DX-M1 con grafos de prompt (`--prefill`) y de decodificación.
- Muestreo en el host (`--outliers`, `--threads`, `--spin-us`).
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en dispositivos de borde: desplegar un VLM de 2B en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) para tareas de descripción de imagen o VQA en equipos con presupuesto térmico y de potencia limitado, usando la torre de visión de Qwen3-VL-2B-Vision-DEEPX junto con este decodificador.
- Asistentes locales sin conexión: aprovechar los 22,3 tokens/s de decodificación y los 712 ms de TTFT para un asistente de texto en un host x86 con NPU, sin depender de la nube.
- Clasificación y extracción de información en línea de producción: procesar documentos o capturas con prompts cortos (el ejemplo usa `--ctx 1024`) en un flujo por lotes donde el coste por token importa más que la latencia interactiva.
- Prototipado de pipelines NPU/host: usar el pack y el runtime `dx_open_vlm` para validar la integración de grafos `dxnn` en una aplicación propia antes de escalar a modelos mayores.
- Evaluación de cuantización en hardware real: comparar la fidelidad frente a FP32 (KL 0,0332, top-1 90,2% en WikiText-2) con otras configuraciones de bits para decidir el compromiso calidad/velocidad.
- Investigación en eficiencia de inferencia: estudiar el reparto NPU/host (atención y outliers en CPU, feed-forward en NPU) como caso de diseño para aceleradores de borde.

## Benchmarks y rendimiento

Mediciones del autor en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, prompt de 128 tokens de WikiText-2 y 128 tokens greedy, media de 5 ejecuciones:

| Metrica | Valor |
|---|---|
| Decodificacion | 22,3 tokens/s (44,86 ms por token) |
| Time to first token | 712 ms |
| Grafos en la tarjeta | 2,43 GiB (116 decode, 112 prompt) |
| WikiText-2 KL / top-1 vs FP32 | 0,0332 / 90,2% |
| Chat KL / top-1 vs FP32 | 0,0325 / 97,3% |
| Answer check | 30/33 (BF16: 30/33; 0 perdidos, 1 casi empate) |

Sin `--prefill`, el prompt se ejecuta token a token por los grafos de decodificación y tarda unos 4,8 s para 128 tokens.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con driver `dxm1-open` cargado; los grafos ocupan 2,43 GiB en la tarjeta.
- Host Linux x86 con el runtime `dx_open_vlm` compilado desde `dx-open-runtime` (Rust, commit 496a7ac o posterior; versiones anteriores a `e58ceda` rechazan `--prefill`).
- Host de referencia del autor: Ryzen 5 9600X con 6 hilos (`--threads 6`).
- VRAM en GPU: no aplica; el modelo no está pensado para GPU, sino para NPU DX-M1 más CPU del host.
- Despliegue: exclusivamente mediante `dx_open_vlm` del repositorio `dx-open-runtime`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 712 ms de TTFT y 22,3 tokens/s en decodificación según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-DEEPX | 2B | No disponible | 22,3 tok/s en DX-M1; KL 0,0332 vs FP32 | Apache 2.0 | Hugging Face, runtime `dx-open-runtime` |
| Qwen/Qwen3-VL-2B-Instruct | 2B | No disponible | Referencia FP32/BF16 del propio autor | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B-Vision-DEEPX | Torre de visión | No disponible | No disponible | Apache 2.0 | Hugging Face |
| llama.cpp `Q4_K_M` del base | 2B | No disponible | Comparativa en BENCHMARKS.md del autor | Apache 2.0 | llama.cpp |

No se dispone de cifras de benchmarks de los modelos comparables en la información proporcionada, salvo la referencia BF16 (30/33 en answer check) citada por el autor.

## Limitaciones y advertencias

- Dependencia total del hardware DEEPX DX-M1 y del driver `dxm1-open`; no es portable a GPU ni a CPU sin recompilar.
- El repositorio solo contiene el decodificador de texto; sin la torre de visión separada no hay capacidades multimodales.
- El runtime debe ser posterior a `e58ceda` para usar `--prefill`; versiones antiguas fallan con este pack.
- El ejemplo de uso fija `--ctx 1024`; la longitud de contexto máxima del modelo no está documentada en la información proporcionada.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen3-VL-2B-Instruct; no se documentan evaluaciones de seguridad.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 heredada del modelo base; revisar `NOTICE` para atribuciones.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- La cuantización de 5,49 bits por peso introduce degradación medible (top-1 90,2% en WikiText-2 frente a FP32).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Torre de visión: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DEEPX
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks comparativos: BENCHMARKS.md (referenciado en la model card)
- Licencia: LICENSE y NOTICE en el repositorio del modelo
