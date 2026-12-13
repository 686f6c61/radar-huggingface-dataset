# Zundanen/finnish-normal-vits

## Resumen

finnish-normal-vits es un par de modelos de síntesis de voz (text-to-speech) en finés publicados por el desarrollador independiente Zundanen bajo el identificador Zundanen/finnish-normal-vits. Se trata de dos voces basadas en la arquitectura VITS que reproducen los personajes Zundamon y Shikoku Metan, propiedad de la empresa japonesa SSS LLC. El modelo se distribuye como publicación de investigación, no como producto final, y su objetivo declarado es identificar y compartir problemas de pronunciación del finés.

La particularidad del entrenamiento es que no se emplearon grabaciones en japonés: un modelo Chatterbox-Finnish leyó frases en finés y la voz resultante se transformó a la voz de cada personaje mediante RVC (Retrieval-based Voice Conversion). El resultado son dos checkpoints de aproximadamente 68 MB cada uno, en formato PyTorch (.pt), con la misma estructura que el modelo Chatterbox de Zundanen. Solo se publica el estilo "Normal"; los estilos emocionales (Ama, Tsun, Sexy) están en un repositorio separado.

Es relevante ahora porque documenta de forma explícita las dificultades de la síntesis TTS en finés (grupos consonánticos como t/n y diptongos vocálicos como öä) mediante muestras comparativas por etapa de entrenamiento, y porque su licencia restringe el uso a investigación no comercial bajo los términos de la base de datos multimodal de SSS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end) con conversión de voz RVC en el pipeline de datos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finés (fi) |
| Licencia | sss-multimodal-database-terms (other); solo investigación no comercial |
| Formato de pesos | PyTorch (.pt), dos checkpoints de 68 MB cada uno |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |
| Voces incluidas | Zundamon, Shikoku Metan |
| Estilos | Normal (únicamente) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema TTS end-to-end que combina un encoder de texto, un prior normalizing flow, un decoder generativo y un discriminador adversarial en el entrenamiento. Los checkpoints publicados (Zundamon.pt y Metan.pt) tienen el mismo formato que el modelo Chatterbox de Zundanen, lo que facilita su integración en el mismo stack de inferencia.

El pipeline de datos es el elemento diferencial: no se usaron grabaciones en japonés. En su lugar, el modelo Chatterbox-Finnish, que incluye una referencia de voz en finés, leyó las frases de entrenamiento en finés; después, RVC convirtió esa voz sintética a la voz de cada personaje usando los mismos modelos RVC que el repositorio finnish-emotion-vits. La model card describe tres etapas de entrenamiento (base, ajuste de grupos t/n y ajuste de diptongos vocálicos) y publica muestras de audio para cada etapa y personaje. No se especifican el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO, por lo que esos datos figuran como no disponibles.

## Capacidades

- Síntesis de voz en finés a partir de texto, con dos timbres de personaje (Zundamon y Shikoku Metan).
- Estilo "Normal" únicamente; los estilos emocionales están en otro repositorio.
- Pronunciación orientada a la investigación: las muestras documentan la evolución en grupos consonánticos t/n y en diptongos vocálicos (por ejemplo, öä).
- Salida de audio WAV en las muestras; el checkpoint puede generar audio con parámetros de ruido y semilla configurables (las muestras usan Noise 0.4, Seed 0).
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Sin capacidades multilingües: solo finés.
- Sin visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Investigación sobre pronunciación del finés: comparar las muestras base, t/n y diptongos vocálicos para identificar qué fonemas fallan y en qué etapa de entrenamiento se corrigieron.
- Evaluación de pipelines TTS sintéticos: usar Chatterbox-Finnish como generador de referencia y RVC como convertidor de timbre para estudiar la pérdida de calidad en cada paso.
- Docencia de fonética finlandesa: generar pares mínimos con los dos timbres para ilustrar grupos consonánticos y diptongos en el aula.
- Reproducción de experimentos de conversión de voz: servir como caso de estudio de RVC aplicado a voces de personaje con licencia restringida.
- Creación de contenido no comercial: vídeos de YouTube de particulares con ingresos publicitarios, según la interpretación de la model card sobre uso no comercial (sin garantía del desarrollador).
- Desarrollo de herramientas de accesibilidad en finés para entornos de investigación: prototipos de lectura de texto con voces de personaje, siempre dentro del marco no comercial.
- Comparación de arquitecturas TTS: contrastar VITS frente a otros sistemas en finés con el mismo conjunto de frases de prueba (Tatoeba).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye muestras de audio cualitativas por etapa de entrenamiento y personaje, sin métricas objetivas como MOS, WER o similitud de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints de 68 MB son ligeros y compatibles con GPU de consumo, pero no se publican cifras.
- GPU recomendadas: no disponibles; por el tamaño del checkpoint, cualquier GPU con soporte PyTorch debería ser suficiente.
- Cabida en GPU de consumo: previsiblemente sí en RTX 3060, RTX 4060 o superiores, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: inferencia en PyTorch con el mismo stack que el modelo Chatterbox de Zundanen; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| finnish-normal-vits | VITS + RVC en datos | fi | SSS multimodal database terms (no comercial) | Hugging Face, 0 descargas |
| finnish-emotion-vits (Zundanen) | VITS + RVC en datos | fi | SSS multimodal database terms | Hugging Face, mismo autor |
| Chatterbox-Finnish | Chatterbox | fi | no disponible en la información | Referencia usada en el pipeline |
| Otros TTS en finés | no disponible | fi | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Publicación de investigación, no producto final: el autor la describe explícitamente como un trabajo para identificar problemas de pronunciación.
- Solo estilo Normal; los estilos emocionales están en otro repositorio.
- Entrenamiento sin grabaciones en japonés y con voz sintética intermedia (Chatterbox-Finnish + RVC), lo que puede introducir artefactos y pérdida de naturalidad.
- Licencia restrictiva: solo investigación no comercial; el uso comercial requiere revisar los términos de SSS y las guías oficiales de personajes.
- Los personajes Zundamon y Shikoku Metan son propiedad de SSS LLC (©SSS); el uso de las voces está sujeto a sus guías.
- No se garantiza que los ingresos publicitarios de YouTube de particulares se consideren uso no comercial; el desarrollador no ofrece garantías.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de pronunciación incorrecta en fonemas no cubiertos por el entrenamiento.
- Sin datos publicados sobre sesgos, latencia, throughput o calidad objetiva.
- Idioma único (finés); no apto para otros idiomas sin reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Zundanen/finnish-normal-vits
- Repositorio de estilos emocionales: https://huggingface.co/Zundanen/finnish-emotion-vits
- Términos de la base de datos multimodal de SSS: https://zunko.jp/multimodal_dev/login.php
- Guías oficiales de personajes de SSS: https://zunko.jp/guideline.html
