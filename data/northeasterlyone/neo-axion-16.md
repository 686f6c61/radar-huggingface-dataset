# northeasterlyone/neo-axion-16

## Resumen
Neo Axion 16 es un modelo de síntesis de voz (text-to-speech) centrado en turco, desarrollado por Northeasterly One. Concretamente, es la versión Axion 16 (mezcla Axion 16 α0,75, 12k) y resuelve la generación de voz multi-hablante con control emocional y de estilo a partir de texto en turco, incluyendo normalización del texto (números, horas, fechas, porcentajes, dinero, teléfonos y abreviaturas).

El modelo se presenta como un desarrollo propio: el modelo acústico y el generador de voz (NeoStyle) se entrenaron desde cero, junto con componentes propios como Neo-BERT, el modelo de pausas, el denoiser y el conversor de fonemas a turco. Incluye dos voces sintéticas, Lyra y Orhun, con 3 estilos (normal, neşeli, enerjik y modo automático) y etiquetas de emoción en línea. Es relevante porque combina un formato ligero (~0,8 GB en el repo, ~200 millones de parámetros declarados), licencia OpenRAIL-M con uso comercial permitido (con atribución) y generación en streaming.

El modelo trabaja a 24 kHz, con normalización a -18 LUFS y verdadero pico ≤ -1 dBTP. La primera salida en streaming se sitúa aproximadamente en 2251 ms en CPU.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (etiqueta `styletts2-architecture`), con modelo acústico y generador de voz NeoStyle propios |
| Parámetros totales | 200.505.791 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | tr (turco) |
| Licencia | openrail (Neo Axion OpenRAIL-M, con atribución obligatoria) |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento
La model card indica una arquitectura basada en StyleTTS2 para TTS, denominada internamente NeoStyle, con un modelo acústico y un generador de voz entrenados desde cero para esta versión (Axion 16, mezcla α0,75, 12k). No se especifican detalles sobre la composición del dataset, el número de tokens/horas de audio, ni si se usó RLHF, DPO u otras técnicas de optimización preferente.

Como innovaciones destacables se mencionan el bloqueo de voz por oración (mantiene el timbre de la voz seleccionada y la entonación más cercana, sin mezclar voces entre oraciones), el control de pausas por puntuación y párrafo, las vocales largas en notación con guion ("haa-rika"), el énfasis mediante `*palabra*`, la normalización de texto turco (NeoNorm v2) y la generación en streaming mediante `tts.akis()`. También incorpora etiquetas de emoción en el texto, como `[üzgün]` o `[sevinçle]`, y estilos predefinidos `normal`, `neşeli`, `enerjik` y `oto`.

## Capacidades
- Generación de voz multi-hablante en turco con dos voces sintéticas: Lyra (`ses="lyra"`) y Orhun (`ses="orhun"`). Ambas dicen ser sintéticas y no clones de personas reales.
- Control de estilo: `normal`, `neşeli`, `enerjik` y `oto` (automático a partir del texto).
- Etiquetas de emoción en línea en el texto: `[sevinçle]`, `[sevinerek]`, `[neşeyle]`, `[heyecanla]`, `[coşkuyla]`, `[üzgün]`, `[üzülerek]`, `[hüzünle]`, `[şaşırarak]`, `[şaşkınlıkla]`, `[nötr]`, `[sakin]`.
- Bloqueo de voz por oración para mantener coherencia del hablante entre fragmentos.
- Pausas basadas en puntuación y párrafos, vocales largas y énfasis con `*palabra*`.
- Normalización de texto turco: números, horas, fechas, porcentajes, dinero, teléfonos y abreviaturas (NeoNorm v2).
- Generación en streaming: `tts.akis()` devuelve fragmentos de audio; la primera salida ronda los 2251 ms en CPU.
- Salida de audio a 24 kHz, con -18 LUFS y verdadero pico ≤ -1 dBTP.
- Uso por interfaz Python (`NeoTTS`) y por línea de comandos (`python neo_tts.py "..." -v orhun -o neo.wav`).
- No se documentan capacidades de visión, audio de entrada, razonamiento simbólico ni tool calling.

## Casos de uso
- Asistentes de voz en turco para atención al cliente: el modelo puede gestionar respuestas cortas multi-turno mediante streaming (`tts.akis()`), con dos voces diferenciadas y control de emociones por etiquetas para ajustar el tono de la respuesta.
- Generación de locuciones para vídeo y pódcast: permite alternar Lyra y Orhun en un mismo guion, aplicar estilos `normal`, `neşeli` o `enerjik` y usar pausas de párrafo para estructurar el audio sin edición manual.
- Audiolibros y narración de textos largos: las pausas por puntuación y párrafo, las vocales largas y el énfasis con `*palabra*` permiten producir narración extensa de forma automática y coherente entre oraciones.
- Sistemas de anuncios y megafonía: NeoNorm v2 lee correctamente números, horas, fechas, porcentajes, importes y teléfonos, lo que es necesario en avisos de transporte, comercio o administración pública en turco.
- Prototipado de interfaces conversacionales y videojuegos: el paquete Python `NeoTTS` y la descarga mediante `snapshot_download` permiten integrar TTS en pipelines de aplicaciones con dos personajes con voces distintas y control emocional.
- Accesibilidad y lectura en voz alta de contenido: la normalización de texto y la salida con nivel de sonido consistente (-18 LUFS, pico ≤ -1 dBTP) facilitan la lectura de artículos, boletines o notificaciones en turco.
- Evaluación e investigación de TTS: al tener pesos abiertos en safetensors, arquitectura StyleTTS2 documentada y licencia OpenRAIL-M, sirve como punto de partida para experimentos de TTS en turco con control de estilo y emoción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. Como referencia, el repo ocupa 0,8 GB y los pesos declarados son 200.505.791 parámetros, por lo que la huella de memoria en fp32 rondaría aproximadamente 0,8 GB solo en pesos, sin contar activaciones ni el resto de componentes (Neo-BERT, denoiser, etc.), dato no confirmado.
- GPU recomendadas: no disponible. La librería PyTorch se usa automáticamente en GPU si está disponible (`NeoTTS` detecta CUDA); no se detallan modelos concretos de GPU.
- Cabe en GPU de consumo: no disponible; no se especifican requisitos mínimos ni modelos compatibles.
- Opciones de despliegue: inferencia directa con PyTorch y el código propio `neo_tts.py`; también hay un Space de demostración en `spaces/northeasterlyone/neo-axion-16`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a este TTS).
- Latencia y throughput: la model card indica que la primera salida en streaming tarda aproximadamente 2251 ms en CPU. No se publican cifras de throughput ni de latencia en GPU.

## Comparativa con modelos similares
No se han proporcionado datos comparativos en la información disponible.

| Modelo | Tipo | Idiomas | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neo Axion 16 | TTS StyleTTS2 | tr | 200.505.791 | no disponible | OpenRAIL-M | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Riesgo de alucinación: no disponible como tal, pero al ser un modelo de TTS no genera texto nuevo; aun así puede cometer errores de pronunciación o prosodia en textos atípicos.
- Limitaciones de idioma: soporta únicamente turco (`tr`); no se documenta cobertura multilingüe.
- Restricciones de licencia: OpenRAIL-M (Neo Axion OpenRAIL-M). El uso comercial está permitido, pero con atribución obligatoria. La licencia prohíbe expresamente, según la model card, suplantar a personas reales sin consentimiento, fraudes, contenido engañoso y presentar las salidas como palabras de una persona real.
- Uso responsable: los audios generados deben compartirse indicando que han sido producidos por IA.
- Caveat importante: las voces Lyra y Orhun son sintéticas y no clones de personas reales; los nombres antiguos `ses="kadin"` y `ses="erkek"` siguen funcionando según la model card.
- No hay información pública de benchmarks, evaluación perceptual (MOS) ni comparativas con otros sistemas TTS turcos.
- Las dependencias son específicas (`torch`, `numpy`, `scipy`, `safetensors`, `huggingface_hub`, `soundfile`, `pyloudnorm`) y el uso requiere ejecutar código Python del propio repositorio, con el riesgo asociado de confianza en el código del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/northeasterlyone/neo-axion-16
- Demo (Space): https://huggingface.co/spaces/northeasterlyone/neo-axion-16
- Organización / laboratorio: https://www.northeasterlyone.com/
- Licencia: https://huggingface.co/northeasterlyone/neo-axion-16/blob/main/LICENSE
- Paper de referencia de la arquitectura StyleTTS2: https://arxiv.org/abs/2306.07691
- Ejemplos de audio: https://huggingface.co/northeasterlyone/neo-axion-16/tree/main/ornekler
