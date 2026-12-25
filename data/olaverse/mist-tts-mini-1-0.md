# olaverse/MIST-TTS-Mini-1.0

## Resumen

MIST-TTS-Mini-1.0 es un modelo de síntesis de voz (text-to-speech) desarrollado por olaverse, un fine-tune del modelo base kyutai/pocket-tts orientado a lenguas africanas. Cubre diez idiomas (yoruba, hausa, igbo, nigeriano pidgin, ewe, akan/twi, swahili, luganda, kinyarwanda e inglés) con un total de 55 voces integradas (entre 4 y 6 por idioma) y un único checkpoint de aproximadamente 109,5 millones de parámetros según los metadatos del Hub (la model card cita 89M).

Su relevancia reside en la combinación de tamaño reducido, licencia Apache 2.0 y cobertura lingüística: el repositorio completo ocupa 0,4 GB incluyendo el códec de audio, y la model card afirma que funciona en tiempo real o más rápido en dos núcleos de CPU, sin GPU. Según datos publicados por el autor, obtiene un 10,4 % de errores de palabra de media en siete idiomas sobre Higgs-Multilingual-Eval, frente al 10,3 % de OmniVoice (613M) y el 9,9 % de Higgs TTS 3 (4B), y supera a ambos en yoruba, hausa e igbo.

Está pensado para aplicaciones de voz en mercados africanos: asistentes, atención al cliente, banca, salud, lectura de texto y herramientas de accesibilidad, además de despliegue en portátiles, servidores pequeños y entornos sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS basado en kyutai/pocket-tts; incluye códec de audio) |
| Parametros totales | 109.502.146 (metadatos del Hub); la model card indica 89M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se detallan variantes GGUF ni cuantizadas) |
| Idiomas soportados | yo, ha, ig, pcm, ee, ak, sw, lg, rw, en (10 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB con códec de audio incluido) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna detallada del modelo (capas, tipo de decoder, configuración del códec de audio) ni los datos de entrenamiento (número de tokens, horas de audio, composición del dataset, uso de RLHF/DPO). El modelo se presenta como un fine-tune de `kyutai/pocket-tts`, según el campo `base_model` del Hub (con etiqueta `base_model:finetune`).

Los detalles técnicos destacados que sí aparecen en la model card son: procesamiento directo de marcas de tono del yoruba y de letras especiales de cada idioma (ẹ, ọ, ṣ, ɓ, ɗ, ƙ, ɛ, ɔ, ŋ, ƒ); un conjunto de 55 voces seleccionadas mediante medición para garantizar claridad y diferenciación entre ellas; y la inclusión del códec de audio dentro del peso total de 0,4 GB. La librería asociada es `pocket-tts` y el pipeline declarado es `text-to-speech`.

## Capacidades

- Síntesis de voz en diez idiomas africanos e inglés: yoruba, hausa, igbo, nigeriano pidgin, ewe, akan (twi), swahili, luganda, kinyarwanda e inglés.
- 55 voces integradas, de 4 a 6 por idioma, con perfiles de tono, ritmo y vivacidad medidos; cualquier voz puede leer texto en cualquier idioma.
- Lectura directa de marcas diacríticas de tono del yoruba y de caracteres especiales ortográficos de cada lengua (ẹ, ọ, ṣ, ɓ, ɗ, ƙ, ɛ, ɔ, ŋ, ƒ) sin transliteración previa.
- Inferencia en CPU: la model card indica tiempo real o más rápido en dos núcleos, sin necesidad de GPU.
- Ejecución offline en hardware modesto, con descarga total de 0,4 GB.
- No se documentan capacidades de clonación de voz, control emocional explícito, tool calling, agentes, visión ni audio de entrada. El modelo es exclusivamente text-to-speech.

## Casos de uso

- Atención al cliente automatizada en lenguas africanas: el modelo puede sintetizar respuestas de un asistente de voz en yoruba, hausa, igbo o swahili con voces diferenciadas por idioma, manteniendo un único checkpoint y código para todos los mercados.
- Banca y servicios financieros: notificaciones y avisos hablados de transacciones en pidgin nigeriano o swahili para usuarios con baja alfabetización, desplegables en servidores pequeños sin GPU.
- Información de salud pública: lectura en voz alta de mensajes sanitarios en hausa, igbo, luganda o kinyarwanda, aprovechando la corrección ortográfica de caracteres especiales para pronunciación fiel.
- Lectura de noticias, lecciones y mensajes: conversión a audio de contenidos educativos y editoriales en diez idiomas con una única integración técnica.
- Herramientas de accesibilidad: lectores de pantalla para dispositivos de bajo coste, dado que el modelo funciona en CPU en tiempo real en dos núcleos.
- Voicebots offline en portátiles y equipos de campo: asistentes sin conexión para zonas con conectividad limitada, donde la descarga de 0,4 GB y la ausencia de requisitos de GPU son determinantes.
- Aplicaciones multilingües para varios mercados simultáneos: un producto que atiende Nigeria, Ghana, Kenia, Uganda y Ruanda con el mismo modelo y 55 voces disponibles.

## Benchmarks y rendimiento

| Metrica | MIST-TTS-Mini-1.0 | OmniVoice (613M) | Higgs TTS 3 (4B) |
|---|---|---|---|
| Errores de palabra (media en 7 idiomas, Higgs-Multilingual-Eval) | 10,4 % | 10,3 % | 9,9 % |
| Errores de palabra en yoruba, hausa e igbo | Menos errores que ambos (sin cifra publicada) | -- | -- |
| Errores de carácter en frases no vistas (10 idiomas) | 4,9 % | no disponible | no disponible |
| Errores de carácter de grabaciones reales (mismo reconocedor) | 5,9 % (referencia) | -- | -- |

No se han publicado resultados de benchmarks de otros tipos (por ejemplo, MOS subjetivo, latencia o throughput medidos) en la información disponible. Los datos de la tabla proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 109,5M de parámetros en safetensors, el peso en memoria en precisión original es del orden de unos cientos de MB, y el repositorio completo con códec ocupa 0,4 GB en disco.
- GPU recomendadas: el modelo no requiere GPU; la model card especifica ejecución en CPU en tiempo real o más rápido con dos núcleos. No se publican requisitos de VRAM para GPU.
- Cabe en cualquier GPU de consumo, e incluso sin GPU, en CPU.
- Opciones de despliegue: librería `pocket-tts` (declarada en el Hub); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son stacks habituales para TTS.
- Latencia y throughput: "tiempo real o más rápido" en dos núcleos de CPU según la model card; no se publican cifras de RTF, latencia por carácter ni throughput por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad | Rendimiento (errores de palabra, Higgs-Multilingual-Eval) |
|---|---|---|---|---|---|
| MIST-TTS-Mini-1.0 | 109,5M (89M segun model card) | 10 (africanos + ingles) | Apache 2.0 | Hugging Face, libreria pocket-tts | 10,4 % (media 7 idiomas) |
| OmniVoice | 613M | no disponible | no disponible | no disponible | 10,3 % |
| Higgs TTS 3 | 4B | no disponible | no disponible | no disponible | 9,9 % |
| kyutai/pocket-tts (modelo base) | no disponible | no disponible | no disponible | Hugging Face | no disponible |

Los tres modelos comparados se citan en la model card como referencia de calidad; no se dispone de más datos de contexto, licencia ni formato de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; siendo el entrenamiento específico para lenguas africanas y con datasets no divulgados, cabe esperar sesgos derivados de las fuentes de audio empleadas, pero no están caracterizados.
- Riesgo de alucinación o de pronunciación errónea: la model card informa de un 4,9 % de errores de carácter en frases no vistas, y de un 10,4 % de errores de palabra en la evaluación multilingüe; la salida debe revisarse en contenidos sensibles (salud, banca, emergencias).
- Protocolo de evaluación no detallado: el autor no describe el reconocedor usado ni la composición exacta de las pruebas más allá de las cifras citadas, por lo que la reproducibilidad es limitada.
- Cobertura lingüística acotada: diez idiomas y 4-6 voces por idioma; las variedades dialectales dentro de cada lengua no están documentadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; conviene verificar las condiciones del modelo base `kyutai/pocket-tts`, no detalladas en esta información.
- Caveat sobre parámetros: existe una discrepancia entre los metadatos del Hub (109,5M) y la model card (89M); no queda aclarado si la diferencia se debe al códec u otro componente.
- En producción: al no haber integración documentada con servidores de inferencia habituales (vLLM, TGI), la escalabilidad horizontal dependerá de implementar la librería `pocket-tts` directamente.
- Voces sintéticas con nombres inventados; la model card advierte que todas las voces son generadas por ordenador, lo que reduce el riesgo de suplantación de personas reales.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/MIST-TTS-Mini-1.0
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Muestras de audio (yoruba): https://huggingface.co/olaverse/MIST-TTS-Mini-1.0/resolve/main/samples/yetunde.mp3
- Muestras de audio (hausa): https://huggingface.co/olaverse/MIST-TTS-Mini-1.0/resolve/main/samples/zainab.mp3
- Muestras de audio (igbo): https://huggingface.co/olaverse/MIST-TTS-Mini-1.0/resolve/main/samples/adaeze.mp3
- Muestras de audio (nigerian pidgin): https://huggingface.co/olaverse/MIST-TTS-Mini-1.0/resolve/main/samples/blessing.mp3
- Muestras de audio (suajili): https://huggingface.co/olaverse/MIST-TTS-Mini-1.0/resolve/main/samples/amina.mp3
- Muestras de audio (inglés): https://huggingface.co/olaverse/MIST-TTS-Mini-1.0/resolve/main/samples/grace.mp3
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
