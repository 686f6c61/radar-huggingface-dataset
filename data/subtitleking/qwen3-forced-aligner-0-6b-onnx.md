# subtitleking/qwen3-forced-aligner-0.6b-onnx

## Resumen
`subtitleking/qwen3-forced-aligner-0.6b-onnx` es la conversion a ONNX del modelo Qwen/Qwen3-ForcedAligner-0.6B del equipo Qwen (Alibaba), un alineador forzado de audio y transcripcion que devuelve marcas temporales a nivel de palabra o caracter a partir de un texto ya conocido. El autor, subtitleking, ha reescrito los grafos con su propio conversor para que la inferencia pueda ejecutarse integramente en el navegador mediante ONNX Runtime Web sobre WebGPU.

El modelo resuelve un problema concreto de los pipelines de subtitulado: sincronizar un guion o transcripcion existente con la pista de audio sin enviar el video a servidores externos. Con 0,6 mil millones de parametros, es ligero y adecuado para ejecucion en cliente, y su precision se mantiene muy cerca del checkpoint original en PyTorch.

Su relevancia actual radica en que empaqueta un alineador de ultima generacion en formatos cuantizados (4 bits y fp16) con pesos como datos externos, y en que lo usa un generador de subtitulos gratuito que corre en el navegador (Wolfcaps). El repositorio ocupa 1,0 GB y esta bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador tipo Qwen3-ASR adaptado a alineacion forzada (conversor propio de grafos ONNX) |
| Parametros totales | 0,6 mil millones (segun el check point base Qwen3-ForcedAligner-0.6B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; ventanas de audio de 8 segundos en el codificador |
| Tipos de cuantizacion | fp16 en el codificador de audio; 4 bits en `embed_tokens_q4` y `decoder_model_q4` |
| Idiomas soportados | chino mandarin (zh) y cantonés (yue) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (`*.onnx_data`), 1.018 MB |

Otros datos tecnicos: el decodificador emite logits sobre 5.000 bins temporales de 80 ms en una sola pasada y usa MatMulNBits de 4 y 8 bits con `accuracy_level` 4. Todo operador tiene kernel en ONNX Runtime WebGPU. Las caracteristicas de entrada son log-mel estilo Whisper con frecuencia de muestreo de 16000 Hz.

## Arquitectura y entrenamiento
El modelo original es Qwen3-ForcedAligner-0.6B, del equipo Qwen de Alibaba. Se trata de un alineador forzado que, dada una transcripcion conocida, proyecta cada token sobre una rejilla de bins temporales de 80 ms (5.000 bins) para obtener marcas de inicio y fin por palabra o caracter. El repositorio no aporta datos sobre el entrenamiento (tokens, composicion del corpus, uso de RLHF o DPO), por lo que esa informacion debe consultarse en la model card del checkpoint original.

La aportacion de este repositorio se limita al formato de archivo y a la precision numerica. Los grafos ONNX no se han trazado con herramientas automaticas, sino que se escribieron manualmente con el conversor propio del autor (`tools/convert-qwen/`, en el repositorio SubtitleKing), cuyo README funciona como especificacion completa: entradas y salidas, caracteristicas log-mel, ids de prompt, decodificacion voraz y parseo de salida. El alcance es inferior al modelo base completo: la transcripcion ha de ser conocida y la salida son marcas temporales, no texto nuevo.

## Capacidades
- Alineacion forzada de audio con transcripcion conocida, devolviendo marcas temporales a nivel de palabra o caracter.
- Operacion con ventanas de audio de 8 segundos en el codificador, con rejilla de tiempos de 80 ms (5.000 bins).
- Ejecucion en navegador mediante ONNX Runtime Web sobre WebGPU, sin transferir el audio a servidores.
- Idiomas: mandarin (zh) y cantonés (yue), segun los metadatos y la model card.
- No incluye generacion de transcripcion (ASR libre), razonamiento, codigo, matematicas, vision ni tool calling: la tarea es exclusivamente de sincronizacion temporal.
- Compatibilidad con Transformers.js parcial: `config.json` conserva el `model_type` original y las clases de Transformers.js no lo soportan aun.

## Casos de uso
- Generacion de subtitulos en el navegador: el modelo alinea un guion con la locucion y aporta marcas de tiempo sin subir el video, como hace Wolfcaps; la ventana de 8 s y el procesado por bins ofrecen ajuste multicapítulo en clientes ligeros.
- Re-sincronizacion de subtitulos desfasados: a partir de transcripciones existentes, se recalcular los tiempos por palabra para corregir deriva acumulada sin reelaborar el texto.
- Karaoke o subtitulado enfocado a la lectura: las marcas por caracter y por palabra permiten resaltar palabras en el momento en que se pronuncian en aplicaciones web con WebGPU.
- Edicion de video en clientes ligeros (navegador, Electron, móvil con WebGPU): el modelo cabe en memoria del dispositivo con cuantizacion de 4 bits y evita dependencias de servidor.
- Investigacion en lingüistica computacional sobre tiempos de habla: alineacion automática de corpus de mandarin y cantonés para estudiar duraciones silábicas o ritmo con rejilla fija de 80 ms.
- Catalogacion y archivado de material audiovisual ya transcrito: indexar por palabra o carácter dentro de archivos locales garantizando la privacidad del contenido.
- Generacion de fuentes de tiempo para TTS o doblaje: usar las salidas como guia temporal para ajustar la duracion de segmentos sintetizados.

## Benchmarks y rendimiento
La model card aporta un dato de fidelidad frente al modelo original en PyTorch, medido en 20 clips de mandarin y cantonés:

| Metrica | Resultado |
|---|---|
| Porcentaje de tiempos identicos al original | 97,9 % |
| Porcentaje de tiempos dentro de un bin (80 ms) | 99,4 % |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 1,0 GB en disco; con cuantizacion de 4 bits y fp16 el uso de memoria durante la inferencia se situa por debajo de ese tamano (estimacion no publicada por el autor).
- GPU recomendadas: cualquier GPU con soporte WebGPU; no hay modelo de GPU indicado en la informacion disponible.
- Cabe en GPU de consumo y en dispositivos con WebGPU: el diseno esta pensado para ejecutarse en el navegador con ONNX Runtime Web sobre WebGPU.
- Opciones de despliegue: ONNX Runtime Web sobre WebGPU (escenario principal); no se menciona compatibilidad verificada con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye otros alineadores forzados ni resultados comparativos con alternativas como ForcedAligner de Whisper o MMS. El unico punto de comparacion es el checkpoint base Qwen/Qwen3-ForcedAligner-0.6B en PyTorch (misma arquitectura, sin cuantizar, fuera de navegador).

## Limitaciones y advertencias
- Es un alineador forzado: no transcribe audio. Requiere una transcripcion previa, y los errores o erratas de esa transcripcion degradan el alineamiento.
- Cobertura linguistica limitada a mandarin y cantonés; no se documenta soporte para otros idiomas.
- Resolucion temporal fija de 80 ms; no hay marcas sub-bin.
- La cuantizacion a 4 bits introduce una pequena perdida medida (2,1 % de marcas distintas del original, 0,6 % fuera de un bin), aceptable para subtitulos pero no para medidas finas en investigacion.
- Compatibilidad con Transformers.js incompleta: `config.json` conserva el `model_type` original y no hay clase en Transformers.js que lo cargue. Requiere el cargador de ONNX Runtime Web proporcionado o equivalente.
- Dependencia de WebGPU en el navegador; los equipos sin WebGPU no pueden ejecutar la configuracion tal cual.
- La licencia Apache-2.0 permite uso comercial, pero exige conservar los avisos y citar al equipo Qwen como autores del modelo original.
- Los enlaces de demostracion y el conversor (`tools/convert-qwen/`) dependerian de un repositorio que no viene referenciado directamente en el README. Enlace no disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/subtitleking/qwen3-forced-aligner-0.6b-onnx
- Checkpoint original: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Organizacion Qwen: https://huggingface.co/Qwen
- Aplicacion Wolfcaps: https://wolfcaps.com
- Demo de transcripcion de chino y cantonés: https://wolfcaps.com/chinese-speech-to-text
