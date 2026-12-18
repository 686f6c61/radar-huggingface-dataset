# northeasterlyone/neo-axion-14-plus

## Resumen

Neo Axion 14 Plus es un modelo de síntesis de voz (text-to-speech) en turco desarrollado por Northeasterly One, identificado como la versión «Faz 2, 52k» de la familia Neo Axion. El modelo convierte texto turco en audio a 24 kHz con una única voz (la de «Neo», entrenada a partir de grabaciones propias del autor con su consentimiento) y soporta tres estilos de habla (`normal`, `neşeli`, `enerjik`) más un modo automático que infiere la emoción del texto.

La arquitectura declarada en las etiquetas es StyleTTS2, un modelo acústico no autorregresivo con generador neuronal de voz denominado NeoStyle. El autor indica que todos los componentes —modelo acústico, generador de voz, Neo-BERT, modelo de pausas, limpiador de ruido y conversor de fonemas turcos— se entrenaron o escribieron con datos propios, sin pesos de terceros. El repositorio pesa 0,8 GB y los metadatos del Hub registran 199.809.301 parámetros.

Su relevancia radica en ser un TTS específicamente diseñado para las particularidades del turco (lectura de números, horas, fechas, porcentajes, moneda, teléfonos y abreviaturas, además de vocales largas), con licencia OpenRAIL-M que permite uso comercial con atribución. El modelo está publicado con 34 descargas y 2 «likes» en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (modelo acústico no autorregresivo) + generador neuronal de voz NeoStyle |
| Parametros totales | 199.809.301 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | OpenRAIL (Neo Axion OpenRAIL-M 1.0, uso comercial permitido con atribución obligatoria) |
| Formato de pesos | safetensors (librería PyTorch) |
| Frecuencia de muestreo | 24 kHz |
| Sonoridad / pico | -18 LUFS, pico real ≤ -1 dBTP |
| Estilos de voz | `normal`, `neşeli`, `enerjik`, `oto` (automático por emoción del texto) |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2, referenciada en las etiquetas del repositorio con el identificador arXiv 2306.07691. Se trata de un sistema TTS de dos etapas: un modelo acústico que predice representaciones intermedias a partir del texto y un generador neuronal (NeoStyle) que sintetiza la forma de onda final. El pipeline incluye componentes auxiliares propios: Neo-BERT para representaciones textuales, un modelo de pausas, un limpiador de ruido y un conversor de fonemas turcos, además de NeoNorm para la normalización de números, horas, fechas, porcentajes, moneda, teléfonos y abreviaturas.

El autor declara que no se emplearon pesos de terceros y que el entrenamiento se realizó con datos propios. La voz única del modelo se aprendió a partir de grabaciones del propietario con su permiso explícito. No se proporcionan en la información disponible el número de tokens, horas de audio, composición del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La model card menciona que una parte de los textos de entrenamiento provino de un corpus intermedio filtrado cuya licencia estuvo en revisión entre el 13 de noviembre y el 17 de diciembre de 2026; el titular concedió permiso escrito de uso comercial el 17 de noviembre de 2026 y añadió licencia MIT a la ficha del dataset el 18 de noviembre de 2026.

## Capacidades

- Síntesis de voz en turco a 24 kHz con una única voz («Neo»).
- Tres estilos de habla seleccionables (`normal`, `neşeli`, `enerjik`) y modo automático (`oto`) que elige el estilo a partir de la emoción detectada en el texto.
- Marcado de énfasis en línea mediante asteriscos alrededor de una palabra (`*kelime*`).
- Inserción de sonidos intermedios mediante etiquetas entre corchetes: `[gülme]`, `[gülerek]`, `[hmm]`, `[iç çekme]`, `[kahkaha]`, `[kıkırdama]`, entre otras.
- Normalización de texto turco: números, horas, fechas, porcentajes, moneda, teléfonos, abreviaturas y vocales largas (por ejemplo, «haa-rika»).
- Control de reproducibilidad mediante semilla (`tohum`): la misma semilla produce la misma locución y semillas distintas introducen variaciones naturales pequeñas.
- Ajuste fino de parámetros de síntesis a través de `tts.say(...)` (velocidad de habla, fuerza del énfasis, melodía de párrafo, etc.).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; el modelo es exclusivamente text-to-speech.

## Casos de uso

- Audiolibros y narración de contenido editorial en turco: el modelo lee texto largo con normalización automática de números, fechas y abreviaturas, y permite marcar énfasis con asteriscos para reproducir la intención del autor en pasajes concretos.
- Asistentes de voz y atención al cliente: al ser un TTS puro con salida a 24 kHz y sonoridad normalizada a -18 LUFS, se integra como etapa final de un pipeline de diálogo (ASR + LLM + TTS) para responder al usuario en turco con una voz consistente.
- Generación de avisos y notificaciones automatizadas: el modo `oto` selecciona el estilo según la emoción del texto, lo que permite producir mensajes informativos en estilo `normal` y mensajes promocionales o de alerta en estilo `enerjik` sin intervención manual.
- Accesibilidad y lectura de pantalla: la normalización de horas, porcentajes, moneda y teléfonos cubre los casos que más fallan en lectores de pantalla genéricos, y la API por semilla permite reproducir exactamente una locución ya validada.
- Doblaje y locución para vídeo corto: los estilos `neşeli` y `enerjik`, junto con sonidos intermedios como `[gülme]` o `[kahkaha]`, permiten generar locuciones con matices expresivos para piezas de marketing o redes sociales.
- Prototipado de interfaces conversacionales: la instalación vía `pip install neo-axion` y la API `neo_axion.konus(...)` permiten integrar el modelo en prototipos en pocas líneas, con selección automática de la versión más reciente mediante `model="son"`.
- Sistemas de megafonía o anuncios en espacios públicos: la salida normalizada a -18 LUFS con pico ≤ -1 dBTP reduce la necesidad de post-procesado de nivel antes de emitir por altavoces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS, CMOS, WER de ASR sobre la salida ni comparaciones numéricas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 199,8 millones de parámetros en precisión completa (fp32), los pesos ocupan aproximadamente 0,8 GB, por lo que la inferencia cabe holgadamente en GPU de consumo; el consumo adicional depende del generador de voz y de los componentes auxiliares (Neo-BERT, modelo de pausas, limpiador de ruido), cuyo tamaño no se detalla.
- GPU recomendadas: no se especifican modelos concretos. La librería `NeoTTS` detecta GPU automáticamente (`device=None` usa GPU si está disponible) y puede ejecutarse en CPU.
- GPU de consumo: por el tamaño del repositorio (0,8 GB) y el número de parámetros, es razonable esperar que quepa en tarjetas de consumo con 4-8 GB de VRAM, aunque el fabricante no publica requisitos mínimos verificados.
- Opciones de despliegue: paquete Python `neo-axion` (PyPI) o `northeasterlyone` (familia completa), con CLI `neo-axion konus "texto" -m 14-plus -o salida.wav`; carga directa desde el repositorio de Hugging Face con `snapshot_download` y la clase `NeoTTS`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles. La model card no publica tiempos de síntesis ni factor de tiempo real.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas oficiales con otros sistemas TTS en la información disponible. La tabla siguiente recoge únicamente los atributos declarados del modelo frente a categorías genéricas de TTS, sin cifras de rendimiento:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Neo Axion 14 Plus | 199.809.301 | No disponible (TTS) | Turco | OpenRAIL-M (comercial con atribución) | No disponible |
| StyleTTS2 (referencia de arquitectura) | No disponible | No disponible (TTS) | Inglés principalmente | MIT (según el paper original) | No disponible en esta ficha |
| Otros TTS turcos open source | No disponible | No disponible (TTS) | Turco | Variable | No disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Una sola voz: el modelo solo reproduce la voz «Neo»; no soporta clonación de voz ni selección entre múltiples hablantes.
- Un solo idioma: únicamente turco (`tr`); no se declara soporte para otros idiomas.
- Riesgo de alucinación y artefactos: no se publican métricas de calidad (MOS, WER) ni análisis de errores de pronunciación; la calidad en textos atípicos (siglas poco frecuentes, nombres propios extranjeros) no está verificada.
- Restricciones de licencia: la licencia Neo Axion OpenRAIL-M 1.0 permite uso comercial pero exige atribución. El uso responsable prohíbe suplantar a personas reales sin consentimiento, fraudes, contenido engañoso y presentar las salidas como palabras de una persona real. Las salidas deben identificarse como generadas por inteligencia artificial.
- Historial de licencia: entre el 13 de noviembre y el 17 de diciembre de 2026 el modelo estuvo bajo licencia experimental no comercial por la situación legal de un corpus intermedio; aunque el autor declara el problema resuelto, conviene conservar la documentación de atribución (`ATIF.md`) por si se requiere trazabilidad.
- Dependencia de componentes propios: el pipeline incluye Neo-BERT, modelo de pausas, limpiador de ruido y conversor de fonemas cuyas características, tamaño y licencias individuales no se detallan en la información disponible.
- Ausencia de benchmarks: no hay evidencia publicada de rendimiento comparativo, lo que dificulta la evaluación objetiva frente a alternativas antes de desplegar en producción.
- Repositorio con adopción baja (34 descargas, 2 «likes»): el soporte comunitario y la validación por terceros son limitados.
- El paquete Python se distribuye bajo licencia MIT, pero los pesos del modelo se rigen por la licencia OpenRAIL-M de la model card; es necesario revisar ambas por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/northeasterlyone/neo-axion-14-plus
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/northeasterlyone/neo-axion-14-plus
- Paper de referencia de la arquitectura StyleTTS2: https://arxiv.org/abs/2306.07691
- Documento de atribución: https://huggingface.co/northeasterlyone/neo-axion-14-plus/blob/main/ATIF.md
- Licencia: https://huggingface.co/northeasterlyone/neo-axion-14-plus/blob/main/LICENSE
- Ejemplos de audio: https://huggingface.co/northeasterlyone/neo-axion-14-plus/tree/main/ornekler
