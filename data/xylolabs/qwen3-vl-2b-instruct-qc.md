# Xylolabs/Qwen3-VL-2B-Instruct-QC

## Resumen

Qwen3-VL-2B-Instruct-QC es una distribucion precompilada del modelo multimodal Qwen3-VL-2B-Instruct de Qwen, empaquetada por Xylolabs Inc. como binarios de contexto QNN para el acelerador Hexagon HTP v68 de Qualcomm, junto con un runner en Python puro. El objetivo es ejecutar un modelo de vision-lenguaje de 2.000 millones de parametros integramente en la NPU del SoC, sin caida a CPU (`session.disable_cpu_ep_fallback=1`), sobre dispositivos edge como el QCS6490 DragonWing.

El paquete combina una torre de vision de 384x384 con inyeccion de caracteristicas DeepStack de tres niveles y un decodificador de texto de 28 capas con atencion GQA (16 cabezas de consulta, 8 de clave/valor, head_dim 128, hidden_size 2048) y M-RoPE 3D intercalado. La cuantizacion es agresiva: vision en W8A16 y texto con QuaRot + W4A16, capas L2/L21..27 en W8, KV en UINT8 y cabeza lm_head en W8.

Su relevancia radica en que demuestra inferencia multimodal real sobre NPU de bajo consumo (48,4 C de temperatura maxima, RSS de 245-265 MB) con paridad verificada frente a PyTorch BF16 en ingles, matematicas y coreano. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer 384x384 con DeepStack (3 niveles) + decodificador transformer de 28 capas, GQA, M-RoPE 3D |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en la configuracion medida (`ctx_len=1024`) |
| Tipos de cuantizacion | Vision W8A16; texto QuaRot + W4A16 + L2/L21..27-W8 + KV UINT8 + head W8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN), empaquetado ONNX |
| Libreria | onnxruntime 1.27.0 + onnxruntime-qnn 2.9.0 |
| Tamano del repo | 3,0 GB |
| Hardware objetivo | Qualcomm Hexagon HTP v68 (QCS6490 DragonWing) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La torre de vision procesa imagenes de 384x384 y produce 144 tokens fusionados mas tres mapas DeepStack que se inyectan en el decodificador de texto. El decodificador consta de 28 capas con atencion GQA (16 cabezas Q, 8 cabezas KV, head_dim 128, hidden_size 2048) y M-RoPE 3D intercalado para posiciones espaciales y temporales. Todo el grafo, vision incluida, se ejecuta en Hexagon HTP v68 mediante ONNX Runtime QNN.

No se dispone de informacion sobre el entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO). La cuantizacion aplicada por Xylolabs emplea QuaRot para el decodificador de texto con pesos W4A16, manteniendo capas concretas (L2 y L21-L27) en W8, KV en UINT8 y cabeza en W8. El repositorio incluye un runner en Python puro (`run_qwen3_vl_qc.py`) y binarios de contexto QNN con footprints de 1.076,4 MB (AR=1 + lm_head) y 769,2 MB (AR=64).

## Capacidades

- Generacion de texto y respuesta a instrucciones en modo conversacional.
- Comprension de imagen y texto (image-text-to-text): VQA de escena, descripcion de imagenes.
- OCR sobre imagenes (verificado con la cadena "Okanana" en silicio real).
- Razonamiento matematico basico (paridad verificada en tareas EN/math/KO).
- Capacidades multilingues en ingles, chino y coreano.
- Ejecucion 100% en NPU Hexagon HTP v68 sin fallback a CPU.
- Soporte de prefill por lotes (pp128) y decodificacion autoregresiva (AR=1 y AR=64).
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente visual en dispositivos edge: el modelo responde preguntas sobre imagenes capturadas por camara en un SoC QCS6490, con latencia de 710,2 ms para la torre de vision y 139,16 ms por token generado, adecuado para aplicaciones de campo sin conexion a la nube.
- OCR embebido en terminales industriales: lectura de etiquetas, matriculas o documentos en dispositivos con NPU Hexagon, aprovechando la paridad verificada en OCR frente a PyTorch BF16.
- Descripcion de escenas para accesibilidad: generacion de descripciones en una frase de imagenes en tiempo real en hardware de bajo consumo (48,4 C de temperatura maxima, RSS de 245-265 MB).
- Clasificacion y moderacion visual en el borde: analisis de imagenes en camaras IP o dispositivos IoT que requieren inferencia local por privacidad y latencia.
- Demostraciones y prototipos de IA multimodal en Qualcomm: validacion de pipelines ONNX Runtime QNN sobre HTP v68 con el runner incluido (`run_qwen3_vl_qc.py --image ... --prompt ...`).
- Benchmarking comparativo entre NPUs: el repositorio enlaza datos cruzados de NPU (`npu-benchmarks`) para comparar throughput de prefill (186,58 tok/s) y decode (7,19 tok/s) entre plataformas.
- Aplicaciones multilingues en ingles, chino y coreano en entornos embebidos, como interfaces de voz con componente visual en mercados asiaticos.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel 6.18.2-3-qcom), modo QNN `burst`, sin fallback a CPU, `ctx_len=1024`, 2026-12-14:

| Metrica | Valor |
|---|---|
| Torre de vision (384x384 -> 144 tokens + 3 mapas DeepStack) | 710,2 ms; 551,65 MB; coseno 0,9977 / 0,9905 / 0,9910 (DeepStack) y 0,9326 (pooler) vs FP32 |
| Footprint binario de contexto de texto | 1.076,4 MB (AR=1 + lm_head) / 769,2 MB (AR=64) |
| Prefill (pp128) | 186,58 tokens/s (686,0 ms) |
| Decode (tg32) | 7,19 tokens/s (139,16 ms por token) |
| RSS del host / temperatura pico | 245-265 MB / 48,4 C |
| Paridad vs PyTorch BF16 | 3/3 coincidencia top-1 QDQ en CPU (EN/math/KO); texto exacto EN/math/KO, OCR ("Okanana") y VQA de escena en silicio real |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing, Radxa Dragon Q6A, 12 GB RAM).
- Memoria: footprint de contexto de 1.076,4 MB (AR=1) o 769,2 MB (AR=64) para texto, mas 551,65 MB para la torre de vision; RSS del host de 245-265 MB.
- No esta disenado para GPU consumer (RTX 4090, A100, H100); los binarios son especificos de QNN/HTP v68.
- Despliegue: ONNX Runtime 1.27.0 con `onnxruntime-qnn` 2.9.0; runner incluido `run_qwen3_vl_qc.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 186,58 tok/s en prefill (pp128) y 7,19 tok/s en decode (tg32) en QCS6490.
- Latencia de vision: 710,2 ms por imagen 384x384.
- Temperatura pico: 48,4 C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct-QC (este) | 2B | 1024 (config. medida) | Hexagon HTP v68 (QNN) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | No disponible en la informacion | GPU/CPU generico | Apache 2.0 | Hugging Face |
| Otros modelos VLM edge para NPU | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de alternativas equivalentes para NPU Hexagon en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en la configuracion medida; no apto para conversaciones o documentos largos.
- Solo tres idiomas soportados (en, zh, ko); el espanol no esta declarado.
- Riesgo de alucinacion inherente a modelos de 2B parametros, especialmente en VQA y OCR con imagenes de baja calidad.
- Cuantizacion agresiva (W4A16 en texto, W8A16 en vision) con perdida de fidelidad: coseno de 0,9326 en el pooler de vision frente a FP32.
- Dependencia estricta de hardware Qualcomm Hexagon HTP v68 y versiones concretas de ONNX Runtime; no ejecutable en GPU consumer ni en CPU con rendimiento practico.
- Throughput de decode bajo (7,19 tok/s), limitante para aplicaciones interactivas de texto largo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE del repositorio para atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Benchmarks del repositorio: BENCHMARKS.md (en el propio repo)
- Manifest: MANIFEST (en el propio repo)
- Datos cruzados de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
