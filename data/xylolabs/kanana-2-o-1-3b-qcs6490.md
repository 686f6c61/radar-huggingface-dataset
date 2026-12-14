# Xylolabs/kanana-2-o-1.3b-QCS6490

## Resumen

kanana-2-o-1.3b-QCS6490 es un paquete de inferencia precompilado del modelo multimodal kanana-2-o-1.3b de Kakao Corp, empaquetado por Xylolabs para ejecutarse íntegramente en la NPU Hexagon HTP v68 del SoC Qualcomm QCS6490. No se trata de un modelo nuevo, sino de una distribucion cuantizada y compilada a context binaries QNN de las tres modalidades del modelo original (texto, vision y audio), junto con runners en Python puro que no requieren PyTorch en el dispositivo.

El modelo base es un transformer omnimodal de 1.290 millones de parametros en el decodificador de texto (32 capas), acompañado de una torre de vision de 98,7 millones de parametros y una torre de audio de 122 millones. El paquete permite ejecutar generacion de texto, comprension de imagen y comprension de audio sin ningun fallback a CPU (`session.disable_cpu_ep_fallback=1`), lo que lo convierte en una pieza relevante para desplegar IA generativa en hardware de borde con aceleracion NPU.

Su relevancia actual reside en que demuestra un pipeline completo de cuantizacion (W4A16 en el decodificador, W8A16 en los encoders) y compilacion para un SoC de gama media-baja ampliamente usado en dispositivos industriales y de borde, con paridad exacta respecto a PyTorch BF16 en generacion codiciosa para coreano e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 32 capas + torre de vision + torre de audio), compilado a QNN context binaries para Hexagon HTP v68 |
| Parametros totales | 1.290 M (texto) + 98,7 M (vision) + 122 M (audio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (en esta compilacion) |
| Tipos de cuantizacion | W4A16 (proyecciones lineales del decodificador), W8A16 (LM head, torres de vision y audio), KV cache en UINT8, embeddings en FP16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement, derivada de kakaocorp/kanana-2-o-1.3b) |
| Formato de pesos | QNN context binaries (HTP v68), ONNX wrappers, `embed_tokens.fp16.npy`, `mel_filters_128.npy`, `rope_tables.npz` |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un transformer omnimodal con decodificador autorregresivo de 32 capas y dos encoders especializados: una torre de vision que procesa imagenes de 384x384 y las proyecta en 144 tokens con M-RoPE 3D intercalado, y una torre de audio que procesa 128 bins log-mel sobre ventanas de 5,12 segundos y las proyecta en 64 tokens. El paquete de Xylolabs no reentrena el modelo: parte de los pesos publicados por Kakao Corp (revision `5112669c1f03`) y los cuantiza y compila.

La innovacion tecnica de esta distribucion es el pipeline de compilacion: el decodificador de 32 capas se divide en cuatro shards de 8 capas compilados para `AR=64` (prefill) y `AR=1` (decodificacion), con `soc_model=93`, `htp_arch=68` y `vtcm_mb=2`. Las proyecciones lineales usan pesos INT4 simetricos por canal con activaciones UINT16, el LM head usa INT8 por canal, y la tabla de embeddings se mapea en memoria en FP16. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto autorregresiva en coreano e ingles con paridad exacta respecto a PyTorch BF16 en decodificacion codiciosa.
- Comprension de imagen: entrada de 384x384 píxeles procesada por la torre de vision y proyectada como 144 tokens visuales.
- Comprension de audio: entrada de hasta 5,12 segundos a 16 kHz mono WAV, procesada por la torre de audio y proyectada como 64 tokens.
- Razonamiento multimodal de un solo turno (imagen + texto, audio + texto).
- Ejecucion 100% en NPU Hexagon HTP v68 sin fallback a CPU.
- Runners autocontenidos en Python puro (NumPy + Pillow + soundfile + ONNX Runtime QNN) que no requieren PyTorch en el dispositivo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de voz en dispositivos de borde: el modelo procesa audio de hasta 5,12 segundos con un factor de tiempo real de 0,0125 (63,9 ms por ventana), lo que permite transcripcion y respuesta conversacional en tiempo real sobre un SoC QCS6490 sin conexion a la nube.
- Descripcion de imagenes en camaras industriales: la torre de vision procesa una imagen de 384x384 en 748,3 ms y genera descripciones en coreano o ingles, adecuado para inspeccion visual o accesibilidad en dispositivos empotrados.
- Atencion al cliente en coreano e ingles: el decodificador de 1024 tokens de contexto permite conversaciones de varios turnos en ambos idiomas con 6,95 tokens por segundo en generacion, suficiente para respuestas cortas en terminals de punto de venta o kioscos.
- Procesamiento de documentos escaneados: combinacion de vision y texto para extraer y resumir informacion de formularios o recibos en dispositivos de campo sin conectividad.
- Robots de servicio y domotica: el paquete completo (texto + vision + audio) cabe en 12 GB de RAM con un RSS de host de 230 MB para el decodificador, lo que permite integrarlo en robots con NPU Qualcomm para interaccion multimodal local.
- Prototipado de IA en el borde: los runners en Python puro y los context binaries precompilados permiten validar pipelines omnimodales en QCS6490 sin necesidad de configurar toolchains de compilacion QNN, acelerando la evaluacion de viabilidad en productos empotrados.
- Investigacion de cuantizacion: la paridad exacta frente a BF16 en generacion codiciosa y las metricas de similitud coseno publicadas (0,9860 en vision, 0,9907 en audio) lo convierten en una referencia para estudiar el impacto de W4A16 y W8A16 en modelos multimodales pequeños.

## Benchmarks y rendimiento

Medidos en una Radxa Dragon Q6A (Qualcomm QCS6490, Hexagon HTP v68, 12 GB RAM) en modo QNN `burst` con cero fallback a CPU:

| Componente | Precision | Tamano del context binary | Latencia / throughput | Paridad vs referencia | RSS host / temperatura |
|---|---|---|---|---|---|
| Decodificador de texto (1,29 B, 32 capas, ctx=1024) | W4A16 + KV UINT8 + head W8 | 740 MB (AR=1 + head) / 605 MB (AR=64) | pp128: 130,54 tok/s (980,5 ms); tg32: 6,95 tok/s (143,9 ms/token) | Coincidencia exacta codiciosa en coreano e ingles vs PyTorch BF16 | 230 MB / 50,8 °C |
| Torre de vision (98,7 M, 384x384) | W8A16 por canal | 129,2 MB | 748,3 ms mediana (747,9 ms minimo) | 0,9860 coseno vs FP32 (0,9906 vs QDQ) | 79 MB / 48,9 °C |
| Torre de audio (122 M, 5,12 s) | W8A16 por canal | 121,8 MB | 63,9 ms mediana (62,8 ms minimo, RTF 0,0125) | 0,9907 coseno vs FP32 (0,9912 vs QDQ) | 73 MB / 48,9 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- SoC objetivo: Qualcomm QCS6490 con Hexagon HTP v68 y `/dev/fastrpc-cdsp` habilitado (probado en Radxa Dragon Q6A con Radxa OS R2, kernel `6.18.2-3-qcom`, y Ubuntu 24.04).
- RAM: 12 GB en la placa de referencia; el RSS del host para el decodificador es de 230 MB, 79 MB para vision y 73 MB para audio.
- Almacenamiento: repositorio de 1,9 GB; los context binaries suman aproximadamente 740 MB (texto AR=1) + 605 MB (texto AR=64) + 129,2 MB (vision) + 121,8 MB (audio).
- No cabe en GPU de consumo convencional en este formato: los pesos estan compilados especificamente para la NPU Hexagon HTP v68 y no son ejecutables en CUDA, ROCm ni Metal.
- Despliegue: ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`) sobre Linux; runners `run_qnn_llm.py` y `run_kanana_omni.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 130,54 tok/s en prefill (pp128) y 6,95 tok/s en generacion (tg32); vision a 748,3 ms por imagen; audio a 63,9 ms por ventana de 5,12 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Despliegue en NPU de borde |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-QCS6490 (este) | 1,29 B + 98,7 M vision + 122 M audio | 1024 | texto, vision, audio | kanana-open-license | Si, HTP v68 precompilado |
| kakaocorp/kanana-2-o-1.3b (base) | 1,29 B + torres | no disponible | texto, vision, audio | kanana-open-license | Requiere compilacion propia |
| Modelos multimodales pequeños tipo Qwen2-VL-2B | ~2 B | 32k (tipico) | texto, vision | Apache 2.0 (tipico) | No precompilado para QCS6490 |
| Modelos de audio-texto pequeños tipo Whisper-small | ~244 M | no aplica (audio) | audio | MIT (tipico) | No precompilado para QCS6490 |

La comparativa directa con alternativas esta limitada porque este paquete es una compilacion especifica de hardware, no un modelo con benchmarks publicos comparables. Los datos de los modelos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens en esta compilacion, insuficiente para documentos largos o conversaciones extensas.
- Solo coreano e ingles: no se documenta soporte de castellano ni de otros idiomas.
- Ventana de audio fija de 5,12 segundos y resolucion de imagen fija de 384x384; no admite entradas variables sin recompilar.
- Dependencia estricta del hardware: los context binaries estan compilados para `soc_model=93` y `htp_arch=68`; no son portables a otras NPU o GPU.
- Licencia kanana-open-license: es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- Riesgo de alucinacion inherente al modelo base de 1,3 B; la cuantizacion W4A16 puede amplificar errores en tareas de razonamiento complejo, aunque la paridad codiciosa frente a BF16 esta verificada.
- Sin soporte documentado de tool calling, agentes o modo thinking; no apto para pipelines que requieran esas capacidades.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicacion muy reciente sin validacion comunitaria.
- Los runners requieren dependencias Python especificas y un kernel con soporte FastRPC; la configuracion incorrecta del entorno puede provocar fallos silenciosos o caidas a CPU no deseadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QCS6490
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Benchmarks del paquete: BENCHMARKS.md (incluido en el repositorio)
- Manifest con digests SHA-256: MANIFEST (incluido en el repositorio)
- Benchmarks cruzados de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE (incluido en el repositorio)
- Aviso legal: NOTICE (incluido en el repositorio)
