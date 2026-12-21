# Xylolabs/PaddleOCR-VL-1.8-QC

## Resumen

PaddleOCR-VL-1.8-QC es una version cuantizada del modelo PaddleOCR-VL-1.8 de PaddlePaddle, distribuida por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para ejecutar inferencia sobre la NPU Hexagon de Qualcomm. El modelo base pertenece a la familia PaddleOCR-VL, orientada al analisis de documentos y reconocimiento optico de caracteres (OCR) mediante un VLM (vision-language model) de pipeline image-text-to-text. Esta variante concreta no es un checkpoint entrenable, sino un paquete de artefactos compilados y cuantizados (W8A16) listos para desplegar sobre aceleradores Hexagon HTP.

La relevancia de esta ficha radica en que muestra un caso de despliegue edge de un VLM de OCR: el encoder de vision NaViT opera a 392x392 con 196 tokens visuales tras un merge espacial 2x2, acoplado a un decoder de 18 capas con cache KV en UINT8 y contexto de 1024 tokens. El repo ocupa 2,5 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

Al tratarse de una cuantizacion para hardware especifico (QNN/Hexagon), su uso esta restringido a plataformas Qualcomm compatibles, y no se ofrecen pesos en safetensors ni GGUF para GPU o CPU generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con encoder de vision NaViT y decoder transformer de 18 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones fp16) en encoder, projector, decoder y LM head; KV cache en UINT8 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (onnxruntime-qnn); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue un esquema VLM clasico de dos torres: un encoder de vision NaViT a resolucion 392x392 que produce 196 tokens visuales tras un merge espacial 2x2, y un projector que alinea la representacion visual con el espacio del decoder. El decoder es un transformer de 18 capas con pesos W8A16 por canal, compartidos entre dos configuraciones de atencion (AR=64 y AR=1) dentro de un mismo binario de contexto, con la cabeza LM tambien en W8A16 y cache KV en UINT8. El limite de contexto es de 1024 tokens.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card indica que el entrenamiento de PaddleOCR-VL-1.8 parte de PaddleOCR-VL-1.6, pero no aporta mas detalles sobre el proceso. Esta variante QC no reentrena: solo cuantiza y compila el modelo base para la NPU Hexagon.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Comprension de documentos (document parsing) mediante pipeline image-text-to-text.
- Generacion de texto condicionada a imagen, con prompts como "OCR:".
- Soporte multilingue declarado: ingles, chino y otros idiomas (etiqueta multilingual).
- Encoder de vision NaViT con resolucion de entrada 392x392.
- Inferencia sobre NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- No se documenta soporte de tool calling, agentes, modo thinking, audio ni vision de video en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en dispositivos edge: el modelo puede ejecutarse sobre la NPU Hexagon de plataformas como QCS6490 para extraer texto de imagenes sin depender de la nube, gracias a sus binarios QNN de 681 MB (vision) y 367 MB (texto).
- Procesamiento de formularios y facturas en kioscos o terminales industriales: con contexto de 1024 tokens y 196 tokens visuales por imagen, es adecuado para documentos de una pagina con prompts de OCR acotados.
- Pipelines de OCR multilingue en ingles y chino: la etiqueta multilingual y el soporte declarado de en/zh permiten usarlo en flujos de digitalizacion con documentos en ambos idiomas.
- Prototipado de VLM de OCR en hardware Qualcomm: util para evaluar latencia y consumo en plataformas DragonWing antes de integrar el modelo en producto.
- Sistemas de lectura de etiquetas o tickets en entornos con conectividad limitada: el bajo consumo de memoria (RSS de 207 MB en el benchmark publicado) facilita su despliegue en dispositivos con recursos restringidos.
- Investigacion en cuantizacion W8A16 para VLM: sirve como referencia reproducible de un pipeline de compilacion QNN con pesos compartidos AR=64/AR=1 y cache KV en UINT8.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 392x392, ctx_len=1024, pesos compartidos AR=64/AR=1):

| Hardware | Precision | Binarios (V + T) | Vision | Prefill | Decode | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 V + W8A16 T | 681,0 + 366,9 MB | 1.557,7 ms | 776,4 tok/s | 30,15 tok/s | 207 MB / 46,1 °C |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68 en el benchmark, plataforma QCS6490 DragonWing).
- VRAM/RAM: no aplica VRAM de GPU; el benchmark reporta un RSS de 207 MB en ejecucion.
- Almacenamiento: repo de 2,5 GB; binarios QNN de 681,0 MB (vision) y 366,9 MB (texto).
- GPU recomendadas: no aplica; el modelo esta compilado para Hexagon, no para CUDA ni ROCm.
- Compatibilidad con GPU consumer: no disponible; no se distribuyen pesos en formatos ejecutables en RTX 4090 u otras GPU.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn; script `run_paddleocr_vl_qcs6490.py` incluido en el repo.
- Latencia y throughput: vision 1.557,7 ms, prefill 776,4 tok/s y decode 30,15 tok/s en QCS6490 con modo burst.
- Temperatura medida en el benchmark: 46,1 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-QC (este) | no disponible | 1024 | QNN (Hexagon) | Apache 2.0 | Hugging Face, solo NPU Qualcomm |
| PaddleOCR-VL-1.8 (base) | no disponible | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face, PaddlePaddle |
| PaddleOCR-VL-1.6 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, PaddlePaddle |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal entre la version QC y el modelo base es el formato de despliegue: la QC esta compilada y cuantizada para Hexagon, mientras que el base se distribuye para ejecucion general.

## Limitaciones y advertencias

- El modelo esta restringido a hardware Qualcomm Hexagon; no es ejecutable en GPU NVIDIA, AMD ni CPU generica con los artefactos distribuidos.
- La cuantizacion W8A16 y la cache KV en UINT8 pueden degradar la precision respecto al modelo base, aunque no se publican metricas de calidad comparativas.
- Contexto limitado a 1024 tokens, lo que restringe documentos largos o prompts complejos.
- Resolucion de vision fija a 392x392, con solo 196 tokens visuales tras el merge 2x2; documentos con texto muy pequeno pueden perder detalle.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como VLM de OCR, puede generar texto plausible no presente en la imagen.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Qualcomm.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa.
- La model card contiene notas TODO del autor sobre la licencia y el modelo base, lo que sugiere metadatos no completamente confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-QC
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/paddleocr-vl-1.8-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado: arXiv:2612.04209
