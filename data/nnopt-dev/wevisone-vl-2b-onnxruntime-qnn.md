# nnopt-dev/WeVisOne-VL-2B-ONNXRuntime-QNN

## Resumen

WeVisOne-VL-2B-ONNXRuntime-QNN es un port a ONNX Runtime con ejecución en NPU Qualcomm (QNN) del modelo tencent/WeVisOne-VL-2B, publicado por nnopt-dev. No es un modelo de lenguaje completo: contiene únicamente la etapa de generación de máscaras (vision tower de Qwen3-VL y decodificador de máscara), exportada como cuatro grafos ONNX en fp16 más kernels OpenCL para la GPU. El LLM del modelo original queda fuera de este port.

El paquete está optimizado para ejecutarse en un Samsung Galaxy S26+ (SoC Snapdragon 8 Elite Gen 5, SM8850) usando la NPU Hexagon HTP v81 para tres de los grafos y la GPU Adreno 840 para las características de la caja, el lienzo de imagen 1024x1024 y el predictor de máscara gruesa. La entrada es una foto de 480x640 junto con la caja delimitadora y el estado oculto de la etiqueta `<OBJ>` que produce el LLM de WeVisOne-VL; la salida es la máscara (matte) a resolución de la foto.

Su relevancia radica en que demuestra la viabilidad de ejecutar una etapa de segmentación por prompt de un modelo visión-lenguaje de 2B en hardware móvil de consumo, con 1,78 s por máscara, 706 MB de memoria pico y una fidelidad numérica verificada frente al código de referencia (coseno mínimo 0,99989, error relativo máximo 1,65%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision tower de Qwen3-VL + decodificador de máscara (4 grafos ONNX: vision, dec_a, dec_b, dec_c) |
| Parametros totales | No disponible (etapa de máscara de un modelo base de 2B; el LLM no está incluido) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada: imagen 480x640 + caja + estado oculto `<OBJ>`) |
| Tipos de cuantizacion | fp16 en NPU (pesos bf16 almacenados como fp16); fp32 en GPU |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos fp16) + kernels OpenCL + tablas auxiliares; 0,64 GB en `models/` |

## Arquitectura y entrenamiento

El modelo procede de tencent/WeVisOne-VL-2B (Tencent, WeChat Vision), que a su vez se construye sobre Qwen3-VL-2B-Instruct. Este repositorio no entrena nada: es un port de la etapa de segmentación. La arquitectura se descompone en cuatro grafos ONNX: `vision.onnx` (vision tower de Qwen3-VL), `dec_a.onnx`, `dec_b.onnx` y `dec_c.onnx` (decodificador de máscara), más tres tablas pequeñas. En el dispositivo, los grafos del vision tower y del decodificador se ejecutan en la NPU Hexagon HTP v81 con precisión fp16; las características de la caja, el lienzo de imagen de 1024x1024 y el predictor de máscara gruesa se ejecutan en la GPU Adreno 840 mediante kernels OpenCL propios en fp32; la CPU gestiona E/S de ficheros y orquestación.

La verificación se realizó con un kit bloqueado contra el código de referencia del modelo sobre entradas ocultas: 12 casos ejecutados, 11 calificados dentro del umbral (coseno ≥ 0,999, error relativo ≤ 3%), con peor coseno de 0,99989 y peor error relativo de 1,65%. La máscara obtenida en el teléfono para la foto de demostración tiene un coseno de 0,999998 frente a la máscara del modelo original. No hay información sobre datos de entrenamiento, RLHF/DPO ni innovaciones de decodificación en la documentación disponible.

## Capacidades

- Segmentación de imágenes por prompt: genera una máscara (matte) a partir de una foto, una caja delimitadora y el estado oculto de la etiqueta `<OBJ>` producido por el LLM de WeVisOne-VL.
- Image matting: la salida es un matte a resolución de la foto de entrada.
- Ejecución on-device en Android: NPU Qualcomm (Hexagon v81) y GPU Adreno 840 mediante ONNX Runtime con execution provider QNN y kernels OpenCL propios.
- Entrada multimodal limitada: imagen 480x640 + caja + estado oculto `<OBJ>`; no incluye el LLM que genera la caja ni el estado oculto.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: esas funciones pertenecen al LLM de WeVisOne-VL, que no forma parte de este port.

## Casos de uso

- Segmentación interactiva en móvil: el usuario toca o delimita un objeto en una foto y la app obtiene una máscara precisa en 1,78 s usando la NPU del teléfono, sin enviar la imagen a la nube.
- Edición fotográfica on-device: recorte y sustitución de fondos mediante el matte generado, integrándolo en una app de galería o editor que ya dispone de la caja del objeto.
- Eliminación de objetos en tiempo de captura: combinando este port con el LLM de WeVisOne-VL en el mismo dispositivo, se puede seleccionar un objeto por texto y generar la máscara para inpainting local.
- Privacidad en procesamiento de imágenes: aplicaciones médicas, de documentos o de identidad que requieren segmentación sin salida de datos del dispositivo, aprovechando que todo el cómputo ocurre en NPU/GPU locales.
- Automatización de flujos en Android: integración en pipelines de automatización de capturas o análisis de imágenes en dispositivos Snapdragon SM8850 mediante el runner C++ y adb.
- Prototipado y evaluación de ports: como referencia reproducible (REPRO.md, report.html) para medir el rendimiento de segmentación por prompt en hardware móvil Qualcomm antes de portar el modelo completo.
- Segmentación de productos en catálogos: generación de mattes para fotos de producto en un dispositivo de campo, con 706 MB de memoria pico, apto para terminales de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son las mediciones del port en el dispositivo:

| Metrica | Valor |
|---|---|
| Tiempo por máscara | 1,78 s (foto 480x640, una caja) |
| Tiempo de carga | 1,46 s |
| Memoria pico | 706 MB |
| Compilación de grafos en el teléfono | ~7 min (una vez) |
| Coseno mínimo (11 casos calificados) | 0,99989 |
| Error relativo máximo | 1,65% |
| Coseno en foto de demostración | 0,999998 |

## Requisitos de hardware

- Dispositivo objetivo: teléfono con Snapdragon SM8850; probado en Samsung Galaxy S26+ con Android 16.
- NPU: Hexagon HTP v81 para el vision tower y el decodificador (3 grafos), sin fallback a CPU.
- GPU: Adreno 840 para características de caja, lienzo 1024x1024 y predictor de máscara gruesa (kernels OpenCL).
- Memoria: 706 MB pico; los pesos ocupan 0,64 GB en fp16.
- Host de compilación: Linux x86-64 o macOS arm64 con git, curl, unzip, python3, bash y NDK r27d.
- Runtime: ONNX Runtime 1.29.0 con QNN execution provider (qnn-runtime 2.42.0), obtenidos de Maven Central por `build.sh`.
- Despliegue: runner C++ propio vía `fetch.sh`, `build.sh`, `deploy.sh` y adb; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este port).
- No cabe en GPU de consumo convencional: está ligado a NPU/GPU móviles Qualcomm SM8850.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeVisOne-VL-2B-ONNXRuntime-QNN (este) | Etapa de máscara de un 2B; LLM no incluido | No disponible | 1,78 s/máscara en Galaxy S26+ NPU; coseno 0,99989 mínimo | Apache 2.0 | Hugging Face (nnopt-dev) |
| tencent/WeVisOne-VL-2B | 2B (modelo completo) | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face (tencent) |
| Qwen3-VL-2B-Instruct | 2B | No disponible | No disponible en esta ficha | Apache 2.0 (según NOTICE) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El LLM de WeVisOne-VL no está incluido: sin la caja y el estado oculto `<OBJ>` generados por el LLM, este port no puede producir máscaras por sí solo.
- Solo funciona en hardware Snapdragon SM8850 (probado en Galaxy S26+); no hay soporte documentado para otras NPU o GPU.
- La compilación inicial de los cuatro grafos en el teléfono tarda aproximadamente 7 minutos.
- La precisión es fp16 en NPU y fp32 en GPU: no se han publicado resultados con otras precisiones o cuantizaciones.
- No hay información sobre sesgos, riesgo de alucinación, idiomas ni comportamiento fuera de la tarea de segmentación.
- Licencia Apache 2.0, con términos adicionales de Qwen3-VL-2B-Instruct en el LICENSE y el código del decodificador de Tencent en `src/wevisone_dec/`; ONNX Runtime y qnn-runtime se descargan de Maven Central bajo sus propias licencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un port reciente y poco validado por la comunidad.
- Los pesos ocupan 0,64 GB y la memoria pico es de 706 MB, lo que exige un dispositivo de gama alta.

## Enlaces

- Hugging Face: https://huggingface.co/nnopt-dev/WeVisOne-VL-2B-ONNXRuntime-QNN
- Carpeta del port: https://huggingface.co/nnopt-dev/WeVisOne-VL-2B-ONNXRuntime-QNN/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/tencent/WeVisOne-VL-2B
- Repositorio de Tencent WeVisOne-VL: https://github.com/Tencent/WeVisOne-VL
- nnopt: https://nnopt.dev
