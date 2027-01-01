# Xylolabs/kanana-2-o-1.3b-QCS6490

## Resumen

kanana-2-o-1.3b-QCS6490 es una conversión cuantizada del modelo multimodal kakaocorp/kanana-2-o-1.3b (1.300 millones de parámetros), publicada por Xylolabs como binarios de contexto QNN listos para ejecutarse sobre la NPU Hexagon (HTP v68) de la plataforma Qualcomm QCS6490 DragonWing mediante ONNX Runtime con el proveedor de ejecución QNN. El paquete incluye tres componentes separados: decodificador de texto en W8A16 con KV cache UINT8 (1.319 MB, contexto de 1.024 tokens), torre de visión a 384x384 (129,2 MB) y torre de audio (121,8 MB). Resuelve el problema de desplegar un modelo de visión-lenguaje-audio en hardware embebido de bajo consumo sin GPU, ofreciendo una alternativa ejecutable en dispositivos IoT y placas industriales.

Es relevante ahora porque el ecosistema de NPU Qualcomm (QNN + onnxruntime-qnn) se está consolidando como vía práctica de inferencia local en dispositivos, y este es uno de los pocos paquetes publicados con torres de visión y audio cuantizadas y con benchmarks medidos sobre placa real. El modelo base soporta coreano e inglés, lo que lo orienta a aplicaciones en esos idiomas. El repositorio ocupa 1,9 GB y la licencia deriva de la Kanana Open License de Kakao.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal con decodificador de texto transformer, torre de visión y torre de audio (detalles internos del base no disponibles) |
| Parametros totales | 1.300 millones (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (decodificador de texto) |
| Tipos de cuantizacion | W8A16 en decodificador, torre de visión y torre de audio; KV cache UINT8; binarios QNN |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Kanana Open License (license_name: kanana-open-license, license: other) |
| Formato de pesos | Binarios de contexto QNN (qnn_context_binary) para ONNX Runtime QNN; repo en formato ONNX |
| Resolución de visión | 384x384 |
| Tamaño del repositorio | 1,9 GB |
| Plataforma objetivo | Qualcomm QCS6490 DragonWing (Hexagon HTP v68) |

## Arquitectura y entrenamiento

El modelo base kakaocorp/kanana-2-o-1.3b es un modelo multimodal de 1.300 millones de parámetros con capacidades de imagen-texto y audio-texto, orientado a los idiomas coreano e inglés. La model card no detalla la arquitectura interna (tipo de atención, composición del dataset, uso de RLHF/DPO ni número de tokens de entrenamiento). El paquete de Xylolabs no reentrena el modelo: lo cuantiza y lo compila a binarios QNN para la NPU Hexagon.

La innovación técnica del paquete reside en la cuantización y compilación: decodificador de texto con pesos de 8 bits y activaciones de 16 bits (W8A16) más KV cache de 8 bits, torre de visión W8A16 y torre de audio W8A16, todo ejecutable con `onnxruntime-qnn` y `fastrpc` en la placa. Según el changelog del 29 de diciembre de 2026, la revisión actual sustituye un decodificador W4 previo por uno W8: la precisión sube (responde correctamente 90 de 96 preguntas cortas frente a 76 antes) a costa de latencia (5,79 tok/s frente a 6,74 tok/s).

## Capacidades

- Generación de texto en coreano e inglés con contexto de 1.024 tokens.
- Comprensión de imágenes (torre de visión a 384x384) y de audio (torre de audio integrada).
- Pipeline `image-text-to-text`: descripción de imágenes, preguntas sobre contenido visual.
- Conversación multi-turno limitada por la ventana de 1.024 tokens.
- Ejecución en NPU Hexagon (QNN) mediante ONNX Runtime.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.
- No se documentan capacidades de agentes ni multi-step reasoning.

## Casos de uso

- **Descripción de imágenes en dispositivos embebidos**: el paquete incluye torre de visión funcional (748,3 ms por imagen en QCS6490) y un decodificador de texto con contexto de 1.024 tokens, suficiente para peticiones cortas tipo "describe esta foto" sin conexión.
- **Asistentes de voz locales**: la torre de audio (63,9 ms de latencia) permite transcribir o interpretar audio en el propio dispositivo, útil en placas industriales con micrófono y sin acceso a la nube.
- **Inspección visual en placas IoT**: al ejecutarse sobre la NPU Hexagon del QCS6490, el modelo puede clasificar o describir capturas de cámara en tiempo casi real en dispositivos de bajo consumo energético.
- **Atención al usuario en coreano dentro de aplicaciones de kiosco**: la ventana de 1.024 tokens admite turnos breves de conversación en coreano o inglés; encaja en interfaces de kiosco con SoC Qualcomm de gama media.
- **Automatización de lectura de carteles o etiquetas**: combinación visión-texto para extraer descripciones de fotografías tomadas por una cámara del dispositivo, con la ventaja de no salir del hardware local.
- **Retransmisión y resumen de audio corto**: audios breves (notas de voz, avisos) pueden procesarse en el dispositivo; la torre de audio está cuantizada a W8A16 y ocupa 121,8 MB, un ajuste aceptable para imágenes de firmware de menor tamaño.

## Benchmarks y rendimiento

Medidos por el autor sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`). Son métricas de la cuantización y del runtime, no comparativas con otros modelos.

| Componente | Hardware | Precisión | Binario | Velocidad / latencia | Paridad |
|---|---|---:|---:|---|---:|
| Decodificador de texto | QCS6490 DragonWing | W8A16 + KV UINT8 | 1.319 MB | pp128 118,49 / tg32 5,79 tok/s | 90 de 96 preguntas (original: 90) |
| Torre de visión | QCS6490 DragonWing | W8A16 | 129,2 MB | 748,3 ms | 0,9860 coseno |
| Torre de audio | QCS6490 DragonWing | W8A16 | 121,8 MB | 63,9 ms | 0,9907 coseno |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Plataforma objetivo**: Qualcomm QCS6490 DragonWing con NPU Hexagon HTP v68. Requiere `onnxruntime` y `onnxruntime-qnn`, además de `fastrpc` 1.0.7 en la placa y el paquete `fastrpc-dev`.
- **VRAM/RAM**: los binarios suman aproximadamente 1,57 GB (1.319 MB + 129,2 MB + 121,8 MB); el repo completo ocupa 1,9 GB en disco. No se especifica el requisito de memoria del runtime en la placa.
- **GPU**: no aplica; está compilado para NPU Hexagon, no para GPUs NVIDIA/AMD.
- **¿Cabe en GPU de consumo?**: no es el uso previsto; los binarios QNN son específicos de la NPU Hexagon.
- **Opciones de despliegue**: ONNX Runtime con `onnxruntime-qnn` en el dispositivo; el script `run_kanana_omni.py` del repo sirve como ejemplo de ejecución. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: medidos en placa real: 118,49 tok/s en prefill (pp128), 5,79 tok/s en generación (tg32), 748,3 ms de visión y 63,9 ms de audio.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia estructural, la alternativa natural es el propio modelo base sin cuantizar (kakaocorp/kanana-2-o-1.3b), que ofrece pesos en formato estándar y puede ejecutarse en GPU, mientras que esta versión está optimizada en exclusiva para NPU Hexagon y prioriza el despliegue en placa embebida.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/kanana-2-o-1.3b-QCS6490 | 1,3 mil M | 1.024 | 5,79 tok/s tg32 en QCS6490 (medido por el autor) | Kanana Open License | Hugging Face (ONNX/QNN) |
| kakaocorp/kanana-2-o-1.3b (base) | 1,3 mil M | no disponible | no disponible | Kanana Open License | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Específico de hardware**: los binarios QNN solo se ejecutan sobre la NPU Hexagon HTP v68 del QCS6490; no son portables a GPU ni a otras arquitecturas sin recompilar.
- **Contexto corto**: la ventana de 1.024 tokens limita conversaciones multi-turno y documentos largos.
- **Idiomas restringidos**: solo coreano e inglés; el rendimiento en castellano no está soportado.
- **Precisión**: la cuantización W8A16 introduce degradación; el autor reporta 90 aciertos de 96 preguntas cortas, es decir, cierta tasa de error inherente.
- **Latencia**: 5,79 tok/s en QCS6490 puede ser insuficiente para aplicaciones interactivas exigentes.
- **Licencia**: Kanana Open License remite a las directrices de IA responsable de Kakao; el uso debe cumplir la normativa aplicable y las directrices, también para cualquier tercero al que se redistribuya.
- **Compatibilidad de dependencias**: requiere `tokenizers<1`, además de `soundfile` y `pillow` para audio e imagen.
- **Marca**: proyecto comunitario independiente; no está afiliado ni patrocinado por Qualcomm. Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QCS6490)
- [Modelo base kakaocorp/kanana-2-o-1.3b](https://huggingface.co/kakaocorp/kanana-2-o-1.3b)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-qc/)
- [Repositorio de benchmarks NPU](https://github.com/XylolabsInc/npu-benchmarks)
- [Repositorio tensix-bfp-gptq (activos de Xylolabs)](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Directrices de IA responsable de Kakao](https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI)
- [Ficha original referenciada en la model card](https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QC)
