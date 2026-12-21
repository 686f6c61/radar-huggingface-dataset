# Xylolabs/Unlimited-OCR-2-QC

## Resumen

Unlimited-OCR-2-QC es una distribucion cuantizada del modelo multimodal baidu/Unlimited-OCR-2, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante QNN context binaries y onnxruntime-qnn. El modelo original es un VLM orientado a OCR de horizonte ilimitado ("unlimited-horizon parsing") desarrollado por Baidu, disenado para transcribir y estructurar documentos de forma continua sin las limitaciones tipicas de ventana de contexto en tareas de parsing de paginas largas.

La variante QC mantiene la torre de vision DeepEncoder a 640x640 (SAM-ViT-B + CLIP-L + proyector, W8A16, 111 tokens visuales por pagina) y un decoder MoE de 12 capas con 64 expertos y enrutamiento top-6 en W4A16, con KV cache UINT8 y LM head W8A16. El contexto de ejecucion en esta build es de 1024 tokens. El repositorio ocupa 2,4 GB y se distribuye bajo licencia MIT.

Su relevancia actual radica en que permite desplegar OCR multimodal de alta calidad en hardware de borde Qualcomm (QCS6490 DragonWing) sin GPU dedicada, con un consumo de memoria RSS de 196 MB y temperaturas de 49,6 C en las pruebas publicadas, lo que abre la puerta a pipelines de digitalizacion documental en dispositivos empotrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con torre de vision DeepEncoder (SAM-ViT-B + CLIP-L + proyector) y decoder MoE de 12 capas y 64 expertos (top-6) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-6 de 64 expertos) |
| Longitud de contexto | 1024 tokens (ctx_len en esta build QNN) |
| Tipos de cuantizacion | W8A16 (vision y LM head), W4A16 (MoE decoder), UINT8 (KV cache) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | MIT |
| Formato de pesos | QNN context binaries (ONNX/onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base Unlimited-OCR-2 emplea una arquitectura hibrida vision-lenguaje: una torre visual DeepEncoder que combina SAM-ViT-B y CLIP-L con un proyector, que comprime cada pagina a 111 tokens visuales a resolucion 640x640, acoplada a un decoder MoE de 12 capas con 64 expertos y enrutamiento top-6. La innovacion principal del modelo original es el mecanismo SR-SWA (sliding-window attention con horizonte extendido) que da nombre a la propuesta "unlimited-horizon parsing", permitiendo procesar documentos muy largos de forma continua sin degradacion por limite de ventana.

La build QC de Xylolabs aplica cuantizacion especifica para Hexagon HTP v68: W8A16 en vision y LM head, W4A16 en el decoder MoE con shards de pesos compartidos AR=64 y AR=1, y KV cache en UINT8. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento optico de caracteres (OCR) multimodal sobre imagenes de documentos.
- Parsing de documentos multi-pagina con horizonte extendido (SR-SWA en el modelo base).
- Generacion de texto estructurado a partir de imagenes (pipeline image-text-to-text).
- Soporte multilingue: ingles, chino y otros idiomas.
- Procesamiento de imagenes a 640x640 con 111 tokens visuales por pagina.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion documental en dispositivos de borde: el modelo cabe en 196 MB de RSS y se ejecuta sobre QCS6490 DragonWing, por lo que es adecuado para escaneres, terminales industriales o dispositivos IoT que necesiten OCR local sin conexion a la nube.
- Procesamiento de facturas y formularios en campo: con 111 tokens visuales por pagina y parsing multi-pagina, permite extraer texto estructurado de documentos en entornos sin conectividad.
- Pipelines de archivo y bibliotecas: la capacidad de horizonte extendido del modelo base lo hace apto para transcribir libros, expedientes o informes de muchas paginas de forma continua.
- Automatizacion de back-office en kioscos o terminales de autoservicio: el bajo consumo (49,6 C, 196 MB RSS) facilita su integracion en hardware empotrado con restricciones termicas.
- OCR multilingue en entornos industriales: el soporte de en, zh y multilingual cubre documentos tecnicos y etiquetas en cadenas de produccion internacionales.
- Prototipado e investigacion en OCR de borde: al ser una build ONNX/QNN reproducible con script de ejecucion incluido, sirve como banco de pruebas para medir latencia y throughput en NPU Qualcomm.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 640x640, ctx_len=1024):

| Hardware | Precision | Binarios (V + T) | Vision | Prefill | Decode | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 V + W4A16 MoE | 527,1 + 1.511,9 MB | 975,0 ms | 194,72 tok/s | 7,80 tok/s | 196 MB / 49,6 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing).
- Memoria: 196 MB de RSS en ejecucion; binarios de 527,1 MB (vision) y 1.511,9 MB (texto).
- No esta disenado para GPU consumer (RTX 4090, etc.) ni para A100/H100; requiere onnxruntime-qnn y el stack QNN de Qualcomm.
- Despliegue: onnxruntime + onnxruntime-qnn, con script `run_unlimited_ocr2_qcs6490.py` incluido en el repositorio.
- Latencia y throughput medidos: vision 975,0 ms, prefill 194,72 tok/s, decode 7,80 tok/s.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta build QC (el modelo base si tiene soporte de vLLM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Unlimited-OCR-2-QC (este) | no disponible (MoE 12 capas, 64 expertos) | 1024 tokens | QNN/ONNX | MIT | NPU Qualcomm Hexagon |
| baidu/Unlimited-OCR-2 (base) | no disponible | horizonte extendido (SR-SWA) | safetensors (no confirmado) | MIT | GPU (vLLM) |
| Otros VLM OCR de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Contexto reducido a 1024 tokens en esta build QNN, muy por debajo del horizonte extendido del modelo base; puede limitar el parsing de paginas densas.
- Dependencia exclusiva del stack Qualcomm (QNN, Hexagon HTP v68); no es portable a GPU o CPU sin reconversion.
- Throughput de decode bajo (7,80 tok/s), adecuado para OCR por lotes pero no para interaccion en tiempo real.
- Riesgo de alucinacion inherente a modelos VLM en la transcripcion de texto poco legible o imagenes de baja calidad.
- Sesgos no documentados en la informacion disponible; el modelo base esta orientado a en, zh y multilingual, con cobertura incierta en otros idiomas.
- Licencia MIT permite uso comercial, pero se recomienda revisar LICENSE y NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El modelo base tiene soporte de vLLM, pero esta build QC no lo documenta; no asumir compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-OCR-2-QC
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/unlimited-ocr-2-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Paper Unlimited OCR 2: https://arxiv.org/abs/2610.39308
- Paper Unlimited OCR 1: https://arxiv.org/abs/2606.23050
- GitHub Baidu: https://github.com/baidu/Unlimited-OCR
- Demo Hugging Face Spaces: https://huggingface.co/spaces/baidu/Unlimited-OCR-2
- ModelScope: https://modelscope.cn/models/PaddlePaddle/Unlimited-OCR-2
- Baidu AI Cloud TextMind: https://console.bce.baidu.com/textmind/application/textParser
- Documentacion Baidu Cloud: https://cloud.baidu.com/doc/OCR/s/fmr1p39gb
