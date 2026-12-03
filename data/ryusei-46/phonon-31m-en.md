# ryusei-46/phonon-31m-en

## Resumen

Phonon 31M English es un modelo de síntesis de voz (text-to-speech) desarrollado originalmente por Gradium, distribuido bajo licencia Apache 2.0. El repositorio `ryusei-46/phonon-31m-en` es una copia sin modificaciones de cuatro archivos del modelo original (el peso cuantizado en Q8 GGUF, el tokenizer, la configuración y la licencia), fijada a un commit concreto para servir como fuente de descarga estable de una herramienta de lectura en navegador.

El modelo está diseñado específicamente para la síntesis de voz en inglés y su reducido tamaño (41.096.035 parámetros reales según safetensors, comercializado como "31M") lo hace apto para ejecución en entornos con recursos limitados, incluido el navegador mediante el paquete npm `phonon-tts`. La arquitectura concreta no se detalla en la información disponible más allá de las etiquetas `phonon` y `gradium_phonon_tts`.

Este repositorio no aporta ninguna modificación técnica sobre el modelo original: su relevancia es logística (fijar una versión concreta para descargas reproducibles), no investigadora. Cualquier evaluación de capacidades, entrenamiento o benchmarks debe remitirse al repositorio original de Gradium.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `phonon` / `gradium_phonon_tts`) |
| Parametros totales | 41.096.035 (dato real, safetensors); denominado comercialmente "31M" |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (archivo `model.q8.gguf`); el repo original incluye además Q4_K (`model.q4k.gguf`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8); el original incluye safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna (tipo de transformer, mecanismos de atención, capas) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La model card de este repositorio es una nota de redistribución y remite explícitamente al repositorio original `gradium/phonon-31m-en` para la descripción del modelo y sus prestaciones.

El único dato técnico verificable es el tamaño del peso cuantizado: `model.q8.gguf` ocupa 64.512.352 bytes. El modelo emplea un tokenizer propio (`tokenizer.json`, 277.967 bytes) y un `config.json` de 4.634 bytes. La separación entre el modelo y los archivos de voz (alojados en `ryusei-46/phonon-voices-en`, derivado de `gradium/phonon-voices`) sugiere una arquitectura en la que el timbre o la identidad vocal se suministra como artefacto separado en formato `.safetensors`.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés: conversión de texto a audio.
- Ejecución en navegador mediante el paquete npm `phonon-tts`, que consume el GGUF, el tokenizer, la configuración y un archivo de voz `.safetensors`.
- Soporte de voces intercambiables mediante archivos de voz externos.
- Generación de texto, razonamiento, código, matemáticas, visión: no disponible (el modelo es exclusivamente TTS).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, audio de entrada: no disponible.

## Casos de uso

- Lectura de páginas web en el navegador: la herramienta Media Tools "text-to-speech" usa este repositorio como fuente fija de descarga; el modelo Q8 se carga en el cliente y sintetiza el texto sin enviar datos a un servidor.
- Accesibilidad para personas con discapacidad visual: integración en extensiones o aplicaciones web que lean contenido en inglés con latencia baja gracias al tamaño reducido del peso (unos 64 MB).
- Asistentes de voz en aplicaciones de escritorio o web: el formato GGUF permite cargar el modelo en runtimes ligeros y generar respuestas habladas en inglés en tiempo casi real.
- Audioguías y contenido educativo: generación por lotes de narraciones en inglés a partir de texto, con voces seleccionables mediante los archivos `.safetensors` de voz.
- Prototipado de interfaces conversacionales: al ser Apache 2.0 y de tamaño pequeño, sirve para validar pipelines TTS antes de migrar a modelos mayores.
- Sistemas embebidos o de borde con recursos limitados: el modelo cabe en memoria de dispositivos modestos y no requiere GPU dedicada para inferencia básica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el peso Q8 ocupa aproximadamente 64,5 MB, por lo que la huella de memoria del modelo es muy reducida y el cuello de botella estará en el runtime y en los buffers de audio.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es sobradamente suficiente, y probablemente también CPU.
- Cabe en GPU consumer: sí, con margen amplio; también es viable en CPU y en el navegador.
- Opciones de despliegue: el paquete npm `phonon-tts` es la vía documentada; al ser GGUF, es compatible en principio con runtimes GGUF, aunque no se confirma soporte explícito de llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (TTS en inglés de tamaño reducido) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio es una copia sin modificaciones de cuatro archivos del modelo original; no incluye `model.safetensors`, `model.q4k.gguf` ni las voces por defecto, por lo que no es un paquete completo autónomo.
- Solo soporta inglés; no se debe esperar calidad en otros idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación acústica, artefactos de pronunciación o robustez ante texto anómalo.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el archivo `LICENSE` incluido y verificarse las condiciones del repositorio original de Gradium.
- El modelo depende de archivos de voz externos (`ryusei-46/phonon-voices-en`); sin ellos no se puede generar audio con una identidad vocal concreta.
- Para producción, conviene fijar el commit original (`8f7a37c94a4c58b04c8287300c53f11d2e208eae`) y validar la integridad mediante los hashes sha256 publicados.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/ryusei-46/phonon-31m-en
- Modelo original: https://huggingface.co/gradium/phonon-31m-en
- Voces (copia): https://huggingface.co/ryusei-46/phonon-voices-en
- Voces originales: https://huggingface.co/gradium/phonon-voices
- Paquete npm: https://www.npmjs.com/package/phonon-tts
- Herramienta de demostración: https://media.tools.ryusei.io/audio/text-to-speech
