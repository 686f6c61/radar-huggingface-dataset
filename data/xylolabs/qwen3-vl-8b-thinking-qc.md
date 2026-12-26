# Xylolabs/Qwen3-VL-8B-Thinking-QC

## Resumen

Qwen3-VL-8B-Thinking-QC es una distribución cuantizada de Qwen/Qwen3-VL-8B-Thinking, publicada por Xylolabs el 24 de diciembre de 2026. Su objetivo no es entrenar un modelo nuevo, sino empaquetar el modelo multimodal de 8.000 millones de parámetros de Qwen en binarios de contexto QNN listos para ejecutarse sobre la NPU Hexagon de Qualcomm mediante el proveedor ONNX Runtime QNN. Incluye un vision tower cuantizado a W8A16 a 384x384 píxeles y un decoder de texto en W4A16 con KV cache UINT8.

Es relevante porque traslada un VLM con modo de razonamiento a SoCs de bajo consumo (QCS6490 DragonWing, Hexagon HTP v68) sin necesidad de GPU: el repo ocupa 10,0 GB en total, la torre de visión en ~761 MB y el decoder en ~4,3 GB, con velocidades reportadas de 924,3 ms por imagen y 61,41 tokens/s en prefill (pp128) y 2,61 tokens/s en generación (tg32) sobre ese SoC.

El modelo conserva la licencia Apache-2.0 del modelo base y declara soporte para inglés, chino y coreano. La ventana de contexto del artefacto QNN está fijada en 1024 tokens, muy por debajo del contexto nativo del modelo original, lo que restringe su uso a aplicaciones de contexto corto en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision tower + decoder de texto) de Qwen3-VL, empaquetado como binarios de contexto QNN para Qualcomm Hexagon NPU; no se detalla en la informacion disponible si el decoder es denso o MoE |
| Parametros totales | 8B (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el decoder QNN); el contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Vision tower W8A16; decoder de texto W4A16; KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-VL-8B-Thinking) |
| Formato de pesos | Binarios de contexto QNN (QNN context binaries) y ONNX para ONNX Runtime QNN; vision tower 760,7 MB, decoder 4.293,5 MB (AR=1) |
| Resolucion de vision | 384x384 píxeles |
| Libreria de ejecucion | onnxruntime, onnxruntime-qnn |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, modo burst), SoC QCS6490 DragonWing |
| Tamano del repo | 10,0 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base, Qwen3-VL-8B-Thinking, es un modelo de visión-lenguaje con un pipeline image-text-to-text y un modo orientado a razonamiento (denominado Thinking en el modelo original). Este artefacto de Xylolabs no aporta entrenamiento adicional: es una conversión cuantizada del checkpoint `Qwen/Qwen3-VL-8B-Thinking` en dos componentes ejecutables sobre Hexagon. El vision encoder se exporta y cuantiza en W8A16 y procesa imágenes a 384x384 píxeles; el decoder de texto se cuantiza en W4A16 con KV cache UINT8, generando binarios de contexto QNN que se cargan con ONNX Runtime QNN.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni detalles sobre innovaciones como decodificación especulativa. El modo de razonamiento del modelo base se documenta en la model card de Qwen, pero este README no lo describe: solo indica que se ejecutan binarios cuantizados. Las etiquetas think del modelo original no se verifican aquí.

## Capacidades

- Generación de texto y descripción de imágenes en un pipeline image-text-to-text.
- Modo de razonamiento heredado del modelo base Thinking (sin detalles en esta model card; no se documenta en la conversión cómo se activa).
- Conversaciones visión-lenguaje en contexto corto (1024 tokens) sobre la NPU.
- Soporte multilingüe limitado a inglés, chino y coreano.
- Ejecución en dispositivo sin GPU, con cargas de trabajo distribuidas entre hacia NPU Hexagon.
- Incluye un script de ejecución (`run_qwen3_vl_qc.py`) que acepta imagen y prompt.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta soporte de audio ni de vídeo en esta conversión.

## Casos de uso

- Verificación visual en el borde en dispositivos móviles: sobre un QCS6490 se procesa una imagen en 924,3 ms y se genera un texto breve con la NPU; encaja en aplicaciones de asistencia donde la imagen no puede salir del dispositivo.
- Descripción accesible de imágenes en aplicaciones Android de asistencia a personas con baja visión: el modelo traduce una captura a una descripción en inglés, chino o coreano sin depender de la nube. La ventana de 1024 tokens limita la longitud de la respuesta y el histórico.
- Clasificación y etiquetado de fotos en campo con un prompt de una sola pregunta ("Describe this image."): el script incluido permite ejecutar la inferencia sobre un archivo de imagen sin integrar un servidor completo.
- Automatización de control de calidad en cámaras industriales ligeras: el pico de visión a 384x384 y las lecturas de temperatura de 52 °C en el SoC permiten inspecciones por lotes de imágenes cortas, con la limitación de que el texto generado es corto.
- Prototipado de agentes en el borde: el README propone lanzar un agente de codificación (prompt "Run ... in ONNX Runtime QNN") para instalar y ejecutar el modelo; ese agente se usa como asistente de despliegue más que como capacidad del modelo.
- Evaluación comparativa en NPUs: el repo `XylolabsInc/npu-benchmarks` y los datos de QCS6490 permiten medir latencia y memoria en dispositivos concretos, útil para decidir despliegues entre configuración W4A16 y otros artefactos QNN.
- Investigación sobre cuantización en dispositivo: al publicar precisiones separadas (W8A16 visión, W4A16 texto, KV UINT8) y RSS de 639 MB y 604 MB, sirve de referencia experimental para estudiar el impacto de la cuantización W4 en un VLM de 8B.

## Benchmarks y rendimiento

Resultados medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst, visión 384x384 y ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / latencia | RSS / temperatura |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 760,7 MB | 924,3 ms por imagen | 639 MB / 52,0 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + KV UINT8 | 4.293,5 MB (AR=1) | pp128 61,41 tokens/s; tg32 2,61 tokens/s | 604 MB / 52,0 °C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son de aceleración y memoria sobre un SoC concreto, no de calidad del modelo.

## Requisitos de hardware

- Hardware nativo: Qualcomm Hexagon NPU, probado en QCS6490 DragonWing (HTP v68). Requiere ONNX Runtime QNN y binarios QNN; no se indica compatibilidad con otras NPUs de Qualcomm.
- Memoria en dispositivo: RSS reportado de 639 MB para la torre de visión y 604 MB para el decoder durante la ejecución; los binarios en disco ocupan ~761 MB y ~4.294 MB respectivamente, y el repo completo 10,0 GB (incluye artefactos adicionales no desglosados).
- GPU: no aplica; el artefacto está orientado a corresponde NPU, no a CUDA/ROCm. No se documenta ejecución en A100, H100 ni RTX 4090.
- GPU de consumo: no se documenta que funcione en ninguna GPU de consumo con este paquete QNN.
- Despliegue: ONNX Runtime QNN mediante `run_qwen3_vl_qc.py`; requiere `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow` y `huggingface-hub`.
- Rendimiento observado: 924,3 ms por imagen a 384x384, 61,41 tokens/s en prefill de 128 tokens y 2,61 tokens/s en generación autoregresiva a contexto 1024. A 2,61 tokens/s, una respuesta de 100 tokens tarda alrededor de 38 s, lo que condiciona los casos de uso.
- Limitación de contexto: 1024 tokens fijados en el decoder QNN, frente al contexto nativo del modelo base, que no está documentado aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / objetivo | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Thinking-QC | 8B (base) | 1024 tokens (QNN) | Binarios QNN para Hexagon | Apache-2.0 | Hugging Face, 75 descargas, 0 likes | 924,3 ms/img; 61,41 tok/s pp128; 2,61 tok/s tg32 en QCS6490 |
| Qwen/Qwen3-VL-8B-Thinking | 8B (base) | no disponible en esta ficha | Pesos originales (formato no disponible) | Apache-2.0 | Hugging Face | No disponible en esta ficha |
| Otras conversiones quantizadas de Qwen3-VL para GPU | no disponible | no disponible | GGUF, AWQ, etc. | Apache-2.0 probable, no confirmado | no verificado | no disponible |

La única comparación verificable es con el modelo base: este artefacto sacrifica contexto (1024 tokens frente al nativo) y depende de hardware Qualcomm, pero gana ejecución en dispositivo sin GPU. No se dispone de comparación con alternativas QNN de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy reducido: 1024 tokens en el decoder. Promríguez razonamientos extensos, diálogos largos o descripciones detalladas; además, el modo thinking del modelo base suele consumir muchos tokens, lo que en la práctica puede bloquear la respuesta dentro de esa ventana.
- Resolución de entrada fijada a 384x384 píxeles: se pierde detalle fino en texto dentro de imágenes, documentos o escenas complejas.
- Vocabulario visual corto: únicamente inglés, chino y coreano; no se documenta castellano.
- Dependencia de hardware: requiere NPU Qualcomm Hexagon y ONNX Runtime QNN; no funciona con CUDA, ROCm ni Metal. No se documenta que funcione en GPU de consumo.
- Rendimiento de generación bajo (2,61 tokens/s en QCS6490): no apto para chat interactivo en tiempo real.
- Cuantización agresiva (W4A16 en texto y KV UINT8) sin publicación de evaluaciones de calidad: el impacto en exactitud no está medido frente al modelo original.
- Riesgo de alucinación: como VLM de 8B, no hay datos de evaluación aquí para cuantificar el riesgo; no se recomienda su uso en decisiones críticas sin validación propia.
- Licencia Apache-2.0, pero debe cumplirse también el NOTICE del proyecto; no se describen restricciones adicionales de uso comercial.
- Proyecto comunitario: el propio README indica que no está afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse por ser un modelo Qwen3-VL.
- Solo 75 descargas y 0 likes en el momento de la consulta: proyecto con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking/tree/92f3c4b4feadd3a016ef468d103bb5f58b2a2c6b
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-thinking-qc/
- Repositorio de benchmarks para NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (dentro del repositorio de Hugging Face)
