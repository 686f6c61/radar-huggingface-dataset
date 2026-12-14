# Xylolabs/LFM3-1.7B-QC

## Resumen

LFM3-1.7B-QC es una distribucion precompilada del modelo LiquidAI/LFM3-1.7B para aceleracion en NPU Qualcomm Hexagon HTP v68. Xylolabs empaqueta los binarios de contexto QNN (formato nativo de Qualcomm para ejecucion en el Hexagon Tensor Processor) junto con un runner en Python puro que usa NumPy, `tokenizers` y ONNX Runtime QNN. El objetivo es ejecutar el modelo integramente en la NPU del SoC sin fallback a CPU, algo poco habitual en modelos de 1.700 millones de parametros.

El modelo subyacente es un hibrido de 24 capas que combina 13 capas ShortConv con ventana de 7 (convoluciones separables en profundidad con compuerta) y 11 capas de atencion GQA (6 de atencion completa con RoPE parcial y 5 de ventana deslizante de 256 tokens). La cuantizacion es W4A16: pesos INT4 por canal calibrados con AWQ y GPTQ ponderado por Hessiano, cabecera LM y compuertas de atencion en INT8, y caches KV en UINT8 nativo.

Es relevante porque demuestra que un modelo de lenguaje de 1,7 B puede ejecutarse a 10,5 tokens por segundo en decodificacion y 227 tokens por segundo en prefill sobre un SoC de gama media (QCS6490) con 12 GB de RAM, sin GPU dedicada. Esto abre la puerta a inferencia local en dispositivos de borde con NPU integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas (13 ShortConv con ventana 7 + 11 GQA, de las cuales 6 con atencion completa y RoPE parcial y 5 con atencion de ventana deslizante 256) |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en la configuracion medida; el modelo base puede soportar mas, pero no se detalla en la informacion disponible |
| Tipos de cuantizacion | W4A16: pesos INT4 por canal (AWQ + GPTQ), activaciones UINT16; cabecera LM W8A16; compuertas de atencion W8; KV cache UINT8 |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh), japones (ja) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Binarios de contexto QNN para Hexagon HTP v68, mas `embed_tokens.fp16.npy` y tablas RoPE en `.npz` |

## Arquitectura y entrenamiento

La arquitectura del modelo base LFM3-1.7B es un transformer hibrido que alterna capas de convolucion ShortConv con capas de atencion GQA. Las ShortConv son convoluciones separables en profundidad con compuerta de 7 taps, que capturan dependencias locales de forma eficiente en computo. Las capas de atencion se dividen en 6 capas de atencion completa con RoPE parcial y 5 capas de atencion con ventana deslizante de 256 tokens, lo que reduce el coste cuadratico en contextos largos. El modelo se divide en 4 shards para su despliegue en la NPU.

La distribucion LFM3-1.7B-QC no reentrena el modelo: parte de los pesos de LiquidAI/LFM3-1.7B (commit `f382538cba9c`) y aplica cuantizacion W4A16 mediante AWQ con plegado de canales y GPTQ ponderado por Hessiano para las proyecciones lineales. Las compuertas de salida de atencion por cabeza y la cabecera LM se mantienen en INT8 por canal. Los taps de ShortConv se ejecutan como multiplicaciones-acumulaciones explicitas de 7 taps en UINT16, y las caches KV usan E/S nativa UINT8. Todos los shards del transformer y la cabecera LM se ejecutan al 100 % en Hexagon HTP v68 con `session.disable_cpu_ep_fallback=1`, es decir, sin respaldo en CPU. No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto en ingles, coreano, chino y japones.
- Razonamiento y matematicas basicas: en las pruebas en silicio real se obtuvieron salidas exactas como `Paris.`, `391` y `대한민국의 수도는 서울입니다.`.
- Ejecucion integra en NPU Qualcomm Hexagon HTP v68 sin fallback a CPU.
- Prefill y decodificacion optimizados mediante binarios de contexto QNN separados para `AR=1` (decodificacion) y `AR=64` (prefill).
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo puede ejecutarse en un SoC Qualcomm con Hexagon HTP v68 (por ejemplo, QCS6490) sin GPU dedicada, gestionando conversaciones de hasta 1.024 tokens de contexto con 10,5 tokens por segundo en decodificacion. Es adecuado para asistentes embebidos en dispositivos con restricciones termicas y de memoria (244 MB de RSS en host).
- Clasificacion y generacion de texto en coreano, chino y japones en dispositivos moviles: al soportar estos idiomas junto con ingles, puede usarse para respuestas localizadas en aplicaciones de mensajeria o interfaces de voz en mercados asiaticos.
- Procesamiento de lenguaje natural en tiempo real en robots o drones: el prefill de 227 tokens por segundo y la carga del modelo en 2,14 s permiten arranques rapidos y respuestas interactivas en sistemas embebidos con NPU.
- Prototipado de inferencia en NPU para investigacion: el runner `run_lfm3_qc.py` y los binarios QNN permiten evaluar el rendimiento de un LLM cuantizado en Hexagon sin necesidad de compilar desde cero.
- Generacion de codigo ligero y autocompletado en entornos de desarrollo embebidos: con 1.700 millones de parametros y cuantizacion W4A16, el modelo cabe en 1 GB de huella de contexto y puede ofrecer sugerencias en editores sobre hardware con NPU.
- Benchmarking comparativo de NPUs: el repositorio incluye datos de referencia entre NPUs y un script `--bench` para medir throughput `pp128` y `tg32`, util para evaluar el rendimiento de distintos SoC Qualcomm.

## Benchmarks y rendimiento

Mediciones realizadas en QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel `6.18.2-3-qcom`) en modo QNN `burst` sin fallback a CPU, con `ctx_len=1024`, el 14 de diciembre de 2026:

| Metrica | Valor |
|---|---|
| Precision | W4A16 + UINT8 KV + W8A16 LM head + W8 compuertas de atencion |
| Huella de binarios de contexto | 1.005,6 MB (AR=1 + head) / 747,6 MB (AR=64) |
| Tiempo de carga del modelo | 2,14 s |
| Prefill (`pp128`) | 227,44 tokens/s (562,8 ms), 8,95x frente a 4 x Cortex-A78 CPU (25,41 tokens/s) |
| Decodificacion (`tg32`) | 10,51 tokens/s (95,18 ms por token) |
| RSS host / temperatura pico | 244 MB / 59,0 °C |
| Paridad frente a PyTorch BF16 | 3/3 coincidencia top-1 exacta (coseno 0,9738 EN, 0,9803 math, 0,9676 KO) |

## Requisitos de hardware

- VRAM/RAM: no aplica VRAM dedicada; el modelo se ejecuta en NPU Hexagon HTP v68 con 12 GB de RAM del sistema (QCS6490 DragonWing). La huella de los binarios de contexto es de 1.005,6 MB (AR=1) y 747,6 MB (AR=64), y el RSS del host es de 244 MB.
- GPU recomendadas: no aplica; el modelo esta compilado especificamente para la NPU Hexagon HTP v68 de Qualcomm. No se menciona soporte para GPU NVIDIA, AMD o Intel.
- Cabe en GPU consumer: no, porque el formato es QNN para NPU Hexagon, no tensores estandar (safetensors/GGUF) para GPU.
- Opciones de despliegue: ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`) en una placa Linux Qualcomm con `/dev/fastrpc-cdsp` habilitado, usando el script `run_lfm3_qc.py`.
- Latencia y throughput: prefill de 227,44 tokens/s (562,8 ms para `pp128`), decodificacion de 10,51 tokens/s (95,18 ms por token), carga en 2,14 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-QC | 1.700 M | 1.024 tokens (configuracion medida) | LFM Open License v1.0 | Hugging Face, solo NPU Hexagon HTP v68 |
| LiquidAI/LFM3-1.7B (base) | 1.700 M | No disponible en la informacion | LFM Open License v1.0 | Hugging Face, pesos estandar |
| No disponible | - | - | - | - |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La distribucion esta compilada exclusivamente para Qualcomm Hexagon HTP v68; no es portable a GPU, CPU generica ni otras NPU sin recompilacion.
- El contexto medido es de 1.024 tokens; no se detalla si el modelo base soporta ventanas mayores en esta configuracion.
- La cuantizacion W4A16 introduce perdida de precision frente al modelo BF16 original (coseno 0,9738 en ingles, 0,9803 en matematicas, 0,9676 en coreano), aunque la coincidencia top-1 fue exacta en las 3 pruebas realizadas.
- Riesgo de alucinacion inherente a modelos de 1.700 millones de parametros; no se han publicado evaluaciones de seguridad o sesgos.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva estandar como Apache 2.0 o MIT.
- Solo se documentan capacidades de generacion de texto; no hay soporte de tool calling, agentes, vision ni audio.
- El modelo base no incluye informacion sobre datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Benchmarks del modelo: https://huggingface.co/Xylolabs/LFM3-1.7B-QC/blob/main/BENCHMARKS.md
- Manifest: https://huggingface.co/Xylolabs/LFM3-1.7B-QC/blob/main/MANIFEST
- Datos comparativos entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
