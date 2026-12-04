# Xylolabs/supertonic-3-Tenstorrent-Tensix

## Resumen

Supertonic 3 para Tenstorrent Tensix es una conversión del modelo de síntesis de voz Supertone/supertonic-3, publicada por Xylolabs, que empaqueta los pesos ONNX originales como bundles de safetensors preparados para su despliegue en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante la pila TTNN. El objetivo es trasladar un pipeline TTS completo (predictor de duración, codificador de texto, estimador de vectores y vocoder) desde la ejecución en CPU con ONNX Runtime hacia hardware de inferencia dedicado, manteniendo la fidelidad numérica respecto a los grafos originales.

El repositorio no introduce un modelo nuevo ni reentrena pesos: es un artefacto de conversión y empaquetado. Incluye dos carpetas diferenciadas, una con los grafos en BF16/FP32 y otra con componentes cuantizados en BFP8 (bloques de 64 tokens para el codificador de texto y grupos de estimador/vocoder para ventanas de 32, 48 y 64 frames latentes), lo que permite ajustar el compromiso entre precisión y ocupación de memoria en el NPU.

Es relevante para equipos que ya trabajan con Supertone/supertonic-3 y quieren evaluar el coste y la viabilidad de ejecutar TTS en NPUs de Tenstorrent en lugar de GPUs o CPU. La licencia es OpenRAIL-M heredada del modelo base, con restricciones de uso que se propagan a las derivaciones de grafos y pesos. No se dispone de información sobre idiomas soportados ni sobre benchmarks de calidad de síntesis en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en cuatro etapas ONNX: predictor de duración, codificador de texto, estimador de vectores y vocoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (codificador de texto empaquetado para ventanas de 64 tokens en BFP8) |
| Tipos de cuantizacion | BF16, FP32, BFP8 (bloques de 64 tokens en codificador de texto; grupos de estimador/vocoder para 32, 48 y 64 frames latentes) |
| Idiomas soportados | no disponible |
| Licencia | OpenRAIL-M (BigScience Open RAIL-M, heredada del modelo base) |
| Formato de pesos | safetensors (bundle de grafos ONNX); script de restauración a ONNX |
| Tamano del repo | 0,9 GB |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (TTNN) |
| Carpeta bf16 | 0,20 GB; BF16/FP32 |
| Carpeta components-bfp8 | 0,69 GB; BFP8/BF16 |

## Arquitectura y entrenamiento

El modelo base Supertone/supertonic-3 es un sistema TTS por etapas que se distribuye como grafos ONNX independientes: un predictor de duración que estima la longitud de la secuencia acústica, un codificador de texto que proyecta la entrada lingüística, un estimador de vectores que genera los latentes acústicos y un vocoder que convierte dichos latentes en forma de onda. Esta conversión no modifica la topología de esos grafos: los pesos se extraen de los ONNX originales y se serializan en safetensors, con un script (`convert_supertonic.py`) que reconstruye los ficheros ONNX con las interfaces de entrada/salida originales para poder reutilizar el bucle de síntesis del repositorio de Supertone.

No hay información sobre el volumen de datos de entrenamiento, la composición del corpus ni sobre si el modelo base empleó RLHF o DPO; esos detalles corresponden a la model card de Supertone/supertonic-3, no a esta conversión. La innovación técnica de este repositorio es el empaquetado para TTNN: separación de componentes en formatos BFP8 con granularidad de bloque (64 tokens para el codificador de texto y agrupaciones por número de frames latentes para estimador y vocoder), lo que permite descargar únicamente el subconjunto necesario para una ventana de síntesis concreta. La fidelidad numérica declarada frente a los grafos originales en CPU es de L2 relativo 0 y SNR 40,22 dB para el predictor de duración, 0,00975 (40,22 dB) para el codificador de texto, 0,00848 (41,43 dB) para el estimador de vectores y 0,04679 (26,60 dB) para el vocoder.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, mediante el pipeline de cuatro etapas del modelo base.
- Predicción de duración fonética para controlar el ritmo de la locución.
- Codificación de texto con ventana de 64 tokens en la variante BFP8.
- Generación de latentes acústicos en ventanas de 32, 48 y 64 frames para el estimador de vectores y el vocoder.
- Restauración a ONNX con interfaces originales, lo que permite usar el bucle de síntesis, el front-end de texto y las voces del repositorio de Supertone.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante TTNN.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es un modelo exclusivamente TTS.

## Casos de uso

- Despliegue de TTS en infraestructura Tenstorrent: equipos con NPUs Wormhole o Blackhole pueden servir síntesis de voz sin depender de GPUs, usando los bundles BFP8 para reducir la huella de memoria por instancia.
- Síntesis por lotes de audiolibros y contenido largo: el pipeline por etapas permite procesar texto en ventanas de 64 tokens y generar latentes en bloques de 32, 48 o 64 frames, lo que facilita el streaming por segmentos.
- Integración en asistentes de voz embebidos: al ejecutarse sobre NPU con formatos de baja precisión, encaja en dispositivos con restricciones térmicas y de consumo donde una GPU no es viable.
- Evaluación comparativa de precisión BF16 frente a BFP8: los datos de SNR publicados (40,22 dB en codificador de texto, 41,43 dB en estimador, 26,60 dB en vocoder) permiten decidir qué componentes admiten cuantización agresiva en producción.
- Reproducción de investigación en TTS: el script de restauración devuelve grafos ONNX idénticos en interfaz a los originales, lo que permite experimentar con el front-end y las voces de Supertone sin reescribir el pipeline.
- Generación de locuciones para accesibilidad: lectura de contenido textual en aplicaciones con requisitos de privacidad, ejecutando el modelo en hardware local en lugar de servicios en la nube.
- Prototipado de pipelines TTS multimodelo: la separación en componentes permite sustituir solo el vocoder o el estimador por variantes alternativas y medir el impacto numérico con las métricas L2/SNR ya reportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de síntesis (MOS, WER, similitud de hablante) en la información disponible. Los únicos datos numéricos publicados son métricas de fidelidad de la conversión frente a los grafos ONNX originales en CPU:

| Componente | L2 relativo | SNR (dB) |
|---|---|---|
| Predictor de duración | 0 | no disponible |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

No se dispone de datos de latencia ni throughput en NPU Wormhole o Blackhole.

## Requisitos de hardware

- NPU Tenstorrent Wormhole o Blackhole con pila TTNN; es el requisito principal de esta conversión.
- Almacenamiento: 0,20 GB para la carpeta `bf16/` y 0,69 GB para `components-bfp8/`; el repo completo ocupa 0,9 GB.
- Memoria del NPU: no disponible de forma explícita; los componentes BFP8 están dimensionados por ventana (64 tokens, 32/48/64 frames latentes), lo que sugiere que la ocupación se ajusta al tamaño de la ventana elegida.
- GPU: no es necesaria para la inferencia objetivo; para la restauración a ONNX y la validación en CPU se requiere un entorno con torch, numpy, safetensors, ONNX y ONNX Runtime.
- Consumer GPU: no aplica a esta conversión; el modelo base podría ejecutarse en GPU mediante ONNX Runtime, pero no se documentan requisitos de VRAM.
- Opciones de despliegue: TTNN sobre Wormhole/Blackhole; ONNX Runtime en CPU para la restauración y validación. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/supertonic-3-Tenstorrent-Tensix | Conversión TTS por etapas | safetensors + ONNX restaurable | NPU Tenstorrent Wormhole/Blackhole | OpenRAIL-M | Hugging Face |
| Supertone/supertonic-3 | Modelo TTS base | ONNX | CPU/GPU con ONNX Runtime | OpenRAIL-M | Hugging Face |
| Conversiones TTS a otros aceleradores (p. ej. TensorRT, CoreML) | Conversión TTS | Específico del runtime | GPU NVIDIA / Apple Silicon | Depende del modelo base | no disponible |

No se dispone de información sobre parámetros, contexto ni benchmarks de calidad de alternativas comparables en la misma categoría (TTS por etapas sobre NPU), por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia OpenRAIL-M con restricciones de uso del anexo A del modelo base; cualquier distribución derivada debe conservar y hacer cumplir dichas restricciones.
- El código de conversión (`convert_supertonic.py`) tiene licencia Apache-2.0, distinta de la de los pesos y grafos.
- No se documentan idiomas soportados; la cobertura lingüística depende del modelo base y no está verificada en esta conversión.
- No hay benchmarks de calidad de síntesis (MOS, WER, similitud de hablante) para esta variante; las métricas publicadas solo miden fidelidad numérica frente a los grafos originales.
- La SNR del vocoder (26,60 dB) es notablemente inferior a la del resto de componentes, lo que podría traducirse en artefactos audibles que no se han caracterizado.
- Riesgo de alucinación y errores de pronunciación inherente a los sistemas TTS; no se documenta mitigación específica.
- Dependencia de la pila TTNN y del hardware Tenstorrent; no es portable a GPU o CPU sin volver a los ONNX originales.
- El repositorio es un artefacto de conversión, no un modelo entrenado: no debe citarse como modelo original, sino citar Supertone/supertonic-3.
- Fecha de creación y actualización del repositorio (noviembre-diciembre de 2026) posterior a la fecha de referencia habitual; verificar la vigencia de los enlaces y de la revisión `724fb5abbf5502583fb520898d45929e62f02c0b` usada en la restauración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Licencia: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix/blob/main/LICENSE
- Código de conversión: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix/blob/main/bf16/convert_supertonic.py
- Repositorio de código de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
