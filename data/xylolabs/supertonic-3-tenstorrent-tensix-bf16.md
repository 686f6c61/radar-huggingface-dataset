# Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16

## Resumen

Supertonic 3 for Tenstorrent Tensix es una exportación comunitaria del modelo de síntesis de voz (text-to-speech) Supertone/supertonic-3, preparada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El paquete redistribuye los pesos ONNX originales en formato safetensors, reorganizados por componentes del pipeline TTS: predictor de duración, codificador de texto, estimador de vectores y vocoder.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una conversión de formato y precisión orientada a hardware NPU. Se ofrecen dos variantes: una en BF16/FP32 con fidelidad numérica cercana a los grafos originales, y otra en BFP8 (bloques de punto flotante de 8 bits) con componentes agrupados para 32, 48 y 64 tramas latentes. El repositorio ocupa 0,9 GB en total y no incluye el front-end de texto ni las voces, que deben obtenerse del repositorio original de Supertone.

Al tratarse de una derivación cuantizada y reempaquetada de un modelo base, su utilidad principal es el despliegue de TTS en hardware Tenstorrent mediante el runner de Xylolabs, no el entrenamiento ni la experimentación con arquitecturas nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS por componentes ONNX (predictor de duración, codificador de texto, estimador de vectores, vocoder); arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible (el recuento de parámetros de la model card está sin verificar y no debe inferirse) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; el codificador de texto de la variante BFP8 procesa 64 tokens de texto) |
| Tipos de cuantizacion | BF16, FP32 (carpeta `bf16/`); BFP8 con bloques BF16 (carpeta `components-bfp8/`) |
| Idiomas soportados | No disponible |
| Licencia | OpenRAIL (BigScience Open RAIL-M, con restricciones de uso del Anexo A); el script `convert_supertonic.py` es Apache-2.0 |
| Formato de pesos | Safetensors que empaquetan grafos ONNX; conversión a ONNX mediante `convert_supertonic.py` |

## Arquitectura y entrenamiento

El modelo base Supertone/supertonic-3 es un sistema de síntesis de voz estructurado en cuatro componentes diferenciados: un predictor de duración que determina la longitud de cada segmento fonético, un codificador de texto que transforma la entrada textual en representaciones, un estimador de vectores que genera las representaciones latentes intermedias y un vocoder que convierte esas representaciones en audio. Esta ficha no redistribuye el modelo entrenado desde cero, sino los grafos ONNX de cada componente convertidos a safetensors para su carga en NPU Tenstorrent mediante TTNN.

La carpeta `bf16/` contiene los pesos en BF16/FP32 con una fidelidad numérica medida frente a los grafos originales en CPU: error L2 relativo de 0 en el predictor de duración, 0,00975 (SNR 40,22 dB) en el codificador de texto, 0,00848 (SNR 41,43 dB) en el estimador de vectores y 0,04679 (SNR 26,60 dB) en el vocoder. La carpeta `components-bfp8/` aplica cuantización BFP8 con agrupaciones específicas: un codificador de texto de 64 tokens y grupos de estimador de vectores/vocoder para 32, 48 y 64 tramas latentes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, mediante el pipeline de cuatro componentes del modelo base.
- Control de duración mediante el predictor de duración, que permite ajustar la longitud de la locución.
- Generación de audio a distintas resoluciones latentes (32, 48 y 64 tramas) en la variante BFP8.
- Ejecución en NPU Tenstorrent Wormhole y Blackhole a través de TTNN y del runner de Xylolabs.
- Restauración de los grafos ONNX originales con interfaces de entrada/salida idénticas a las del repositorio base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento, al no ser un modelo de lenguaje general.

## Casos de uso

- Síntesis de voz en dispositivo con NPU Tenstorrent: el paquete permite cargar los componentes en Wormhole o Blackhole y ejecutar el bucle de síntesis del repositorio original, sustituyendo la inferencia en CPU por aceleración NPU.
- Integración en un servidor TTS autoalojado: usando el runner `XylolabsInc/tensix-runner`, se puede desplegar el pipeline completo en un nodo con NPU Tenstorrent y servir peticiones de texto a audio sin depender de servicios en la nube.
- Evaluación de fidelidad numérica de cuantización: la variante `bf16/` incluye métricas SNR frente a CPU, útil para validar que la conversión a safetensors no degrada la calidad del audio antes de pasar a BFP8.
- Prototipado de TTS de baja latencia en hardware heterogéneo: la variante `components-bfp8/` reduce el peso a 0,69 GB y agrupa componentes por número de tramas, lo que permite elegir el compromiso entre latencia y calidad según el caso.
- Investigación en cuantización de grafos ONNX: los scripts de conversión y los metadatos de modificación permiten estudiar cómo se comporta BFP8 en cada componente del pipeline (codificador, estimador, vocoder) de forma aislada.
- Generación de audio para aplicaciones de accesibilidad: el modelo puede producir locuciones a partir de texto en un entorno local con NPU, evitando el envío de contenido a servicios externos.
- Reproducción de experimentos del modelo base: al restaurar los grafos ONNX con `convert_supertonic.py --restore`, se puede ejecutar el bucle de síntesis original y comparar resultados con la versión acelerada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica numérica proporcionada es la comparación de fidelidad de los grafos convertidos frente a los originales en CPU:

| Componente | Error L2 relativo | SNR (dB) |
|---|---|---|
| Predictor de duración | 0 | No aplica |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

No se han publicado métricas de calidad de audio (MOS, WER, etc.) ni de throughput en NPU en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma fiable; el tamaño del repo es de 0,9 GB y la carpeta `bf16/` ocupa 0,20 GB, mientras que `components-bfp8/` ocupa 0,69 GB.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (Tensix), según la model card.
- GPU consumer: no aplica como objetivo principal; el paquete está preparado para NPU Tenstorrent, aunque los grafos ONNX restaurados pueden ejecutarse en CPU con ONNX Runtime.
- Opciones de despliegue: `XylolabsInc/tensix-runner` y la guía del Model Zoo de Xylolabs; para CPU, ONNX Runtime con los grafos restaurados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16 | Derivación TTS (ONNX en safetensors) | Safetensors + ONNX restaurable | OpenRAIL-M (código Apache-2.0) | NPU Tenstorrent Wormhole/Blackhole | Hugging Face, 64 descargas |
| Supertone/supertonic-3 | Modelo base TTS | ONNX | OpenRAIL-M | CPU/GPU genérico | Hugging Face |
| Otros modelos TTS open source | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de información sobre alternativas TTS comparables en la búsqueda proporcionada.

## Limitaciones y advertencias

- El paquete no incluye el front-end de texto, las voces ni el bucle de síntesis; deben obtenerse del repositorio original Supertone/supertonic-3.
- Los idiomas soportados no están documentados en esta ficha; deben consultarse en el modelo base.
- La licencia OpenRAIL-M impone restricciones de uso del Anexo A (usos prohibidos) que deben preservarse y hacerse cumplir en cualquier redistribución derivada.
- La variante BFP8 introduce cuantización adicional; no se proporcionan métricas de calidad de audio para esa variante, solo para `bf16/`.
- El vocoder presenta la mayor desviación numérica (SNR 26,60 dB) frente al grafo original, lo que podría afectar a la calidad del audio si no se valida.
- El recuento de parámetros de la model card está sin verificar; no debe usarse para estimar tamaño de pesos ni VRAM.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos conocidos ni riesgo de alucinación, al no ser un modelo de lenguaje generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/supertonic-3-tenstorrent-tensix/
- Runner de Xylolabs: https://github.com/XylolabsInc/tensix-runner
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
