# subtitleking/oddadmix-whisper-large-v3-ar-dialectal-onnx

## Resumen

`subtitleking/oddadmix-whisper-large-v3-ar-dialectal-onnx` es una conversion a ONNX del checkpoint `oddadmix/whisper-large-v3-arabic-dialectal-v2`, un Whisper large-v3 afinado por oddadmix para reconocimiento automatico del habla en arabe dialectal sobre el corpus lahgtna (unas 255 horas de audio en distintos dialectos arabes). El repositorio no entrena ni modifica los pesos: solo cambia el formato para permitir inferencia en navegador con Transformers.js sobre WebGPU.

La relevancia practica esta en el despliegue: al estar exportado con Optimum ONNX en variantes cuantizadas (encoder fp16 y decoder 4-bit), el modelo puede ejecutarse integramente en el cliente sin enviar audio a un servidor. Es la pieza que usa Wolfcaps, un generador de subtitulos gratuito que procesa el video localmente en el dispositivo.

El repo ocupa 2,1 GB y esta publicado bajo licencia Apache-2.0, con soporte declarado unicamente para arabe (`ar`). El credito del modelo base corresponde a oddadmix; este repositorio solo aporta la conversion de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), exportado a ONNX |
| Parametros totales | no disponible (Whisper large-v3 base: ~1.550 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v3: ventana de audio de 30 s por chunk) |
| Tipos de cuantizacion | fp16 (encoder, con I/O fp32) y 4-bit MatMul (decoder, bloque 32, simetrico) |
| Idiomas soportados | arabe (`ar`), con enfasis en dialectos arabes |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_fp16.onnx`, `decoder_model_merged_q4.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3, un transformer encoder-decoder para reconocimiento automatico del habla que procesa audio en ventanas de 30 segundos y genera tokens de texto de forma autorregresiva. oddadmix lo ajusto sobre el corpus lahgtna, aproximadamente 255 horas de audio en dialectos arabes, lo que desplaza el comportamiento del modelo hacia variantes dialectales frente al arabe estandar.

La conversion a ONNX se realizo con Optimum ONNX export en modo `automatic-speech-recognition-with-past`. El encoder se exporta en fp16 con entradas y salidas en fp32; el decoder se cuantiza a 4 bits mediante MatMul con bloque de 32 y cuantizacion simetrica, y se fusiona con past key values para reutilizar la cache de atencion entre pasos de decodificacion. El proceso es reproducible con el directorio `tools/convert-whisper/` del repositorio SubtitleKing. No se dispone de informacion sobre datos de RLHF, DPO ni detalles adicionales del ajuste fino.

## Capacidades

- Reconocimiento automatico del habla en arabe, con cobertura de dialectos arabes gracias al ajuste sobre lahgtna.
- Transcripcion de audio en ventanas de 30 segundos, con generacion autorregresiva y cache de atencion (past key values) para reducir coste por token.
- Inferencia en navegador mediante Transformers.js con backend WebGPU, sin envio de audio a servidores.
- Salida de texto transcrito apta para generacion de subtitulos.
- No dispone de tool calling, function calling, modo de razonamiento, vision ni audio de salida: es un modelo exclusivamente ASR.
- Capacidad multilingue limitada al arabe segun la model card.

## Casos de uso

- Generacion de subtitulos en navegador: el modelo transcribe audio de video localmente con WebGPU, de modo que el video no abandona el dispositivo; es el caso de uso real de Wolfcaps.
- Transcripcion de contenido dialectal arabe: al estar afinado sobre lahgtna, cubre variantes dialectales que un Whisper generico trata con mas errores.
- Herramientas de accesibilidad en cliente: subtitulado de videos para personas con discapacidad auditiva sin subir material sensible a la nube.
- Edicion y postproduccion de video: generacion de pistas de subtitulos en formato SRT/VTT a partir de material grabado en arabe dialectal.
- Aplicaciones de privacidad estricta: transcripcion de entrevistas, reuniones o material clinico/legal donde el audio no puede salir del dispositivo.
- Prototipado web sin infraestructura: integracion directa en una pagina con Transformers.js, evitando levantar un servidor GPU.
- Analisis de contenido audiovisual en arabe: indexacion y busqueda de material grabado mediante transcripciones generadas en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El encoder en fp16 y el decoder en 4-bit reducen el peso del modelo respecto al checkpoint original, pero el repo completo ocupa 2,1 GB; el modelo base Whisper large-v3 ronda 1.550 M de parametros, por lo que la VRAM necesaria para inferencia en GPU dedicada se situa en el orden de varios GB, dependiendo del backend y del batch.
- GPU recomendadas: no disponible en la informacion proporcionada. Para el checkpoint original en fp16 se suelen emplear A100, H100 o RTX 4090; este export esta pensado para WebGPU en navegador.
- Cabe en GPU consumer si el navegador soporta WebGPU con memoria de video suficiente; no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js con WebGPU (objetivo principal del repo); al ser ONNX, tambien es compatible con runtimes ONNX en servidor, aunque no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| subtitleking/oddadmix-whisper-large-v3-ar-dialectal-onnx | ~1.550 M (base) | 30 s por chunk | ar (dialectos) | Apache-2.0 | ONNX (fp16 + 4-bit) |
| oddadmix/whisper-large-v3-arabic-dialectal-v2 | ~1.550 M | 30 s por chunk | ar (dialectos) | Apache-2.0 | safetensors (checkpoint fuente) |
| openai/whisper-large-v3 | ~1.550 M | 30 s por chunk | multilingue | MIT | safetensors, etc. |

La diferencia frente al checkpoint fuente es exclusivamente el formato: este repo anade ONNX cuantizado para inferencia en navegador. Frente a Whisper large-v3 original, el ajuste sobre lahgtna mejora la cobertura de dialectos arabes, a costa de especializarse en arabe.

## Limitaciones y advertencias

- El modelo solo cubre arabe; no debe usarse para otros idiomas.
- Es un modelo ASR: no realiza razonamiento, tool calling ni generacion de texto libre.
- La cuantizacion 4-bit del decoder puede introducir degradacion en la calidad de transcripcion frente al checkpoint fp16 original; no se han publicado metricas comparativas.
- Riesgo de alucinacion tipico de Whisper en segmentos con silencio, ruido o audio de baja calidad.
- Ventana de audio de 30 segundos por chunk: audios largos requieren segmentacion y ensamblado externo.
- Requiere un navegador con soporte WebGPU para el despliegue objetivo; en entornos sin WebGPU el rendimiento puede ser insuficiente.
- Licencia Apache-2.0 permite uso comercial, pero el credito del modelo corresponde a oddadmix y debe citarse su trabajo.
- El repositorio tiene solo 19 descargas y 0 likes: no hay evidencia publica de validacion en produccion.
- No se documentan sesgos especificos del ajuste dialectal ni evaluaciones por dialecto.

## Enlaces

- Hugging Face: https://huggingface.co/subtitleking/oddadmix-whisper-large-v3-ar-dialectal-onnx
- Checkpoint fuente: https://huggingface.co/oddadmix/whisper-large-v3-arabic-dialectal-v2
- Transformers.js: https://github.com/huggingface/transformers.js
- Demo / uso en Wolfcaps: https://wolfcaps.com/arabic-speech-to-text
- Wolfcaps: https://wolfcaps.com
