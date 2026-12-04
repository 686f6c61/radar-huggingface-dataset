# openlimi/IndexTTS-2.5-Uzbek-TTS

## Resumen

IndexTTS-2.5 Uzbek TTS es un adaptador LoRA de síntesis de voz (text-to-speech) entrenado específicamente para el idioma uzbeko sobre el modelo base IndexTTS-2.5 del equipo IndexTeam. Lo publica el usuario openlimi y resuelve la falta de cobertura de voces neuronales de calidad en uzbeko dentro de un sistema TTS moderno que ya ofrece clonación de voz zero-shot y control emocional. El resultado es un modelo que toma un audio de referencia corto y genera habla en uzbeko imitando el timbre de esa referencia, con control explícito de ocho emociones.

El modelo se distribuye como un adaptador LoRA (rank 32, alpha 64) entrenado durante 3000 pasos sobre el checkpoint base, más los checkpoints completos de entrenamiento para su exportación. No es un modelo autónomo: requiere descargar el IndexTTS-2.5 original y fusionar el adaptador mediante el script de exportación del repositorio de fine-tuning. El repositorio ocupa 4,4 GB e incluye los pesos del adaptador en safetensors y los checkpoints en formato PyTorch.

Es relevante ahora porque el uzbeko es un idioma de bajos recursos en el ecosistema TTS y este adaptador demuestra que un fine-tuning LoRA ligero sobre un modelo base multilingüe puede dotar de voz clonable y emocional a un idioma con pocos recursos, con un requisito de hardware modesto (unos 6 GB de VRAM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre IndexTTS-2.5 (modelo TTS neuronal con clonación de voz y control emocional); arquitectura interna del base no detallada en la información disponible |
| Parametros totales | No disponible (el adaptador LoRA rank 32 / alpha 64; el tamaño del modelo base no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el texto largo se segmenta en fragmentos) |
| Tipos de cuantizacion | No disponible; el entrenamiento e inferencia usan bf16/fp16 |
| Idiomas soportados | Uzbeko (uz) |
| Licencia | bilibili-model-license (Bilibili Model Use License Agreement) |
| Formato de pesos | safetensors (adaptador), .pt (checkpoints de entrenamiento), .pth (tras exportación) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning por LoRA del modelo base IndexTTS-2.5, que aporta la arquitectura TTS subyacente, la clonación de voz zero-shot y el módulo de emoción. El adaptador se entrena con rango 32 y alpha 64, durante 3000 pasos, con learning rate 1e-4, acumulación de gradiente 32 y precisión fp16. Se conserva la red de emoción del modelo base (opción `preserve_emotion`), de modo que el control emocional de ocho dimensiones sigue operativo tras el fine-tuning.

El entrenamiento se realizó sobre texto en uzbeko normalizado y en minúsculas, con un normalizador específico para ese idioma; el repositorio incluye los ficheros `text_rows.json` y `text_token_counts_uz.json` con información de los tokens de texto uzbeko. El proceso de uso requiere exportar el checkpoint `step3000.pt` a un fichero `gpt.pth` mediante el script `export.py` del repositorio de fine-tuning y sustituirlo en el directorio de checkpoints del modelo base.

## Capacidades

- Síntesis de voz en uzbeko a partir de texto.
- Clonación de voz zero-shot: basta un audio de referencia corto para imitar el timbre.
- Control emocional con un vector de ocho dimensiones (`emo_vector`): feliz, enfadado, triste, asustado, asqueado, melancólico, sorprendido y tranquilo, con intensidad ajustable por valor.
- Control de velocidad mediante `duration_factor` en el rango 0,5 a 2,0.
- Generación de habla con prosodia derivada del audio de referencia.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje, es un modelo TTS).

## Casos de uso

- Audiolibros y narración en uzbeko: el modelo sintetiza texto largo por fragmentos con una voz de referencia consistente y permite ajustar la emoción por tramos para dar variedad narrativa.
- Doblaje y localización de contenido al uzbeko: con un audio de referencia del hablante original se puede generar una pista de voz clonada en uzbeko, útil para vídeos y cursos.
- Asistentes de voz y atención al cliente en uzbeko: integrado en un pipeline de diálogo, genera respuestas habladas con el timbre de la marca y control de tono (tranquilo, alegre) según el contexto.
- Accesibilidad y lectura de textos: conversión de documentos y noticias a voz para usuarios con discapacidad visual, con velocidad ajustable mediante `duration_factor`.
- Contenido para redes y formación: generación de locuciones en uzbeko con emoción marcada (sorpresa, entusiasmo) para material promocional o educativo.
- Prototipado de voces personalizadas: creación de voces sintéticas para personajes o demos con un único audio de referencia, gracias a la clonación zero-shot.
- Investigación en TTS de bajos recursos: base reproducible para experimentos de fine-tuning LoRA en uzbeko y otros idiomas de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB según la model card.
- GPU recomendadas: cualquier NVIDIA con al menos 6 GB de VRAM; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo con 6 GB o más de VRAM (por ejemplo, gama media de NVIDIA); no se confirma compatibilidad con modelos concretos.
- Opciones de despliegue: el repositorio oficial de index-tts (index-tts-2.5) con `uv`, más el repositorio de fine-tuning `oberkayb/index-tts-2.5-ft` para exportar el checkpoint. No se documentan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de rendimiento ni modelos comparables de TTS en uzbeko con los que contrastar parámetros, contexto o calidad.

## Limitaciones y advertencias

- Puede haber errores de pronunciación en algunas palabras del uzbeko.
- Los textos largos se dividen en fragmentos y puede producirse una discontinuidad de entonación entre ellos.
- La calidad del resultado depende de la calidad del audio de referencia.
- El texto de entrenamiento se normalizó a minúsculas con un normalizador específico; se recomienda escribir números y abreviaturas con palabras.
- Licencia bilibili-model-license: es necesario revisar sus términos antes de cualquier uso comercial; el titular original no respalda ni garantiza las modificaciones de este trabajo derivado.
- Riesgo de uso indebido de la clonación de voz: solo debe clonarse la voz de una persona con su consentimiento; se prohíbe su uso para engaño, fraude o suplantación.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo TTS, el riesgo principal es de pronunciación y prosodia, no de contenido factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openlimi/IndexTTS-2.5-Uzbek-TTS
- Modelo base: https://huggingface.co/IndexTeam/IndexTTS-2.5
- Repositorio oficial de index-tts: https://github.com/index-tts/index-tts
- Repositorio de fine-tuning: https://github.com/oberkayb/index-tts-2.5-ft
- Informe técnico (arXiv): https://arxiv.org/abs/2601.03888
