# Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.1

## Resumen
Kuih TTS Yeelian es un modelo de síntesis de voz (text-to-speech) especializado exclusivamente en hokkien, en sus variantes de Malasia y Singapur, desarrollado por Suarify. Se trata de un modelo compacto orientado a despliegue ligero: el grafo ONNX ocupa 987.449 bytes (alrededor de 1 MB) y genera audio mono a 24 kHz. Forma parte de la familia Kuih TTS y deriva de la versión base `Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1`.

La versión Fast 0.1 no es un reentrenamiento, sino una optimización del grafo de inferencia: conserva los pesos del hablante, sustituye el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. El resultado es un sintetizador extremadamente pequeño, pensado para aplicaciones con restricciones fuertes de memoria o para ejecución local.

Su relevancia radica en la escasez de recursos TTS para hokkien, una lengua con poca representación en los modelos de voz comerciales. No obstante, el repositorio es muy reciente, no tiene descargas ni valoraciones, carece de licencia declarada y su model card advierte de que la validación realizada no acredita precisión de pronunciación ni equivalencia perceptual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (grafo ONNX de síntesis de voz; el autor menciona banco armónico sustituido por suma en forma cerrada y limitador) |
| Parámetros totales | No disponible (el peso ONNX ocupa 987.449 bytes) |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible (no aplica a TTS; la entrada es texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Hokkien únicamente (variantes malasia y Singapur) |
| Licencia | No disponible (la model card remite a términos no comerciales de terceros en el frontend Paradee-Hokkien) |
| Formato de pesos | ONNX (`kuih-tts-yeelian-hokkien-1mb-fast-0.1.onnx`) |
| Frecuencia de muestreo | 24 kHz mono |
| Dependencias adicionales | Diccionarios compartidos de unos 10,53 MB para runtime y pronunciación |
| Pipeline | Text-to-speech |

## Arquitectura y entrenamiento
La model card no describe la arquitectura completa del sintetizador. Lo que sí detalla es que el grafo Fast 0.1 parte del modelo `kuih-tts-yeelian-hokkien-1mb-v0.1` y aplica cuatro optimizaciones: mantiene los pesos del hablante, reemplaza el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. El número de versión Fast es independiente del número de versión de entrenamiento, por lo que esta release no implica un nuevo entrenamiento.

El frontend de pronunciación incorpora Paradee-Hokkien, de Sivasubramanian Ramanathan, y el pipeline original de voz se apoyó en MERaLiON-OmniVoice-Hokkien-TTS (A*STAR I2R). No se publican datos sobre volumen de entrenamiento, composición del corpus, ni uso de RLHF o DPO.

## Capacidades
- Síntesis de voz a partir de texto en hokkien, con salida mono a 24 kHz.
- Control de tono (pitch en semitonos), rango de movimiento de tono y velocidad de lectura mediante parámetros de inferencia (`--pitch`, `--range`, `--speed`).
- Ejecución local mediante ONNX y un script de síntesis (`synth.py`) con dependencias en `requirements.txt`.
- Compatibilidad con demo en navegador que gestiona el streaming por separado.
- Cobertura limitada a hokkien; no se declaran capacidades multilingües.
- No se declaran tool calling, razonamiento, visión, audio de entrada ni modo agente.

## Casos de uso
- Avisos y anuncios en comercios de comunidades hokkien parlantes: el modelo permite generar locuciones breves en hokkien para megafonía o cartelería digital con un coste de almacenamiento mínimo (menos de 1 MB de grafo).
- Señalización y transporte público en zonas de Malasia y Singapur: síntesis local en dispositivos embebidos para anuncios de paradas o incidencias, aprovechando que el modelo cabe en memoria muy reducida.
- Aplicaciones de aprendizaje de hokkien: lectura de frases de ejemplo con control de velocidad y tono para ajustar la dificultad al estudiante.
- Sistemas de accesibilidad en kioscos o terminales: convertir texto en voz para personas con discapacidad visual en entornos donde el hokkien es la lengua de uso.
- Prototipado de asistentes conversacionales en hokkien: integración como módulo TTS dentro de un pipeline mayor, combinado con reconocimiento de voz o un LLM, para pruebas de concepto.
- Generación de contenido divulgativo o podcast local: producción de locuciones en hokkien para vídeos, audios o materiales educativos con recursos de cómputo limitados.
- Evaluación comparativa de motores TTS de bajo consumo: el repositorio incluye muestras (`preview.wav`, `comparison.wav`) y `validation.json` con transcripciones y hashes, útil como referencia reproducible en estudios de eficiencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una validación interna de 60 comprobaciones de síntesis en las que la salida fue finita, no silenciosa y por debajo del nivel máximo, con longitudes de demo coincidentes con la fuente compacta. El autor advierte explícitamente de que estas comprobaciones no acreditan precisión de pronunciación, equivalencia perceptual ni velocidad específica por dispositivo.

## Requisitos de hardware
- El grafo ONNX ocupa 987.449 bytes; el requisito real de almacenamiento incluye los diccionarios compartidos (unos 10,53 MB) y las dependencias del runtime.
- VRAM estimada: no disponible; por el tamaño del modelo es previsible que quepa en CPU y en GPU de gama muy baja, pero el autor no publica cifras.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna sería sobrada; el cuello de botella sería el frontend de pronunciación y el runtime, no el grafo.
- Cabe en GPU consumer y en dispositivos embebidos, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: ejecución local con ONNX Runtime mediante `python synth.py`; el autor menciona una demo de navegador con gestión de streaming separada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un TTS ONNX).
- Latencia y throughput: no disponibles. La model card indica que la velocidad depende del dispositivo y no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yeelian Hokkien 1MB Fast 0.1 | TTS ONNX | Grafo de 987.449 bytes + diccionarios de ~10,53 MB | Hokkien (Malasia y Singapur) | No disponible (con términos no comerciales de terceros en el frontend) | Hugging Face, repo de 0,0 GB, 0 descargas |
| MERaLiON-OmniVoice-Hokkien-TTS (A*STAR I2R) | TTS | No disponible | Hokkien | No disponible en la información proporcionada | Hugging Face; usado en el pipeline original de este modelo |
| Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1 | TTS (fuente compacta) | ~1 MB (versión base) | Hokkien | No disponible | Hugging Face; modelo base del que deriva esta versión Fast |

No se dispone de datos de rendimiento comparativo entre estas alternativas. La diferencia documentada entre la versión base y la Fast 0.1 es la optimización del grafo (suma en forma cerrada en lugar de banco armónico, normalización precalculada y limitador simplificado), no los pesos del hablante.

## Limitaciones y advertencias
- Licencia no declarada: no se especifica si el uso comercial está permitido. Además, el frontend Paradee-Hokkien incluye términos no comerciales de terceros según la model card, lo que condiciona el uso en producción.
- Validación insuficiente: las 60 comprobaciones realizadas no acreditan precisión de pronunciación ni calidad perceptual; no hay evaluación con hablantes nativos publicada.
- Cobertura lingüística restringida: solo hokkien, sin soporte declarado para mandarín, inglés u otras lenguas; el campo de idioma aparece como `nan` en los metadatos.
- Dependencia de diccionarios externos: los diccionarios compartidos de pronunciación añaden unos 10,53 MB, muy por encima del grafo en sí, y son necesarios para el funcionamiento.
- Riesgo de alucinación en la pronunciación: al ser un sistema basado en reglas de frontend más un grafo compacto, los errores de tonicidad o de transcripción pueden producir lecturas incorrectas sin aviso.
- Repositorio sin tracción: 0 descargas y 0 valoraciones en el momento de la consulta, por lo que no existe evidencia comunitaria de estabilidad.
- Sin datos de latencia ni de rendimiento por dispositivo; el autor remite a pruebas propias del usuario.
- El tamaño de repo reportado es 0,0 GB, coherente con un paquete pequeño, pero no se detalla la estructura completa de artefactos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1/tree/d6b7fa25821636d1add18abd3bfd740dc5439ae9
- MERaLiON-OmniVoice-Hokkien-TTS (A*STAR I2R): https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Aviso de terceros de Paradee-Hokkien: frontend/vendor/paradee_hokkien/NOTICE (dentro del repositorio)
- Licencia de Paradee-Hokkien: frontend/vendor/paradee_hokkien/LICENSE (dentro del repositorio)
- Muestra de audio: samples/preview.wav (dentro del repositorio)
- Comparativa de audio: samples/comparison.wav (dentro del repositorio)
- Validación: validation.json (dentro del repositorio)
