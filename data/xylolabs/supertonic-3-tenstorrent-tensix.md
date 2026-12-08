# Xylolabs/supertonic-3-Tenstorrent-Tensix

## Resumen

Supertonic 3 para Tenstorrent Tensix es una conversión de los pesos del modelo de síntesis de voz Supertone/supertonic-3 a formatos consumibles por las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo publica Xylolabs y no entrena un modelo nuevo: empaqueta los grafos ONNX originales como bundles de safetensors en BF16/FP32 y una variante cuantizada BFP8 (bfloat8_b) para distintos tramos de frames latentes. El objetivo es permitir la inferencia de un pipeline TTS completo (predictor de duración, codificador de texto, estimador de vectores y vocoder) sobre hardware Tenstorrent con la librería TTNN.

El repositorio pesa 0,9 GB y contiene dos carpetas: `bf16/` (0,20 GB), con los cuatro submodelos en BF16/FP32 y una comparación numérica frente a los grafos originales en CPU, y `components-bfp8/` (0,69 GB), con un codificador de texto de 64 tokens y grupos de estimador de vectores/vocoder para 32, 48 y 64 frames latentes en BFP8. La licencia es OpenRAIL-M heredada del modelo base, con todas las restricciones de uso del Attachment A.

Es relevante ahora porque es una de las pocas conversiones públicas de un TTS moderno a la pila Tensix/TTNN, lo que abre la puerta a síntesis de voz en aceleradores de bajo consumo fuera del ecosistema GPU convencional. No obstante, la información publicada sobre el modelo base (número de parámetros, idiomas, datos de entrenamiento) es muy limitada en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en cuatro etapas ONNX: predictor de duración, codificador de texto, estimador de vectores y vocoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el codificador de texto empaquetado procesa 64 tokens) |
| Tipos de cuantizacion | BF16, FP32 (carpeta `bf16/`); BFP8 / bfloat8_b (carpeta `components-bfp8/`) |
| Idiomas soportados | no disponible |
| Licencia | OpenRAIL-M (BigScience Open RAIL-M, heredada del modelo base) |
| Formato de pesos | safetensors (bundle de pesos ONNX), con script de restauración a ONNX |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por Xylolabs, sino de una conversión de pesos. El modelo base Supertone/supertonic-3 es un sistema de text-to-speech compuesto por cuatro grafos ONNX independientes: un predictor de duración, un codificador de texto, un estimador de vectores (probablemente un modelo de difusión o flow-matching sobre latentes) y un vocoder. La conversión preserva las interfaces de entrada/salida originales y permite restaurar los ficheros ONNX con el script `bf16/convert_supertonic.py`, que reconstruye los grafos con los pesos guardados en safetensors.

La innovación técnica está en el empaquetado para Tensix: los pesos se exportan en BF16/FP32 para la carpeta `bf16/` y en BFP8 (bfloat8_b, formato de bloque de 8 bits con exponente compartido típico de TTNN) para `components-bfp8/`. Esta segunda carpeta agrupa el codificador de texto de 64 tokens y los grupos de estimador de vectores/vocoder para 32, 48 y 64 frames latentes, lo que sugiere un despliegue por tramos de longitud de audio. No hay información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con pipeline completo de duración, codificación, estimación de vectores y vocoder.
- Generación de audio en tramos de 32, 48 y 64 frames latentes en la variante BFP8.
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN.
- Restauración a ONNX para usar el bucle de síntesis original del repositorio base.
- Soporte de voces: el repositorio original del modelo base aporta el front-end de texto y las voces; esta conversión no las incluye.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, agentes, visión, audio de entrada o modo thinking: no aplica (es un modelo TTS).

## Casos de uso

- Síntesis de voz en aceleradores Tenstorrent: desplegar el pipeline TTS sobre Wormhole o Blackhole para generar audio sin GPU, aprovechando la carpeta `bf16/` como referencia numérica.
- Validación de precisión de cuantización: usar la comparación relativa L2/SNR publicada (predictor de duración 0, codificador de texto 0,00975 / 40,22 dB, estimador de vectores 0,00848 / 41,43 dB, vocoder 0,04679 / 26,60 dB) para decidir si BFP8 es aceptable en producción.
- Generación por tramos de longitud fija: con `components-bfp8/` se pueden sintetizar audios de 32, 48 o 64 frames latentes, útil para pipelines de streaming o por lotes.
- Reproducción de resultados: restaurar los ONNX con `convert_supertonic.py` y ejecutar el bucle de síntesis original para comparar CPU frente a NPU.
- Investigación en TTS sobre hardware no-GPU: estudiar el comportamiento del vocoder y del estimador de vectores en TTNN con precisión reducida.
- Integración en entornos de bajo consumo: al no requerir GPU, encaja en despliegues edge con NPU Tenstorrent donde el consumo y la disponibilidad de GPU son limitantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta comparaciones numéricas de fidelidad de la conversión frente a los grafos originales en CPU:

| Componente | Formato | L2 relativo | SNR (dB) |
|---|---|---|---|
| Predictor de duración | BF16/FP32 | 0 | no disponible |
| Codificador de texto | BF16/FP32 | 0,00975 | 40,22 |
| Estimador de vectores | BF16/FP32 | 0,00848 | 41,43 |
| Vocoder | BF16/FP32 | 0,04679 | 26,60 |

No hay datos de latencia, throughput ni calidad perceptual (MOS) en la información proporcionada.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, con la librería TTNN.
- VRAM: no aplica; el modelo se ejecuta en memoria de la NPU Tensix. El repositorio ocupa 0,9 GB en disco (0,20 GB BF16, 0,69 GB BFP8).
- GPU: no es el objetivo de esta conversión; para ejecutar el modelo base en GPU se requiere el repositorio original Supertone/supertonic-3.
- Consumer GPU: no disponible para esta conversión; el modelo base podría ejecutarse en GPU consumer según el repositorio original, pero no se detalla.
- Opciones de despliegue: TTNN sobre Tenstorrent; ONNX Runtime para la versión restaurada en CPU; el bucle de síntesis original del repositorio base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (TTS sobre NPU Tenstorrent) ni datos de rendimiento del modelo base frente a alternativas.

## Limitaciones y advertencias

- No es un modelo entrenado: es una conversión de pesos; cualquier limitación del modelo base Supertone/supertonic-3 se hereda.
- Licencia OpenRAIL-M con restricciones de uso del Attachment A; la distribución posterior debe preservar y hacer cumplir dichas restricciones. El uso comercial está condicionado por OpenRAIL-M.
- El código `convert_supertonic.py` es Apache-2.0, pero los pesos y derivados de grafos quedan bajo OpenRAIL-M.
- La carpeta `components-bfp8/` solo cubre tramos de 32, 48 y 64 frames latentes; no hay información sobre otros tamaños.
- El vocoder es el componente con mayor degradación numérica (SNR 26,60 dB), lo que puede afectar a la calidad perceptual del audio.
- No se especifican idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinación: no aplica en el sentido de texto, pero un TTS puede producir pronunciaciones incorrectas o artefactos en entradas fuera de distribución.
- No se incluyen voces ni front-end de texto en este repositorio; hay que obtenerlos del modelo base.
- No hay datos de latencia ni throughput en NPU, por lo que el rendimiento real en producción no está validado públicamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Script de conversión: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix/blob/main/bf16/convert_supertonic.py
- Licencia: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix/blob/main/LICENSE
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
