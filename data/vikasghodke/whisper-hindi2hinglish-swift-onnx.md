# vikasghodke/Whisper-Hindi2Hinglish-Swift-ONNX

## Resumen

Whisper-Hindi2Hinglish-Swift-ONNX es una conversion al formato ONNX cuantizado (q8) del modelo Oriserve/Whisper-Hindi2Hinglish-Swift, un fine-tuning de openai/whisper-base (73 millones de parametros) especializado en reconocimiento automatico del habla (ASR) sobre audio en hindi con acento indio y conmutacion de codigo hindi-ingles. El modelo no transcribe a devanagari: genera directamente la salida en **hinglish romanizado**, manteniendo las palabras inglesas en alfabeto latino tal como aparecen en el habla. Este repositorio concreto es un espejo (mirror) sin cambios del repositorio Hirecentive-D3l/Whisper-Hindi2Hinglish-Swift-ONNX en el commit `5f3742e`, publicado por vikasghodke para mantener operativas las herramientas en navegador de quietchip.com.

La relevancia del artefacto es su formato: al estar exportado con `optimum-cli` y cuantizado dinamicamente con onnxruntime a QUInt8, puede ejecutarse en el navegador mediante Transformers.js con `dtype: 'q8'` sobre WASM/CPU, sin GPU ni backend Python. El repositorio pesa solo 0,4 GB y contiene dos ficheros ONNX: el encoder cuantizado (23 MB) y el decoder fusionado cuantizado (79 MB). Esto lo convierte en una opcion practica para transcripcion en cliente, con privacidad de audio y latencia baja en equipos modestos.

La licencia es Apache-2.0, heredada del fine-tuning original de Oriserve. El modelo base fue entrenado sobre aproximadamente 550 horas de audio hindi ruidoso con acento indio, y esta pensado especificamente para el fenomeno del code-switching hindi-ingles propio del registro coloquial en India.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a ONNX con decoder fusionado y cache de pasado |
| Parametros totales | 73 millones (whisper-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se documenta en la model card) |
| Tipos de cuantizacion | QUInt8 (cuantizacion dinamica de onnxruntime, `EnableSubgraph` en el decoder fusionado); formato `dtype: 'q8'` de Transformers.js |
| Idiomas soportados | hi, en (con salida en hinglish romanizado) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper en su variante base: un transformer encoder-decoder con atencion completa, disenado originalmente por OpenAI para ASR multilingue y traduccion de voz. El fine-tuning lo realizo Oriserve partiendo de openai/whisper-base, con aproximadamente 550 horas de audio hindi con acento indio y ruido ambiental, orientado a producir transcripciones en hinglish romanizado en lugar de devanagari. No se documentan en la informacion disponible detalles sobre el dataset exacto, el uso de RLHF/DPO ni tecnicas adicionales de alineacion.

La innovacion tecnica de este repositorio es la cadena de conversion: exportacion con `optimum-cli export onnx --task automatic-speech-recognition-with-past` (lo que genera un decoder fusionado con cache de pasado, requisito para la generacion autorregresiva eficiente en Transformers.js) y cuantizacion dinamica QUInt8 con onnxruntime. El resultado mantiene la disposicion de tensores que Transformers.js espera para `dtype: 'q8'`, lo que permite inferencia en WASM/CPU sin pasos intermedios. No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio en hindi con acento indio, incluyendo grabaciones ruidosas.
- Transcripcion con conmutacion de codigo hindi-ingles: las palabras inglesas se emiten en alfabeto latino y el resto en hinglish romanizado.
- Generacion de texto a partir de audio con la tarea `transcribe` de Transformers.js.
- Ejecucion en navegador mediante Transformers.js sobre WASM/CPU, sin backend Python ni GPU.
- Soporte de audio de 16 kHz en formato Float32Array como entrada.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion en navegador de notas de voz en hindi coloquial: el modelo se integra con Transformers.js y procesa audio de 16 kHz en el cliente, de modo que el audio no sale del dispositivo. Adecuado por el tamano reducido (23 MB + 79 MB) y la licencia permisiva.
- Subtitulado de contenido audiovisual hindi-ingles: la salida en hinglish romanizado evita el paso de transliteracion desde devanagari y es directamente legible para audiencias que consumen contenido mixto.
- Herramientas de accesibilidad web: dictado y transcripcion en aplicaciones de navegador para usuarios que hablan hindi con prestamos del ingles, sin depender de APIs en la nube.
- Procesamiento por lotes de grabaciones de atencion al cliente: transcripcion de llamadas con acento indio y ruido de fondo para su posterior analisis de texto, aprovechando el entrenamiento sobre audio ruidoso.
- Prototipado rapido de pipelines ASR: al ser un artefacto ONNX q8 con decoder fusionado, sirve como base para experimentar con Transformers.js y comparar latencia en CPU antes de escalar a modelos mayores.
- Investigacion sobre code-switching: permite obtener transcripciones normalizadas en hinglish de corpus orales para estudios linguisticos o para construir datasets de texto romanizado.
- Aplicaciones de mensajeria con transcripcion local: integracion en clientes web o extensiones que convierten mensajes de voz en texto sin servidor propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de uso previsto (WASM/CPU); en GPU, el modelo cuantizado ocupa del orden de 100 MB, por lo que cualquier GPU con 1 GB o mas es suficiente.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier A100, H100, RTX 4090 o similar queda sobradamente dimensionada.
- Cabe en cualquier GPU de consumo e incluso en navegadores sin aceleracion grafica, al ejecutarse sobre WASM.
- Opciones de despliegue: Transformers.js (`dtype: 'q8'`), onnxruntime (web, C++, Python) y cualquier runtime compatible con ONNX; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI para este artefacto ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper-Hindi2Hinglish-Swift-ONNX (este) | 73 M | ventana Whisper (no documentada) | hi, en (salida hinglish) | Apache-2.0 | ONNX q8 |
| openai/whisper-base | 73 M | ventana Whisper | multilingue | MIT | safetensors, ONNX |
| Oriserve/Whisper-Hindi2Hinglish-Swift | 73 M | ventana Whisper | hi, en (salida hinglish) | Apache-2.0 | safetensors (formato original) |
| Hirecentive-D3l/Whisper-Hindi2Hinglish-Swift-ONNX | 73 M | ventana Whisper | hi, en (salida hinglish) | Apache-2.0 | ONNX q8 (origen del espejo) |

La diferencia frente a whisper-base es la especializacion en hinglish romanizado y audio con acento indio; frente al fine-tuning original de Oriserve, la diferencia es el formato ONNX cuantizado listo para navegador. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (73 M de parametros): la precision en audio dificil, acentos no indios o ruido extremo sera inferior a la de variantes Whisper mayores.
- Especifico para hindi con acento indio y code-switching hindi-ingles; no es un modelo ASR general multilingue y su rendimiento en otros idiomas no esta documentado.
- Salida en hinglish romanizado, no en devanagari: puede no ser adecuada para flujos que esperen escritura hindi estandar.
- Riesgo de alucinacion propio de Whisper en segmentos de silencio, musica o audio de baja calidad; conviene validar la salida en produccion.
- No se documentan sesgos especificos, pero al entrenarse sobre audio con acento indio puede degradarse con otras variedades dialectales del hindi.
- Este repositorio es un espejo sin cambios de otro repositorio; el mantenimiento y las actualizaciones dependen del origen (Hirecentive-D3l) y, en ultima instancia, de Oriserve.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar la atribucion a Oriserve y revisar la licencia del modelo base whisper-base (MIT) en la cadena de derivacion.
- El autor del espejo no ofrece garantias; la model card indica que se mantiene solo para que las herramientas de quietchip.com sigan funcionando.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vikasghodke/Whisper-Hindi2Hinglish-Swift-ONNX
- Modelo base: https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Swift
- Repositorio origen del espejo: https://huggingface.co/Hirecentive-D3l/Whisper-Hindi2Hinglish-Swift-ONNX
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
