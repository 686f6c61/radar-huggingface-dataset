# SC117/Plinth-Live-Voices

## Resumen

SC117/Plinth-Live-Voices es un repositorio de recursos de voz sintética, no un modelo de lenguaje propiamente dicho. Contiene ocho pares de archivos: una caché de prompt en formato GGUF para el módulo Token2Wav de Plinth Live (basado en MiniCPM-o 5.5, arquitectura O5) y una referencia de audio WAV coincidente para cada voz. El repositorio lo publica SC117 y su uso está pensado para la aplicación Plinth Live, que descarga cada voz bajo demanda y verifica su tamaño y su SHA-256 frente a un commit inmutable.

El problema que resuelve es la distribución de voces de referencia deterministas y reproducibles para el motor de síntesis de voz de Plinth Live: en lugar de grabar muestras de voz real, todas las referencias son sintéticas y se generaron con Qwen3-TTS-12Hz-1.7B-VoiceDesign (Apache-2.0), y las cachés se hornearon a partir de esas referencias con los pesos Token2Wav de MiniCPM-o 5.5 (Apache-2.0). Cada voz se identifica por un ID (`qingling`, `xiyin`, `lively_girl`, `warm_female`, `cool_female`, `calm_male`, `bright_male`, `neutral`) y un nombre para mostrar en chino e inglés.

Es relevante ahora porque ejemplifica un patrón de empaquetado de voces para TTS de pocos pasos (5 pasos de decodificación en la caché O5) con verificación criptográfica de integridad, y porque separa claramente los activos de voz de la aplicación que los consume. Los metadatos del Hub indican 48.377.024 parámetros de pesos completos, un tamaño de repositorio de 2,0 GB, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: cachés de prompt Token2Wav (MiniCPM-o 5.5, O5) más referencias de audio sintéticas |
| Parámetros totales | 48.377.024 (según metadatos del Hub para los pesos completos) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantización | GGUF (caché de prompt); WAV PCM16 para las referencias |
| Idiomas soportados | No disponibles |
| Licencia | Other (`sc117-voices`), con enlace a LICENSE en el repositorio |
| Formato de pesos | GGUF (`<id>/prompt_cache.gguf`) y WAV 24 kHz mono PCM16 (`<id>/reference.wav`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: empaqueta artefactos derivados de dos modelos existentes. Por un lado, las referencias de audio (`reference.wav`, 24 kHz mono PCM16) se generaron con Qwen3-TTS-12Hz-1.7B-VoiceDesign, un modelo TTS bajo licencia Apache-2.0; no se grabó ni clonó la voz de ninguna persona real. Por otro lado, las cachés de prompt (`prompt_cache.gguf`) se hornearon a partir de esas referencias contra los pesos Token2Wav de MiniCPM-o 5.5 (Apache-2.0), con una caché de 5 pasos O5 por voz.

En tiempo de ejecución, Plinth Live incorpora la caché GGUF a su caché de voz Token2Wav (una por voz) y envía la referencia WAV coincidente en el segmento de audio del sistema de `session.init`. La aplicación obtiene la voz bajo demanda y comprueba el tamaño exacto y el SHA-256 de cada archivo, fijados junto a un commit inmutable del repositorio; cambiar de voz reinicia el motor. El archivo `voices.json` lista cada archivo con sus bytes y SHA-256, y `CHECKSUMS.sha256` permite verificar la carpeta completa. La voz predeterminada integrada del motor no está en este repositorio.

## Capacidades

- Proporciona ocho voces de referencia sintéticas con ID y nombre para mostrar: `qingling` (晴铃 · 小队长 / Qingling · Captain), `xiyin` (汐音 · 夜航 / Xiyin · Night Flight), `lively_girl` (元气少女 / Lively), `warm_female` (温柔女声 / Warm), `cool_female` (清冷御姐 / Composed), `calm_male` (沉稳男声 / Calm), `bright_male` (阳光男声 / Bright) y `neutral` (中性声线 / Neutral).
- Cada voz incluye una caché Token2Wav de 5 pasos (O5) precalculada, lo que evita recomputar la caché en la aplicación.
- Cada voz incluye una referencia de audio WAV de 24 kHz mono PCM16 para el segmento de audio del sistema en `session.init`.
- Verificación de integridad mediante tamaño exacto de archivo y SHA-256, con fijado a un commit inmutable del repositorio.
- Listado programático de archivos, tamaños y hashes en `voices.json`, más verificación de carpeta con `CHECKSUMS.sha256`.
- No incluye generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: es un conjunto de activos de voz para un motor TTS.

## Casos de uso

- Personajes de voz en Plinth Live: la aplicación descarga `qingling` o `xiyin` bajo demanda y los usa como voces de personaje con caché de 5 pasos ya horneada, reduciendo la latencia de arranque del motor de voz.
- Distribución reproducible de voces: un pipeline de empaquetado puede fijar un commit del repositorio y verificar `voices.json` y `CHECKSUMS.sha256` antes de publicar una build de la aplicación, garantizando que todos los clientes usan exactamente los mismos activos.
- Evitar problemas de derechos de voz: al ser referencias 100 % sintéticas generadas con Qwen3-TTS-12Hz-1.7B-VoiceDesign, el repositorio sirve para entornos donde no se puede grabar ni clonar la voz de personas reales.
- Selección de timbre por perfil de usuario: la aplicación puede ofrecer las ocho voces (femeninas, masculinas y neutra) y reiniciar el motor al cambiar de voz, cubriendo casos de asistente, narración y personajes.
- Integración en un motor TTS propio basado en MiniCPM-o 5.5: las cachés Token2Wav O5 y las referencias WAV pueden reutilizarse siempre que el motor respete el mismo formato de `session.init` y el mismo mecanismo de caché de 5 pasos.
- Verificación de integridad en CDN o almacenamiento de objetos: los tamaños y SHA-256 publicados permiten validar las descargas de voces en un CDN antes de servirlas a los clientes.
- Pruebas de regresión de audio: las referencias WAV de 24 kHz mono PCM16 sirven como entradas fijas para comparar la salida del motor TTS entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El repositorio no contiene el motor TTS (MiniCPM-o 5.5 Token2Wav); solo aporta cachés GGUF y referencias WAV. El tamaño del repositorio es de 2,0 GB y los metadatos del Hub indican 48.377.024 parámetros de pesos completos, pero no se detalla el reparto por archivo.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del motor que cargue los pesos de MiniCPM-o 5.5 Token2Wav, no de este repositorio.
- Opciones de despliegue: no especificadas. Los archivos GGUF son consumibles por el motor Plinth Live; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y estos motores no están pensados para Token2Wav.
- Latencia y throughput: no disponibles. La única referencia de rendimiento es que las cachés corresponden a 5 pasos Token2Wav (O5).

## Comparativa con modelos similares

| Aspecto | SC117/Plinth-Live-Voices | Qwen3-TTS-12Hz-1.7B-VoiceDesign | MiniCPM-o 5.5 Token2Wav |
|---|---|---|---|
| Tipo | Conjunto de activos de voz (cachés GGUF + referencias WAV) | Modelo TTS generador de voces | Módulo TTS del motor MiniCPM-o 5.5 |
| Parámetros | 48.377.024 (metadatos del Hub) | 1,7B (según el nombre) | No disponible |
| Contexto | No aplica | No disponible | No disponible |
| Licencia | Other (`sc117-voices`) | Apache-2.0 | Apache-2.0 |
| Disponibilidad | Repositorio público en Hugging Face, 0 descargas y 0 likes | Modelo base usado para generar las referencias | Pesos base usados para hornear las cachés |

Alternativas equivalentes de otras voces preempaquetadas en el mismo formato no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier evaluación de esas capacidades carece de sentido.
- Licencia restrictiva: `qingling` (晴铃 · 小队长) y `xiyin` (汐音 · 夜航) son voces de personaje de SC117 y están reservadas para uso en Plinth. El uso comercial de esas dos voces fuera de Plinth debe revisarse en LICENSE.
- Dependencia de versiones: las cachés están horneadas contra unos pesos concretos de MiniCPM-o 5.5 Token2Wav; si esos pesos cambian, las cachés pueden quedar incompatibles.
- Verificación obligatoria: la aplicación comprueba tamaño exacto y SHA-256 fijados a un commit; sustituir o modificar archivos rompe la integridad y puede invalidar la descarga de la voz.
- Cambio de voz con reinicio del motor: el autor indica que cambiar de voz reinicia el motor, lo que introduce una interrupción en el servicio.
- Idiomas no declarados en los metadatos del Hub; los nombres de voz incluyen etiquetas en chino e inglés, pero no se documenta el conjunto de idiomas sintetizables.
- Sin datos de benchmarks, sesgos, alucinación de audio o calidad subjetiva de las voces en la información disponible.
- El repositorio no incluye la voz predeterminada integrada del motor.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por parte de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SC117/Plinth-Live-Voices
- Licencia: https://huggingface.co/SC117/Plinth-Live-Voices/blob/main/LICENSE
- Qwen3-TTS-12Hz-1.7B-VoiceDesign (modelo usado para las referencias, Apache-2.0; enlace no proporcionado en la información disponible)
- MiniCPM-o 5.5 Token2Wav (pesos base usados para las cachés, Apache-2.0; enlace no proporcionado en la información disponible)
- Aplicación Plinth Live (enlace no proporcionado en la información disponible)
