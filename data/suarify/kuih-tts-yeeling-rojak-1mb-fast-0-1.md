# Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.1

## Resumen
Kuih TTS Yeeling Rojak 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) extremadamente compacto desarrollado por Suarify, disponible en Hugging Face bajo licencia Apache-2.0. Su propósito es generar audio de 24 kHz mono a partir de texto en inglés, malayo, mandarín y las variantes criollas singlish y manglish, incluyendo texto mixto (rojak). El componente ONNX de pesos ocupa 987.449 bytes (menos de 1 MB), lo que lo posiciona como una solución pensada para entornos con restricciones severas de almacenamiento o de despliegue en dispositivo.

Esta versión "Fast 0.1" deriva de Suarify/kuih-tts-yeeling-rojak-1mb-v0.1 y aplica optimizaciones en el grafo: sustituye el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador, mientras conserva los pesos del hablante. La familia compacta procede de destilar la fuente Yeeling v0.3. El número de versión "Fast" es independiente de la versión de entrenamiento.

Su relevancia radica en el tamaño mínimo del grafo y en su naturaleza abierta: no requiere token de Hugging Face ni acceso privado para descargar o ejecutar. El repositorio incluye código de ejecución Python (synth.py), utilidades de validación y muestras de audio, aunque el runtime y los recursos de pronunciación requieren almacenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafo ONNX compacto; el modelo card menciona banco armónico sustituido por suma en forma cerrada, lo que sugiere una arquitectura de síntesis armónica, sin más detalle) |
| Parametros totales | No disponible (pesos en ONNX: 987.449 bytes) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo text-to-speech) |
| Tipos de cuantizacion | No disponible (modelo ya distribuido como grafo ONNX compacto) |
| Idiomas soportados | Inglés (en), malayo (ms), mandarín (zh); etiquetas adicionales: singlish, manglish, texto mixto (rojak) |
| Licencia | Apache-2.0 (con excepciones declaradas para recursos upstream: CC BY-SA 4.0 Wiktionary o léxicos hokkien, CC BY 4.0 fuentes cantonés, según LICENSE y NOTICE) |
| Formato de pesos | ONNX (fichero kuih-tts-yeeling-rojak-1mb-fast-0.1.onnx) |

## Arquitectura y entrenamiento
La model card no describe en detalle la arquitectura interna. Indica que se trata de un grafo ONNX que conserva los pesos del hablante de Suarify/kuih-tts-yeeling-rojak-1mb-v0.1, que reemplaza un banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. El tamaño del grafo ONNX es de 987.449 bytes y genera audio a 24 kHz mono.

La familia compacta se obtuvo por destilación de la fuente Yeeling v0.3. No se dispone de información sobre datos de entrenamiento (número de tokens, composición, horas de audio), uso de RLHF/DPO ni otras innovaciones técnicas más allá de las optimizaciones del grafo mencionadas. El runtime y los recursos auxiliares de pronunciación deben descargarse aparte del fichero ONNX.

## Capacidades
- Síntesis de voz a partir de texto (text-to-speech) en inglés, malayo y mandarín.
- Soporte de singlish y manglish, y de texto mixto ("rojak") que combina idiomas en una misma frase.
- Control de pronunciación vía parámetros de ejecución: pitch en semitonos, range (escala de movimiento de tono) y speed (velocidad de lectura; mayor velocidad acorta la lectura).
- Salida de audio a 24 kHz mono.
- Ejecución local sin token ni autenticación en Hugging Face.
- No se indica soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento: no disponible.
- Modo streaming: la model card indica que la demo de navegador gestiona el streaming por separado.

## Casos de uso
- **Asistentes de voz en dispositivo (edge)**: el grafo ONNX ocupa menos de 1 MB, lo que permite integrar TTS en hardware con espacio limitado (microcontroladores con capacidades de audio, routers, cajas de altavoz) para dar respuesta hablada a comandos locales en inglés, malayo o mandarín.
- **Aplicaciones móviles multilingües en el sudeste asiático**: para apps de mensajería, lectores de noticias o navegación que necesitan leer textos mixtos (malayo-inglés, manglish) sin recurrir a servicios TTS en la nube, reduciendo coste y latencia.
- **Lectura de avisos y notificaciones con frases coloquiales**: soporte de etiquetas singlish y manglish para servicios locales en Singapur o Malasia que desean una voz que respete expresiones coloquiales ("lah", "meh") en vez de forzar registro formal.
- **Sistemas de megafonía y atención en puntos de venta**: integrar la síntesis local en un kiosco o terminal que anuncia turnos y avisos en varios idiomas (malayo, mandarín, inglés) con un footprint mínimo.
- **Prototipado rápido de interfaces de voz**: usar synth.py, pitch, range y speed como parámetros para experimentar con entonación y velocidad en pruebas de UX antes de pasar a un modelo de mayor calidad.
- **Tests automatizados de pipelines TTS**: los 60 checks de validación (salida finita, no silenciosa y por debajo de full scale) permiten usar el modelo como caso base en CI para verificar encoders de texto o cadenas de audio sin depender de un modelo grande.
- **Generación de audio para prototipos en navegador**: la demo con streaming recogida en la tarjeta del modelo se puede reutilizar para validar experiencia en web sin infraestructura de servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del modelo solo menciona 60 comprobaciones de síntesis que produjeron salida finita, no silenciosa y por debajo de full scale, con longitudes de demo coincidentes con la fuente compacta. El propio autor advierte que estas comprobaciones no establecen precisión de pronunciación, equivalencia perceptiva ni velocidad específica por dispositivo.

## Requisitos de hardware
- **VRAM estimada para inferencia**: no disponible de forma explícita; dado que el grafo ONNX es de 987.449 bytes y la síntesis se ejecuta sobre CPU ONNX Runtime, el consumo de memoria de pesos es mínimo (menos de 1 MB), a lo que se suma el runtime de ONNX Runtime y los recursos auxiliares de pronunciación (spaCy con en_core_web_sm y dependencias del requirements.txt).
- **GPU recomendadas**: no disponibles en la información proporcionada; con un grafo de este tamaño, la ejecución en CPU es la vía natural, aunque ONNX Runtime admite ejecución en GPU (CUDA/TensorRT) si se configura ExecutionProvider.
- **Cabida en GPU de consumo**: el tamaño del grafo no supone restricción en GPUs de consumo como RTX 4090, RTX 3060 o similares; no obstante, no hay datos sobre throughput o si la grafo requiere operaciones específicas.
- **Opciones de despliegue**: ONNX Runtime (vía el paquete onnx y librería indicada en la tarjeta); la tarjeta incluye script Python synth.py y requirements.txt, además de descarga de en_core_web_sm de spaCy. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables al ser un modelo TTS no basado en LLM).
- **Latencia y throughput**: no disponibles. La tarjeta advierte explícitamente que las pruebas no establecen velocidad por dispositivo.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos comparativos con otros modelos TTS de tamaño o funcionalidad equivalentes.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yeeling Rojak 1MB Fast 0.1 | Pesos ONNX < 1 MB | No aplica | No disponible | Apache-2.0 (con excepciones upstream) | Público en Hugging Face |
| Alternativa 1 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativa 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- **Alucinación y precisión de pronunciación**: el autor advierte que los 60 checks de validación no demuestran precisión de pronunciación ni equivalencia perceptiva. No hay evaluación perceptual sistemática (MOS u otras métricas).
- **Idiomas limitados**: solo en, ms, zh y etiquetas singlish/manglish; no se soportan otros idiomas. La cobertura de mandarín y malayo no se cuantifica.
- **Licencias upstream**: aunque el modelo se publica bajo Apache-2.0, la tarjeta indica excepciones declaradas para recursos upstream, como Wiktionary o léxicos hokkien (CC BY-SA 4.0) y fuentes cantonés (CC BY 4.0). Antes de uso comercial conviene revisar LICENSE y NOTICE en el repositorio GitHub suarify/kuih-tts.
- **Dependencias externas**: el runtime y los recursos de pronunciación requieren almacenamiento adicional; el fichero ONNX por sí solo no es suficiente. La instalación exige descargar en_core_web_sm de spaCy.
- **Sin garantía**: el modelo se ofrece AS IS, sin garantía de ningún tipo ni cobertura de responsabilidad por parte de Suarify.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-24; es un lanzamiento muy reciente y con validación comunitaria nula.
- **Separación de versiones**: el número "Fast 0.1" es independiente de la versión de entrenamiento; no confundir con mejoras de calidad respecto a v0.1 de entrenamiento.
- **Streaming**: la demo del navegador gestiona el streaming de forma separada, por lo que el script Python de referencia no lo cubre de serie.

## Enlaces
- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.1/tree/7a5a11c3d56989e8aca3ce723d319623411c0901
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Fichero ONNX: kuih-tts-yeeling-rojak-1mb-fast-0.1.onnx (en la raíz del repositorio de Hugging Face)
- Muestras de audio: samples/preview.wav y samples/comparison.wav (en el repositorio de Hugging Face)
- Validación: validation.json (en el repositorio de Hugging Face)
