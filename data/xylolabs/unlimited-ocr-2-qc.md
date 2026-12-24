# Xylolabs/Unlimited-OCR-2-QC

## Resumen

Unlimited-OCR-2-QC es una distribucion cuantizada de baidu/Unlimited-OCR-2 preparada por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original es un VLM especializado en OCR de Baidu que combina un encoder visual DeepEncoder de 640x640 (torre SAM-ViT-B y CLIP-L mas proyector, con 111 tokens visuales por pagina) con un decoder MoE de 12 capas y 64 expertos, enrutamiento top-6 y ventana de contexto de 1024 tokens.

La relevancia de esta variante es que permite ejecutar el modelo de OCR directamente sobre hardware Qualcomm (HTP v68, por ejemplo QCS6490 DragonWing) mediante onnxruntime-qnn, sin GPU ni servidores, con pesos W8A16 en la torre visual y W4A16 en el MoE, cache KV en UINT8 y cabecera LM en W8A16. El repositorio ocupa 2,4 GB y se publica bajo licencia MIT, heredada del modelo base.

Se trata de un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con encoder visual DeepEncoder (SAM-ViT-B + CLIP-L + proyector) y decoder MoE de 12 capas con 64 expertos, enrutamiento top-6 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE de 64 expertos con top-6) |
| Longitud de contexto | 1024 tokens (ctx_len) |
| Tipos de cuantizacion | W8A16 (vision tower y LM head), W4A16 (MoE, shards AR=64 y AR=1), cache KV UINT8 |
| Idiomas soportados | en, zh, multilingue |
| Licencia | MIT |
| Formato de pesos | QNN context binaries (ONNX/onnxruntime-qnn) |
| Entrada visual | 640x640, 111 tokens visuales por pagina |
| Libreria | onnxruntime / onnxruntime-qnn |
| Tamano del repo | 2,4 GB |
| Pipeline | image-text-to-text |
| Modelo base | baidu/Unlimited-OCR-2 (commit cb16b920ec22) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de VLM para OCR: una torre visual DeepEncoder de 640x640 que combina un backbone SAM-ViT-B, un CLIP-L y un proyector que reduce cada pagina a 111 tokens visuales, alimentando un decoder MoE de 12 capas con 64 expertos y enrutamiento top-6. La variante QC mantiene esa arquitectura pero convierte los pesos a formatos compatibles con la NPU Hexagon de Qualcomm: W8A16 para vision y cabecera, W4A16 para el MoE con shards compartidos AR=64 y AR=1, y cache KV en UINT8. El contexto de generacion esta limitado a 1024 tokens.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base de Baidu se presenta como parte de la linea Unlimited OCR, con innovaciones como SR-SWA (ventana deslizante de alcance ilimitado, segun la documentacion de Baidu) para parsing de documentos de horizonte ilimitado, pero esos detalles pertenecen al modelo original y no al proceso de cuantizacion de Xylolabs. La cuantizacion fue realizada por Xylolabs para ejecucion en NPU, sin cambios en la arquitectura logica.

## Capacidades

- OCR de imagenes y documentos, con soporte de parsing multipagina ("Multi page parsing" en el ejemplo de uso).
- Generacion de texto a partir de imagen (pipeline image-text-to-text).
- Razonamiento multimodal basico dentro de la ventana de 1024 tokens.
- Soporte multilingue con enfasis en ingles y chino, segun los tags del modelo.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn, con modo burst y shards de pesos compartidos.
- Decodificacion con cache KV en UINT8 para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en dispositivos edge: el modelo procesa paginas de 640x640 en la NPU Hexagon de un QCS6490 con 975 ms de vision y prefill de 194,72 tok/s, adecuado para escaneo en kioscos o terminales industriales sin servidor.
- OCR en entornos con presupuesto termico y de memoria reducido: el benchmark reporta 196 MB de RSS y 49,6 grados C en QCS6490, lo que permite integrarlo en dispositivos embebidos con refrigeracion pasiva.
- Parsing multipagina de contratos y facturas: el prompt "Multi page parsing" y los 111 tokens visuales por pagina permiten encadenar paginas dentro de la ventana de 1024 tokens para extraer texto estructurado.
- Automatizacion de formularios en chino e ingles: los idiomas soportados (en, zh, multilingue) cubren documentacion bilingue comun en comercio internacional.
- Validacion de calidad de escaneos en linea de produccion: la latencia de vision de 975 ms por pagina permite inspeccionar lotes en tiempo casi real en una cadena de escaneo.
- Prototipado de pipelines OCR sobre hardware Qualcomm: la licencia MIT y la disponibilidad de binarios QNN permiten experimentar con el modelo en placas DragonWing antes de escalar a soluciones en la nube.
- Investigacion en cuantizacion de VLMs MoE: la combinacion W8A16/W4A16 con cache UINT8 y shards AR=64/AR=1 sirve como referencia reproducible para estudiar el impacto de la cuantizacion en modelos MoE.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al benchmark del modelo cuantizado en QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 640x640, ctx_len=1024, shards AR=64/AR=1 con Vision PD aislado):

| Hardware | Precision | Binarios (V + T) | Vision | Prefill | Decode | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 V + W4A16 MoE | 527,1 + 1.511,9 MB | 975,0 ms | 194,72 tok/s | 7,80 tok/s | 196 MB / 49,6 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, benchmarks OCR como OmniDocBench) en la informacion disponible. El modelo base baidu/Unlimited-OCR-2 tiene su propio paper en arXiv (2610.39308) donde podrian encontrarse metricas de calidad, pero no se incluyen en esta ficha.

## Requisitos de hardware

- VRAM/NPU: los binarios QNN suman 527,1 MB para vision y 1.511,9 MB para texto (total aproximado de 2,04 GB), con RSS de 196 MB medida en QCS6490.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA, AMD ni CPU generica en esta variante.
- No cabe en GPU consumer en el sentido habitual: esta disenado para NPU Qualcomm, no para CUDA.
- Despliegue: onnxruntime con onnxruntime-qnn, paquetes numpy, pillow, tokenizers<1 y huggingface-hub. El script de ejecucion es run_unlimited_ocr2_qcs6490.py.
- Latencia y throughput: vision 975,0 ms por pagina; prefill 194,72 tok/s; decode 7,80 tok/s en QCS6490 en modo burst.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para esta variante cuantizada; el modelo base si soporta vLLM segun la model card de Baidu.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-OCR-2-QC (este) | no disponible (MoE 64 expertos, 12 capas) | 1024 tokens | Qualcomm Hexagon NPU | MIT | Hugging Face, repo 2,4 GB |
| baidu/Unlimited-OCR-2 | no disponible | no disponible | GPU (soporta vLLM) | MIT | Hugging Face, ModelScope, Baidu AI Cloud |
| Unlimited-OCR (1.0) | no disponible | no disponible | GPU (soporta vLLM) | no disponible | Hugging Face, GitHub, ModelScope |

La comparativa se limita a las variantes de la misma familia porque no se dispone de datos de modelos OCR comparables (PaddleOCR-VL, GOT-OCR, Donut) en la informacion proporcionada. La diferencia clave de la variante QC es el objetivo de despliegue (NPU Qualcomm) y la cuantizacion W4A16/W8A16, frente al modelo base orientado a GPU.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo entrenado por Baidu con foco en en y zh, puede tener sesgos hacia esos idiomas y hacia documentos de ese contexto.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad OCR ni tasas de error en la informacion disponible; en OCR de documentos densos conviene validar la salida.
- Limitacion de contexto: ctx_len=1024 tokens es reducido para documentos largos; el parsing multipagina debe trocearse cuidadosamente.
- Idiomas: solo se declaran en, zh y multilingue generico; el rendimiento en otros idiomas no esta verificado.
- Licencia: MIT, heredada de baidu/Unlimited-OCR-2, con uso comercial permitido. Ver LICENSE y NOTICE en el repositorio.
- Caveat de produccion: es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Dependencia de hardware: solo funciona en NPU Hexagon con onnxruntime-qnn; no es portable a GPU sin reconvertir pesos.
- Modelo cuantizado: la cuantizacion W4A16 del MoE y W8A16 de vision puede degradar la precision frente al modelo base; no se publican comparativas de calidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-OCR-2-QC
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/unlimited-ocr-2-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix BFP GPTQ (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de Baidu: https://github.com/baidu/Unlimited-OCR
- Paper Unlimited OCR Works 2: https://arxiv.org/abs/2610.39308
- Paper Unlimited OCR: https://arxiv.org/abs/2606.23050
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/baidu/Unlimited-OCR-2
- ModelScope: https://modelscope.cn/models/PaddlePaddle/Unlimited-OCR-2
- Baidu Cloud OCR: https://cloud.baidu.com/doc/OCR/s/fmr1p39gb
- TextMind (Baidu AI Cloud): https://console.bce.baidu.com/textmind/application/textParser
