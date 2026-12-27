# Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.1

## Resumen
Yiklun · Rojak · Kuih TTS 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) publicado por Suarify en Hugging Face, orientado a la generación de audio a 24 kHz en formato mono a partir de texto en inglés, malayo, mandarín y variantes mixtas como Singlish y Manglish. El modelo se distribuye como un grafo ONNX compacto de 987.449 bytes (aproximadamente 1 MB), lo que lo convierte en una opción muy ligera para inferencia en dispositivos con pocos recursos.

La versión Fast 0.1 deriva de Suarify/kuih-tts-yiklun-rojak-1mb-v0.1 y se centra en la optimización del grafo: mantiene los pesos del hablante, sustituye el banco harmónico explícito por una suma de forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. El repositorio incluye además el código de ejecución (synth.py), los requisitos y los recursos de pronunciación, que requieren almacenamiento adicional.

El proyecto es relevante por su enfoque en modelos TTS ultraligeros de código abierto (Apache-2.0) y por su cobertura de registros lingüísticos mixtos del sudeste asiático (Singlish, Manglish, malayo y mandarín), un nicho poco cubierto por los sistemas TTS comerciales habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal exportada a ONNX (arquitectura interna no detallada en la información disponible) |
| Parametros totales | No disponible (peso del grafo ONNX: 987.449 bytes) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto de texto; genera audio por fragmentos) |
| Tipos de cuantizacion | No disponible (se distribuye directamente como grafo ONNX de tamaño reducido) |
| Idiomas soportados | en, ms, zh; además Singlish y Manglish (texto mixto) |
| Licencia | Apache-2.0 (salvo fuentes con licencias propias declaradas, p. ej. Wiktionary CC BY-SA 4.0, fuentes CC BY 4.0 de cantonés) |
| Formato de pesos | ONNX (kuih-tts-yiklun-rojak-1mb-fast-0.1.onnx) |

## Arquitectura y entrenamiento
No se proporciona una descripción detallada de la arquitectura neuronal interna (tipo de capas, mecanismo de atención, vocoder o banco harmónico). Los datos disponibles indican que el modelo se exporta en formato ONNX y que la versión Fast 0.1 se construyó a partir de Suarify/kuih-tts-yiklun-rojak-1mb-v0.1 mediante optimizaciones de grafo: sustitución del banco harmónico explícito por una suma de forma cerrada, precomputación de la normalización de solapamiento y simplificación de la interpolación del limitador, manteniendo los pesos del hablante.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del conjunto de datos ni si se emplearon técnicas de alineación como RLHF o DPO. La validación reportada por el autor se limita a 60 comprobaciones de síntesis que produjeron salidas finitas, no silenciosas y por debajo de escala completa; el propio autor indica que estas comprobaciones no establecen exactitud de pronunciación, equivalencia perceptiva ni velocidad específica por dispositivo.

## Capacidades
- Generación de texto a voz a 24 kHz en formato mono.
- Soporte de inglés, malayo y mandarín, además de entradas mixtas Singlish y Manglish.
- Control de parámetros de síntesis: tono (pitch en semitonos), rango (amplitud del movimiento de tono) y velocidad.
- Ejecución local mediante script Python (synth.py) con requisitos instalables vía pip y recurso spacy en_core_web_sm.
- Posibilidad de ejecutarse sin token ni autenticación de Hugging Face (descarga pública).
- No se indican capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento extendido.
- El demo de navegador gestiona el streaming de forma separada, según la model card.

## Casos de uso
- Prototipado rápido de voces en aplicaciones de accesibilidad: el modelo pesa ~1 MB y puede integrarse en apps locales para leer texto en inglés, malayo o mandarín sin depender de servicios en la nube.
- Asistentes de voz embebidos en dispositivos con almacenamiento y cómputo limitados (Raspberry Pi, móviles): el grafo ONNX compacto y el runtime de Python permiten inferencia local con control de tono y velocidad.
- Generación de avisos o anuncios en Singlish y Manglish: adecuado para contenidos de atención al público en Singapur o Malasia donde se mezclan inglés y malayo en una misma frase.
- Narración de contenidos multilingües en otome/culturales: conversión de guiones en mandarín, malayo e inglés con ajuste de rango y tono para diferenciar locuciones.
- Pruebas de pipeline de TTS en CI: al ser un modelo pequeño con validación automatizada (validation.json), sirve para comprobar que un entorno de síntesis produce audio válido y no silencioso.
- Educación y aprendizaje de idiomas: generación de frases de ejemplo en inglés, malayo y mandarín con velocidad ajustable para practicar la pronunciación.
- Integración en demos web con streaming separado: la model card menciona que el demo de navegador gestiona el streaming, por lo que puede usarse como base para interfaces de lectura de texto en tiempo real.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única validación reportada son 60 comprobaciones de síntesis que generaron salidas finitas, no silenciosas y por debajo de escala completa, sin métricas perceptuales ni de inteligibilidad (MOS, WER, etc.).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el grafo ONNX ocupa menos de 1 MB y el repositorio declara 0.0 GB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; no se requiere GPU específica y es probable que funcione en CPU dado el tamaño del grafo.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, etc.) y en dispositivos de bajo consumo como Raspberry Pi, siempre que el runtime ONNX y el entorno Python estén disponibles.
- Opciones de despliegue: ONNX Runtime (el modelo se distribuye en ONNX) y script Python synth.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS con este formato).
- Latencia y throughput estimados: no disponibles; el autor advierte que las comprobaciones no establecen la velocidad específica por dispositivo.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni comparativas en la información proporcionada. Se indica únicamente como referencia la existencia del modelo base Suarify/kuih-tts-yiklun-rojak-1mb-v0.1, del que esta versión Fast 0.1 deriva mediante optimizaciones de grafo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yiklun · Rojak · Kuih TTS 1MB Fast 0.1 | ~1 MB ONNX (no disponible en param.) | no aplica | No disponible | Apache-2.0 | Hugging Face y GitHub |
| Suarify/kuih-tts-yiklun-rojak-1mb-v0.1 | No disponible | no aplica | No disponible | Apache-2.0 | Hugging Face |
| Otros modelos TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No hay evaluación de exactitud de pronunciación ni de equivalencia perceptiva frente al modelo base; el autor lo advierte explícitamente.
- La validación de 60 comprobaciones solo garantiza salidas finitas, no silenciosas y dentro de escala, no calidad subjetiva.
- No se especifica el comportamiento con idiomas distintos de en, ms y zh; el soporte de Singlish y Manglish es de tipo mixto y no se detalla su cobertura.
- Licencia Apache-2.0 en el código y pesos, pero con excepciones por fuentes de terceros (Wiktionary CC BY-SA 4.0, léxicos Hokkien, fuentes de cantonés CC BY 4.0); es necesario revisar LICENSE y NOTICE del repositorio de GitHub antes de un uso comercial.
- El runtime y los recursos de pronunciación requieren almacenamiento adicional más allá del archivo ONNX.
- No se documenta la arquitectura interna ni el proceso de entrenamiento, lo que dificulta evaluar sesgos del modelo.
- Sin datos de latencia por dispositivo, no se puede garantizar el cumplimiento de requisitos de tiempo real en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.1/tree/cf40dd2a78c5c85b251059ccbb4a60b1e1c8fadc
- Repositorio GitHub (código y licencias): https://github.com/suarify/kuih-tts
- Archivo ONNX: kuih-tts-yiklun-rojak-1mb-fast-0.1.onnx (en el repositorio de Hugging Face)
- Muestras de audio: samples/preview.wav y samples/comparison.wav (en el repositorio)
- Validación: validation.json (en el repositorio)
