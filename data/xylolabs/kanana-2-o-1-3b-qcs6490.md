# Xylolabs/kanana-2-o-1.3b-QCS6490

## Resumen

kanana-2-o-1.3b-QCS6490 es una compilación de binarios de contexto QNN (Qualcomm Neural Network) del modelo multimodal kakaocorp/kanana-2-o-1.3b, publicada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo base es un transformer omni (texto, visión y audio) de 1.3 mil millones de parámetros desarrollado por Kakao Corp, con soporte para coreano e inglés. Esta versión concreta no distribuye pesos en formato estándar, sino artefactos ONNX Runtime QNN precompilados para el SoC QCS6490 (Hexagon HTP v68).

El interés de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo multimodal de 1.3B en hardware de borde con NPU dedicada: el decodificador de texto en W4A16 ocupa 740 MB, la torre de visión en W8A16 ocupa 129.2 MB y la torre de audio en W8A16 ocupa 121.8 MB. La ventana de contexto está limitada a 1024 tokens, lo que la convierte en una opción orientada a aplicaciones embebidas de baja latencia más que a razonamiento de contexto largo.

La relevancia actual es doble: por un lado, muestra el ecosistema emergente de cuantización específica para aceleradores de borde (QNN, Hexagon) frente a las rutas habituales de GGUF o safetensors; por otro, sirve como referencia reproducible de despliegue multimodal en dispositivos con NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, visión, audio); detalles internos no disponibles |
| Parametros totales | 1.3B (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | Texto: W4A16 + KV UINT8; visión: W8A16; audio: W8A16 |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Kanana Open License (license: other) |
| Formato de pesos | Binarios QNN context (ONNX Runtime QNN); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base kakaocorp/kanana-2-o-1.3b es un transformer multimodal que integra tres torres: un decodificador de texto, una torre de visión (entrada 384x384) y una torre de audio. La versión publicada por Xylolabs no incluye información sobre el dataset de entrenamiento, número de tokens, ni si hubo fases de RLHF o DPO; la model card se centra exclusivamente en el proceso de cuantización y compilación para QNN.

La innovación técnica destacable de esta ficha es el pipeline de cuantización y compilación: el decodificador de texto se cuantiza a W4A16 con caché KV en UINT8, mientras que las torres de visión y audio se mantienen en W8A16 para preservar fidelidad numérica. Los binarios resultantes se ejecutan sobre Hexagon HTP v68 en modo `burst`. La model card reporta paridad exacta en coreano e inglés para el decodificador de texto, y similitud coseno de 0.9860 (visión) y 0.9907 (audio) frente al modelo sin cuantizar.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Comprensión de imágenes (image-text-to-text) con torre de visión de 384x384.
- Comprensión de audio mediante torre dedicada.
- Razonamiento multimodal básico limitado por la ventana de 1024 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües restringidas a ko y en.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistente de accesibilidad en dispositivo: el modelo puede describir imágenes capturadas por la cámara de un dispositivo QCS6490 (por ejemplo, gafas inteligentes o terminales industriales) en coreano o inglés, con latencia de visión de 748.3 ms y sin depender de la nube.
- Transcripción y resumen de audio en borde: la torre de audio (63.9 ms de latencia) permite procesar notas de voz o grabaciones cortas y generar resúmenes en el propio dispositivo, útil en entornos con conectividad limitada.
- Atención al cliente embebida en terminales: conversaciones multi-turno cortas (hasta 1024 tokens) en coreano para kioscos o puntos de venta con NPU Qualcomm, donde la privacidad de los datos del usuario es un requisito.
- Clasificación y etiquetado de imágenes en línea de producción: integración en inspección visual industrial con latencia subsegundo y modelo de 129.2 MB para visión, adecuado para cámaras conectadas a SoCs QCS6490.
- Análisis de documentos con imagen y texto en dispositivos móviles: extracción de información de capturas o fotos de documentos en coreano, con el decodificador W4A16 de 740 MB como núcleo generativo.
- Prototipado de aplicaciones multimodales en robótica de bajo consumo: el modelo cabe en la memoria de un SoC de borde y permite comandos por voz e imagen sin GPU dedicada.
- Evaluación de pipelines de cuantización QNN: como referencia reproducible para medir paridad numérica (cos 0.9860/0.9907) y throughput (pp128 130.54, tg32 6.95) en Hexagon HTP v68.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precisión | Binario | Velocidad / Latencia | Paridad |
|---|---|---|---|---|---|
| Decodificador de texto | QCS6490 DragonWing | W4A16 + KV UINT8 | 740 MB (AR=1) | pp128 130.54 / tg32 6.95 | exacta ko/en |
| Torre de visión | QCS6490 DragonWing | W8A16 | 129.2 MB | 748.3 ms | 0.9860 cos |
| Torre de audio | QCS6490 DragonWing | W8A16 | 121.8 MB | 63.9 ms | 0.9907 cos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (SoC QCS6490 DragonWing); no se documenta ejecución en GPU o CPU convencional.
- Memoria total de los binarios: aproximadamente 991 MB (740 + 129.2 + 121.8 MB), más overhead de runtime ONNX Runtime QNN.
- No cabe en GPU consumer estándar (RTX 4090, etc.) porque los artefactos son binarios QNN específicos de Hexagon, no pesos portables.
- Despliegue mediante ONNX Runtime con el proveedor de ejecución `onnxruntime-qnn`.
- Dependencias declaradas: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow`, `soundfile`, `huggingface-hub`.
- Throughput del decodificador: 130.54 tokens/s en prefill (pp128) y 6.95 tokens/s en generación (tg32) en QCS6490.
- Latencia de visión: 748.3 ms; latencia de audio: 63.9 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-o-1.3b-QCS6490 | 1.3B | 1024 | Texto, visión, audio | Kanana Open License | Binarios QNN para Hexagon |
| kakaocorp/kanana-2-o-1.3b | 1.3B | No disponible | Texto, visión, audio | Kanana Open License | Pesos originales (no disponible el formato exacto) |
| Alternativas comparables de 1.3B multimodales en borde | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy limitada (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo soporta coreano e inglés; no hay evidencia de rendimiento en castellano.
- Los binarios QNN son específicos de Hexagon HTP v68 (QCS6490); no son portables a otras NPU, GPU o CPU sin recompilación.
- La licencia Kanana Open License no es una licencia open source estándar (OSI); es necesario revisar el acuerdo antes de uso comercial.
- Riesgo de alucinación inherente a un modelo de 1.3B, especialmente en tareas de razonamiento o generación factual.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido, lo que limita su uso en pipelines complejos.
- La cuantización W4A16 del decodificador puede degradar tareas sensibles a precisión numérica, aunque la model card reporta paridad exacta en ko/en.
- Proyecto comunitario independiente; no está afiliado ni respaldado por Qualcomm Incorporated.
- No se han publicado evaluaciones de sesgo ni de robustez frente a entradas adversarias.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QCS6490
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE (en el repositorio de Hugging Face)
- NOTICE: NOTICE (en el repositorio de Hugging Face)
- BENCHMARKS.md: BENCHMARKS.md (en el repositorio de Hugging Face)
