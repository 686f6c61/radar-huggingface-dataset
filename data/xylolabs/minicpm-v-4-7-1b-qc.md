# Xylolabs/MiniCPM-V-4.7-1B-QC

## Resumen

MiniCPM-V-4.7-1B-QC es un paquete de binarios cuantizados y compilados para el NPU Hexagon de Qualcomm, derivado de openbmb/MiniCPM-V-4.7-1B (revision `ad9bf379feb7`). Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y su objetivo es ejecutar un modelo de vision-lenguaje de 1B parametros en plataformas embebidas con aceleracion NPU (en concreto, QCS6490 DragonWing con Hexagon HTP v68).

El modelo base MiniCPM-V 4.7 pertenece a la saga MiniCPM-V de OpenBMB, orientada a comprension de imagen unica, multiples imagenes y video. Esta variante combina un encoder visual de 448x448 en W8A16 (64 tokens visuales por imagen) con un decoder hibrido de 24 capas: 18 capas de Gated DeltaNet y 6 capas de GQA con Partial-RoPE. Todo se empaqueta en dos context binaries QNN con pesos compartidos (AR=8 y AR=1), un head LM W8A16 y una ventana de contexto de 1024 tokens.

La relevancia practica es la inferencia multimodal totalmente local en hardware movil/embebido con licencia Apache 2.0: el paquete mide 1.445 MB de binarios, consume 420 MB de RSS y alcanza 14,21 tok/s en decodificacion sobre QCS6490 en modo burst, con precision de 67/92 frente a 70/92 del modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (18 capas) + GQA con Partial-RoPE (6 capas), 24 capas en el decoder; encoder visual ViT con compresion temprana intra-ViT |
| Parametros totales | 1B (variante de MiniCPM-V 4.7) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W8A16 (encoder visual, decoder y LM head); estado recurrente UINT16; KV cache UINT8 |
| Idiomas soportados | Ingles, chino, coreano y multilingue (segun tags) |
| Licencia | Apache 2.0 (heredada de openbmb/MiniCPM-V-4.7-1B) |
| Formato de pesos | ONNX / QNN context binaries (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El decoder sigue una arquitectura hibrida que mezcla atencion lineal y atencion completa: 18 de las 24 capas son Gated DeltaNet (recurrentes, con estado recurrente de tipo `UINT16`) y 6 son capas de GQA (Grouped Query Attention) con Partial-RoPE, lo que reduce el coste de atencion manteniendo capacidad de modelado posicional. El encoder visual procesa imagenes de 448x448 y aplica compresion temprana de tokens dentro del propio ViT (technica heredada de LLaVA-UHD v4), ademas de soportar compresion mixta 4x/16x de tokens visuales. Cada imagen se traduce en 64 tokens visuales.

El paquete QC no reentrena el modelo: es una cuantizacion y compilacion del checkpoint de OpenBMB para ONNX Runtime con el execution provider QNN. El encoder visual se ejecuta en su propio proceso y el decoder se distribuye en dos context binaries que comparten pesos con relaciones `AR=8` y `AR=1` (la relacion de admision/escalado, segun la nomenclatura del paquete), lo que permite reutilizar los mismos ficheros de pesos en distintos modos de ejecucion. El LM head tambien va en W8A16. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Comprension de imagen unica, multiples imagenes y video (heredado de MiniCPM-V 4.7).
- Generacion de texto condicionada a imagen (`image-text-to-text`).
- Reconocimiento y lectura de texto en imagenes, con buen resultado en OCR de documentos: 91 de 121 numeros leidos en 22 imagenes, frente a 89 del modelo original en BF16.
- Comprension multilingue en ingles, chino y coreano, con preguntas de evaluacion en ingles y coreano.
- Compresion configurable de tokens visuales (4x/16x) para equilibrar detalle y coste de inferencia.
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime QNN, con soporte declarado del ecosistema movil (iOS, Android, HarmonyOS en el modelo base).
- No se documenta en la informacion disponible soporte de tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Inspeccion visual en campo con dispositivos sin conectividad: el paquete corre en QCS6490 a 14,21 tok/s en decodificacion, suficiente para responder "describe esta imagen" o "lee este cartel" en un terminal industrial o movil sin enviar datos a la nube.
- Digitalizacion de facturas y tickets en un dispositivo portatil: el modelo lee 91 de 121 numeros en imagenes de facturas, tablas y texto, por lo que sirve para extraccion local de importes y referencias en comercio o logistica.
- Asistencia a personas con discapacidad visual en un dispositivo empotrado: con 420 MB de RSS y NPU dedicada, se puede mantener un asistente de descripcion de escena en tiempo real sin comprometer la autonomia de la bateria.
- Control de calidad visual en lineas de produccion: con 697,7 ms por imagen de 448x448 en el encoder, el sistema puede analizar hasta aproximadamente 80 imagenes por minuto si se paraleliza el encoder y el decoder en procesos separados.
- Traduccion y comprension de documentos coreanos o chinos en entornos de oficina: los tags y la evaluacion multilingue indican capacidad en los tres idiomas declarados, util en entornos de atencion en mostrador.
- Prototipado de aplicaciones VLM en Android o Linux embebido: el paquete incluye `run_minicpm_v47_qcs6490.py` y puede ejecutarse con `taskset -c 4` para fijar el modelo a un unico core Cortex-A78 y dejar el resto libres.
- Evaluacion comparativa de cuantizacion W8A16 frente a BF16: el paquete publica tablas controladas de precision, lo que facilita medir la perdida de calidad de la cuantizacion en un modelo real.

## Benchmarks y rendimiento

Rendimiento en hardware QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, un core Cortex-A78 con `taskset -c 4`, vision 448x448, `pp128`/`tg32`, `ctx_len=1024`, 2-PD, `AR=1`):

| Metrica | Valor |
|---|---:|
| Precisión | W8A16 |
| Binarios (vision + shards + head) | 1.445,0 MB |
| Vision (448x448) | 697,7 ms |
| Prefill (pp128) | 17,54 tok/s |
| Decode (tg32) | 14,21 tok/s |
| RSS / Temperatura | 420 MB / 52,4 °C |

Precision de respuestas (92 preguntas en ingles y coreano, decodificacion greedy; 4 de 96 excluidas por estar en los prompts de calibracion):

| Modelo | Aciertos |
|---|---:|
| openbmb/MiniCPM-V-4.7-1B, BF16 | 70 de 92 |
| Este paquete, W8A16, QCS6490 DragonWing | 67 de 92 |

Lectura de numeros (22 imagenes: fotos, facturas, tablas y texto; 121 numeros impresos):

| Modelo | Numeros leidos |
|---|---:|
| Original, BF16 | 89 de 121 |
| Este paquete, W8A16, QCS6490 DragonWing | 91 de 121 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks academicos similares.

## Requisitos de hardware

- Hardware objetivo declarado: QCS6490 DragonWing con Hexagon HTP v68; el paquete esta compilado para el execution provider QNN de ONNX Runtime, por lo que no es portable a GPU x86 sin reconversion.
- Almacenamiento: 2,0 GB de repositorio; 1.445,0 MB de binarios activos (vision + shards + head).
- Memoria en ejecucion: 420 MB de RSS medidos en QCS6490.
- Termica: 52,4 °C medidos en el escenario de referencia.
- No cabe en GPU consumer de NVIDIA: el formato QNN no es compatible con CUDA ni con llama.cpp. Para RTX 4090, A100, H100 o similares habria que usar el checkpoint original `openbmb/MiniCPM-V-4.7-1B` en BF16.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, instalacion via `pip install onnxruntime onnxruntime-qnn numpy pillow "tokenizers<1" huggingface-hub`, descarga con `hf download`, y ejecucion con `run_minicpm_v47_qcs6490.py` y `qnn_multipd.py`. En placa con `fastrpc` 1.0.7 hace falta ademas `sudo apt install fastrpc-dev`.
- Latencia y throughput: 697,7 ms por imagen de 448x448, 17,54 tok/s en prefill y 14,21 tok/s en decode sobre el hardware de referencia. No hay datos de latencia para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Xylolabs/MiniCPM-V-4.7-1B-QC | 1B | 1024 | ONNX/QNN | 67/92 en set propio; 14,21 tok/s (QCS6490) | Apache 2.0 | HF, repo comunitario |
| openbmb/MiniCPM-V-4.7-1B | 1B | no disponible | safetensors/transformers | 70/92 en el mismo set propio; 89/121 numeros | Apache 2.0 | HF oficial |
| Qwen3.5 0.8B | 0,8B | no disponible | no disponible | La model card afirma que MiniCPM-V 4.7 1B le supera en puntuacion global y eficiencia de inferencia, sin cifras | no disponible | no disponible |

Ademas, MiniCPM-V 4.6 y MiniCPM-OCR 1.0 aparecen citados en la model card como predecesores o modelos emparejados, pero no se aportan cifras para comparar directamente.

## Limitaciones y advertencias

- Paquete experimental y de proyecto comunitario: no esta afiliado ni respaldado por Qualcomm Incorporated (Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm).
- Solo ejecutable en NPU Hexagon mediante ONNX Runtime QNN; no hay ruta directa a GPU, CPU x86 ni a otros SDK.
- El contexto es de solo 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- La cuantizacion W8A16 implica una perdida medida de 3 respuestas sobre 92 (67 frente a 70) en el set propio, aunque la lectura de numeros fue ligeramente superior (91 frente a 89).
- La evaluacion se realizo con decodificacion greedy y en un conjunto propio de 92 preguntas en ingles y coreano; 4 preguntas se excluyeron por solapamiento con los prompts de calibracion, lo que sesga el resultado al alza.
- No hay datos de sesgos, alucinacion ni evaluacion de seguridad publicados en la informacion disponible.
- Riesgo de compatibilidad: el changelog del 2026-12-29 indica que los scripts `run_minicpm_v47_qcs6490.py` y `qnn_multipd.py` se reemplazaron porque las versiones antiguas podian colgar la placa; hay que volver a descargar los ficheros de pesos anteriores al 2026-12-25.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La licencia Apache 2.0 obliga a mantener los avisos de `LICENSE` y `NOTICE` del modelo base en cualquier redistribucion.

## Enlaces

- Paquete QC en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-1B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Modelo base (revision concreta): https://huggingface.co/openbmb/MiniCPM-V-4.7-1B/tree/ad9bf379feb7
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/minicpm-v-4.7-1b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del paquete (assets y scripts): https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub de MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- GitHub de MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- LLaVA-UHD v4 (tecnica de compresion intra-ViT): https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- Detalles de benchmarks del paquete: BENCHMARKS.md dentro del repositorio de Hugging Face
