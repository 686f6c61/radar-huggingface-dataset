# Xylolabs/SmolVLM-256M-Instruct-QC

## Resumen

SmolVLM-256M-Instruct-QC es una cuantización del modelo multimodal SmolVLM-256M-Instruct de Hugging Face, empaquetada como context binaries QNN para la NPU Hexagon de Qualcomm. El modelo original es un vision-language model compacto de 256 millones de parámetros que procesa imagen y texto para generar respuestas en inglés; esta versión lo adapta a inferencia en hardware Qualcomm mediante ONNX Runtime con el backend QNN.

La relevancia de esta ficha radica en que permite ejecutar un modelo visión-lenguaje en dispositivos edge con NPU Hexagon (por ejemplo, la plataforma QCS6490 DragonWing) con un consumo de memoria muy bajo: el vision tower ocupa 149,8 MB y el decoder de texto 138,1 MB en precisión W8A16. El repo pesa 0,5 GB y la licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (encoder de visión + decoder de texto transformer) |
| Parámetros totales | 256M (según el modelo base SmolVLM-256M-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el decoder de texto) |
| Tipos de cuantización | W8A16 (vision encoder y text decoder); KV cache UINT8 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base SmolVLM-256M-Instruct sigue una arquitectura vision-language con un encoder de visión que procesa imágenes a resolución 512x512 y un decoder de texto tipo transformer con ventana de contexto de 1024 tokens. Esta versión QC no reentrena el modelo: cuantiza los pesos a W8A16 y los compila a context binaries QNN para ejecutarse en la NPU Hexagon (HTP v68) mediante ONNX Runtime con el proveedor QNN.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. La cuantización W8A16 mantiene las activaciones en 16 bits y los pesos en 8 bits, con KV cache en UINT8, lo que reduce el tamaño de los binarios a 149,8 MB (vision tower) y 138,1 MB (text decoder).

## Capacidades

- Generación de texto condicionada a imagen (image-text-to-text).
- Descripción de imágenes y respuesta a preguntas visuales en inglés.
- Procesamiento de imágenes a 512x512 píxeles.
- Inferencia en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento extendido (etiquetas think), visión de vídeo ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Descripción automática de imágenes en dispositivos edge: el modelo puede generar descripciones de imágenes capturadas por cámaras en hardware Qualcomm con NPU, gracias a su reducido consumo de memoria (118 MB RSS) y a la ejecución en Hexagon HTP.
- Asistencia visual en aplicaciones móviles o embebidas: integración en apps que necesitan responder preguntas sobre una imagen en local, sin conexión a la nube, aprovechando la latencia de 469,5 ms del vision tower en QCS6490.
- Clasificación y etiquetado visual de bajo coste: uso en pipelines de preprocesado donde se requiere un VLM ligero para generar etiquetas o resúmenes de imágenes antes de un modelo mayor.
- Prototipado de aplicaciones de accesibilidad: lectura de texto en imágenes o descripción de escenas para usuarios, ejecutándose en hardware de bajo consumo.
- Validación de pipelines QNN/ONNX en desarrollo: como referencia para medir throughput (pp128 510,98 tokens/s, tg32 51,74 tokens/s) y comparar cuantizaciones en NPU Hexagon.
- Investigación en cuantización y despliegue edge: base para estudiar el impacto de W8A16 y KV cache UINT8 en calidad y velocidad sobre NPU Qualcomm.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, visión 512x512 + texto ctx_len=1024):

| Componente | Hardware | Precisión | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 149,8 MB | 469,5 ms | 118 MB / 46,9 °C |
| Text decoder | QCS6490 DragonWing | W8A16 + UINT8 KV | 138,1 MB (AR=1) | pp128 510,98 / tg32 51,74 tokens/s | 118 MB / 46,9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 118 MB RSS en QCS6490 DragonWing durante la inferencia; binarios de 149,8 MB (vision) y 138,1 MB (text decoder).
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing); requiere soporte QNN.
- No está pensado para GPU consumer (RTX 4090, etc.) en este formato; para GPU sería necesario usar el modelo base en otro formato.
- Despliegue: ONNX Runtime con onnxruntime-qnn, numpy, tokenizers, pillow y huggingface-hub; script `run_smolvlm_qc.py`.
- Latencia/throughput medidos: vision tower 469,5 ms; text decoder pp128 510,98 tokens/s y tg32 51,74 tokens/s en QCS6490.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolVLM-256M-Instruct-QC (este) | 256M | 1024 | Apache-2.0 | ONNX/QNN para NPU Hexagon |
| SmolVLM-256M-Instruct (base) | 256M | no disponible en la información | Apache-2.0 | Hugging Face, formato original |
| Otros VLM compactos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- Ventana de contexto limitada a 1024 tokens.
- Riesgo de alucinación inherente a un VLM de 256M parámetros; no se han publicado evaluaciones de calidad.
- Diseñado específicamente para NPU Qualcomm Hexagon; no es directamente ejecutable en GPU o CPU sin conversión.
- La cuantización W8A16 y KV cache UINT8 pueden degradar la precisión respecto al modelo base.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; revisar NOTICE para atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolVLM-256M-Instruct-QC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
- Repositorio Tensix BFP GPTQ (assets citados en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa proporcionada)
- NOTICE: NOTICE (referenciado en la model card, sin URL directa proporcionada)
