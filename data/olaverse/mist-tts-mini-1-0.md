# olaverse/MIST-TTS-Mini-1.0

## Resumen

MIST-TTS-Mini-1.0 es un modelo de síntesis de voz (text-to-speech) multilingüe desarrollado por olaverse, orientado específicamente a lenguas africanas. Se trata de un modelo pequeño, de aproximadamente 89 millones de parámetros (109.502.146 según los metadatos del Hub) y un tamaño de repositorio de 0,4 GB incluyendo el códec de audio, con licencia Apache 2.0.

El modelo cubre diez idiomas: yoruba (yo), hausa (ha), igbo (ig), nigeriano pidgin (pcm), ewe (ee), akan/twi (ak), swahili (sw), luganda (lg), kinyarwanda (rw) e inglés (en). Su principal propuesta de valor es ofrecer síntesis de voz de calidad comparable a modelos mucho mayores (como OmniVoice, de 613M, o Higgs TTS 3, de 4B) en un paquete que puede ejecutarse en CPU sin GPU.

Es relevante ahora porque la mayoría de los modelos TTS multilingües de código abierto tienen una cobertura muy pobre de lenguas africanas o requieren hardware especializado. MIST-TTS-Mini-1.0 se presenta como una alternativa ligera y desplegable en hardware modesto, con soporte directo de marcas de tono del yoruba y caracteres especiales de cada lengua.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS basado en kyutai/pocket-tts) |
| Parámetros totales | 89M (109.502.146 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | yo, ha, ig, pcm, ee, ak, sw, lg, rw, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | kyutai/pocket-tts |
| Librería | pocket-tts |
| Pipeline | text-to-speech |
| Tamaño del repositorio | 0,4 GB (incluye códec de audio) |
| Voces integradas | 55 (4 a 6 por idioma) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se indica que está construido sobre kyutai/pocket-tts y que se distribuye a través de la librería pocket-tts. El repositorio incluye el códec de audio, lo que explica que el paquete completo ocupe 0,4 GB frente a los aproximadamente 89M de parámetros del modelo en sí.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que las 55 voces integradas (4 a 6 por idioma) fueron seleccionadas "por medición para ser claras y distintas entre sí", lo que sugiere un proceso de selección basado en métricas objetivas de inteligibilidad y diferenciación entre voces, aunque no se especifica la metodología exacta.

## Capacidades

- Síntesis de voz (text-to-speech) en diez idiomas: yoruba, hausa, igbo, nigeriano pidgin, ewe, akan (twi), swahili, luganda, kinyarwanda e inglés.
- 55 voces integradas, con 4 a 6 voces por idioma, con distintos rangos de tono (de agudo a grave) y estilos (por ejemplo, voces "brillantes y vivas" para radio y anuncios).
- Lectura directa de marcas de tono del yoruba y de caracteres especiales de cada lengua (ẹ, ọ, ṣ, ɓ, ɗ, ƙ, ɛ, ɔ, ŋ, ƒ).
- Ejecución sin GPU: aproximadamente tiempo real o más rápido en dos núcleos de CPU.
- Cualquier voz puede leer cualquier texto, independientemente del idioma asignado a la voz.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Atención al cliente automatizada en lenguas africanas: el modelo permite construir asistentes de voz para servicios de atención en yoruba, hausa, igbo o swahili, con 4 a 6 voces por idioma para personalizar la experiencia del usuario. Su tamaño reducido permite desplegarlo en servidores modestos sin GPU.
- Lectura de noticias y contenidos en voz alta: aplicaciones de noticias, lecciones educativas, cuentos y mensajes que necesiten convertirse a voz en lenguas africanas, aprovechando la lectura directa de marcas de tono y caracteres especiales.
- Herramientas de accesibilidad: lectores de pantalla y aplicaciones de accesibilidad para personas con discapacidad visual en regiones donde las lenguas africanas son predominantes, ejecutándose en portátiles sin GPU.
- Información pública y sanitaria: campañas de información en salud, agricultura o servicios públicos que requieran síntesis de voz en múltiples lenguas africanas desde un único modelo y código.
- Despliegue en hardware pequeño y uso offline: dispositivos con recursos limitados (portátiles, pequeños servidores, entornos sin conexión) donde un modelo TTS grande no cabe, gracias a su ejecución en CPU a velocidad de tiempo real o superior.
- Productos multi-mercado: una misma aplicación que cubra diez mercados lingüísticos con el mismo modelo y código, reduciendo la complejidad de mantenimiento frente a integrar un modelo distinto por idioma.
- Banca y servicios financieros: mensajes de voz para notificaciones, alertas y atención telefónica en lenguas locales, con voces diferenciadas por idioma y género.

## Benchmarks y rendimiento

La model card proporciona datos de evaluación propios:

| Métrica | MIST-TTS-Mini-1.0 | OmniVoice (613M) | Higgs TTS 3 (4B) |
|---|---|---|---|
| Errores de palabra (WER) en Higgs-Multilingual-Eval, media sobre 7 idiomas | 10,4% | 10,3% | 9,9% |
| Errores de carácter (CER) en frases no vistas, 10 idiomas | 4,9% | No disponible | No disponible |
| CER de grabaciones reales con el mismo reconocedor | 5,9% | No disponible | No disponible |

Según la model card, en yoruba, hausa e igbo el modelo comete menos errores que OmniVoice y Higgs TTS 3. No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo cual es esperable al tratarse de un modelo TTS y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modelo no requiere GPU.
- Cabe en consumer GPU: sí, por su tamaño (89M de parámetros, 0,4 GB con códec), aunque su diseño apunta a ejecución en CPU.
- Ejecución en CPU: aproximadamente tiempo real o más rápido en dos núcleos de CPU.
- Opciones de despliegue: librería pocket-tts (según la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: tiempo real o superior en dos núcleos de CPU; no se proporcionan cifras más detalladas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas africanos | Licencia | Ejecución en CPU | WER (Higgs-Multilingual-Eval, 7 idiomas) |
|---|---|---|---|---|---|
| MIST-TTS-Mini-1.0 | 89M | 9 lenguas africanas + inglés | Apache 2.0 | Sí (tiempo real en 2 núcleos) | 10,4% |
| OmniVoice | 613M | No disponible | No disponible | No disponible | 10,3% |
| Higgs TTS 3 | 4B | No disponible | No disponible | No disponible | 9,9% |

MIST-TTS-Mini-1.0 ofrece un rendimiento en WER comparable a modelos entre 7 y 45 veces mayores, con la ventaja de ejecutarse en CPU y cubrir lenguas africanas que los otros modelos no detallan. No se dispone de información sobre la cobertura lingüística africana de OmniVoice ni de Higgs TTS 3 en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero no se documenta el comportamiento ante texto fuera de dominio o caracteres no soportados.
- Limitaciones de contexto o idioma: el modelo cubre diez idiomas; no se especifica el comportamiento con otros idiomas ni con mezclas de código.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación de la licencia.
- Caveats para producción: las voces son generadas por ordenador y los nombres son inventados; la model card no detalla el proceso de entrenamiento, la composición del dataset ni las métricas de evaluación completas. El modelo tiene pocas descargas (76) y ningún "like" en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- No se han publicado datos sobre latencia, throughput ni requisitos de memoria más allá de la ejecución en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/MIST-TTS-Mini-1.0
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Muestras de audio (ejemplos por idioma y voz): https://huggingface.co/olaverse/MIST-TTS-Mini-1.0/resolve/main/samples/ (archivos como yetunde.mp3, zainab.mp3, adaeze.mp3, blessing.mp3, abla.mp3, akosua.mp3, amina.mp3, nakato.mp3, uwase.mp3, grace.mp3)
