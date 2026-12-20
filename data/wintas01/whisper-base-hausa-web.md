# wintas01/whisper-base-hausa-web

## Resumen

`whisper-base-hausa-web` es una conversión a formato ONNX del modelo `EYEDOL/whisper-base-hausa`, preparada por el usuario `wintas01` para su ejecución en navegador mediante la librería `transformers.js`. Se trata de un modelo de reconocimiento automático del habla (ASR) derivado de la arquitectura Whisper en su variante "base", ajustado para el idioma hausa y adaptado a un flujo de inferencia local en el cliente web.

La relevancia de esta ficha radica en que el modelo permite transcribir audio sin enviar datos a servidores externos: todo el procesamiento ocurre en el dispositivo del usuario, lo que resulta útil para aplicaciones de privacidad sensible como asistentes de reuniones o dictado. El repositorio ocupa aproximadamente 0,1 GB, lo que facilita su distribución y carga en el navegador.

No obstante, la información pública disponible es muy limitada: el autor no documenta el número exacto de parámetros, la longitud de contexto, los idiomas soportados (más allá del hausa implícito en el nombre) ni resultados de benchmarks. Esta ficha refleja únicamente los datos verificables y marca explícitamente como "no disponible" todo aquello que no consta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), variante base |
| Parámetros totales | no disponible (la variante base de Whisper suele rondar los 74 millones, pero no se confirma en la información) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper base usa ventanas de audio de 30 segundos, pero no se documenta en la ficha) |
| Tipos de cuantización | Pesos de 8 bits en el decoder (y en el encoder cuando el nombre del archivo lo indica) |
| Idiomas soportados | no disponible (el nombre indica hausa; no se documenta lista oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (compatible con transformers.js) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI en su variante "base": un encoder-decoder de tipo transformer diseñado para reconocimiento automático del habla, que procesa espectrogramas de audio y genera transcripciones de texto. El modelo original `EYEDOL/whisper-base-hausa` fue ajustado para el idioma hausa, aunque no se documenta en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión realizada por `wintas01` no altera la arquitectura, sino que transforma los pesos a ONNX y aplica cuantización de 8 bits en el decoder (y en el encoder según el archivo), con el objetivo de reducir el tamaño y permitir la inferencia en navegador mediante `transformers.js`. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en hausa, orientado a transcripción de audio.
- Ejecución local en navegador mediante ONNX y `transformers.js`, sin envío de audio a servidores.
- Procesamiento de audio de reuniones en el propio dispositivo, según la model card.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del hausa.
- No se documentan capacidades de visión, audio generativo ni modo "thinking".

## Casos de uso

- Transcripción de reuniones en el navegador: el modelo permite convertir audio de reuniones en texto directamente en el dispositivo del usuario, lo que encaja con el propósito declarado en la model card ("Meeting audio is transcribed on the user's own device; nothing is uploaded").
- Aplicaciones de privacidad sensible: al no subir audio a servidores, resulta adecuado para entornos donde el contenido de las conversaciones no puede salir del cliente.
- Asistentes de secretaría ("Smart Secretary Assistant"): el modelo fue convertido específicamente para esta aplicación, por lo que su uso principal es la transcripción integrada en asistentes de productividad.
- Dictado por voz en aplicaciones web: al ejecutarse con `transformers.js`, puede integrarse en interfaces web para convertir voz en texto sin backend de inferencia.
- Prototipado de ASR en hausa: sirve como base para experimentar con reconocimiento de voz en hausa en entornos de desarrollo web.
- Despliegue en dispositivos con recursos limitados: la cuantización a 8 bits y el formato ONNX reducen el peso del modelo (0,1 GB en el repo), facilitando su carga en clientes ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,1 GB con pesos cuantizados a 8 bits, lo que sugiere un consumo de memoria bajo.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en navegador, por lo que no requiere GPU dedicada necesariamente.
- Compatibilidad con GPU de consumo: no disponible de forma explícita, pero el tamaño reducido (0,1 GB) y la cuantización a 8 bits indican que puede ejecutarse en hardware modesto.
- Opciones de despliegue: `transformers.js` (navegador, ONNX); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wintas01/whisper-base-hausa-web` | no disponible (variante base) | no disponible | no disponible | Apache-2.0 | Hugging Face, ONNX para transformers.js |
| `EYEDOL/whisper-base-hausa` (modelo base) | no disponible (variante base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Whisper base original (OpenAI) | ~74 millones (dato general, no confirmado en la ficha) | ventanas de 30 s (dato general) | no disponible en esta ficha | MIT (dato general) | Hugging Face / OpenAI |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a parámetros estructurales y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no documentado; los modelos ASR pueden generar transcripciones incorrectas en audio ruidoso o con acentos no vistos en entrenamiento, pero no se aportan datos específicos.
- Limitaciones de contexto o idioma: el modelo está orientado al hausa; no se documenta el conjunto completo de idiomas soportados.
- Restricciones de licencia: Apache-2.0, lo que permite uso comercial con atribución y cumplimiento de la licencia; el autor indica que se mantiene la licencia original.
- Caveats para producción: el repositorio tiene 0 descargas y 0 "likes", y la documentación es mínima; no hay benchmarks ni evaluación publicada, por lo que su uso en producción debería ir precedido de una validación propia. La cuantización a 8 bits puede degradar la precisión respecto al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/wintas01/whisper-base-hausa-web
- Modelo base: https://huggingface.co/EYEDOL/whisper-base-hausa
- Librería transformers.js: https://github.com/huggingface/transformers.js
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
