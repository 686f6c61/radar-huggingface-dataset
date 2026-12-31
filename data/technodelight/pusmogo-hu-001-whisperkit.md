# technodelight/pusmogo-hu-001-whisperkit

## Resumen
Pusmogo HU 001 for WhisperKit (Core ML) es una conversion de formato del modelo vatsonai/pusmogo-hu-001, un ajuste fino en hungaro de openai/whisper-large-v3-turbo realizado por vatson.ai. La conversion, no oficial y sin entrenamiento adicional, la firma technodelight y empaqueta los pesos para que WhisperKit los cargue directamente como carpeta de modelo Core ML (AudioEncoder, TextDecoder y MelSpectrogram en formato `.mlmodelc`).

El modelo resuelve el reconocimiento automatico del habla (ASR) exclusivamente en hungaro y su relevancia radica en que permite ejecutar el fine-tune de Whisper en aplicaciones nativas de Apple (iOS 18 / macOS 15 o superior) sobre Apple Silicon, con un paquete de unos 655 MB que incluye una cuantizacion adicional con paletas k-means por tensor (encoder a 6 bits, decoder a 8 bits).

No es un modelo generativo generalista: hereda la arquitectura whisper-large-v3-turbo, pero su finalidad es transcripcion de audio en hungaro en dispositivos y entornos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (whisper-large-v3-turbo) |
| Parametros totales | no disponible (el paquete Core ML ocupa unos 655 MB; el original es un fine-tune de whisper-large-v3-turbo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio de Whisper: 30 segundos por segmento, segun la arquitectura base) |
| Tipos de cuantizacion | Paletizado por tensor con k-means en coremltools 9.0: encoder a 6 bits y decoder a 8 bits. El punto de partida fue un archivo GGUF de 5 bits (q5_0) expandido a fp16 |
| Idiomas soportados | Hungaro (hu) unicamente; es obligatorio fijar el idioma a `hu` |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlmodelc`): AudioEncoder, TextDecoder y MelSpectrogram, mas config y tokenizer de whisper-large-v3-turbo |

## Arquitectura y entrenamiento
La arquitectura corresponde a whisper-large-v3-turbo, un transformer encoder-decoder para reconocimiento automatico del habla. El encoder procesa el espectrograma Mel de la entrada y el decoder genera el texto token a token. El modelo base vatsonai/pusmogo-hu-001 es un ajuste fino en hungaro de ese checkpoint, realizado por vatson.ai.

Esta version de technodelight no aplica entrenamiento adicional: es una conversion de formato. El procedimiento de conversion consistio en (1) expandir a fp16 el archivo publicado en 5 bits (`ggml-pusmogo-hu-q5_0.bin`), con la perdida de esa cuantizacion incluida al no ser publicos los pesos a precision completa originales; (2) convertir con los modulos de whisperkittools (commit 84f77a83); y (3) paletizar por tensor con k-means usando coremltools 9.0 (encoder a 6 bits, decoder a 8 bits). La autoria original del modelo y de los datos de entrenamiento corresponde a vatson.ai; consulte la model card original para la composicion del dataset y los limites conocidos.

## Capacidades
- Reconocimiento automatico del habla en hungaro con salida de texto.
- Transcripcion offline en aplicaciones nativas de Apple gracias al formato Core ML.
- Ejecucion en CPU y GPU de Apple Silicon (en el Neural Engine no se han publicado mediciones).
- Integracion con WhisperKit como carpeta de modelo directa, sin convertir pesos en tiempo de ejecucion.
- No se documentan capacidades de traduccion, diarizacion, vision, audio generativo ni tool calling.

## Casos de uso
- Transcripcion de reuniones en hungaro en aplicaciones de macOS: el modelo se carga como carpeta Core ML en WhisperKit y procesa audio en local sin enviar datos a la nube.
- Aplicaciones moviles de iOS 18+ para dictado y toma de notas por voz: el paquete de 655 MB y su ejecucion en Apple Silicon encajan bien en un flujo de transcripcion on-device.
- Secciones en hungaro de grabaciones de atencion al cliente: el modelo permite transcribir audio para revision posterior manteniendo la privacidad del hablante.
- Subtitulado offline de contenido en hungaro: la salida de texto del ASR se segmenta en SyRT (15 segundos por fragmento). Las marcas de tiempo por palabra no se documentan en esta broncheja.
- Busqueda por voz en aplicaciones de macOS/iOS: el reconocimiento en hungaro se integra en la capa de captura de texto para alimentar un buscador local.
- Investigacion en estudios realizados con Reela es. sobre el procesamiento del habla en hungaro: WhisperKit permite reproducir experimentos de ASR en un Mac sin depender de servicios externos.

## Benchmarks y rendimiento
Los unicos datos publicados en la model card son mediciones de tasa de error de palabra (WER) sobre el conjunto de prueba FLEURS en hungaro:

| Prueba | Palabras erróneas |
|---|---|
| WhisperKit en un Mac con Apple Silicon (CPU y GPU), 24 frases del conjunto FLEURS en hungaro | 11,1 % |
| Mismos pesos comprimidos en PyTorch, 24 frases del conjunto FLEURS en hungaro | 11,8 % |
| Pesos originales (sin compresion adicional) en PyTorch, 40 frases del conjunto FLEURS en hungaro | 12,4 % |
| Pesos comprimidos en PyTorch, 40 frases del conjunto FLEURS en hungaro | 13,9 % |

La model card indica que la compresion incremento la tasa de error de palabra de 12,4 % a 13,9 % en PyTorch sobre 40 frases de FLEURS. No se proporcionan datos de MMLU, HumanEval, GSM8K ni mediciones en el Neural Engine, porque el modelo es exclusivamente de reconocimiento automatico del habla.

## Requisitos de hardware
- Tamano del paquete: unos 655 MB en disco (encoder 6 bits, decoder 8 bits, espectrograma Mel y ficheros de configuracion).
- Requiere iOS 18 / macOS 15 o posterior para cargar los `.mlmodelc`.
- Ejecucion verificada en Mac con Apple Silicon (CPU y GPU); no se publican mediciones en el Neural Engine.
- No hay datos sobre VRAM ni memoria unificada minima; el modelo esta pensado para Apple Silicon en lugar de GPU NVIDIA.
- Opciones de despliegue: WhisperKit (formato nativo), con lo que se pueden prescindir de vLLM, llama.cpp, Ollama o TGI, que no son compatibles con este formato Core ML.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| technodelight/pusmogo-hu-001-whisperkit (este) | Whisper large-v3-turbo en Core ML, encoder 6 bits / decoder 8 bits | Paquete de unos 655 MB | hungaro | MIT | Hugging Face, formato WhisperKit |
| vatsonai/pusmogo-hu-001 | Whisper large-v3-turbo fine-tune | no disponible | hungaro | MIT (segun la model card de la conversion) | Hugging Face; pesos en 5 bits publicados (`ggml-pusmogo-hu-q5_0.bin`) |
| openai/whisper-large-v3-turbo | Transformer encoder-decoder de OpenAI | no disponible | multilingue | MIT | Hugging Face, ecosistema Whisper estandar |

Los tres comparten arquitectura base; la diferencia de este checkpoint es el formato Core ML cuantizado con paletas para WhisperKit. No se han publicado benchmarks comparativos con otros modelos ASR en hungaro en la informacion disponible.

## Limitaciones y advertencias
- Es hungaro unicamente; es imprescindible fijar el idioma a `hu`.
- La conversion es no oficial, sin entrenamiento adicional, y no esta respaldada por vatson.ai ni por OpenAI.
- Los pesos a precision completa originales no son publicos: la perdida de la cuantizacion a 5 bits esta incluida en el resultado.
- La compresion adicional (encoders a 6 bits, decoder a 8 bits) incrementa la tasa de error de palabra de 12,4 % a 13,9 % sobre 40 frases de FLEURS en PyTorch, segun la model card.
- Limitacion conocida heredada del modelo original: terminos en ingles dentro de frases en hungaro (consulta la model card de vatsonai/pusmogo-hu-001).
- No se han medido resultados en el Neural Engine.
- Requiere iOS 18 / macOS 15 o posterior para cargar los `.mlmodelc`.
- Licencia MIT; se recomienda revisar `LICENSE` del repositorio antes de uso comercial.
- Riesgo de alucinacion del modelo base Whisper en audio de baja calidad o ruido; no se detallan margenes tecnicos en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/technodelight/pusmogo-hu-001-whisperkit
- Modelo base: https://huggingface.co/vatsonai/pusmogo-hu-001
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Herramienta de conversion (whisperkittools): https://github.com/argmaxinc/whisperkittools
- Sitio del autor del fine-tune: https://vatson.ai
