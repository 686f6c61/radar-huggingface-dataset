# Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16

## Resumen

Supertonic 3 para Tenstorrent Tensix es una exportación comunitaria del modelo de síntesis de voz (text-to-speech) Supertonic 3 de Supertone, adaptada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El repositorio no contiene un modelo monolítico, sino un paquete de componentes ONNX convertidos a safetensors en precisión BF16 y BFP8, listos para su despliegue mediante la pila TTNN sobre hardware Tensix.

La relevancia de esta ficha radica en que demuestra el patrón de portabilidad de modelos TTS hacia NPUs no convencionales: se preservan los grafos originales (predictor de duración, codificador de texto, estimador de vectores y vocoder) y se ofrecen variantes de componentes optimizadas por número de frames latentes (32, 48 y 64). El repo pesa 0,9 GB y se distribuye bajo licencia OpenRAIL-M heredada del modelo base.

El modelo resuelve la generación de audio hablado a partir de texto, y su interés técnico está en la cuantización BFP8 específica de Tensix y en la fidelidad numérica verificada frente a los grafos originales en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS por componentes ONNX (predictor de duración, codificador de texto, estimador de vectores, vocoder); no se detalla la arquitectura interna del transformer subyacente |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP32, BFP8, bfloat8_b |
| Idiomas soportados | No disponible |
| Licencia | OpenRAIL-M (BigScience Open RAIL-M, con restricciones de uso de Attachment A) |
| Formato de pesos | Safetensors (bundle de grafos ONNX restaurables); el código de conversión es Apache-2.0 |

## Arquitectura y entrenamiento

El paquete organiza el modelo en dos carpetas. `bf16/` contiene los pesos ONNX en BF16/FP32 de los cuatro componentes del pipeline TTS: duration predictor, text encoder, vector estimator y vocoder. `components-bfp8/` contiene un text encoder de 64 tokens y grupos de vector estimator/vocoder para 32, 48 y 64 frames latentes en BFP8/BF16. La conversión preserva las interfaces de entrada/salida originales, de modo que los grafos restaurados pueden alimentarse al bucle de síntesis ONNX original del repositorio de Supertone.

La innovación técnica destacable es la cuantización BFP8 (bloque flotante de 8 bits) nativa de Tensix, junto con la verificación numérica frente a los grafos originales en CPU: el predictor de duración presenta error relativo L2 de 0, el text encoder 0,00975 (SNR 40,22 dB), el vector estimator 0,00848 (SNR 41,43 dB) y el vocoder 0,04679 (SNR 26,60 dB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con front-end de texto, voces y bucle de síntesis proporcionados por el repositorio original.
- Generación de audio condicionada por número de frames latentes (32, 48 y 64) mediante los grupos de componentes BFP8.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN.
- Restauración de grafos ONNX con interfaces originales para integración en pipelines existentes.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Síntesis de voz en dispositivos edge con NPU Tenstorrent: el paquete BF16/BFP8 permite ejecutar el pipeline TTS completo en Wormhole o Blackhole sin GPU, reduciendo el consumo energético en aplicaciones embebidas.
- Integración en pipelines ONNX existentes: al restaurar los grafos con sus interfaces originales, se puede sustituir la ejecución en CPU por la ejecución en Tensix sin reescribir el bucle de síntesis.
- Generación de locuciones para contenido bajo demanda: el modelo produce audio a partir de texto con voces del repositorio base, adecuado para narración de artículos o avisos.
- Evaluación de cuantización BFP8 en producción: los grupos de componentes por número de frames permiten medir el impacto de la cuantización en calidad de audio y latencia antes de desplegar.
- Prototipado de asistentes de voz locales: combinado con un ASR y un LLM en el mismo acelerador, sirve para construir un bucle conversacional sin nube.
- Investigación en portabilidad de modelos TTS a NPUs: el código de conversión Apache-2.0 y las métricas SNR documentadas sirven de referencia para portar otros modelos ONNX a Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica proporcionada es la comparación numérica frente a los grafos originales en CPU:

| Componente | Error relativo L2 | SNR (dB) |
|---|---|---|
| Duration predictor | 0 | No disponible |
| Text encoder | 0,00975 | 40,22 |
| Vector estimator | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

## Requisitos de hardware

- VRAM: no aplica; el destino son NPUs Tenstorrent Tensix (Wormhole, Blackhole), no GPU.
- Tamaño en disco: 0,9 GB para el repositorio completo; 0,20 GB para `bf16/` y 0,69 GB para `components-bfp8/`.
- GPU recomendadas: no disponible; el paquete está preparado para Tensix, aunque los grafos ONNX restaurados pueden ejecutarse en CPU con ONNX Runtime.
- Cabe en consumer GPU: no disponible (no se documenta ejecución en GPU).
- Opciones de despliegue: TTNN sobre Wormhole/Blackhole; ONNX Runtime en CPU para los grafos restaurados; el repositorio original de Supertone aporta el front-end de texto, las voces y el bucle de síntesis.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16 | No disponible | No disponible | SNR 26,60–41,43 dB frente a grafos CPU | OpenRAIL-M | Hugging Face (99 descargas) |
| Supertone/supertonic-3 (base) | No disponible | No disponible | Referencia original | OpenRAIL-M | Hugging Face |
| Otros modelos TTS ONNX | No disponible | No disponible | No disponible | Variable | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de alternativas TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia OpenRAIL-M con restricciones de uso de Attachment A: la distribución aguas abajo debe preservar y hacer cumplir dichas restricciones; revisar antes de uso comercial.
- El paquete es una exportación de componentes, no un modelo autónomo: requiere el front-end de texto, las voces y el bucle de síntesis del repositorio original de Supertone.
- No se documentan idiomas soportados; la cobertura multilingüe es desconocida.
- El vocoder presenta el mayor error de cuantización (SNR 26,60 dB), lo que puede afectar a la calidad perceptiva del audio.
- No se han publicado benchmarks de calidad subjetiva (MOS) ni de latencia.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Repositorio de código de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
