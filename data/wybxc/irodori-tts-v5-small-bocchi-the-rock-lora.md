# wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA

## Resumen

Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA es un adaptador LoRA (formato PEFT) para el modelo base de síntesis de voz Aratako/Irodori-TTS-v5-Small, publicado por el usuario wybxc en Hugging Face. Añade ocho identidades vocales en japonés inspiradas en personajes de la serie Bocchi the Rock!: hitori, nijika, ryo, ikuyo, seika, pa, kikuri y futari. El adaptador no genera un modelo completo, sino que ajusta el comportamiento del TTS base para reproducir timbres, estilos y vocalizaciones no verbales característicos de cada personaje.

El proyecto resuelve una necesidad concreta de la comunidad de doblaje y síntesis de voz en japonés: disponer de voces de personaje reutilizables y controlables, con presets de diálogo, tonos y sonidos cortos (risa, inhalación, suspiro). Es relevante ahora porque demuestra un flujo de trabajo reproducible de fine-tuning LoRA sobre un TTS japonés open source, incluyendo scripts de inferencia y un dataset público de entrenamiento.

El repositorio ocupa 2,2 GB e incluye pesos PEFT en safetensors, ejemplos de audio y un script `speak.py` que carga automáticamente las características de referencia de cada personaje y descarga bajo demanda el modelo base y el decodificador de audio. Es un proyecto no oficial de fans y la licencia no está declarada, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo text-to-speech Irodori-TTS v5 Small; arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible (el repositorio ocupa 2,2 GB, incluyendo pesos y muestras de audio) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japonés (ja) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT/LoRA) |
| Modelo base | Aratako/Irodori-TTS-v5-Small |
| Libreria | PEFT |
| Pipeline | Text-to-speech |
| Voces incluidas | 8 (hitori, nijika, ryo, ikuyo, seika, pa, kikuri, futari) |
| Presets de estilo | 3 de diálogo (`personal`, `smile`, `inhale_line`), 8 de tono (`daily`, `excited`, `comfort`, `firm`, `surprise`, `hesitant`, `soft`, `whisper`) y 5 de sonidos vocales (`giggle`, `inhale`, `sigh`, `laugh`, `gasp`) |
| Fecha de creacion | 2026-12-21 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre el modelo de síntesis de voz Irodori-TTS v5 Small de Aratako. No se documenta en la información disponible la arquitectura interna del modelo base (tipo de transformer, codec o decodificador de audio, número de parámetros) ni el rango y las capas objetivo de los adaptadores LoRA. El adaptador se carga mediante la librería PEFT y utiliza pesos en formato safetensors.

El entrenamiento se realizó con el dataset público `wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock`, disponible en Hugging Face junto con archivos de entrenamiento por personaje. La model card menciona la existencia de estos paquetes de entrenamiento, pero no detalla el número de tokens de audio, la composición del dataset, la duración total ni si hubo etapas de RLHF, DPO u optimización adicional. Tampoco se especifican hiperparámetros del fine-tuning.

Una particularidad funcional es que el script de inferencia (`speak.py`) carga automáticamente las características de referencia de cada personaje, de modo que el adaptador incorpora o referencia las huellas vocales necesarias para condicionar el TTS base. Además, se ofrecen presets para sonidos no verbales, algunos de los cuales emplean onomatopeyas japonesas, lo que sugiere que el dataset de entrenamiento incluye grabaciones breves con esos tipos de vocalizaciones.

## Capacidades

- Síntesis de voz en japonés con ocho voces de personaje diferenciadas.
- Control de estilo mediante presets etiquetados: diálogo (`personal`, `smile`, `inhale_line`), tonos (`daily`, `excited`, `comfort`, `firm`, `surprise`, `hesitant`, `soft`, `whisper`) y sonidos vocales (`giggle`, `inhale`, `sigh`, `laugh`, `gasp`).
- Descripción de estilo libre mediante el parámetro `--style`, en japonés.
- Generación de vocalizaciones no verbales: risas, suspiros, inhalaciones y jadeos.
- Control de duración de la síntesis: `--duration-scale` para ajustar la longitud cuando el audio se corta y `--seconds` para fijar la duración total.
- Generación de texto preseleccionado por personaje (campo `--text` opcional) o texto personalizado.
- Muestras de audio de demostración incluidas en el repositorio para cada personaje (diálogo, tonos y sonidos vocales).
- Soporte de tool calling, agentes y razonamiento multi-paso: no aplica (es un modelo TTS, no un LLM).

## Casos de uso

- Doblaje de proyectos de fans en japonés: el adaptador reproduce voces concretas de los personajes de Bocchi the Rock! sobre el modelo base, lo que permite doblar escenas o vídeos cortos sin actor de voz, manteniendo una identidad vocal coherente por personaje.
- Generación de audio para novelas visuales y videojuegos indie: se puede asignar cada una de las ocho voces a un personaje y generar líneas de diálogo con los presets `personal`, `smile` o `inhale_line`, además de reacciones cortas con `giggle`, `sigh` o `gasp`.
- Creación de contenido de vídeo para redes sociales: el control de tono (`excited`, `whisper`, `hesitant`, etc.) permite ajustar la entrega a cada escena y el parámetro `--duration-scale` ayuda a encajar la locución en una duración de clip concreta.
- Prototipado de asistentes o personajes interactivos en japonés: las líneas de texto personalizadas y la generación on-demand de sonidos no verbales permiten construir un bucle de respuesta de voz para prototipos de chatbot con personalidad.
- Investigación en TTS japonés y en fine-tuning LoRA sobre modelos de voz: el repositorio incluye el dataset de entrenamiento y los archivos por personaje, lo que sirve como caso de estudio reproducible de adaptación de un TTS a múltiples hablantes con presets de estilo.
- Accesibilidad y doblaje educativo: la opción `whisper` y los presets de tono pueden usarse para narrar contenidos educativos o audiolibros con voces distintas para cada locutor, reduciendo la monotonía en textos largos.
- Pruebas de audio y demonstraciones: los tres archivos de muestra por personaje (diálogo, tonos y sonidos vocales) permiten evaluar cualitativamente cada voz antes de integrarla, sin necesidad de ejecutar inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (como MOS, WER, RTF o comparativas con otras voces) y se limita a ofrecer clips de audio de demostración por personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,2 GB (incluyendo pesos LoRA y muestras de audio) y la primera ejecución descarga bajo demanda el modelo base y el decodificador de audio, cuyo tamaño no se detalla.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: el flujo documentado usa el entorno Python del proyecto Irodori-TTS v5 y el script `speak.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota práctica de despliegue: es necesario ejecutar `hf download` para obtener la carpeta del personaje, `speak.py` y, en la primera inferencia, los artefactos del modelo base y del decodificador de audio.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables dentro de la documentación proporcionada. A continuación se incluye la referencia más directa, el modelo base, como única alternativa documentada:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA | No disponible (adaptador LoRA sobre 2,2 GB de repo) | No disponible | No disponible | No disponible | Hugging Face (PEFT, safetensors) |
| Aratako/Irodori-TTS-v5-Small | No disponible | No disponible | No disponible | No disponible | Hugging Face y repositorio GitHub de Irodori-TTS v5 |

## Limitaciones y advertencias

- Es un proyecto no oficial de fans; la model card pide etiquetar explícitamente el audio generado como sintético.
- La licencia no está declarada en la información disponible, lo que impide confirmar las condiciones de uso comercial del adaptador. Conviene verificar también la licencia del modelo base y los términos de uso de los personajes originales antes de usarlo en producción.
- Solamente soporta japonés (`ja`); no hay evidencia de calidad para otras lenguas.
- El proyecto está orientado a voces de personajes imaginarios de una obra existente, lo que plantea consideraciones de derechos de imagen y de propiedad intelectual más allá de la licencia técnica.
- La calidad de los sonidos no verbales varía según el personaje, según advierte la propia model card.
- Algunas risas y suspiros emplean onomatopeyas japonesas, por lo que el texto de entrada puede requerir caracteres o expresiones específicas para obtener el resultado buscado.
- Con texto personalizado, el audio puede cortarse al final; la documentación recomienda usar `--duration-scale 1.2` o fijar `--seconds`.
- Al ser un adaptador LoRA, no funciona de forma aislada: requiere el modelo base Aratako/Irodori-TTS-v5-Small y el decodificador de audio para la primera inferencia.
- No se han publicado métricas objetivas de calidad, latencia ni throughput, por lo que la evaluación en producción deberá hacerse mediante pruebas propias con audios de referencia.
- Riesgo de sesgos y de alucinación: al tratarse de un modelo de síntesis de voz, el riesgo relevante es la generación de prosodia o sonidos no esperados y la fidelidad limitada al timbre del personaje; no aplica el concepto clásico de alucinación textual.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Repositorio de Irodori-TTS v5 (commit referenciado): https://github.com/Aratako/Irodori-TTS/tree/671c62b078acc6477662488d12da8e5814029e45
- Muestra de audio de hitori: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA/resolve/main/hitori/preview.wav
- Muestra de audio de nijika: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA/resolve/main/nijika/preview.wav
- Muestra de audio de ryo: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA/resolve/main/ryo/preview.wav
- Muestra de audio de ikuyo: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA/resolve/main/ikuyo/preview.wav
- Muestra de audio de seika: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA/resolve/main/seika/preview.wav
- Muestra de audio de pa: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA/resolve/main/pa/preview.wav
- Muestra de audio de kikuri: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA/resolve/main/kikuri/preview.wav
- Muestra de audio de futari: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA/resolve/main/futari/preview.wav
