# subtitleking/qwen3-asr-1.7b-onnx

## Resumen

`subtitleking/qwen3-asr-1.7b-onnx` es una conversion a ONNX del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B, desarrollado por el equipo Qwen de Alibaba. El repositorio lo mantiene el usuario subtitleking y su proposito es habilitar inferencia en el navegador mediante ONNX Runtime Web sobre WebGPU, de modo que el audio no salga del dispositivo del usuario. Se usa en Wolfcaps, un generador de subtitulos gratuito que funciona integramente en el cliente.

El modelo original tiene 1.700 millones de parametros y esta especializado en transcripcion de voz en mandarin y cantonés (y otros idiomas segun la model card). La conversion cuantiza los pesos del decoder a 4 bits (GPTQ) y mantiene el encoder de audio en fp16, con un total de 1.914 MB de pesos en formato ONNX con datos externos. La relevancia practica radica en que permite transcripcion local sin servidor, con una penalizacion de precision muy pequena frente al checkpoint original en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio + decoder transformer autorregresivo (arquitectura Qwen3-ASR) |
| Parametros totales | 1.700 millones (modelo base Qwen3-ASR-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 8 s en el encoder) |
| Tipos de cuantizacion | Decoder y embeddings en 4 bits GPTQ (`MatMulNBits`, `accuracy_level` 4); encoder en fp16 |
| Idiomas soportados | zh (mandarin), yue (cantonés) y otros segun la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (`*.onnx_data`), 1.914 MB en total |

## Arquitectura y entrenamiento

La conversion mantiene la arquitectura del checkpoint original Qwen/Qwen3-ASR-1.7B: un encoder de audio que procesa ventanas de 8 segundos con caracteristicas log-mel al estilo Whisper y un decoder autorregresivo con cache KV que genera los tokens de transcripcion mediante decodificacion greedy. Los grafos ONNX no se han trazado automaticamente, sino que se han escrito con un conversor propio (`tools/convert-qwen/` en el repositorio SubtitleKing), cuyo README documenta las entradas y salidas del grafo, los ids de tokens de prompt y el parseo de la salida.

Los pesos del decoder y de los embeddings se cuantizan a 4 bits con GPTQ, mientras que el encoder de audio se mantiene en fp16. Todos los operadores empleados tienen kernel en ONNX Runtime WebGPU. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en mandarin y cantonés, con soporte adicional de otros idiomas segun la model card.
- Transcripcion en tiempo real o por lotes en el navegador mediante ONNX Runtime Web sobre WebGPU.
- Procesamiento local: el audio no se envia a ningun servidor.
- Decodificacion greedy con cache KV para generacion de transcripciones.
- Preprocesado de audio tipo Whisper (log-mel, frecuencia de muestreo 16000 Hz).
- No se documenta soporte de tool calling, agentes, vision ni audio bidireccional.

## Casos de uso

- Generacion de subtitulos en el navegador: integrado en Wolfcaps, el modelo transcribe video directamente en el cliente sin subir el archivo, lo que es adecuado para contenido sensible o para usuarios sin conexion estable.
- Transcripcion de reuniones y notas de voz en mandarin o cantonés: al ejecutarse en WebGPU local, permite dictado y actas sin exponer audio confidencial a terceros.
- Herramientas educativas de aprendizaje de idiomas: transcripcion de audio en chino mandarin y cantonés para generar ejercicios o subtitulos bilingues.
- Accesibilidad web: subtitulado automatico de videos en paginas que no pueden enviar contenido a servidores externos por requisitos de privacidad o regulatorios.
- Procesado por lotes en el cliente para archivos de audio cortos: las ventanas de 8 s del encoder facilitan el troceado y la transcripcion secuencial de grabaciones largas.
- Prototipado de aplicaciones ASR sin infraestructura: al ser un unico paquete ONNX de 1.9 GB, permite desplegar transcripcion en aplicaciones de escritorio o web sin GPU dedicada en servidor.

## Benchmarks y rendimiento

La model card reporta el error de tasa de palabras (MER) en varios conjuntos de prueba, comparando la ejecucion ONNX en Chromium con WebGPU frente al checkpoint original en PyTorch:

| Conjunto de prueba | ONNX WebGPU (MER %) | PyTorch original (MER %) |
|---|---|---|
| FLEURS mandarin | 1,81 | 1,88 |
| SpeechIO | 3,90 | 3,76 |
| FLEURS cantonés | 4,39 | 4,44 |
| Common Voice cantonés | 6,19 | 6,06 |

Las diferencias entre la version ONNX cuantizada y el original en PyTorch son inferiores a 0,15 puntos porcentuales en todos los conjuntos.

## Requisitos de hardware

- VRAM estimada: alrededor de 2 GB para los pesos (1.914 MB), mas el espacio de activaciones y cache KV, que depende de la longitud del audio.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (Chromium); en servidor, GPU con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con WebGPU y al menos 2-4 GB de memoria grafica disponibles.
- Opciones de despliegue: ONNX Runtime Web sobre WebGPU (caso principal documentado); tambien es posible ejecutar los grafos ONNX con ONNX Runtime en servidor, aunque no se documenta configuracion para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| subtitleking/qwen3-asr-1.7b-onnx | 1.700 M | no disponible | MER 1,81-6,19 % en los conjuntos de la model card | Apache-2.0 | Hugging Face, ONNX |
| Qwen/Qwen3-ASR-1.7B (original) | 1.700 M | no disponible | MER 1,88-6,06 % en los mismos conjuntos | Apache-2.0 | Hugging Face, PyTorch |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al checkpoint original del que deriva; no se han publicado datos de otros modelos ASR en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 4 bits del decoder introduce una pequena perdida de precision (hasta 0,14 puntos de MER en los conjuntos evaluados).
- Los idiomas documentados son mandarin y cantonés; el soporte de otros idiomas no esta detallado en la informacion disponible.
- El modelo esta pensado para inferencia en navegador con WebGPU; en entornos sin WebGPU (navegadores antiguos o hardware sin soporte) no funcionara.
- Transformers.js no tiene clase para el `model_type` del modelo, por lo que la integracion requiere el conversor y el parseo documentados en el repositorio SubtitleKing.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas; al ser un modelo ASR, los errores se manifiestan como transcripciones incorrectas, especialmente en audio ruidoso o con acentos.
- Licencia Apache-2.0: permite uso comercial con atribucion; el autor pide citar el trabajo del equipo Qwen.
- El repositorio solo cambia el formato de archivo y la precision numerica; cualquier limitacion del modelo base Qwen3-ASR-1.7B se hereda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/subtitleking/qwen3-asr-1.7b-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Equipo Qwen (Alibaba): https://huggingface.co/Qwen
- Aplicacion Wolfcaps: https://wolfcaps.com
- Demo de transcripcion en chino y cantonés: https://wolfcaps.com/chinese-speech-to-text
