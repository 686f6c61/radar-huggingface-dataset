# shah-bakhsh/BalTTS-Multispeaker

## Resumen

BalTTS-Multispeaker es un adaptador LoRA experimental para síntesis de voz (text-to-speech) en idioma balochi, construido sobre el modelo base Microsoft SpeechT5. Lo desarrolla el usuario shah-bakhsh y se publica como vista previa de investigación (v0.1.1) bajo licencia MIT. El objetivo es adaptar un modelo TTS preentrenado en inglés a la escritura árabe del balochi, un idioma de bajos recursos con escasa representación en herramientas de voz.

La adaptación entrena embeddings de caracteres balochi con preservación explícita de espacios entre palabras, LoRA de atención de rango 16, el postnet acústico y vectores de grupo de voz para dos hablantes pseudónimos. Se entrenó con 8.891 pares de audio-texto (9,74 horas de audio medido) durante 2 épocas y 2.224 actualizaciones del optimizador, seleccionando el checkpoint en el paso 2.100.

Es relevante ahora porque documenta de forma transparente un caso de adaptación fallida: la pérdida mel mejora sustancialmente frente al inicializador, pero las pruebas de inteligibilidad con un proxy ASR no alcanzan un umbral utilizable. El autor lo publica explícitamente para inspección y reproducibilidad, no como voz balochi lista para uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer para habla) + adaptador LoRA |
| Parámetros totales | no disponible (adaptador LoRA r=16 sobre SpeechT5; recuento exacto no publicado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 300 caracteres de texto normalizado; salida de audio acotada a ~15 segundos |
| Tipos de cuantización | no disponible |
| Idiomas soportados | bal (balochi en escritura árabe); latín no validado |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador, vectores de voz); pesos base en formato Torch con cargador restringido weights-only |

## Arquitectura y entrenamiento

El modelo parte de Microsoft SpeechT5, un transformer encoder-decoder que mapea texto a espectrogramas mel y utiliza un vocoder HiFi-GAN para generar la forma de onda. Sobre esa base se aplica un adaptador PEFT con LoRA de rango 16 en las capas de atención, además de módulos de texto y acústicos entrenados (embeddings de caracteres balochi, postnet acústico) y vectores de grupo de voz para dos hablantes.

El conjunto de entrenamiento consta de 8.891 pares, 9,7366 horas de audio medido, con 1.106 pares de validación y 1.138 de test. Se completaron 2 épocas y 2.224 actualizaciones del optimizador; el checkpoint seleccionado es step_0002100. La evaluación se realizó con prompts retenidos dentro de los grupos de voz conocidos (no es evaluación de hablantes no vistos) y no hubo revisión auditiva nativa. El perfil de texto es balochi en escritura árabe; el habla en alfabeto latino queda sin validar.

## Capacidades

- Síntesis de voz a partir de texto balochi en escritura árabe, con dos grupos de voz pseudónimos (voice_01, voice_02).
- Preservación de espacios entre palabras mediante embeddings de caracteres entrenados.
- Generación de audio acotada a aproximadamente 15 segundos por petición.
- Rechazo de tokens desconocidos por parte del cargador (hasta 300 caracteres normalizados).
- No incluye traducción de voz, asistente conversacional ni modelo de pronunciación.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo TTS).
- Capacidad multilingüe limitada al balochi; el latín no está validado.

## Casos de uso

- Investigación en adaptación de TTS a idiomas de bajos recursos: sirve como caso reproducible para estudiar por qué una mejora de pérdida mel no se traduce en inteligibilidad, comparando el checkpoint entrenado con el inicializador.
- Análisis de fallos de alineación texto-audio: el paquete incluye evaluation.json, training.json y verification.json para auditar el pipeline completo.
- Reproducción de experimentos PEFT sobre SpeechT5: el adaptador y el script inference.py permiten replicar la carga y la generación acotada en CPU.
- Estudio de evaluación con proxy ASR: los ratios CER/WER publicados permiten comparar metodologías de validación cuando no hay oyentes nativos.
- Docencia sobre limitaciones de métricas automáticas en TTS: ilustra cómo un proxy como Whisper-small puede infravalorar incluso audio natural de referencia.
- Base para futuros trabajos de voz balochi: el tokenizador y los embeddings de caracteres pueden reutilizarse en reentrenamientos con más datos o más épocas.

## Benchmarks y rendimiento

| Prueba (test retenido completo) | Mel loss (menor es mejor) |
|---|---:|
| Checkpoint entrenado | 0,668282 |
| Inicializador: SpeechT5 sin adaptar con la misma inicialización de caracteres | 5,027625 |

| Entrada al proxy ASR (Whisper-small sin adaptar) | Ratio CER | Ratio WER |
|---|---:|---:|
| Habla generada | 1,796848 | 1,865079 |
| Habla natural de referencia | 1,288967 | 1,706349 |

Los ratios son recuentos de error divididos por recuentos de referencia y pueden superar 1 por inserciones. 16 de 16 formas de onda generadas pasaron el filtro de finitud y longitud; 3 alcanzaron el tope de generación. No hay MOS nativo ni verificación de consistencia de hablante.

## Requisitos de hardware

- Inferencia probada en servidor Linux con CPU (cuatro hilos), Torch 2.14.1+cu126, Transformers 5.20.2 y PEFT 0.21.2.
- VRAM estimada: no disponible; el adaptador es pequeño, pero los pesos base de SpeechT5 y el vocoder HiFi-GAN deben descargarse aparte y requieren RAM y disco suficientes.
- GPU recomendadas: no disponible; el autor solo documenta ejecución en CPU.
- Cabe en GPU de consumo: no verificado; no hay datos publicados.
- Opciones de despliegue: carga mediante PEFT y el script inference.py incluido; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este pipeline TTS).
- Latencia y throughput: no disponibles; el autor advierte que la inferencia en CPU puede ser lenta y depende de la máquina.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| BalTTS-Multispeaker | SpeechT5 + LoRA r=16 | no disponible | 300 caracteres / ~15 s audio | MIT | Vista previa de investigación; inteligibilidad no establecida |
| Microsoft SpeechT5 (base) | SpeechT5 | no disponible en la información | no disponible | MIT (según el modelo base) | Modelo preentrenado en inglés; no adaptado a balochi |
| Alternativas TTS multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las pruebas de inteligibilidad del habla generada fallaron; el checkpoint no establece una voz balochi utilizable.
- La mejora de pérdida mel (0,668 frente a 5,028 del inicializador) no implica habla inteligible.
- El proxy ASR (Whisper-small sin adaptar) no es una puntuación de escucha nativa y también falla con algunas grabaciones naturales.
- No hay MOS nativo ni verificación de consistencia de hablante; los grupos de voz no son identidades verificadas.
- La evaluación no cubre hablantes no vistos; los prompts retenidos pertenecen a grupos de voz conocidos.
- Un prompt de test contiene un carácter desconocido; el cargador rechaza tokens desconocidos.
- El habla en alfabeto latino no está validada.
- Salida acotada a ~15 segundos y entrada a 300 caracteres, lo que limita usos de producción.
- Riesgo de alucinación acústica y artefactos no cuantificados; no apto para voz asistencial fiable, identidad de voz ni despliegue en producción.
- Licencia MIT permite uso comercial, pero el estado experimental y la falta de validación desaconsejan ese uso.
- No se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/shah-bakhsh/BalTTS-Multispeaker
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
