# Tabahi/BreathFlow-TTS

## Resumen

BreathFlow-TTS es un sistema de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario independiente Tabahi. Se distribuye como un conjunto de pesos para el repositorio de código homónimo alojado en GitHub, y combina dos modelos de flujo rectificado (rectified flow) —uno para predicción de duraciones y otro acústico— con un vocoder basado en la arquitectura Vocos. A diferencia de los pipelines TTS convencionales que operan sobre mel-espectrogramas, el vocoder de BreathFlow lee un espectrograma log-magnitud lineal de 513 bins, lo que constituye su rasgo técnico más distintivo.

El sistema se entrenó sobre LibriTTS-R (subconjuntos train-clean-100 y train-clean-360) usando alineamientos fonéticos generados por BFA (Bournemouth Forced Aligner). Se publican dos conjuntos de pesos: `base`, pensado como punto de partida para fine-tuning a una voz nueva, y `jenny`, una voz terminada entrenada sobre el dataset Jenny (Dioco). El conjunto base expone además una tabla de 1.151 hablantes de LibriTTS-R.

La relevancia del modelo es acotada: es un proyecto de autor único, sin descargas ni interacciones en el momento de la ficha, con un total de 131,0 M de parámetros (88,5 M en inferencia) y soporte exclusivo de inglés. Resulta interesante por su enfoque de flujo rectificado sobre espectrograma lineal y por su receta de entrenamiento reproducible, más que por competitividad frente a sistemas TTS comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos de flujo rectificado (duración y acústico) + vocoder Vocos sobre espectrograma log-magnitud lineal de 513 bins |
| Parametros totales | 131,0 M (22,6 M duración + 50,9 M acústico con tabla de hablantes + 57,5 M vocoder con discriminadores) |
| Parametros activos | 88,5 M en inferencia (22,6 M duración + 50,9 M acústico + 15,0 M generador del vocoder) |
| Longitud de contexto | No disponible (modelo TTS por utterance; no se documenta ventana de contexto) |
| Tipos de cuantizacion | No disponible (se distribuyen checkpoints `.ckpt` en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) exclusivamente |
| Licencia | Mixta: código GPL-3.0; pesos `base/` bajo CC BY 4.0 (derivados de LibriTTS-R); pesos `jenny/` bajo términos del dataset Jenny (Dioco), con uso comercial permitido y atribución obligatoria |
| Formato de pesos | Checkpoints `.ckpt` (PyTorch); tamaño del repo 1,5 GB |
| Muestreo de audio | No disponible explícitamente (el vocoder parte de `charactr/vocos-mel-24khz`, lo que sugiere 24 kHz, no confirmado) |
| Hablantes | 1.151 en la tabla del conjunto base (IDs de LibriTTS-R) + voz Jenny en el conjunto `jenny/` |

## Arquitectura y entrenamiento

BreathFlow-TTS descompone la síntesis en tres etapas. Primero, un modelo de flujo rectificado de duración (22,6 M de parámetros) predice la duración de cada teléfono y admite cuatro controles; se entrenó desde cero durante 30 épocas. Segundo, un modelo de flujo rectificado acústico (50,9 M, incluida una tabla de 1.151 hablantes) genera el espectrograma log-magnitud lineal de 513 bins; se entrenó desde cero durante 60 épocas. Tercero, un vocoder de arquitectura Vocos (generador de 15,0 M más 42,5 M de discriminadores, estos últimos solo para entrenamiento) convierte ese espectrograma lineal en forma de onda; partió del vocoder Jenny y se entrenó 40 épocas.

Los alineamientos fonéticos provienen de BFA (Bournemouth Forced Aligner) sobre LibriTTS-R train-clean-100 y train-clean-360. El conjunto `jenny/` se obtiene por fine-tuning: 100 épocas del modelo acústico desde `tts_base`, 2 épocas del modelo de duración desde `dur_base` y 60 épocas del vocoder desde Vocos preentrenado. Cada checkpoint incluye los pesos, los pesos EMA (usados en inferencia en los modelos acústicos), los ajustes de entrenamiento, la normalización y la tabla de hablantes; no se incluye el estado del optimizador. La card documenta una incidencia: los modelos base se alinearon antes de añadir la normalización de guiones `--` a la receta, lo que afectó a aproximadamente el 1,6 % de los clips de LibriTTS-R; los modelos Jenny usan los alineamientos corregidos.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con control de duración mediante cuatro controles en el modelo de duración.
- Selección de hablante entre 1.151 voces de LibriTTS-R en el conjunto base (`--speaker libritts_<reader id>`).
- Voz femenina terminada (Jenny) lista para uso directo en el conjunto `jenny/`.
- Respiración aprendida de los datos: la voz Jenny respira de forma audible porque las grabaciones originales lo hacen.
- Punto de partida para fine-tuning a una voz nueva mediante los pesos `base`.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo puramente TTS.
- No dispone de modo thinking, visión ni audio de entrada.
- Multilingüismo: no disponible; solo inglés, y el texto debe escribirse tal como se pronuncia (números y abreviaturas desarrollados).

## Casos de uso

- Fine-tuning a una voz corporativa: partir de `base/tts_base.ckpt` y `base/dur_base.ckpt` con un corpus propio para obtener una voz de marca; el modelo está diseñado explícitamente como punto de partida y sus 50,9 M de parámetros permiten iterar con recursos modestos.
- Generación de audiolibros y narración: usar el conjunto `jenny/` directamente, dado que la respiración audible del modelo encaja con lectura prolongada y el vocoder opera a partir de espectrograma lineal, lo que preserva detalle espectral.
- Prototipado de interfaces de voz: integrar `tts.py` en un servicio local para generar respuestas habladas en inglés; el requisito de atribución ("Jenny (Dioco)") aplica a interfaces que generan audio por acción del usuario.
- Investigación en modelos generativos de audio: reproducir la receta de flujo rectificado sobre espectrograma log-magnitud lineal de 513 bins en lugar de mel, y comparar la calidad del vocoder Vocos en ese dominio.
- Evaluación de alineadores fonéticos: reutilizar los alineamientos de BFA y la corrección de normalización de guiones para estudiar su impacto en la calidad de síntesis, dado que la card documenta el efecto en el 1,6 % de los clips.
- Generación de datasets de voz sintética para aumento de datos: producir utterances con hablantes variados de LibriTTS-R para entrenar otros sistemas, siempre respetando CC BY 4.0 en los pesos `base/`.
- Demostraciones y muestras de audio: el proyecto publica muestras en `tabahi.github.io/BreathFlow-TTS/samples/`, útiles para evaluar antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el conjunto en inferencia suma 88,5 M de parámetros, por lo que en fp32 ocupa del orden de 350 MB y en fp16 alrededor de 175 MB; no se documentan requisitos oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM debería bastar; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4060 y superiores; también es viable en CPU para generación por utterance.
- Opciones de despliegue: el repositorio oficial usa `tts.py` con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no aplicables a este pipeline TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| BreathFlow-TTS | 131,0 M totales (88,5 M en inferencia) | Inglés; sin contexto documentado | Mixta (GPL-3.0 código, CC BY 4.0 base, términos Jenny) | Hugging Face + GitHub, 0 descargas |
| Piper TTS | No disponible en la información proporcionada | Multilingüe | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Coqui TTS (XTTS) | No disponible en la información proporcionada | Multilingüe | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Vocos (vocoder base) | Generador de 15,0 M en BreathFlow | No aplica (vocoder) | MIT (origen del vocoder) | Hugging Face (`charactr/vocos-mel-24khz`) |

No se dispone de datos de benchmarks ni de parámetros verificados de Piper o XTTS en la información proporcionada; la comparación se limita a lo anteriormente indicado.

## Limitaciones y advertencias

- Solo inglés; el texto debe escribirse como se pronuncia (números y abreviaturas desarrollados), lo que impide usarlo tal cual en producción multilingüe.
- Limitación conocida: las vocales tónicas agudas pueden sonar rotas por errores de tono del vocoder por encima de aproximadamente 260 Hz.
- Los modelos `base` suenan más "respirados" y menos limpios que una voz afinada; están pensados como punto de partida, no como producto final.
- La respiración depende de los datos: un fine-tuning sobre una voz sin respiraciones (por ejemplo, LJSpeech) producirá pocas o ninguna.
- La incidencia de alineamiento en los modelos base (guiones `--` mal alineados en aproximadamente el 1,6 % de los clips) puede afectar a la prosodia en esos casos; los modelos Jenny están corregidos.
- Riesgo de alucinación en el sentido de prosodia o pronunciación incorrecta en texto no normalizado; no hay evaluación publicada de inteligibilidad ni de MOS.
- Licencia: el código es GPL-3.0, lo que impone obligaciones de copyleft si se redistribuye; los pesos `base/` son CC BY 4.0 y exigen atribución; la voz Jenny permite uso comercial pero requiere atribución como "Jenny" y, cuando sea práctico, "Jenny (Dioco)" en software, webs, proyectos e interfaces que generen audio por acción del usuario. No se permite reclamar el dataset como propio.
- Proyecto sin tracción (0 descargas, 0 likes) y sin mantenimiento documentado; conviene auditar el código antes de integrarlo en producción.
- No se documentan sesgos demográficos ni evaluación de robustez; la tabla de hablantes proviene de LibriTTS-R y hereda su distribución.

## Enlaces

- Hugging Face: https://huggingface.co/Tabahi/BreathFlow-TTS
- Repositorio GitHub: https://github.com/tabahi/BreathFlow-TTS
- Muestras de audio: https://tabahi.github.io/BreathFlow-TTS/samples/
- Dataset Jenny (Dioco): https://github.com/dioco-group/jenny-tts-dataset
- Vocoder de origen: https://huggingface.co/charactr/vocos-mel-24khz
- Dataset de entrenamiento: https://huggingface.co/datasets/mythicinfinity/libritts_r
- Términos de licencia completos: https://huggingface.co/Tabahi/BreathFlow-TTS#licenses
