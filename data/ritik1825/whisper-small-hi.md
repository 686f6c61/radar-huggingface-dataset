# Ritik1825/whisper-small-hi

## Resumen

Whisper small, fine-tuned on Hindi es una adaptación de `openai/whisper-small` para reconocimiento automático de voz (ASR) en hindi, desarrollada por el usuario Ritik1825. El ajuste se realizó mediante LoRA (rango 32, alpha 64) sobre el split de entrenamiento `hi_in` del dataset FLEURS (2.115 clips) y el adaptador se fusionó en el modelo base antes de convertirlo a CTranslate2 en precisión int8, lo que reduce el tamaño a 245 MB y permite inferencia en CPU mediante `faster-whisper`.

El modelo resuelve la transcripción de voz offline en hindi para un asistente de voz orientado a técnicos de reparación (proyecto `grounded-voice`). Su relevancia radica en que mejora sustancialmente la línea base: en el split de test de FLEURS (100 clips, decodificación greedy) el WER baja del 65,6 % al 27,0 % y el CER del 30,6 % al 10,9 %; antes de la conversión y en fp16 sobre los 418 clips completos, el WER pasa de 82,4 % a 25,5 %.

La arquitectura subyacente es la de Whisper small (transformer encoder-decoder de aproximadamente 244 millones de parámetros), con una ventana de contexto de audio de 30 segundos. El modelo está pensado exclusivamente para hindi y requiere indicar explícitamente el idioma en la decodificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), adaptado con LoRA y convertido a CTranslate2 |
| Parámetros totales | Aproximadamente 244 millones (modelo base Whisper small; no se detalla el recuento exacto tras el fine-tuning) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; Whisper procesa ventanas de audio de 30 segundos |
| Tipos de cuantización | int8 (CTranslate2) |
| Idiomas soportados | Hindi (`hi`) únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (repositorio de 0,2 GB; modelo int8 de 245 MB) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder diseñado para ASR que convierte audio en espectrogramas mel y genera tokens de texto. Sobre él se aplicó un ajuste fino con LoRA de rango 32, alpha 64 y dropout 0,05, con tasa de aprendizaje 0,001 y tamaño de lote 8, entrenado en una única GPU Kaggle T4. Se seleccionó la mejor de 8 épocas según el split de desarrollo. Posteriormente, el adaptador se fusionó con los pesos base y el modelo resultante se convirtió a CTranslate2 con cuantización int8.

Los datos de entrenamiento proceden del split `hi_in` de FLEURS (2.115 clips), con splits de desarrollo y test disjuntos a nivel de frase. La evaluación se realizó sobre el split de test de FLEURS en hindi. No se menciona el uso de RLHF ni DPO; el entrenamiento es supervisado mediante pares audio-transcripción. El notebook de entrenamiento y el script de conversión están publicados en el repositorio `grounded-voice`.

## Capacidades

- Transcripción de voz a texto en hindi (ASR) en modo offline.
- Ejecución en CPU gracias a la cuantización int8 con CTranslate2 y la librería `faster-whisper`.
- Reconocimiento de códigos alfanuméricos cortos (por ejemplo, códigos de error de reparación), aunque con fiabilidad limitada (14 de 20 correctos en pruebas del autor).
- Inferencia sobre audio grabado en ventanas de 30 segundos propias de Whisper.
- No se documenta soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido.
- Capacidad multilingüe: no; el modelo está restringido a hindi y la detección automática de idioma quedó degradada tras el ajuste.

## Casos de uso

- Asistente de voz para técnicos de reparación: el modelo transcribe preguntas habladas en hindi en un entorno offline y alimenta un asistente que consulta procedimientos o códigos de error. Su tamaño de 245 MB y su ejecución en CPU lo hacen adecuado para portátiles sin GPU.
- Dictado de notas técnicas en hindi: permite convertir informes hablados en texto para su posterior registro. La ventana de 30 segundos de Whisper encaja con fragmentos de grabación cortos.
- Transcripción de entrevistas o encuestas en hindi grabadas en entornos limpios: el CER del 9-11 % sobre FLEURS lo hace viable para textos donde el reconocimiento aproximado es aceptable.
- Punto de partida para ajustes en otros idiomas o dominios: el notebook de LoRA y el script de fusión y conversión permiten replicar el proceso con otros datasets o vocabularios técnicos.
- Prototipado rápido de pipelines ASR en CPU con `faster-whisper`: útil en entornos sin acceso a GPU o con restricciones de recursos.
- Evaluación comparativa de técnicas de LoRA y cuantización en ASR de bajo recurso: el modelo documenta métricas antes y después con intervalos de confianza bootstrap.

## Benchmarks y rendimiento

Los resultados publicados corresponden al split de test de FLEURS en hindi. Las dos filas usan configuraciones de decodificación distintas y no son directamente comparables entre sí. Los intervalos entre corchetes son intervalos bootstrap del 95 %.

| Configuración | Clips | WER antes | WER después | CER antes | CER después |
|---|---|---|---|---|---|
| Modelo int8 en el asistente, greedy con un reintento | 100 primeros | 65,6 % [58,4; 74,2] | 27,0 % [24,1; 30,2] | 30,6 % | 10,9 % |
| Antes de la conversión, media precisión, greedy simple | 418 (todos) | 82,4 % [73,5; 92,9] | 25,5 % [24,3; 26,7] | 48,4 % | 9,2 % |

"Antes" corresponde a `openai/whisper-small` en las mismas condiciones.

## Requisitos de hardware

- VRAM estimada: no aplica para el formato int8 en CPU; el modelo en int8 ocupa 245 MB en disco. En GPU con CTranslate2 o PyTorch se podría ejecutar en muy poca memoria, aunque no se publican cifras concretas de VRAM.
- GPU recomendadas: no se especifican; el autor lo ejecuta en CPU y el entrenamiento se realizó en una Kaggle T4.
- ¿Cabe en GPU de consumo? Sí, por tamaño (244 millones de parámetros) cabría en práctica totalidad de GPU de consumo, aunque el modelo se distribuye y documenta para CPU.
- Opciones de despliegue: `faster-whisper` con backend CTranslate2 es la vía soportada. No hay GGUF ni safetensors publicados en este repositorio, por lo que llama.cpp, Ollama o vLLM no aplican directamente.
- Latencia y throughput: no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Hindi | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Ritik1825/whisper-small-hi | ~244 M | Ventanas de 30 s (Whisper) | Sí, solo hindi | Apache 2.0 | CTranslate2 int8 (CPU) |
| openai/whisper-small | ~244 M | Ventanas de 30 s | Multilingüe (incluye hindi) | Apache 2.0 | PyTorch, CTranslate2, GGUF (terceros) |
| openai/whisper-large-v3 | ~1.550 M | Ventanas de 30 s | Multilingüe, mayor precisión | Apache 2.0 | Múltiples (CTranslate2, GGUF) |
| ai4bharat IndicWhisper (no verificado en esta ficha) | No disponible | No disponible | Hindi y lenguas índicas | No disponible | No disponible |

En el mismo split de FLEURS, este modelo mejora claramente a `openai/whisper-small` en hindi (WER de 25,5 % frente a 82,4 % en fp16). No hay datos de comparación directa con modelos más grandes ni con alternativas específicas para hindi en la información proporcionada.

## Limitaciones y advertencias

- Hay que indicar siempre `language="hi"`: el ajuste degradó la detección automática de idioma (54 de 100 clips en tamil fueron asignados a otro idioma). Usar otro modelo para detectar el idioma.
- Solo hindi: en tamil el rendimiento es mucho peor que el del modelo base.
- Aproximadamente una de cada cuatro palabras sigue siendo incorrecta (WER del 27,0 % en la configuración int8 del asistente).
- Los códigos cortos son poco fiables: en 20 preguntas grabadas, 14 de 20 códigos de error fueron correctos y aparecieron 2 códigos erróneos; códigos como E7 se transcriben como una palabra hindi y F60 puede salir como F6. Conviene confirmar cualquier código antes de actuar sobre él.
- Entrenado y evaluado con habla leída en grabaciones limpias; no se ha probado en salas ruidosas, llamadas telefónicas, acentos regionales marcados ni hindi mezclado con inglés.
- Como todo Whisper, puede inventar palabras en silencios.
- Licencia Apache 2.0 con atribución; los datos de FLEURS (CC BY 4.0) no se incluyen en el repositorio.
- El modelo está publicado recientemente y sin descargas registradas; no hay evidencia de uso en producción más allá del proyecto del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ritik1825/whisper-small-hi
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio grounded-voice: https://github.com/Ritik650/grounded-voice
- Notebook de entrenamiento (LoRA): https://github.com/Ritik650/grounded-voice/blob/main/training/whisper_hindi_lora.ipynb
- Script de fusión y conversión: https://github.com/Ritik650/grounded-voice/blob/main/training/merge_hindi.py
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
