# zealerx/drama-3-mlx-4bit

## Resumen

Drama 3 MLX 4-bit es una conversión comunitaria del modelo de síntesis de voz Fish Audio Drama 3, adaptada para ejecutarse en Apple Silicon mediante la librería mlx-audio. Lo publica el usuario zealerx y no constituye una versión oficial de Fish Audio. El modelo resuelve el problema de desplegar un sistema TTS de alta calidad con clonación de voz y control estilístico sobre hardware de Apple, sin depender de CUDA ni de GPUs dedicadas.

La arquitectura subyacente combina una mezcla de expertos (MoE) con una torre de audio dedicada, según se deduce de la precisión diferenciada aplicada en la conversión: expertos enrutados a 4 bits, proyecciones densas del backbone y torre de audio a 8 bits, y router, compuertas y normalizaciones en su precisión original. El resultado ocupa 22,7 GB en disco y requiere un Mac con al menos 48 GB de memoria unificada para funcionar con holgura.

Es relevante ahora porque permite generar audio a 44,1 kHz con velocidades cercanas a 1,85 veces el tiempo real en un M3 Max, con control de estilo mediante prefijos entre corchetes, etiquetas puntuales como suspiros y tokens de hablante para diálogos multi-voz. Está pensado para producción de audiolibros y doblaje, no para servicios TTS alojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con torre de audio dedicada; conversión MLX para Apple Silicon |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE confirmada, sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados 4 bits; proyecciones densas y torre de audio 8 bits; router, compuertas y normalizaciones en precisión original |
| Idiomas soportados | no disponible |
| Licencia | Fish Audio Community License (uso no comercial libre; comercial por debajo de 500.000 USD de ingresos anuales; servicio TTS alojado requiere licencia aparte) |
| Formato de pesos | MLX (formato nativo de mlx-audio) |
| Tamano en disco | 22,7 GB (repo de 23,8 GB) |
| Frecuencia de muestreo de salida | 44,1 kHz |
| Libreria | mlx-audio 0.6.5, pipeline `fish_drama3` |
| Modelo base | fishaudio/drama-3 |

## Arquitectura y entrenamiento

La model card confirma que Drama 3 emplea una arquitectura de mezcla de expertos con un backbone denso y una torre de audio separada. La conversión aplica precisión mixta: los expertos enrutados se cuantizan a 4 bits, mientras que las proyecciones densas del backbone y la torre de audio se mantienen a 8 bits, y el router, las compuertas y las normalizaciones conservan su precisión original. Esta decisión busca preservar la estabilidad del enrutamiento y la calidad de la síntesis, que son los puntos más sensibles a la cuantización agresiva en modelos MoE.

El proceso de conversión se realizó con mlx-audio 0.6.5 mediante el comando `python -m mlx_audio.tts.models.fish_drama3.convert --src fishaudio/drama-3 --dst drama-3-mlx-4bit --expert-bits 4 --dense-bits 8 --tower-bits 8`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original. La innovación técnica destacable es el control de dirección mediante sintaxis propia: prefijo de estilo entre corchetes, etiquetas puntuales y tokens de hablante, documentada en el apéndice C del informe técnico.

## Capacidades

- Síntesis de voz a 44,1 kHz con calidad orientada a producción de audiolibros.
- Clonación de voz a partir de audio de referencia y su transcripción (`ref_audio` y `ref_text`).
- Control estilístico mediante prefijos entre corchetes, por ejemplo `[softly, a little sad]`.
- Etiquetas puntuales de expresividad como `[sighs]` insertadas en el texto.
- Diálogo multi-hablante mediante tokens `<|speaker:N|>`.
- Generación por streaming línea a línea, con velocidad estabilizada tras la primera línea.
- Integración con el estudio de audiolibros VoiceStudio.
- Ejecución nativa en Apple Silicon mediante MLX, sin CUDA.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Producción de audiolibros: el modelo genera capítulos completos con control de estilo por línea y tokens de hablante para narrar diálogos con voces distintas, integrándose en VoiceStudio con velocidades de 1,7 a 1,9 veces el tiempo real.
- Doblaje y locución de personajes: los prefijos de estilo y las etiquetas puntuales permiten dirigir la emoción de cada intervención sin regenerar el audio completo.
- Clonación de voz para contenido propio: con un clip de referencia y su transcripción se replica un timbre concreto para narraciones corporativas o podcasts, siempre con consentimiento del hablante.
- Prototipado de videojuegos en Mac: un estudio pequeño puede generar voces de personajes en local durante el desarrollo, sin costes de API ni envío de datos a la nube.
- Accesibilidad y lectura de documentos: conversión de textos largos a audio de alta fidelidad en un equipo de sobremesa Apple, con control de pausas y entonación.
- Investigación en TTS sobre Apple Silicon: sirve como base para experimentar con cuantización mixta en modelos MoE de audio y comparar la degradación frente al modelo original en precisión completa.
- Generación de material para formación interna: locuciones consistentes de cursos y tutoriales con una voz de referencia fija y variaciones estilísticas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de rendimiento práctico:

| Metrica | Valor |
|---|---|
| Velocidad en M3 Max (48 GB) | ~1,85x tiempo real tras la primera línea |
| Escenas de estudio medidas | 1,7 a 1,9x tiempo real (28 y 32 líneas) |
| Memoria tras carga | 24 GB |
| Pico de memoria | 28,8 GB |
| Verificación de inteligibilidad | Whisper o Paraformer, todas las líneas correctas |

## Requisitos de hardware

- Memoria unificada mínima recomendada: 48 GB en Apple Silicon; el modelo ocupa 22,7 GB en disco, retiene 24 GB tras la carga y alcanza picos de 28,8 GB.
- GPU recomendadas: Apple M3 Max de 48 GB o superior; no se documenta soporte para CUDA ni para GPUs NVIDIA.
- No cabe en configuraciones consumer de memoria unificada inferior a 48 GB, como MacBook Air o Mac mini base.
- Opciones de despliegue: mlx-audio 0.6.5 con el pipeline `fish_drama3`; integración con VoiceStudio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: aproximadamente 1,85 veces el tiempo real en M3 Max tras la primera línea; la primera línea es más lenta por el calentamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Drama 3 MLX 4-bit (este) | no disponible (MoE) | no disponible | Fish Audio Community License | Hugging Face, MLX |
| fishaudio/drama-3 (original) | no disponible (MoE) | no disponible | Fish Audio Community License | Hugging Face |
| Otros TTS con clonación de voz | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Requiere un Mac con al menos 48 GB de memoria unificada; no es desplegable en GPUs NVIDIA ni en equipos de gama baja.
- Es una conversión no oficial: Fish Audio no respalda esta versión y pueden existir diferencias de calidad frente al modelo original en precisión completa.
- La cuantización a 4 bits de los expertos puede introducir degradaciones en voces o estilos poco representados; no se han publicado evaluaciones objetivas al respecto.
- Riesgo de alucinación acústica: el modelo puede generar artefactos, ruidos o pronunciaciones erróneas en textos complejos o idiomas no cubiertos.
- Idiomas soportados no documentados en esta ficha; conviene validar el idioma objetivo antes de producción.
- La licencia prohíbe el servicio TTS alojado sin licencia separada y limita el uso comercial a empresas con ingresos anuales inferiores a 500.000 USD.
- Prohibida la imitación de la voz de una persona identificable sin su consentimiento; implica riesgos legales y éticos en clonación.
- El rendimiento medido corresponde a un único hardware (M3 Max); en equipos inferiores la velocidad puede caer por debajo del tiempo real.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zealerx/drama-3-mlx-4bit
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Librería mlx-audio: https://github.com/Blaizzy/mlx-audio
- VoiceStudio: https://github.com/xiaozealer/voicestudio
- Informe técnico: https://arxiv.org/abs/2610.18010
- Licencia: LICENSE (incluida en el repositorio)
- Aviso de atribución y cambios: NOTICE (incluido en el repositorio)
