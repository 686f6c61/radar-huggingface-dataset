# veripazari/caramel-2-tr

## Resumen
Caramel-2 TR es un modelo de texto a voz (TTS) en turco, ajustado mediante fine-tune sobre el modelo base naklecha/caramel-2. Está pensado para ejecutarse en local, sin conexión, en Apple Silicon mediante el framework MLX, y genera audio WAV a 48 kHz de forma streaming por bloques de 320 ms. Desarrollado originalmente por ekremcet y archivado, con documentación traducida al turco, por VeriPazarı, el modelo resuelve la síntesis de voz natural en turco con control de locutor, tono y pausas para desarrolladores que prefieren inferencia completamente local.

El modelo cuenta con 1.100.845.632 parámetros (aproximadamente 1,1 mil millones) y un repositorio de 2,4 GB en formato MLX safetensors. Incorpora cuatro voces en turco (una femenina y tres masculinas), seis estilos de entonación y etiquetas de pausa configurables (<p:200>, <p:500>, <p:900>). Es relevante ahora porque permite integrar TTS de alta fidelidad y baja latencia en aplicaciones para macOS/iOS sin depender de servicios en la nube, con una licencia Apache 2.0 permisiva para uso comercial.

La version documentada en esta ficha es la v4.1, con un normalizador turco integrado activado por defecto que convierte cifras, fechas, horas, porcentajes y divisas en texto hablado antes de la síntesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en flujo, destilado de openbmb/VoxCPM2 (detalles de capas no disponibles) |
| Parametros totales | 1.100.845.632 (aproximadamente 1,1 mil millones) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo TTS); streaming por bloques de 320 ms a 48 kHz mono |
| Tipos de cuantizacion | No disponible (pesos en formato MLX safetensors sin cuantizar documentado) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento
Caramel-2 TR es un fine-tune del modelo naklecha/caramel-2, que a su vez es una destilación de openbmb/VoxCPM2, desarrollado por Cloudy. Caramel-2 es un modelo TTS de flujo de 1,1 mil millones de parámetros con salida de audio a 48 kHz. El ajuste específico para turco añade cuatro voces turcas (una femenina y tres masculinas), seis estilos de entonación, etiquetas de control de pausa (<p:200>, <p:500>, <p:900>) y un normalizador de texto en turco que se ejecuta antes de la síntesis para expandir números, fechas, horas, porcentajes y monedas.

No se han detallado en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset turco ni si se emplearon técnicas de RLHF o DPO. El modelo está preparado para ejecutarse de forma local y offline en Apple Silicon mediante MLX, e incluye un mecanismo "best-of 4" que genera cuatro candidatos y selecciona el mejor según la precisión de Whisper y el tono (pitch), activado por defecto.

## Capacidades
- Síntesis de voz en turco a 48 kHz en formato WAV mono.
- Cuatro voces: caramel-2-tr-female-2 (femenina), caramel-2-tr-male, caramel-2-tr-narrator y caramel-2-tr-assistant-m (masculinas), con F0 mediana documentada (216 Hz para female-2, 93 Hz para male).
- Seis estilos de entonación configurables (normal, happy, serious, entre otros).
- Control de pausas y titubeos mediante etiquetas <p:200>, <p:500> y <p:900>.
- Normalización turca integrada: convierte cifras, fechas, horas, porcentajes y divisas en texto hablado.
- Inferencia en streaming con baja latencia: bloques de 320 ms a 48 kHz mono.
- Generación de múltiples candidatos (best-of 4) con selección automática por precisión y pitch.
- Uso offline en Apple Silicon mediante MLX.
- No dispone de capacidades de razonamiento, visión, tool calling ni agentes (es un modelo TTS puro).

## Casos de uso
- Audiolibros y narración de contenidos en turco: el estilo narrator y la voz caramel-2-tr-narrator generan voces estables a 48 kHz aptas para lectura de textos largos, con pausas naturales y normalización automática de cifras.
- Asistentes de voz en aplicaciones macOS/iOS: la inferencia local con MLX y el streaming por bloques de 320 ms permiten respuestas habladas de baja latencia sin enviar audio a la nube.
- Sistemas de atención al cliente: las voces male y assistant-m, junto con los estilos serious y normal, permiten generar respuestas telefónicas o de chat con voz natural y pausas controladas para confirmaciones.
- Locución de anuncios y contenidos de marketing: los estilos happy y serious y la etiqueta de pausa permiten ajustar el ritmo y la emoción de guiones promocionales en turco.
- Accesibilidad y lectura en voz alta: el normalizador turco convierte correctamente fechas, horas, porcentajes y divisas, útil para aplicaciones de lectura de noticias, informes financieros o recordatorios de calendario.
- Prototipado y demos de voz en entornos sin red: al ejecutarse offline en Apple Silicon con MLX, permite desarrollar y evaluar productos de voz en local sin coste de API ni dependencia de conectividad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El equipo documenta una muestra de 21 turnos de diálogo en turco generados por defecto, con selección de los mejores resultados por precisión de Whisper y pitch, pero no se incluyen métricas numéricas comparables (MOS, WER, RTF, etc.).

## Requisitos de hardware
- Inferencia pensada para Apple Silicon (Mac) con MLX; no se documenta soporte oficial para CUDA, ROCm ni GPU consumer de otra plataforma.
- Tamaño de repositorio de 2,4 GB en formato MLX safetensors para 1,1 mil millones de parámetros; la VRAM o memoria unificada necesaria no está cuantificada en la información disponible, aunque el tamaño de pesos sugiere varios GB de memoria.
- Requiere ffmpeg para el post-procesado de audio en la generación de salidas.
- Opciones de despliegue documentadas: ejecución local con MLX en Apple Silicon mediante el script caramel.py y la API de Python CaramelEngine.
- No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo TTS MLX).
- Latencia y throughput: no se publican cifras concretas; el streaming emite bloques de 320 ms a 48 kHz mono para reducir la latencia percibida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / salida | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caramel-2 TR | 1,1 mil millones | Streaming 320 ms, 48 kHz | Turco | Apache 2.0 | Hugging Face (MLX) |
| naklecha/caramel-2 (base) | 1,1 mil millones | Streaming, 48 kHz | No disponible (base multilingüe o inglés) | No disponible en la información | Hugging Face |
| openbmb/VoxCPM2 (origen destilado) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Uso limitado al turco: no se documenta soporte para otros idiomas.
- Solo funciona en Apple Silicon mediante MLX; no hay soporte documentado para infraestructura NVIDIA, AMD o CPUs genéricas.
- Riesgo de artefactos o errores de pronunciación en nombres propios, siglas o textos fuera del dominio turco.
- Las voces son limitadas a cuatro y seis estilos; no se documenta clonación de voz ni ajuste fino de timbre.
- El normalizador turco está activado por defecto, pero puede ser necesario desactivarlo en casos con texto pre-normalizado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base naklecha/caramel-2 y del modelo original destilado VoxCPM2.
- Los datos de medición subjetiva (MOS) y objetivos (WER, RTF) no están publicados; para producción se recomienda evaluar la calidad con muestras propias.
- El repositorio es un archivo de documentación de VeriPazarı sobre el modelo de ekremcet; la autoría técnica original corresponde a ekremcet y a Cloudy.

## Enlaces
- Hugging Face: https://huggingface.co/veripazari/caramel-2-tr
- Modelo original: https://huggingface.co/ekremcet/caramel-2-tr
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Modelo destilado de origen: https://huggingface.co/openbmb/VoxCPM2
- Cloudy: https://cloudy.so
- VeriPazarı: https://veripazari.com.tr
- Documentación de uv: https://docs.astral.sh/uv/
- Muestras de audio: https://huggingface.co/veripazari/caramel-2-tr/resolve/main/samples/01_conversational_female2.wav
