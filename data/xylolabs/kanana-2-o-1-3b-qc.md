# Xylolabs/kanana-2-o-1.3b-QC

## Resumen

kanana-2-o-1.3b-QC es un paquete de inferencia precompilado para el NPU Qualcomm Hexagon HTP v68 del modelo omnimodal kakaocorp/kanana-2-o-1.3b (1.3B parametros, 32 capas, contexto de 1024 tokens). Lo publica Xylolabs, que ha cuantizado y compilado los binarios de contexto QNN y ha incluido runners en Python puro (NumPy, Pillow, soundfile y ONNX Runtime QNN) para ejecutar texto, vision y audio sin PyTorch en placas con SoC Qualcomm.

El modelo base es un transformer omnimodal con torre de vision (98.7M parametros, entrada 384x384 que se proyecta a 144 tokens con M-RoPE 3D entrelazado), torre de audio (122M parametros, 128 bins log-mel, ventanas de 5.12 s que se proyectan a 64 tokens) y decodificador de texto de 32 capas. La cuantizacion emplea W4A16 en las proyecciones lineales, cache KV en UINT8 y cabeza LM en W8A16, con todas las modalidades ejecutandose al 100 % en el NPU (sin fallback a CPU).

Es relevante porque demuestra inferencia omnimodal completamente en dispositivo (edge) sobre hardware Qualcomm de gama media, con cifras medidas en placa real (QCS6490 DragonWing): 130.54 tokens/s en prefill y 6.95 tokens/s en decodificacion para el decodificador de texto, y una fidelidad prácticamente idéntica al modelo BF16 de referencia en coreano e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer omnimodal (decodificador de texto de 32 capas + torre de vision + torre de audio), compilado a binarios de contexto QNN para Hexagon HTP v68 |
| Parametros totales | 1.29B en el decodificador de texto, 98.7M en la torre de vision, 122M en la torre de audio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantizacion | W4A16 (INT4 per-channel simetrico con activaciones UINT16) en proyecciones lineales; W8A16 en cabeza LM, torre de vision y torre de audio; cache KV en UINT8; embeddings en FP16 mapeados en memoria |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License (license: other, license_name: kanana-open-license) |
| Formato de pesos | Binarios de contexto QNN para Hexagon HTP v68 (shards de 8 capas), ONNX wrappers, `embed_tokens.fp16.npy`, `rope_tables.npz`, `mel_filters_128.npy`; tokenizer y config de Hugging Face |

## Arquitectura y entrenamiento

El modelo base kakaocorp/kanana-2-o-1.3b es un transformer omnimodal de 1.3B parametros con decodificador de texto de 32 capas y dos torres perceptuales: vision (98.7M, entrada 384x384, 144 tokens con M-RoPE 3D entrelazado) y audio (122M, 128 bins log-mel, ventana de 5.12 s, 64 tokens). El paquete QC divide el decodificador de texto en cuatro shards de 8 capas compilados para `AR=64` (prefill) y `AR=1` (decodificacion), con `soc_model=93`, `htp_arch=68` y `vtcm_mb=2`.

Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable del paquete QC es la ejecucion 100 % en NPU con `session.disable_cpu_ep_fallback=1`, cuantizacion mixta W4A16/W8A16 con cache KV en UINT8, y runners autocontenidos sin dependencia de PyTorch en placa. Los binarios ocupan 740 MB (AR=1 + cabeza) y 605 MB (AR=64) para texto, 129.2 MB para vision y 121.8 MB para audio.

## Capacidades

- Generacion de texto autoregresiva en coreano e ingles con contexto de 1024 tokens.
- Comprension de imagenes (image-text-to-text) con entrada de 384x384 proyectada a 144 tokens mediante M-RoPE 3D entrelazado.
- Comprension de audio (speech-to-text) con ventanas de hasta 5.12 s a 16 kHz mono, 128 bins log-mel y 64 tokens de salida.
- Razonamiento multimodal combinando texto, imagen y audio en una misma conversacion.
- Modo conversacional multi-turno (pipeline image-text-to-text, tag conversational).
- Inferencia completamente en dispositivo sobre NPU Qualcomm Hexagon HTP v68, sin fallback a CPU.
- No se mencionan tool calling, function calling ni capacidades de agentes en la informacion disponible.

## Casos de uso

- Asistentes de voz en dispositivo: el modelo procesa audio de hasta 5.12 s (16 kHz mono) y responde en texto con 63.9 ms de latencia mediana en el codificador de audio, adecuado para interfaces conversacionales en placas Qualcomm sin conexion a la nube.
- Descripcion de imagenes en camaras o dispositivos IoT: la torre de vision acepta 384x384 y produce 144 tokens en 748.3 ms, permitiendo generar descripciones o responder preguntas sobre capturas en el propio dispositivo.
- Traduccion y asistencia coreano-ingles: el modelo base soporta ambos idiomas y el paquete QC mantiene coincidencia exacta en decodificacion greedy frente a PyTorch BF16 en coreano e ingles, lo que lo hace apto para tareas linguisticas en produccion.
- Aplicaciones de accesibilidad: lectura de documentos o pantallas (imagen) y transcripcion de voz (audio) combinadas con generacion de texto, todo en un SoC de gama media con 12 GB de RAM.
- Prototipado de IA en el borde (edge AI): los runners `run_qnn_llm.py` y `run_kanana_omni.py` permiten validar pipelines omnimodales en placas como Radxa Dragon Q6A con Ubuntu 24.04 y `/dev/fastrpc-cdsp` habilitado.
- Evaluacion de cuantizacion y compilacion QNN: el paquete incluye manifiesto con digests SHA-256 y benchmarks por modalidad, util para comparar precision y latencia entre configuraciones de NPU.
- Benchmarking de NPU: el script `--bench` mide throughput pp128/tg32 y permite comparar el rendimiento entre distintos SoC Qualcomm con HTP v68.

## Benchmarks y rendimiento

Mediciones en QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel `6.18.2-3-qcom`), modo QNN `burst`, sin fallback a CPU:

| Componente | Precision | Tamano binario | Latencia / throughput | Paridad vs referencia | RSS / Temp |
|---|---|---|---|---|---|
| Decodificador de texto (1.29B, 32L, ctx=1024) | W4A16 + KV UINT8 + cabeza W8 | 740 MB (AR=1) / 605 MB (AR=64) | pp128: 130.54 tok/s (980.5 ms); tg32: 6.95 tok/s (143.9 ms/token) | Coincidencia greedy exacta en coreano e ingles vs PyTorch BF16 | 230 MB / 50.8 °C |
| Torre de vision (98.7M, 384x384) | W8A16 per-channel | 129.2 MB | 748.3 ms mediana (747.9 ms min) | 0.9860 coseno vs FP32 (0.9906 vs QDQ) | 79 MB / 48.9 °C |
| Torre de audio (122M, 5.12 s) | W8A16 per-channel | 121.8 MB | 63.9 ms mediana (62.8 ms min, RTF 0.0125) | 0.9907 coseno vs FP32 (0.9912 vs QDQ) | 73 MB / 48.9 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el paquete completo ocupa 1.9 GB en disco; en ejecucion el decodificador de texto consume 230 MB de RSS, la torre de vision 79 MB y la de audio 73 MB. El dispositivo de referencia tiene 12 GB de RAM.
- GPU/NPU recomendados: Qualcomm Hexagon HTP v68 (QCS6490 DragonWing, Radxa Dragon Q6A). Los binarios estan compilados para `soc_model=93`, `htp_arch=68`, `vtcm_mb=2`.
- No cabe en GPU consumer convencional: los binarios son especificos de QNN/HTP v68 y no son ejecutables en CUDA, ROCm ni Metal.
- Despliegue: ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`) sobre Linux con `/dev/fastrpc-cdsp` habilitado. Requiere Python con NumPy, Pillow, soundfile, tokenizers y huggingface-hub; no requiere PyTorch en placa.
- Latencia y throughput estimados: 130.54 tok/s en prefill (pp128) y 6.95 tok/s en decodificacion (tg32) para texto; 748.3 ms por imagen 384x384; 63.9 ms por ventana de audio de 5.12 s.
- No se mencionan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-QC (Xylolabs) | 1.29B texto + 98.7M vision + 122M audio | 1024 | Texto, imagen, audio | Kanana Open License | Hugging Face, binarios QNN para HTP v68 |
| kakaocorp/kanana-2-o-1.3b (base) | 1.3B | no disponible en la informacion | Texto, imagen, audio | Kanana Open License | Hugging Face |
| Alternativas de 1-2B en NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- Solo soporta coreano e ingles; no hay datos de otros idiomas.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Ventana de audio maxima de 5.12 s por segmento; audios mas largos requieren troceado.
- Resolucion de imagen fija en 384x384 con 144 tokens de salida.
- Riesgo de alucinacion inherente a modelos de 1.3B; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos no documentados en la informacion disponible.
- Licencia Kanana Open License: es necesario revisar los terminos del archivo LICENSE antes de uso comercial; no es una licencia permisiva estandar.
- Los binarios estan compilados exclusivamente para Qualcomm Hexagon HTP v68; no son portables a otras plataformas sin recompilacion.
- Dependencia de versiones concretas de ONNX Runtime QNN (1.27.0 / 2.9.0) y de `/dev/fastrpc-cdsp`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- El paquete no incluye soporte de tool calling ni agentes segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Benchmarks del paquete: BENCHMARKS.md (en el repositorio de Hugging Face)
- Manifiesto: MANIFEST (en el repositorio de Hugging Face)
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
