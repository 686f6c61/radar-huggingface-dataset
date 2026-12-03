# neugi-com/swarai

## Resumen

SWARAI es un modelo de síntesis de voz (text-to-speech) especializado en bahasa indonesio, desarrollado por Rangga Prayoga Hermawan bajo el paraguas de investigación Atharia AGI y publicado a través de la organización neugi-com. Se trata de un fine-tune del modelo Qwen3-TTS 0.6B Base de Alibaba (licencia Apache 2.0), orientado a producir narración clara y natural en indonesio con una única voz integrada. El modelo resuelve la falta de voces TTS de calidad y licencia permisiva para indonesio, un idioma con cobertura limitada en los sistemas comerciales de síntesis de voz.

Técnicamente, SWARAI emplea la arquitectura `Qwen3TTSForConditionalGeneration` con tokenizador de audio a 12 Hz y una configuración de tipo `custom_voice`, generando audio mono a 24 kHz. El checkpoint publicado contiene 905,8 millones de parámetros en formato safetensors (BF16), aunque el repositorio completo ocupa 7,4 GB al incluir también el codec de voz y las cuantizaciones GGUF experimentales. La ventana de contexto y los detalles de entrenamiento en tokens no están documentados en la información disponible.

Su relevancia actual radica en que ofrece una voz indonesia de calidad narrativa bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, algo poco habitual en modelos TTS de idiomas minoritarios. No obstante, la model card advierte explícitamente sobre las implicaciones éticas y legales de los datos de entrenamiento, que provienen de la lectura de una novela con derechos de autor por parte de una narradora real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (talker + codec), tokenizador de audio a 12 Hz, `tts_model_type: custom_voice` |
| Parametros totales | 905.788.672 (talker); codec adicional de 682 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF experimental (Q8_0, F16 para codec) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (talker + speech_tokenizer), GGUF (experimental) |

## Arquitectura y entrenamiento

SWARAI se construye sobre Qwen3-TTS 0.6B Base, un modelo que descompone la síntesis de voz en dos componentes acoplados: un *talker* que transforma texto en tokens de voz y un *codec* (`speech_tokenizer`) que convierte esos tokens en audio. El talker emplea la clase `Qwen3TTSForConditionalGeneration` con un tokenizador de audio de 12 Hz, y la salida final es audio mono WAV a 24 kHz. El fine-tune fija una única voz integrada identificada como `speaker="swarai"`, eliminando la ruta de clonación por audio de referencia que sí ofrece el modelo base.

El entrenamiento se realizó sobre el Dataset-Text-To-Speech-Indonesia (X-lord), compuesto por 4.531 filas originales de las que se conservaron 4.501 tras limpieza (28 descartadas por texto defectuoso, 1 demasiado corta y 1 demasiado larga). El conjunto se dividió en 4.051 muestras de entrenamiento, 225 de validación y 225 de test, con una duración total conservada de 16,26 horas. Los datos corresponden a una única narradora, Dewi Anggreini, leyendo la novela *Ronggeng Dukuh Paruk* de Ahmad Tohari. El audio de referencia empleado fue `xlord_00727.wav`. No se documenta en la información disponible si se aplicaron técnicas de RLHF, DPO ni el número total de tokens de entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) en bahasa indonesio con una voz integrada fija (`speaker="swarai"`).
- Generación de audio mono a 24 kHz en formato WAV.
- Narración de texto largo con calidad orientada a audiolibros, lectura de noticias y contenido educativo.
- Soporte secundario de inglés según los metadatos del modelo, aunque la model card se centra en indonesio.
- No soporta clonación de voz por audio de referencia en esta versión CustomVoice.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No dispone de modo *thinking* ni de funcionalidades multimodales más allá de la síntesis de voz.

## Casos de uso

- **Audiolibros en indonesio:** el modelo puede narrar textos largos de forma continua con una voz consistente, gracias a su entrenamiento específico sobre 16,26 horas de lectura narrativa de una novela, lo que le confiere un tono adecuado para ficción y prosa literaria.
- **Lectura de noticias y boletines:** adecuado para convertir artículos o guiones informativos en audio, con una voz clara y neutra que resulta apropiada para contenido periodístico y divulgativo.
- **Contenido educativo y accesibilidad:** permite generar versiones en audio de materiales didácticos, apuntes o documentación para personas con discapacidad visual, aprovechando la licencia Apache 2.0 para integrarlo en plataformas educativas sin coste de licencia.
- **Voiceover para vídeo y pódcast:** útil para producir locuciones en indonesio en producción de vídeo, cursos online o pódcast, con la ventaja de que la voz integrada no requiere configuración adicional en tiempo de inferencia.
- **Investigación en TTS para idiomas minoritarios:** sirve como punto de partida para experimentos académicos sobre síntesis de voz en indonesio, al ser un fine-tune reproducible sobre un modelo base abierto y con pesos publicados en safetensors y GGUF.
- **Prototipado de asistentes de voz locales:** puede desplegarse en entornos con recursos limitados (el talker en Q8_0 ocupa 1,33 GB y el codec F16 358 MB), lo que permite integrarlo en prototipos de asistentes conversacionales en indonesio que se ejecuten en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** en BF16, el talker ocupa 1,81 GB y el codec 682 MB, por lo que se requieren al menos unos 3-4 GB de VRAM considerando overhead. En GGUF Q8_0 (talker 1,33 GB) más codec F16 (358 MB), el total ronda los 1,69 GB, permitiendo inferencia en GPUs con 2-3 GB de VRAM.
- **GPU recomendadas:** cualquier GPU moderna con al menos 4 GB de VRAM para BF16; para GGUF, GPUs de gama de entrada como GTX 1650 o superiores. Para despliegues de mayor throughput, A100 o H100 si se requiere procesamiento por lotes.
- **Compatibilidad con GPU de consumo:** sí, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en modelos con 4 GB de VRAM en cuantización GGUF.
- **Opciones de despliegue:** la librería `qwen-tts` es la vía oficial; los archivos GGUF experimentales permiten su uso con herramientas compatibles con llama.cpp, aunque la model card los califica de experimentales. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWARAI (neugi-com) | 905,8 M (talker) + codec | no disponible | id, en | Apache 2.0 | Hugging Face |
| Qwen3-TTS 0.6B Base | 0,6 B | no disponible | multilingue (segun modelo base) | Apache 2.0 | Hugging Face |
| Alternativas TTS indonesio | no disponible | no disponible | id | no disponible | no disponible |

La comparación directa con otros modelos TTS específicos para indonesio no está disponible en la información proporcionada. El referente más inmediato es su modelo base, Qwen3-TTS 0.6B Base, del que SWARAI hereda arquitectura y licencia, pero del que se diferencia por la especialización en una única voz indonesia y la eliminación de la clonación por referencia.

## Limitaciones y advertencias

- **Riesgo de suplantación de identidad:** la voz integrada corresponde a una narradora real, Dewi Anggreini, y la model card prohíbe explícitamente su uso para hacerse pasar por una persona real o para deepfakes, fraude o ingeniería social.
- **Licencia de los datos de voz:** aunque el dataset X-lord se declara bajo licencia MIT por su subidor, el texto subyacente (*Ronggeng Dukuh Paruk*) sigue bajo copyright de Ahmad Tohari y no se ha verificado el consentimiento de la narradora para la clonación de voz. El autor se compromete a retirar el modelo a petición de los titulares de derechos.
- **Voz única y no clonable:** esta versión CustomVoice expone una sola voz fija; no permite clonación por audio de referencia, lo que limita su uso a narración con esa voz concreta.
- **Cobertura lingüística limitada:** el modelo está especializado en indonesio; el soporte de inglés es secundario y no está detallado en la model card.
- **Datos de benchmarks ausentes:** no se han publicado métricas objetivas de calidad (MOS, WER, similitud de voz), lo que dificulta la comparación rigurosa con alternativas.
- **Formato GGUF experimental:** las cuantizaciones GGUF se etiquetan como experimentales, por lo que su uso en producción conlleva riesgos de compatibilidad y calidad.
- **Riesgo de alucinación en la prosodia:** no documentado explícitamente, pero al ser un modelo generativo de audio puede producir entonaciones o pronunciaciones incorrectas en textos fuera de dominio.
- **Uso comercial:** la licencia Apache 2.0 permite uso comercial del modelo, pero las restricciones éticas y legales sobre la voz y el texto de entrenamiento deben evaluarse caso por caso antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neugi-com/swarai
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Sitio del autor: https://www.neugi.com
- Contacto del autor: rangga@neugi.com
- Documentación GGUF del repositorio: https://huggingface.co/neugi-com/swarai/blob/main/gguf/README.md
