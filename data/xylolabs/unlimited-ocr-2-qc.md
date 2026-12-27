# Xylolabs/Unlimited-OCR-2-QC

## Resumen

Unlimited-OCR-2-QC es un paquete de binarios de contexto QNN, cuantizados para la NPU Hexagon de Qualcomm, del modelo de visión-lenguaje baidu/Unlimited-OCR-2, orientado a reconocimiento óptico de caracteres y parsing de documentos. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm Incorporated, y va dirigido a ejecutar el modelo sobre hardware Qualcomm DragonWing/Hexagon (HTP v68) mediante ONNX Runtime QNN.

El modelo combina una torre de visión DeepEncoder de 640x640 (SAM-ViT-B + CLIP-L + proyector, en W8A16, que genera 111 tokens visuales por página) con un decodificador MoE de 12 capas y 64 expertos, enrutamiento top-6, en W4A16 con shards de pesos compartidos AR=64 y AR=1, caché KV en UINT8 y cabeza LM en W8A16. La longitud de contexto configurada en los binarios es ctx_len=1024.

Es relevante ahora porque traslada un VLM de OCR de Baidu a la NPU de un SoC Qualcomm con un reparto de memoria reducido (527,1 MB de visión y 1.511,9 MB de texto como binarios, con 196 MB de RSS en balance) y porque el modelo base de Baidu propone parsing de horizonte ilimitado mediante SR-SWA, publicando papers en arXiv. Las descargas y "likes" registrados en el repositorio son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con torre de visión DeepEncoder (SAM-ViT-B + CLIP-L + proyector) y decodificador MoE de 12 capas, 64 expertos, top-6 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE top-6 sobre 64 expertos; numero de parametros no indicado) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN); el modelo base anuncia parsing de horizonte ilimitado con SR-SWA |
| Tipos de cuantizacion | Vision y cabeza LM en W8A16; decodificador MoE en W4A16 (shards AR=64 y AR=1 con pesos compartidos); cache KV en UINT8 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | MIT (heredada de baidu/Unlimited-OCR-2) |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (repo de 2,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es un VLM de dos componentes. La parte visual es un DeepEncoder a 640x640 compuesto por SAM-ViT-B, CLIP-L y un proyector, y produce 111 tokens visuales por página; se han cuantizado a W8A16. La parte de lenguaje es un decodificador MoE de 12 capas con 64 expertos y enrutamiento top-6, cuantizado a W4A16 mediante shards de pesos compartidos con relaciones AR=64 y AR=1, caché KV en UINT8 y cabeza LM en W8A16. El contexto de los binarios es de 1024 tokens.

El entrenamiento original corresponde a baidu/Unlimited-OCR-2, del que este repositorio es una cuantizacion (base_model_relation: quantized). La model card del base menciona la innovacion SR-SWA para parsing de horizonte ilimitado y dos papers en arXiv (2610.39308 y 2606.23050), pero no se aportan detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Tampoco se especifica el proceso exacto de cuantizacion aplicado por Xylolabs.

## Capacidades

- Reconocimiento óptico de caracteres y parsing de documentos de varias páginas en modo image-text-to-text.
- Generación de texto a partir de imágenes con entrada visual codificada en 111 tokens por página.
- Capacidades multilingües, con inglés, chino y la etiqueta genérica multilingual en las fichas.
- El decodificador MoE permite una inferencia con menor coste de parámetros activos por token (enrutamiento top-6 sobre 64 expertos).
- Pensado para ejecutarse en NPU Qualcomm Hexagon mediante ONNX Runtime QNN, lo que facilita integración en dispositivos empotrados con aceleración dedicada.
- El modelo base de Baidu declara soporte de vLLM y de entrenamiento con ms-swift; estas capacidades corresponden al original, no a estos binarios QNN.
- Soporte de tool calling, function calling, agentes, modo thinking, visión general o audio: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de formularios y documentos escaneados en dispositivos con SoC Qualcomm: el modelo extrae texto mediante OCR con una torre de visión de 640x640 y devuelve transcripción estructurada, aprovechando la NPU Hexagon para consumir poca memoria (196 MB de RSS medidos).
- Parsing de documentos multipágina en aplicaciones de campo (inventarios, albaranes, partes de obra) sobre hardware DragonWing: la cuantización W4A16 del decodificador mantiene el consumo térmico en 49,6 °C, adecuado para dispositivos sin ventilación activa.
- Integración en aplicaciones móviles o de borde con ONNX Runtime: el repositorio incluye un script de ejecución (run_unlimited_ocr2_qcs6490.py) y un flujo de descarga con huggingface-hub, lo que reduce el coste de puesta en marcha en dispositivos embebidos.
- Procesamiento local de documentos sensibles sin envío a la nube: al ejecutarse entirely en la NPU local, los documentos no salen del dispositivo, lo que encaja en casos de privacidad de datos (expedientes médicos o legales).
- Sistemas de captura documental con contexto limitado por página: con 111 tokens visuales por página y un contexto de 1024 tokens, se pueden procesar páginas o fragmentos acotados en tiempo real; para documentos más largos habrá que trocear por página o pasajes.
- Prototipado de pipelines de OCR sobre NPU: el repositorio publica benchmarks en QCS6490 DragonWing (975 ms de visión, 194,72 tok/s en prefill y 7,80 tok/s en decode), lo que permite estimar el rendimiento antes de integrar en producción.
- Evaluación de modelos cuantizados en QNN frente al modelo base: permite comparar la precisión del port QNN con la del modelo baidu/Unlimited-OCR-2 en GPU/servidor, útil para decidir qué versión desplegar según el caso.

## Benchmarks y rendimiento

| Hardware | Precision | Binarios (V + T) | Vision | Prefill | Decode | RSS / Temperatura |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| QCS6490 DragonWing (Hexagon HTP v68, modo burst) | W8A16 V + W4A16 MoE | 527,1 + 1.511,9 MB | 975,0 ms | 194,72 tok/s | 7,80 tok/s | 196 MB / 49,6 °C |

Medición con entrada 640x640, ctx_len=1024 y shards AR=64/AR=1 con Vision PD aislado en un solo disparo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, OCRBench, etc.) en la información disponible.

## Requisitos de hardware

- VRAM o memoria QNN estimada: los binarios de visión y texto suman 527,1 + 1.511,9 MB, aproximadamente 2,04 GB, con 196 MB de RSS medidos en ejecución.
- GPU o aceleradores recomendados: NPU Qualcomm Hexagon (HTP v68) de la plataforma QCS6490 DragonWing; el paquete es específico para onnxruntime-qnn.
- Consumo en GPU de consumo: no disponible, ya que los binarios QNN están destinados a NPU Qualcomm; no se documenta despliegue en RTX 4090, A100, H100, etc.
- Opciones de despliegue: ONNX Runtime con onnxruntime-qnn y el script run_unlimited_ocr2_qcs6490.py; para el modelo base, Baidu documenta vLLM y entrenamiento con ms-swift.
- Latencia y throughput: 975,0 ms para la torre de visión, 194,72 tok/s en prefill y 7,80 tok/s en decode en la configuración medida (entrada 640x640, ctx_len=1024, 196 MB de RSS, 49,6 °C).

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad | Rendimiento |
| --- | --- | --- | --- | --- | --- |
| Xylolabs/Unlimited-OCR-2-QC | VLM + MoE, cuantizado para QNN | 1024 (binarios QNN) | MIT | HF (ONNX Runtime) | 975 ms visión; 194,72 tok/s prefill; 7,80 tok/s decode en QCS6490 |
| baidu/Unlimited-OCR-2 | VLM + MoE (modelo base) | no disponible (SR-SWA, horizonte ilimitado) | MIT | HF, ModelScope, Baidu AI Cloud | vLLM soportado; benchmarks de calidad no disponibles en la información |
| Alternativas de OCR open source | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de comparación cualitativa entre el modelo base y su versión cuantizada; no se aportan datos de otros modelos competidores en la información proporcionada.

## Limitaciones y advertencias

- Proyecto comunitario independiente de Xylolabs, sin afiliación, respaldo ni patrocinio de Qualcomm Incorporated; Qualcomm, DragonWing y Hexagon son marcas registradas de Qualcomm.
- Especificidad de hardware: los binarios QNN están orientados a la NPU Hexagon / QCS6490; no se documenta ejecución en GPU convencional ni en otras NPUs.
- Contexto limitado a 1024 tokens en los binarios QNN, a pesar de que el modelo base reclama parsing de horizonte ilimitado; los documentos largos requerirán troceado o procesos externos.
- La cuantización W4A16 del decodificador y W8A16 de la visión pueden degradar la precisión del OCR respecto al modelo base; no hay datos publicados de la pérdida de calidad.
- Riesgo de alucinación propio de modelos generativos de OCR en texto borroso o degradado; no hay evaluación publicada en la información.
- Sesgos conocidos: no hay información disponible sobre sesgos de idioma, dominio o tipografía.
- Uso comercial: licencia MIT declarada, sin restricciones adicionales documentadas, si bien se recomienda revisar LICENSE y NOTICE del repositorio.
- Soporte de idiomas declarado (en, zh, multilingual) sin métricas concretas por idioma; el rendimiento en castellano no está documentado.
- Repositorio sin descargas ni "likes" registrados y con fecha de creación reciente (2026-12-20), por lo que falta validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-OCR-2-QC
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/unlimited-ocr-2-qc/
- Repositorio de benchmarks de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio XylolabsInc/tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base en Hugging Face: https://huggingface.co/baidu/Unlimited-OCR-2
- Código de Baidu: https://github.com/baidu/Unlimited-OCR
- Paper de Unlimited OCR 2: https://arxiv.org/abs/2610.39308
- Paper anterior relacionado: https://arxiv.org/abs/2606.23050
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/baidu/Unlimited-OCR-2
- ModelScope: https://modelscope.cn/models/PaddlePaddle/Unlimited-OCR-2
- Documentación de Baidu Cloud: https://cloud.baidu.com/doc/OCR/s/fmr1p39gb
- Consola TextMind: https://console.bce.baidu.com/textmind/application/textParser
- ms-swift: https://github.com/modelscope/ms-swift
- vLLM: https://github.com/vllm-project/vllm
