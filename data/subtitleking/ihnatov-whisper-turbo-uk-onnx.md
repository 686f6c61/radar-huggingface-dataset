# subtitleking/ihnatov-whisper-turbo-uk-onnx

## Resumen

`subtitleking/ihnatov-whisper-turbo-uk-onnx` es una conversión a ONNX del modelo de reconocimiento automático del habla (ASR) `ihnatov-yuri/whisper-large-v3-turbo-uk`, un fine-tuning de Whisper large-v3-turbo sobre 617 horas de audio en ucraniano, mayoritariamente conversacional. El modelo original fue entrenado por `ihnatov-yuri` y este repositorio, mantenido por `subtitleking`, únicamente cambia el formato de los pesos para permitir la inferencia en el navegador con Transformers.js sobre WebGPU.

La relevancia práctica del modelo radica en su combinación de precisión (parte de la arquitectura Whisper large-v3-turbo, de aproximadamente 809 millones de parámetros) con un despliegue completamente local: el audio no sale del dispositivo del usuario. Está pensado para aplicaciones de subtitulado en el navegador, como el generador de subtítulos Wolfcaps, que lo utiliza en producción para transcripción de ucraniano.

El repositorio ocupa 1,6 GB e incluye un encoder en fp16 y un decoder fusionado cuantizado a 4 bits con past key values, junto con el tokenizer y las configuraciones del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | No disponible en la informacion (el modelo base Whisper large-v3-turbo tiene ~809 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (estandar en Whisper) |
| Tipos de cuantizacion | Encoder fp16 con I/O fp32; decoder fusionado 4-bit (MatMul, bloque 32, simetrico) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder_model_fp16.onnx, decoder_model_merged_q4.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de Whisper large-v3-turbo: un transformer encoder-decoder con atención completa, donde el encoder procesa espectrogramas Mel de 30 segundos y el decoder genera tokens de texto autorregresivamente. El fine-tuning se realizó sobre 617 horas de audio en ucraniano, en su mayoría conversacional, partiendo del checkpoint Whisper large-v3-turbo.

El modelo fue entrenado sin timestamps (etiqueta `<|notimestamps|>`), por lo que no genera marcas temporales dentro de una ventana de 30 segundos. La conversión a ONNX se realizó con Optimum (exportación `automatic-speech-recognition-with-past`), manteniendo el encoder en fp16 con entradas y salidas en fp32 y cuantizando el decoder a 4 bits mediante MatMul con bloque de 32 y cuantización simétrica. El tokenizer y el preprocesador son los estándar de Whisper large-v3-turbo, ya que el modelo fuente conserva su vocabulario sin cambios.

## Capacidades

- Reconocimiento automático del habla en ucraniano, con salida de texto plano.
- Inferencia en el navegador mediante Transformers.js y WebGPU, sin envío de audio a servidores externos.
- Procesamiento de segmentos de audio de hasta 30 segundos por ventana.
- Ejecución local en el dispositivo del usuario, adecuada para aplicaciones de privacidad estricta.
- No genera timestamps dentro de la ventana de 30 s (entrenado con la etiqueta `<|notimestamps|>`).
- No dispone de soporte de tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Subtitulado en el navegador: integración directa en aplicaciones web que generan subtítulos de vídeo sin subir el archivo a un servidor, como hace Wolfcaps; el modelo transcribe cada segmento de 30 s en el dispositivo mediante WebGPU.
- Transcripción de reuniones y entrevistas en ucraniano: el modelo puede procesar grabaciones conversacionales (su dominio de entrenamiento principal) y devolver texto plano para actas o búsqueda posterior.
- Herramientas de accesibilidad: generación de subtítulos en tiempo casi real para contenido en ucraniano en páginas web, aprovechando la inferencia local para evitar latencia de red y costes de API.
- Aplicaciones de dictado por voz: entrada de texto por voz en ucraniano dentro de editores o formularios web, con privacidad total al no salir el audio del dispositivo.
- Archivado y búsqueda de contenido audiovisual: transcripción por lotes de vídeos en ucraniano para indexar y buscar por texto, ejecutada en el cliente o en un servidor con ONNX Runtime.
- Prototipado de ASR ucraniano sin infraestructura GPU: al ser ONNX y estar cuantizado a 4 bits el decoder, permite pruebas en equipos modestos o incluso en navegador antes de escalar a un despliegue mayor.
- Educación y aprendizaje de idiomas: transcripción de material audiovisual en ucraniano para generar ejercicios o transcripciones de apoyo, con la ventaja de que el modelo cabe en un repositorio de 1,6 GB y se ejecuta localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1,6 GB; el encoder fp16 y el decoder 4-bit permiten ejecución con aproximadamente 1-2 GB de memoria disponible, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la informacion; al estar orientado a WebGPU, funciona en GPUs integradas y dedicadas compatibles con WebGPU en navegadores modernos.
- Cabe en GPU de consumo: sí, por el tamaño del repositorio (1,6 GB) y la cuantización 4-bit del decoder; no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js con WebGPU (objetivo principal), ONNX Runtime en servidor o escritorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a Whisper ONNX).
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| subtitleking/ihnatov-whisper-turbo-uk-onnx | ~809 M (base Whisper large-v3-turbo) | 30 s por ventana | Ucraniano | MIT | ONNX (fp16 + 4-bit) | Hugging Face, Transformers.js/WebGPU |
| ihnatov-yuri/whisper-large-v3-turbo-uk | ~809 M | 30 s por ventana | Ucraniano | MIT | Checkpoint original (safetensors/PyTorch, no especificado) | Hugging Face |
| openai/whisper-large-v3-turbo | ~809 M | 30 s por ventana | Multilingue (99 idiomas) | MIT | Safetensors/PyTorch | Hugging Face, OpenAI |

La diferencia principal frente al checkpoint fuente es el formato (ONNX cuantizado para navegador) y frente a Whisper large-v3-turbo original, el fine-tuning específico en ucraniano conversacional. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sin timestamps: no genera marcas temporales dentro de la ventana de 30 s, lo que limita su uso en aplicaciones que requieran alineación temporal fina.
- Dominio de entrenamiento mayoritariamente conversacional: el rendimiento en otros registros (lectura formal, acentos muy marcados, ruido de fondo) no está documentado.
- Solo ucraniano: no es un modelo multilingüe; el vocabulario se mantiene del Whisper large-v3-turbo original, pero el fine-tuning está orientado a un único idioma.
- Riesgo de alucinación: como todo modelo ASR generativo, puede producir texto plausible en segmentos con silencio o ruido; no se documentan mitigaciones específicas.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; el autor pide citar el trabajo de `ihnatov-yuri`.
- Caveat de producción: el tokenizer y el preprocesador son los de Whisper large-v3-turbo estándar porque el modelo fuente usa un layout más nuevo que Transformers.js no lee; conviene verificar compatibilidad si se cambia de runtime.
- La cuantización 4-bit del decoder puede introducir pequeñas pérdidas de precisión frente al checkpoint original; no se han publicado métricas comparativas.
- Dependencia de WebGPU para la inferencia en navegador: navegadores o dispositivos sin soporte WebGPU no podrán ejecutar el modelo en el cliente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/subtitleking/ihnatov-whisper-turbo-uk-onnx
- Modelo base: https://huggingface.co/ihnatov-yuri/whisper-large-v3-turbo-uk
- Transformers.js: https://github.com/huggingface/transformers.js
- Aplicación Wolfcaps: https://wolfcaps.com
- Demo de transcripción en ucraniano: https://wolfcaps.com/ukrainian-speech-to-text
