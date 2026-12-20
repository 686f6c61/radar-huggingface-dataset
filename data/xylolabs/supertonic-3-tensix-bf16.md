# Xylolabs/supertonic-3-Tensix-BF16

## Resumen

Supertonic 3 para Tenstorrent Tensix es una exportación comunitaria del modelo de síntesis de voz Supertone/supertonic-3, preparada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El paquete redistribuye los grafos ONNX originales como bundles de safetensors, con dos carpetas diferenciadas: una en BF16/FP32 con los cuatro componentes del pipeline (predictor de duración, codificador de texto, estimador de vectores y vocoder) y otra en BFP8/BF16 con variantes optimizadas para 32, 48 y 64 frames latentes.

El modelo no es una arquitectura de lenguaje generativa, sino un sistema TTS multi-componente que convierte texto en audio mediante un pipeline de codificación, estimación de latentes y vocoder. Su relevancia radica en que demuestra la portabilidad de un TTS moderno a hardware NPU no convencional, manteniendo interfaces de entrada/salida compatibles con el bucle de síntesis ONNX original y con métricas de fidelidad numérica verificadas frente a los grafos de referencia en CPU.

La licencia es OpenRAIL-M (heredada de BigScience), lo que impone restricciones de uso en el anexo A que deben propagarse aguas abajo. El repo ocupa aproximadamente 0,9 GB y el script de conversión de grafos es código Apache-2.0 de Xylolabs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline TTS multi-componente (predictor de duración, codificador de texto, estimador de vectores, vocoder) exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; el codificador de texto de la variante BFP8 trabaja con ventanas de 64 tokens) |
| Tipos de cuantización | BF16, FP32, BFP8 (bfloat8_b) |
| Idiomas soportados | no disponible |
| Licencia | openrail (OpenRAIL-M, con restricciones del anexo A) |
| Formato de pesos | safetensors (bundle de grafos ONNX materializables) |

## Arquitectura y entrenamiento

El modelo sigue el diseño de Supertone/supertonic-3, un sistema TTS por etapas: un codificador de texto transforma la entrada lingüística, un predictor de duración estima la longitud de cada segmento, un estimador de vectores genera los latentes acústicos y un vocoder convierte esos latentes en forma de onda. La exportación de Xylolabs mantiene los grafos ONNX originales y sus interfaces de entrada/salida, de modo que el bucle de síntesis del repositorio original puede consumir los pesos restaurados sin cambios en la lógica de inferencia.

La innovación principal de esta release es la adaptación a Tensix: los pesos se empaquetan en safetensors y se ofrece una variante BFP8 (bfloat8_b) con bloques de 32, 48 y 64 frames latentes, pensada para el formato numérico nativo de los NPU de Tenstorrent. La fidelidad numérica frente a los grafos originales en CPU se documenta con L2 relativa y SNR: 0 para el predictor de duración, 0,00975 (40,22 dB) para el codificador de texto, 0,00848 (41,43 dB) para el estimador de vectores y 0,04679 (26,60 dB) para el vocoder. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo ajuste por RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, mediante el pipeline de cuatro componentes.
- Generación de audio con control de duración por segmento (predictor de duración dedicado).
- Estimación de latentes acústicos y vocoder para conversión a forma de onda.
- Ejecución en NPU Tenstorrent Wormhole y Blackhole mediante el runtime ttnn/tensix-runner.
- Compatibilidad con el front-end de texto, voces y bucle de síntesis del repositorio original de Supertone.
- Variantes optimizadas por tamaño de bloque latente (32, 48 y 64 frames) en BFP8.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Síntesis de voz en dispositivos con NPU Tenstorrent: el paquete permite desplegar el pipeline TTS completo en Wormhole o Blackhole sin GPU, usando los grafos ONNX restaurados y el runtime tensix-runner.
- Integración en el bucle ONNX original: al conservar las interfaces de entrada/salida, se puede sustituir el backend de ejecución por el NPU manteniendo el front-end de texto y las voces de Supertone.
- Evaluación de precisión numérica en hardware: los índices L2/SNR publicados permiten comparar el comportamiento del vocoder (26,60 dB) y del codificador (40,22 dB) frente a CPU para decidir si la degradación es aceptable en producción.
- Prototipado de TTS de baja latencia en edge: la variante BFP8 con bloques de 32 frames reduce el tamaño del bundle (0,69 GB) y encaja en escenarios de generación por tramos cortos.
- Investigación en cuantización bfloat8_b: el repo sirve como referencia reproducible para estudiar el impacto de BFP8 en componentes TTS individuales.
- Distribución derivada con cumplimiento OpenRAIL: equipos que necesiten redistribuir un TTS con restricciones de uso pueden partir de este bundle preservando LICENSE y NOTICE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica cuantitativa proporcionada es la comparación numérica frente a los grafos originales en CPU:

| Componente | L2 relativa | SNR (dB) |
|---|---|---|
| Predictor de duración | 0 | no disponible |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

## Requisitos de hardware

- VRAM estimada: no disponible (el modelo está orientado a NPU Tenstorrent, no a GPU).
- GPU recomendadas: no aplica; el destino son aceleradores Tenstorrent Wormhole y Blackhole.
- Cabe en consumer GPU: no disponible; no se documenta ejecución en GPU consumer.
- Opciones de despliegue: runtime tensix-runner de Xylolabs y ttnn sobre NPU Tenstorrent; para CPU, restauración de los grafos ONNX con ONNX Runtime y el bucle de síntesis original.
- Latencia y throughput: no disponible.
- Tamaño en disco: bundle BF16/FP32 de 0,20 GB y bundle BFP8/BF16 de 0,69 GB; repo total de 0,9 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/supertonic-3-Tensix-BF16 | TTS multi-componente para NPU Tensix | no disponible | openrail | Hugging Face, 64 descargas |
| Supertone/supertonic-3 | TTS original (ONNX) | no disponible | openrail | Hugging Face |
| Otros TTS open source (p. ej. Coqui, Piper) | TTS | no disponible | variable | Hugging Face / GitHub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el TTS puede producir artefactos de audio; no se documentan tasas de error.
- Limitaciones de contexto o idioma: los idiomas soportados no están indicados; el codificador de texto de la variante BFP8 trabaja con ventanas de 64 tokens, lo que puede limitar entradas largas.
- Restricciones de licencia: OpenRAIL-M con restricciones de uso del anexo A; la redistribución debe preservar y hacer cumplir dichas restricciones.
- Caveat de producción: el vocoder presenta la mayor degradación numérica (26,60 dB), por lo que conviene validar la calidad auditiva antes de desplegar.
- El proyecto es comunitario y no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tensix-BF16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/supertonic-3-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
