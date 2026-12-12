# Zundanen/finnish-emotion-vits

## Resumen

finnish-emotion-vits es un conjunto de modelos de síntesis de voz (text-to-speech) en finés con control de emoción, desarrollado por el usuario Zundanen. El proyecto investiga la transferencia de estilos emocionales desde habla emocional japonesa hacia la síntesis de voz en finés, partiendo de una VITS finlandesa propia (denominada Chatterbox-Finnish) y de modelos RVC de conversión de voz. Incluye dos personajes (Zundamon y Shikoku Metan) con cuatro estilos cada uno: Normal, Ama, Tsun y Sexy.

El modelo se distribuye como publicación de investigación, no como producto terminado. Su objetivo declarado es identificar y compartir problemas de pronunciación del finés, y su uso está restringido a investigación no comercial. Cada personaje se empaqueta en un único fichero de 144 MB que contiene el modelo VITS, la rama de estilo, los ajustes de carga (hablante, tono, tempo por estilo) y las diferencias de calidad de voz entre estilos.

La relevancia es acotada pero específica: es uno de los pocos recursos públicos que combina TTS en finés con control explícito de emoción y transferencia de estilo entre idiomas (japonés a finés), un área con muy pocos modelos abiertos. El repositorio ocupa 1,0 GB e incluye también los modelos RVC y muestras de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (síntesis extremo a extremo) con rama de estilo emocional; modelos RVC complementarios para conversión de voz |
| Parametros totales | no disponible (fichero de modelo de 144 MB por personaje) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada de texto de longitud variable) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finés (fi); datos de entrenamiento con habla emocional japonesa (ja) |
| Licencia | sss-multimodal-database-terms (uso solo no comercial de investigación) |
| Formato de pesos | .pt (VITS por personaje); .pth e .index (RVC) |

## Arquitectura y entrenamiento

La base es una VITS finlandesa (Chatterbox-Finnish, bajo licencia MIT) entrenada con frases finlandesas de Tatoeba (CC BY 2.0 FR) y una voz de referencia de Mozilla Common Voice (CC0 1.0), con la silencios inicial recortado. Sobre esa base se construyó un puente de datos: el habla finlandesa se convirtió con los modelos RVC de cada personaje en habla del personaje con distintos tonos (Zundamon +8/+12/+16 semitonos; Shikoku Metan +7/+11/+15 semitonos).

El entrenamiento combina habla emocional japonesa y los datos puente en cinco fases partiendo de la VITS de Chatterbox, de modo que los estilos presentes solo en japonés (Ama, Tsun, Sexy) puedan generarse en finés. En la fase final, Chatterbox-Finnish leyó además 3.000 frases con la voz del personaje (estilos Normal y Sexy, usando como referencia el modelo previo del personaje leyendo dos frases en finés), incorporando solo las frases con CER igual o inferior al 3 %, y se añadió habla emocional de Kyushu Sora. Los datos de entrenamiento provienen del "ITA corpus multimodal database" de SSS LLC (Zundamon, Shikoku Metan, Tohoku Itako, Kyushu Sora); las grabaciones de la base de datos no se incluyen en el repositorio.

## Capacidades

- Síntesis de voz en finés a partir de texto, con voz de personaje concreta (Zundamon o Shikoku Metan).
- Control de emoción mediante cuatro estilos por personaje: Normal, Ama, Tsun y Sexy.
- Ajuste de tono (pitch) por estilo y de tempo por estilo, definidos en los ajustes de carga del fichero del modelo.
- Transferencia de estilo emocional desde japonés a finés como capacidad central del proyecto.
- Conversión de voz complementaria mediante los modelos RVC incluidos (.pth e .index).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente de síntesis de voz.
- No dispone de modo thinking, visión ni audio de entrada (solo texto de entrada, audio de salida).

## Casos de uso

- Investigación sobre pronunciación del finés: generar frases con los distintos estilos y transcribirlas con Whisper large-v2 para calcular el CER y localizar errores de pronunciación, que es el objetivo declarado del proyecto.
- Estudio de transferencia de emoción entre idiomas: comparar cómo se materializan los estilos Ama, Tsun y Sexy (originalmente japoneses) en la prosodia finlandesa, con las muestras de audio ya publicadas como referencia.
- Evaluación de pipelines TTS: usar los modelos como línea base en experimentos que midan naturalidad y precisión fonética de TTS finlandés con control de estilo.
- Docencia y demostraciones de TTS emocional: ilustrar en un aula o charla la diferencia entre estilos Normal y Ama con los ficheros de muestra incluidos en el repositorio.
- Comparación de arquitecturas VITS frente a RVC: el repositorio incluye ambos tipos de modelo y muestras de Chatterbox con y sin RVC, lo que permite analizar el efecto de la conversión de voz sobre la calidad final.
- Reproducción de experimentos: el método en cinco fases está documentado y los pesos están publicados, lo que permite reentrenar o adaptar el flujo a otros personajes del corpus ITA (Tohoku Itako, Kyushu Sora) para investigación comparativa.

## Benchmarks y rendimiento

La model card describe una evaluación de pronunciación con 60 frases no usadas en entrenamiento, transcritas con Whisper large-v2 y medidas con el porcentaje de error de carácter (CER). Los resultados numéricos completos no están incluidos en la información disponible (la sección "Tulokset" aparece truncada); solo se indica que la actualización del 23 de noviembre de 2026 mejoró la pronunciación en todos los estilos de Zundamon y Shikoku Metan, y que los modelos RVC no cambiaron. No se han publicado resultados de benchmarks estándar (MOS, MCD, WER) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del fichero (144 MB por personaje VITS), la inferencia cabe holgadamente en GPU de consumo y probablemente en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño del modelo; no se detalla la GPU mínima.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS); el repositorio incluye un directorio `runtime/rvc` para los modelos RVC.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Estilos emocionales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finnish-emotion-vits (este) | VITS + RVC | fi (entrenado con ja) | 4 (Normal, Ama, Tsun, Sexy) | SSS multimodal, solo investigación no comercial | Hugging Face, 0 descargas |
| Chatterbox-Finnish | VITS | fi | no documentado | MIT | Base del proyecto; no se detalla su disponibilidad pública |
| VITS finlandés genérico | VITS | fi | sin control de emoción | variable según autor | no disponible |

No se dispone de datos comparativos de rendimiento (CER, MOS) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación, no producto: el propio autor lo declara no terminado y sin garantía.
- Licencia restrictiva: solo uso no comercial de investigación; además hay que cumplir los términos de la base de datos multimodal de SSS LLC, con copyright ©SSS.
- Los ingresos publicitarios de YouTube y los Super Chat de particulares pueden considerarse uso no comercial según las directrices de SSS, pero los vídeos patrocinados son uso de pago; el desarrollador no garantiza ninguna interpretación y SSS no responde a consultas sobre uso gratuito.
- Las grabaciones originales de la base de datos ITA no se incluyen en el repositorio, lo que limita la reproducibilidad completa del entrenamiento.
- Riesgo de errores de pronunciación en finés: es precisamente el problema que el proyecto busca identificar; la evaluación se limita a 60 frases y a la transcripción de Whisper large-v2 como referencia.
- Idiomas: solo finés como salida; el japonés aparece únicamente como fuente de estilos emocionales, no como idioma de síntesis.
- Sin datos publicados de sesgos, alucinación (no aplica en el sentido de texto generado) ni latencia; no hay evidencia de calidad fuera de los estilos y personajes entrenados.
- Los modelos RVC pueden introducir artefactos de conversión de voz no cuantificados en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/Zundanen/finnish-emotion-vits
- Términos de la base de datos multimodal de SSS: https://zunko.jp/multimodal_dev/login.php
- Directrices oficiales de personajes de SSS: https://zunko.jp/guideline.html
- Muestras de audio: https://huggingface.co/Zundanen/finnish-emotion-vits/resolve/main/samples/Zundamon/normal.wav (y rutas análogas para ama, tsun, sexy, Metan y Chatterbox)
