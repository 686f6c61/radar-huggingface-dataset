# Xylolabs/supertonic-3-Tenstorrent-Tensix

## Resumen

Supertonic 3 for Tenstorrent Tensix es una exportación del modelo de síntesis de voz (text-to-speech) Supertone/supertonic-3, adaptada por Xylolabs para ejecutarse sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El paquete redistribuye los pesos ONNX originales como un bundle de safetensors organizado en carpetas, con formatos BF16/FP32 y BFP8, y las plantillas de grafo necesarias para materializar de nuevo los ficheros ONNX con las interfaces originales.

El modelo base resuelve la conversión de texto a audio mediante una cadena de componentes diferenciados: predictor de duración, codificador de texto, estimador de vectores y vocoder. Esta ficha se centra en la variante cuantizada y empaquetada para Tensix, que incluye además grupos de componentes optimizados para 32, 48 y 64 tramas latentes.

Es relevante porque permite desplegar TTS en hardware NPU de Tenstorrent sin depender de GPUs convencionales, manteniendo una comparación numérica explícita frente a los grafos originales en CPU. El repositorio ocupa 0,9 GB y se publica bajo licencia OpenRAIL-M heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (cadena de componentes ONNX: predictor de duración, codificador de texto, estimador de vectores y vocoder) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el codificador de texto de la carpeta `components-bfp8/` procesa 64 tokens) |
| Tipos de cuantizacion | BF16, FP32 y BFP8 (bfloat8_b) |
| Idiomas soportados | No disponible |
| Licencia | OpenRAIL-M (BigScience Open RAIL-M, heredada de Supertone/supertonic-3); `convert_supertonic.py` bajo Apache-2.0 |
| Formato de pesos | Safetensors como bundle de pesos ONNX; salida restaurable a ONNX |

## Arquitectura y entrenamiento

El modelo base Supertonic 3 es un sistema de text-to-speech compuesto por cuatro módulos encadenados: predictor de duración, codificador de texto, estimador de vectores y vocoder. Esta variante no reentrena el modelo, sino que exporta los grafos ONNX a safetensors y los prepara para las NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante el stack TTNN.

La carpeta `bf16/` contiene los pesos ONNX de los cuatro componentes en BF16/FP32 (0,20 GB) y ofrece una comparación numérica frente a los grafos originales en CPU: el predictor de duración presenta un error relativo L2 de 0, el codificador de texto 0,00975 (SNR de 40,22 dB), el estimador de vectores 0,00848 (SNR de 41,43 dB) y el vocoder 0,04679 (SNR de 26,60 dB). La carpeta `components-bfp8/` (0,69 GB) agrupa un codificador de texto de 64 tokens y grupos de estimador de vectores y vocoder para 32, 48 y 64 tramas latentes, en BFP8/BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, mediante la cadena de predictor de duración, codificador de texto, estimador de vectores y vocoder.
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) a través de TTNN.
- Exportación en BF16/FP32 y BFP8 (bfloat8_b) con comparación numérica frente a los grafos originales en CPU.
- Componentes preagrupados para 32, 48 y 64 tramas latentes, lo que permite variar la duración del audio generado.
- Restauración de los ficheros ONNX originales con sus interfaces de entrada y salida, compatibles con el bucle de síntesis ONNX original.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Síntesis de voz en dispositivos con NPU Tenstorrent: el paquete permite ejecutar la cadena TTS completa sobre Wormhole o Blackhole, evitando el uso de GPU y aprovechando el formato BFP8 para reducir el consumo de memoria.
- Integración en pipelines ONNX existentes: al restaurar los grafos ONNX con `convert_supertonic.py --restore`, el modelo puede sustituir a la ejecución original en CPU dentro del bucle de síntesis de Supertone sin cambiar las interfaces.
- Generación de audio con duración variable: los grupos de componentes para 32, 48 y 64 tramas latentes permiten seleccionar la longitud de salida según el caso de uso (locuciones cortas o frases más largas).
- Evaluación comparativa de cuantización: la comparación numérica (SNR y error L2) entre BF16 y los grafos originales facilita validar la pérdida de calidad antes de desplegar en producción.
- Servicios de lectura de texto en entornos edge: el tamaño del bundle (0,9 GB) y la disponibilidad de BFP8 lo hacen adecuado para despliegues con memoria limitada en hardware Tenstorrent.
- Investigación en aceleración de TTS sobre NPU: el repositorio y el runner asociado permiten reproducir la exportación y medir el rendimiento de cada componente por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica proporcionada es la comparación numérica frente a los grafos originales en CPU:

| Componente | Error relativo L2 | SNR (dB) |
|---|---|---|
| Predictor de duración | 0 | No disponible |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

## Requisitos de hardware

- VRAM o memoria del dispositivo: el bundle completo ocupa 0,9 GB; la carpeta `bf16/` pesa 0,20 GB y `components-bfp8/` 0,69 GB.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (Tensix).
- No se indica compatibilidad con GPU consumer (RTX 4090, etc.) ni con GPU de centro de datos (A100, H100); la información disponible solo cubre NPU Tenstorrent.
- Despliegue: mediante el runner XylolabsInc/tensix-runner y la guía del Model Zoo de Xylolabs; para la restauración ONNX se requiere torch, numpy, safetensors, ONNX y ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/supertonic-3-Tenstorrent-Tensix | No disponible | No disponible (codificador de 64 tokens en BFP8) | Safetensors (bundle ONNX), BF16/FP32/BFP8 | OpenRAIL-M | NPU Tenstorrent Tensix |
| Supertone/supertonic-3 | No disponible | No disponible | ONNX | OpenRAIL-M | CPU/GPU (grafo original) |

No se dispone de información sobre otros modelos comparables en la búsqueda realizada.

## Limitaciones y advertencias

- La licencia OpenRAIL-M incluye restricciones de uso de Attachment A; cualquier redistribución debe preservar y hacer cumplir dichas restricciones.
- El vocoder presenta la mayor desviación numérica frente al grafo original (SNR de 26,60 dB), lo que puede afectar a la calidad del audio en comparación con la ejecución original.
- No hay información sobre idiomas soportados, sesgos, riesgo de alucinación o limitaciones de contexto del modelo base.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La ejecución requiere el front end de texto, las voces y el bucle de síntesis del repositorio original de Supertone, que no se incluyen en este bundle.
- No se documentan requisitos de hardware fuera de las NPU Tenstorrent Tensix.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/supertonic-3-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
