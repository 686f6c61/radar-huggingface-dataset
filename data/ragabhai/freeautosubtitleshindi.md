# Ragabhai/freeautosubtitlesHINDI

## Resumen

FreeAutoSubtitles es un conjunto de pesos de reconocimiento automático del habla (ASR) cuantizados en formato ONNX, publicados por el usuario Ragabhai, que alimentan la aplicación web FreeAutoSubtitles.com. No se trata de un modelo único, sino de un paquete de tres sistemas de transcripción orientados a distintos idiomas: un IndicConformer de 120M para hindi y hinglish, un Parakeet de 110M para inglés y una combinación de Whisper Base y Moonshine Streaming Small para español. El objetivo es ofrecer subtitulado automático local, sin subida de vídeo a servidores y sin marcas de agua.

La propuesta técnica clave es la ejecución íntegra en el navegador mediante ONNX Runtime Web, con aceleración por WebGPU y WASM multihilo. El paquete incluye además la segmentación de voz con Silero VAD y el quemado de subtítulos en MP4, de modo que todo el proceso ocurre en el cliente. Los pesos están cuantizados con un esquema asimétrico Q4 propietario denominado PWMM (block_size=16), lo que reduce el tamaño de descarga a unos 105-158 MB por idioma.

El modelo resulta relevante para desarrolladores que necesiten transcripción de bajo coste y privacidad estricta en aplicaciones web, y como referencia de despliegue de ASR en el navegador. La licencia es MIT y el repositorio ocupa 0,8 GB, con 22 descargas y ningún like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IndicConformer 120M CTC (hindi/hinglish); Parakeet 110M FastConformer-CTC con 8x subsampling (inglés); Whisper Base y Moonshine Streaming Small (español) |
| Parametros totales | 120M (hindi), 110M (inglés), no disponible con precisión para los modelos de español |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PWMM asimétrica Q4 (block_size=16) para hindi e inglés; FP16 / Q4 / INT8 para español |
| Idiomas soportados | Hindi (devanagari), hinglish (transliteración), inglés, español (España y Latinoamérica) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con onnxruntime-web) |

## Arquitectura y entrenamiento

El paquete combina tres arquitecturas ASR distintas según el idioma. Para hindi y hinglish se emplea un IndicConformer de 120M parámetros con cabecera CTC y un vocabulario de 257 canales podado específicamente para hindi, lo que permite generar devanagari nativo y, mediante transliteración en el navegador, hinglish en un clic. Para inglés se usa Parakeet 110M FastConformer-CTC con subsampling 8x y decodificación PnC (punctuation and capitalization), que incorpora puntuación y mayúsculas de forma nativa. Para español se ofrecen dos alternativas: Whisper Base adaptado a WebGPU y Moonshine Streaming Small en variantes ES, con soporte de acentos de España y Latinoamérica, puntuación y tildes.

La innovación principal no está en el entrenamiento, del que la model card no aporta detalles (no se indican tokens, composición del dataset ni si hubo RLHF o DPO), sino en la optimización para inferencia en navegador. La cuantización PWMM asimétrica Q4 con block_size=16 reduce el peso a unos 105-115 MB por modelo, y el pipeline integra Silero VAD para segmentar el habla antes de la inferencia. Todo el procesamiento, incluida la decodificación de audio y el quemado de subtítulos H.264, se ejecuta localmente con WebGPU y WASM multihilo.

## Capacidades

- Transcripción de voz a texto en hindi (devanagari), inglés y español (España y Latinoamérica).
- Transliteración automática de hindi a hinglish en el navegador.
- Generación de subtítulos con marcas de tiempo y exportación a SRT, VTT, ASS y JSON con timestamps a nivel de palabra.
- Puntuación y mayúsculas nativas en inglés; puntuación y tildes en español.
- Segmentación de voz integrada mediante Silero VAD.
- Quemado de subtítulos en vídeo MP4 (H.264) sin subida a servidor.
- Funcionamiento offline tras la primera caché de los pesos en el almacenamiento del navegador.
- Ejecución en cliente con WebGPU y WASM multihilo, sin cuotas de servidor ni marcas de agua.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado de vídeo para creadores: un editor web puede cargar un MP4, transcribirlo con el modelo hindi o inglés y exportar SRT o quemar los subtítulos, todo sin subir el archivo a ningún servidor, lo que elimina costes de GPU y problemas de privacidad.
- Generación de subtítulos para Reels, TikTok y Shorts: el pipeline ligero (105-158 MB) y la ejecución en WebGPU permiten procesar clips cortos en el navegador con latencia baja y sin marcas de agua.
- Transcripción de reuniones y clases en inglés: el modelo Parakeet con PnC produce texto con puntuación y mayúsculas listo para actas o apuntes, sin necesidad de postprocesado.
- Contenido en hindi y hinglish para audiencias indias: la transliteración integrada permite generar subtítulos en caracteres latinos (hinglish) además de devanagari, útil para redes sociales y vídeos informales.
- Subtitulado en español para España y Latinoamérica: las variantes Whisper Base y Moonshine cubren acentos de ambas regiones, adecuado para plataformas de formación o divulgación con audiencia hispanohablante.
- Herramientas de accesibilidad offline: al cachear los pesos, una aplicación web puede ofrecer transcripción en entornos con conectividad limitada o políticas de datos estrictas (sanidad, educación, sector público).
- Conversión por lotes en el cliente: la integración con Silero VAD y la exportación a múltiples formatos permite construir utilidades de conversión MP4/MP3 a SRT que se ejecutan íntegramente en el navegador del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos cuantizados ocupan entre 105 y 158 MB, por lo que el consumo de memoria es moderado y compatible con GPUs integradas y navegadores con WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU (por ejemplo, integradas de Intel, AMD o Apple Silicon); en ausencia de WebGPU, el fallback es WASM multihilo en CPU.
- Cabe en GPU de consumo: sí, al ejecutarse en el navegador sobre hardware de consumo; no requiere GPU de datacenter.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM multihilo), con integración de Silero VAD; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la inferencia es rápida en GPU y CPU WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| FreeAutoSubtitles (este paquete) | 110M-120M por modelo | no disponible | hi, hinglish, en, es | MIT | ONNX, navegador (WebGPU/WASM) |
| OpenAI Whisper (base/small) | 74M-244M | 30 s de audio por ventana | multilingüe | MIT | PyTorch, ONNX, whisper.cpp |
| NVIDIA Parakeet CTC | ~110M (variantes) | no disponible | principalmente inglés | no disponible | NeMo, ONNX |
| Moonshine | ~27M-62M (variantes) | streaming | inglés (variantes ES) | MIT | ONNX, edge |

La comparativa es aproximada: la model card no ofrece métricas comparativas ni detalles de entrenamiento de los modelos base, por lo que no es posible establecer una comparación cuantitativa de precisión (WER) frente a Whisper, Parakeet o Moonshine originales.

## Limitaciones y advertencias

- La model card no documenta el proceso de entrenamiento, los datos utilizados ni evaluaciones de sesgo; se desconoce el comportamiento en acentos, ruido o dominios alejados de los datos de entrenamiento.
- Riesgo de alucinación y errores de transcripción inherentes a los modelos CTC y Whisper, especialmente en audio con ruido, solapamiento de hablantes o vocabulario técnico.
- El soporte de idiomas se limita a hindi, hinglish, inglés y español; no hay evidencia de otras lenguas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre los modelos base subyacentes (IndicConformer, Parakeet, Whisper, Moonshine) ni sobre posibles restricciones heredadas de sus licencias originales; conviene verificar cada componente.
- La ejecución depende de WebGPU o WASM multihilo; navegadores sin WebGPU pueden degradar el rendimiento o no funcionar correctamente.
- El repositorio tiene muy poca tracción (22 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que la madurez y el mantenimiento a largo plazo no están contrastados.
- No se ofrecen métricas de latencia, throughput ni WER, lo que dificulta planificar producción sin una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ragabhai/freeautosubtitlesHINDI
- Aplicación principal: https://freeautosubtitles.com/
- Subtítulos en hindi y hinglish: https://freeautosubtitles.com/hindi-auto-captions
- Subtítulos en inglés: https://freeautosubtitles.com/english-auto-captions
- Subtítulos en español: https://freeautosubtitles.com/subtitulos-automaticos-gratis
- Conversor MP4 a SRT: https://freeautosubtitles.com/mp4-to-srt-free
- Generador MP3/audio a SRT: https://freeautosubtitles.com/mp3-to-srt-free
- Quemar SRT en MP4: https://freeautosubtitles.com/burn-srt-to-mp4-free
- Subtítulos para Reels, TikTok y Shorts: https://freeautosubtitles.com/reels-shorts-auto-captions
