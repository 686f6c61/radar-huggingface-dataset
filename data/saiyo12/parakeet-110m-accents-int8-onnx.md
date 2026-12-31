# saiyo12/parakeet-110m-accents-int8-onnx

## Resumen

Parakeet 110M accents int8 ONNX es un modelo de reconocimiento automático del habla (ASR) en inglés, derivado de la familia Parakeet de NVIDIA (concretamente de `nvidia/parakeet-tdt_ctc-110m`), publicado por el usuario `saiyo12`. Se trata de una variante afinada para reconocer nombres de medicamentos pronunciados en voz alta y exportada a ONNX con pesos cuantizados a int8, pensada para inferencia en dispositivo (móviles y CPU).

El modelo conserva únicamente la cabeza CTC del Parakeet original (descarta la parte TDT), lo que reduce el coste computacional y simplifica el despliegue. El repositorio ocupa unos 0,1 GB y contiene un único archivo `model.int8.onnx` de 114.250.733 bytes, lo que lo hace adecuado para aplicaciones de dictado o documentación clínica en entornos con recursos limitados.

Es relevante ahora porque demuestra un patrón de ajuste fino y cuantización de un modelo ASR pequeño para un dominio vertical muy concreto (fármacos), manteniendo la licencia permisiva CC BY 4.0 y una ventana de entrada de 60 segundos, lo que encaja en flujos de captura de voz de duración corta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza CTC (Parakeet 110M, sin la parte TDT) |
| Parametros totales | 110 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 60 segundos de audio (tabla de posiciones recortada a 60 s) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/parakeet-tdt_ctc-110m`, un transformer de 110 millones de parámetros con doble salida TDT y CTC. En esta variante se conserva solo la salida CTC y se eliminan las convoluciones de anchura 1 reescribiéndolas como multiplicaciones de matrices, lo que acelera la inferencia en CPU. La tabla de posiciones se recorta a 60 segundos, por lo que la entrada máxima de audio es de 60 s.

El entrenamiento consistió en reentrenar las últimas 6 de las 17 capas junto con la cabeza CTC sobre frases cortas relacionadas con medicamentos, partiendo de una mezcla del modelo de NVIDIA y una cuarta parte del aprendizaje de `Scrya/parakeet-tdt_ctc-110m-singlish-v1`. Posteriormente se añadió la mitad de la diferencia entre `FeanorLabs/Kirinki-110M` v2 y el modelo de NVIDIA. Los datos de ajuste incluyeron voces sintéticas (Kokoro), grabaciones de nombres de medicamentos del Eka Medical ASR Evaluation Dataset y Common Voice 17 (CC0). No se menciona el uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automático del habla en inglés mediante decodificación CTC.
- Reconocimiento afinado de nombres de medicamentos pronunciados en voz alta.
- Exportación ONNX con pesos int8 para inferencia en dispositivo.
- Compatible con los archivos `vocab.txt` y `nemo80.onnx` del export ONNX de OpenVoiceOS (`nvidia-parakeet-tdt_ctc-110m-onnx`).
- Salida con una fila cada 0,08 segundos de audio.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Dictado de recetas o listas de medicamentos en aplicaciones móviles: el modelo reconoce nombres de fármacos en frases cortas, con una ventana de hasta 60 s, lo que encaja en la grabación de una receta por consulta.
- Documentación clínica asistida por voz: transcripción de notas breves de un profesional sanitario en un dispositivo sin conexión a la nube.
- Registro de inventario farmacéutico por voz: el operario pronuncia nombres de medicamentos y el modelo devuelve la transcripción para búsqueda o alta en el sistema.
- Pruebas de accesibilidad en aplicaciones de salud: transcripción de entradas de voz en dispositivos de gama baja gracias a la cuantización int8.
- Evaluación de precisión de ASR en dominio médico: uso como referencia para comparar modelos en el Eka Medical ASR Evaluation Dataset.
- Integración en asistentes de voz sin conexión: despliegue con ONNX Runtime en móviles o Raspberry Pi para comandos cortos en inglés relacionados con medicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo ONNX int8 ocupa unos 114 MB, por lo que la inferencia requiere aproximadamente 200-300 MB de RAM en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, GPU integrada o aceleradores móviles con soporte ONNX Runtime.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en dispositivos móviles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU, CoreML, NNAPI, XNNPACK), Sherpa-ONNX y otros entornos compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| saiyo12/parakeet-110m-accents-int8-onnx | 110M (int8) | 60 s de audio | CC BY 4.0 | Hugging Face, ONNX |
| nvidia/parakeet-tdt_ctc-110m | 110M | No disponible | CC BY 4.0 | Hugging Face |
| FeanorLabs/Kirinki-110M | 110M (aprox.) | No disponible | CC BY 4.0 | Hugging Face |
| Scrya/parakeet-tdt_ctc-110m-singlish-v1 | 110M (aprox.) | No disponible | CC BY 4.0 | Hugging Face |

Todos los modelos comparables comparten la base Parakeet de NVIDIA; la variante presentada se distingue por el ajuste a nombres de medicamentos, la cuantización int8 y la exportación ONNX.

## Limitaciones y advertencias

- Puede transcribir mal cifras numéricas (por ejemplo, "eight" en lugar de "eighty"); no debe usarse como única fuente para guardar cantidades.
- No está destinado a decisiones médicas, según indica el autor.
- La ventana máxima es de 60 segundos de audio; no debe alimentarse con fragmentos más largos.
- Solo soporta inglés.
- El modelo no fue revisado ni avalado por NVIDIA, Feanor Labs ni Scrya.
- Licencia CC BY 4.0: requiere atribución a NVIDIA, Feanor Labs y Scrya, e indicar que el modelo fue modificado.
- Riesgo de alucinación y errores en dominios fuera del ajuste (medicamentos), como cualquier modelo de ASR con vocabulario limitado.
- Distribución sensible a la calidad de la grabación y al acento; el autor no documenta métricas de robustez por acento.

## Enlaces

- Repositorio del modelo: https://huggingface.co/saiyo12/parakeet-110m-accents-int8-onnx
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- FeanorLabs/Kirinki-110M: https://huggingface.co/FeanorLabs/Kirinki-110M
- Scrya/parakeet-tdt_ctc-110m-singlish-v1: https://huggingface.co/Scrya/parakeet-tdt_ctc-110m-singlish-v1
- Export ONNX de referencia: https://huggingface.co/OpenVoiceOS-Model-Exports/nvidia-parakeet-tdt_ctc-110m-onnx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset Eka Medical ASR Evaluation Dataset: https://huggingface.co/datasets/ekacare/eka-medical-asr-evaluation-dataset
- Dataset Common Voice 17: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
