# Tryll/tinyasr-en-ru-uk-sherpa-onnx-int8

## Resumen

TinyASR en-ru-uk para sherpa-onnx (int8) es una conversión a ONNX con cuantización dinámica int8 del checkpoint multilingüe en-ru-uk de TinyASR, un modelo de reconocimiento automático del habla (ASR) desarrollado por Telegram Messenger. La conversión la ha realizado el usuario Tryll y no constituye una publicación oficial de TinyASR. El modelo resuelve el problema de la transcripción de voz offline en dispositivos con recursos limitados, al ofrecer un reconocedor de tres idiomas (inglés, ruso y ucraniano) en un repositorio de apenas 0,1 GB.

El interés actual de esta ficha radica en que permite desplegar ASR multilingüe sin GPU y sin conexión a servicios en la nube, integrándolo en aplicaciones de escritorio, móviles o servidores modestos mediante el runtime sherpa-onnx. Al tratarse de una cuantización int8 del checkpoint original, el tamaño se reduce de forma drástica frente a los pesos en float32, manteniendo un decodificador recurrente en float32 para preservar la calidad de la decodificación.

La información pública disponible es escasa: no se detallan el número de parámetros ni la arquitectura interna más allá de las referencias a los formatos TZF4 y Zipformer TZF7 que acepta el script de exportación, por lo que varios campos de la ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el exportador acepta formatos TZF4 y Zipformer TZF7; incluye un decodificador recurrente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinamico (ONNX Runtime) para encoder y joiner; decodificador recurrente en float32 |
| Idiomas soportados | en, ru, uk |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (`*.weights`), un grafo pequeno por idioma (`encoder.<lang>.onnx`, `decoder.<lang>.onnx`, `joiner.<lang>.onnx`) mas `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint en-ru-uk de TinyASR en su revisión `044d057f3a5b9145c0ffd9a4db7f9353ddf376b7` (SHA-256 `e5c47d158af0c31fe0dde7471876b967f6b0cadb99964caa9e2e3108dc72f461`). La exportación se realizó con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, modificado para leer el número de salidas de duración desde los propios pesos y para aceptar los formatos TZF4 y Zipformer TZF7. La cuantización emplea cuantización dinámica int8 de ONNX Runtime, dejando el decodificador recurrente en float32.

Los pesos se almacenan una sola vez en ficheros `*.weights` (datos externos de ONNX) y los comparten los grafos pequeños de cada idioma, por lo que todos los ficheros deben mantenerse en la misma carpeta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en inglés, ruso y ucraniano.
- Decodificación mediante `greedy_search` en el runtime sherpa-onnx.
- Ejecución sin GPU gracias a la cuantización int8 y al formato ONNX.
- Selección de idioma por ficheros: se elige el juego de encoder, decoder y joiner del idioma deseado (`en`, `ru` o `uk`).
- Integración con el ecosistema sherpa-onnx (CLI offline y APIs del runtime).
- No se documentan capacidades de traducción, identificación automática de idioma, puntuación, diarización ni tool calling.

## Casos de uso

- Transcripción offline en aplicaciones de escritorio: el modelo puede integrarse con sherpa-onnx para convertir notas de voz o reuniones grabadas en texto sin enviar audio a servidores externos, lo que es adecuado por su tamaño reducido y su licencia permisiva.
- Subtitulado de contenido en ruso y ucraniano: al soportar ambos idiomas junto con el inglés, permite generar subtítulos en pipelines de vídeo locales usando el grafo del idioma correspondiente.
- Asistentes de voz embebidos en dispositivos con CPU: la cuantización int8 y la ausencia de dependencia de GPU lo hacen apto para Raspberry Pi o mini-PC con sherpa-onnx compilado con soporte TinyASR (posterior a 2.0.4).
- Procesamiento por lotes de archivos de audio en servidores modestos: el comando `sherpa-onnx-offline` permite transcribir directorios completos con `greedy_search` sin infraestructura de GPU.
- Privacidad en entornos sanitarios o legales: al ejecutarse completamente en local, facilita el cumplimiento de requisitos de confidencialidad en la transcripción de conversaciones.
- Prototipado de aplicaciones de voz multilingües: el repositorio de 0,1 GB permite incluir el modelo en imágenes de contenedor ligeras para pruebas de concepto de ASR en inglés, ruso y ucraniano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,1 GB, por lo que la huella en memoria es muy reducida y compatible con ejecución en CPU.
- GPU recomendadas: no se requieren; el modelo está pensado para sherpa-onnx en CPU. No hay datos sobre comportamiento en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU con unos cientos de MB libres, aunque no es el escenario de despliegue previsto.
- Opciones de despliegue: sherpa-onnx (build posterior a 2.0.4 con soporte TinyASR), mediante `sherpa-onnx-offline` o las APIs del runtime. No se documentan otros formatos como GGUF, vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (ASR multilingüe en ONNX int8 para sherpa-onnx).

## Limitaciones y advertencias

- Es una conversión no oficial de TinyASR realizada por Tryll; no debe considerarse una publicación oficial de Telegram Messenger.
- No se han publicado benchmarks ni métricas de precisión (WER) para esta cuantización int8, por lo que el impacto de la cuantización en la calidad de transcripción es desconocido.
- Solo soporta tres idiomas (en, ru, uk); no hay detección automática de idioma documentada.
- Todos los ficheros (`*.onnx`, `*.weights`, `tokens.txt`) deben permanecer en la misma carpeta para que los datos externos de ONNX se resuelvan correctamente.
- Requiere una compilación de sherpa-onnx posterior a la versión 2.0.4 y el modo `greedy_search`; no se documentan otros modos de decodificación.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso de licencia correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/Tryll/tinyasr-en-ru-uk-sherpa-onnx-int8
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original en-ru-uk: https://huggingface.co/TelegramMessenger/TinyASR/blob/044d057f3a5b9145c0ffd9a4db7f9353ddf376b7/checkpoints/float32/en-ru-uk/model.safetensors
- Script de exportación de sherpa-onnx: `scripts/tiny_asr/export_onnx.py` (repositorio sherpa-onnx)
