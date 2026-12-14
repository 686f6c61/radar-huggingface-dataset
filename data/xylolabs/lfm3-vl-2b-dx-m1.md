# Xylolabs/LFM3-VL-2B-DX-M1

## Resumen

LFM3-VL-2B-DX-M1 es una compilación cuantizada a INT8 del decodificador de texto del modelo LiquidAI/LFM3-VL-2B, empaquetada en grafos DXNN v9 y un runtime de host para las NPU DEEPX DX-M1. Lo publica Xylolabs y no es un modelo entrenado desde cero, sino una conversión de inferencia optimizada para aceleradores de borde: los 114 grafos de decodificación se ejecutan como particiones únicas en NPU (`NPU 1 / CPU 0`) residentes en 1,62 GiB de LPDDR5 del DX-M1, mientras que las embeddings, RMSNorm, estados de convolución corta, atención GQA de ventana deslizante y argmax se ejecutan en el host.

El modelo base, LFM3-VL-2B, es un modelo híbrido multimodal de 2B parámetros de LiquidAI con 24 capas híbridas (ancho oculto 2048, FFN 7680) y un vocabulario de 128.000 tokens. Esta versión DX-M1 mantiene las proyecciones lineales en INT8 y las embeddings en BF16, con I/O de grafo en FP32. Es relevante porque demuestra inferencia de un modelo de lenguaje de 2B parámetros en una NPU de borde de bajo consumo con 17,12 tokens/s y una fidelidad de paridad frente a FP32 del 92,05% top-1 en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (24 capas híbridas, atención GQA de ventana deslizante + convolución corta) del modelo base LFM3-VL-2B |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (en el ejemplo de la model card se usa `--ctx 320`) |
| Tipos de cuantizacion | INT8 para proyecciones lineales y LM-head; BF16 para embeddings; FP32 para RMSNorm, convoluciones, RoPE y escalas |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`, `license: other`) |
| Formato de pesos | Grafos DXNN v9 (`.dxnn`) + pack de runtime de host (`embed.bf16`, `host.f32`, `scales.f32`, `dims.json`, `layout.txt`, `source.json`) |
| Hardware objetivo | NPU DEEPX DX-M1 (M.2, PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5) |
| Libreria / runtime | `dxrt`, `dx-open-runtime` (`dx_open_llm --lfm3`, `dxm1-open 3.1.0`, `exec_abi=3`) |
| Tamano del repo | 2,3 GB |
| Modelo base | LiquidAI/LFM3-VL-2B (commit `2c4698d322e0`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del LFM3-VL-2B de LiquidAI: un transformer híbrido de 24 capas con ancho oculto 2048, FFN de 7680, atención GQA de ventana deslizante y convolución corta (short-convolution states), con un LM-head atado de 128.000 tokens dividido en 18 shards. No se dispone de datos sobre el entrenamiento del modelo base en la información proporcionada (número de tokens, composición del dataset, RLHF/DPO, etc.).

La innovación de esta ficha es la compilación para NPU: los 114 grafos de decodificación (96 proyecciones de capa y 18 shards del LM-head atado) se compilan con `dx-com 2.5.1` como particiones únicas en NPU, con pesos INT8 en DXNN v9 e I/O de grafo en FP32. Las embeddings (`pack/embed.bf16`) permanecen en BF16 y los pesos de RMSNorm, convolución causal, tablas RoPE y escalas de entrada/salida en FP32. El manifiesto incluye metadatos de calibración por grafo y un fichero `fp32-parity.json` que reporta paridad 171/171 top-1 y coseno medio 0,9999999999997 frente a PyTorch en el decodificador FP32 de host.

## Capacidades

- Generación de texto autoregresiva del decodificador de LFM3-VL-2B (la parte de visión del modelo base no se incluye en esta compilación, que cubre solo el decodificador de texto).
- Razonamiento y respuesta a preguntas en formato chat (plantilla `<|im_start|>user ... <|im_start|>assistant`, con `<|startoftext|>`).
- Decodificación greedy verificada: 26/33 respuestas correctas en la comprobación de 33 ítems, igual que BF16, sin regresiones.
- Ejecución en NPU de borde con 17,12 tokens/s y 58,41 ms por token (TPOT), con 2,49 ms de matemáticas en host.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo thinking, visión ni audio para esta compilación.

## Casos de uso

- Asistente de chat local en dispositivos de borde: el runtime `dx_open_llm` con `--lfm3` permite ejecutar conversaciones multi-turno en una NPU DX-M1 de bajo consumo, con 1,62 GiB de memoria residente y 17,12 tokens/s, adecuado para dispositivos embebidos sin GPU.
- Clasificación y resumen de texto en el borde: el modelo puede generar resúmenes o etiquetas sobre entradas cortas (el ejemplo usa `--ctx 320`) en un host Linux con DX-M1, evitando enviar datos a la nube.
- Prototipado de pipelines de inferencia en NPU: los grafos DXNN v9 y el manifiesto con dimensiones y calibración por grafo permiten integrar el modelo en aplicaciones que usan `dx-open-runtime` y validar la paridad frente a FP32 con `fp32-parity.json`.
- Evaluación de cuantización INT8 en hardware de borde: la model card reporta paridad WikiText-2 (0,03462 KL, 92,05% top-1, PPL 120,60) y paridad de chat de 8 prompts (0,01324 KL, 94,50% top-1, PPL 113,09), útil como referencia para comparar otras cuantizaciones en DX-M1.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre DX-M1 y host Linux, el modelo es apto para aplicaciones donde los datos no pueden salir del dispositivo.
- Benchmarking cruzado de NPUs: el repositorio `npu-benchmarks` de Xylolabs y las métricas de esta ficha (carga de 1.059 ms, throughput, memoria residente) permiten comparar DX-M1 con otras NPUs en tareas de decodificación de LLM de 2B.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5, host Ryzen 5 9600X) con `dx_open_llm --lfm3` (`EXEC_BATCH`) sobre `dxm1-open 3.1.0` (`exec_abi=3`), prompt de 128 tokens, 128 tokens greedy de salida, mediana de 10 ejecuciones:

| Metrica | Valor |
|---|---|
| Grafos compilados | 114 grafos de decodificación, 114/114 `NPU 1 / CPU 0` (`dx-com 2.5.1`) |
| Memoria residente en DX-M1 | 1,62 GiB (41,3% de 3,92 GiB LPDDR5) |
| Tiempo de carga del modelo | 1.059 ms |
| Throughput de decodificación | 17,12 tokens/s (58,41 ms/token TPOT, 2,49 ms de matemáticas en host) |
| Paridad WikiText-2 vs FP32 (4.088 filas) | 0,03462 KL, 92,05% (3.763/4.088) top-1, PPL 120,60 |
| Paridad chat 8 prompts vs FP32 (291 filas) | 0,01324 KL, 94,50% (275/291) top-1, PPL 113,09 |
| Comprobación greedy de 33 ítems | 26/33 correctas vs BF16 26/33 (0 regresiones, 0 rotas) |
| Paridad decodificador FP32 de host vs PyTorch | 171/171 top-1, coseno medio 0,9999999999997 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (M.2, PCIe Gen3 x4, firmware 2.7.6) con 3,92 GiB LPDDR5; el modelo ocupa 1,62 GiB residentes (41,3% de la memoria de la NPU).
- Host Linux de 64 bits con el dispositivo `/dev/dxrt0`; el ejemplo de la model card usa un Ryzen 5 9600X.
- No cabe en GPU de consumo: el formato DXNN v9 está compilado específicamente para NPU DX-M1 y no es ejecutable en CUDA, ROCm ni CPU genérica.
- Despliegue mediante `dx-open-runtime` (`cargo build --release --bin dx_open_llm`) y descarga con `huggingface-cli download Xylolabs/LFM3-VL-2B-DX-M1`.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput medidos: 17,12 tokens/s, 58,41 ms/token TPOT, carga de 1.059 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-DX-M1 (esta ficha) | 2B (decodificador de texto) | no disponible | 17,12 tok/s en DX-M1; 92,05% top-1 vs FP32 en WikiText-2 | LFM Open License v1.0 | Hugging Face + `dx-open-runtime` |
| LiquidAI/LFM3-VL-2B | 2B | no disponible | no disponible en la información proporcionada | LFM Open License v1.0 | Hugging Face |
| Otras cuantizaciones INT8 de LFM3-VL-2B | 2B | no disponible | no disponible | LFM Open License v1.0 | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Esta compilación cubre solo el decodificador de texto del modelo base; las capacidades de visión de LFM3-VL-2B no están incluidas en los grafos DXNN.
- Dependencia estricta de hardware: requiere una NPU DEEPX DX-M1 con firmware 2.7.6 y el runtime `dx-open-runtime`; no es portable a otras plataformas.
- La cuantización INT8 introduce degradación frente a FP32: 92,05% top-1 en WikiText-2 y 94,50% top-1 en chat, con PPL de 120,60 y 113,09 respectivamente.
- No se documentan idiomas soportados ni longitud de contexto máxima; el ejemplo de la model card usa `--ctx 320`, por lo que no hay garantía de ventanas largas.
- Riesgo de alucinación inherente a un modelo de 2B parámetros; no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- La licencia LFM Open License v1.0 es `other`/`lfm1.0`; es necesario revisar sus términos antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No hay soporte documentado de tool calling, agentes ni modo thinking en esta compilación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
