# saostad/cohere-transcribe-2.0-nano-fa

## Resumen

`saostad/cohere-transcribe-2.0-nano-fa` es un ajuste fino para reconocimiento automático del habla (ASR) en persa (farsi) sobre el modelo base `CohereLabs/cohere-transcribe-2.0-nano`. Lo desarrolla el usuario de Hugging Face saostad y resuelve un problema concreto: proporcionar transcripción de audio en persa con calidad competitiva usando una arquitectura compacta de unos 456 millones de parámetros, publicada bajo licencia Apache 2.0. El modelo base combina un encoder FastConformer con un decoder Transformer, una arquitectura habitual en ASR moderno que equilibra precisión y coste computacional.

La relevancia del modelo está en su tamaño reducido (455.985.527 parámetros reales según safetensors) y en su enfoque de entrenamiento: 234,6 horas de audio persa procedente de cinco corpus distintos, con aumentación de velocidad, volumen y ruido, y con eliminación de las frases de validación y test del conjunto de entrenamiento. Esto lo hace apto para despliegue en hardware modesto, incluyendo GPU de consumo, algo poco común en sistemas ASR de calidad para idiomas de recursos medios como el persa.

El modelo se distribuye en formatos safetensors y ONNX, es compatible con la librería transformers y con endpoints, y soporta tanto el prompt de idioma explícito (`language="fa"`) como el modo automático (`language=None`), lo que permite el troceado automático de audio largo sin configuración adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decoder Transformer (familia cohere_asr_v2) |
| Parametros totales | 455.985.527 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por ventanas; troceado automático en clips de 30 s con `language=None`) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; el tag indica `base_model:quantized`) |
| Idiomas soportados | Persa (farsi, `fa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `CohereLabs/cohere-transcribe-2.0-nano`, que emplea un encoder FastConformer seguido de un decoder Transformer. Esta combinación es típica en ASR neuronal: el encoder convolucional con atención por bloques extrae representaciones acústicas eficientes y el decoder autorregresivo genera la secuencia de tokens de texto. El tokenizador original se conserva sin redimensionar embeddings: el vocabulario ya incluye el token `<|fa|>` preasignado y un mecanismo de fallback de bytes UTF-8, lo que simplifica el ajuste fino y evita romper la correspondencia entre tokens y pesos.

El entrenamiento utilizó 234,6 horas de audio persa de cinco fuentes: Neyshekar (86,1 h, CC0-1.0), Mana-TTS (70,0 h, CC0-1.0, un único hablante leyendo artículos de revista), Common Voice 26 Persian Clean (42,2 h), Common Voice 22 (24,4 h de frases nuevas, de las cuales 10,9 h no validadas por la comunidad) y FLEURS `fa_ir` train (11,9 h, CC-BY-4.0, con ortografía normalizada). Se aplicó aumentación de velocidad, volumen y ruido, se repararon palabras pegadas de Common Voice (por ejemplo, `نرمافزار` a `نرم‌افزار`) y se eliminaron del entrenamiento todas las frases de validación y test. El modelo se entrenó con doble prompt: `language=None` (`<|unklang|>`) y `language="fa"` (`<|fa|>`).

## Capacidades

- Reconocimiento automático del habla en persa (farsi) con salida de texto.
- Transcripción de audio corto y, mediante troceado automático con `language=None`, de audio de duración superior a 30 segundos.
- Soporte de doble prompt de idioma: modo explícito (`language="fa"`) y modo automático (`language=None`).
- Inferencia estándar con transformers, sin necesidad de redimensionar embeddings ni adaptar el tokenizador.
- Exportación a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, agentes, visión, audio de entrada más allá de la transcripción ni generación de texto libre: es un modelo especializado exclusivamente en ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en persa: el modelo convierte audio multi-hablante en texto con un WER declarado del 5,2 % en frases no vistas de Neyshekar, adecuado para actas y resúmenes posteriores.
- Subtitulado automático de vídeo en persa: con clips de hasta 30 segundos y troceado automático, se puede integrar en pipelines de generación de subtítulos para plataformas de contenido.
- Atención al cliente por voz: transcripción de llamadas en centros de soporte en farsi para análisis de calidad, búsqueda en grabaciones y cumplimiento normativo.
- Dictado y accesibilidad: aplicaciones de escritura por voz para usuarios persa-hablantes, ejecutables en GPU de consumo gracias al tamaño reducido del modelo.
- Investigación lingüística y corpus: generación de transcripciones a escala de grabaciones de campo o archivos orales en persa para análisis posteriores.
- Despliegue en el borde (edge): la variante ONNX y los 456 M de parámetros permiten inferencia en servidores modestos o dispositivos con aceleración, sin depender de APIs externas.
- Evaluación comparativa de ASR en persa: sirve como referencia reproducible con métricas publicadas en cuatro conjuntos de test distintos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). Todas las transcripciones se hicieron con `language=None` y decodificación greedy; se excluyeron clips de más de 30 s o que fallaban comprobaciones básicas de texto.

| Conjunto de test | Clips | WER version anterior | WER esta version | CER esta version | WER / CER estandar |
|---|---:|---:|---:|---:|---:|
| Neyshekar test, frases nunca vistas en entrenamiento | 777 | 8,5 % | 5,2 % | 1,5 % | 5,49 % / 1,59 % |
| Common Voice 26 Persian Clean test | 341 | 12,5 % | 8,7 % | 1,9 % | 19,50 % / 3,51 % |
| Google FLEURS fa_ir test | 858 | 16,1 % | 8,4 % | 3,5 % | 10,93 % / 4,23 % |
| Common Voice 22 test, solo frases nuevas | 1.239 | 31,9 % | 20,6 % | 7,1 % | 29,82 % / 8,66 % |

Notas del autor: la métrica WER/CER normalizada trata variantes ortográficas como equivalentes (por ejemplo, `میزد` = `می زد`); la métrica estándar solo elimina puntuación y diacríticos. En Neyshekar, el conjunto de test comparte frases con el de entrenamiento entre hablantes distintos: 1.372 de 2.149 clips (64 %) leen una frase presente en entrenamiento. La tabla cuenta solo los 777 clips cuyas frases no se usaron en ninguna versión; sobre los 2.149 clips completos el WER estándar es 6,23 % (8,4 % en la versión anterior).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 1,8 GB solo para pesos (456 M de parámetros); en fp16, unos 0,9 GB; el repo completo ocupa 3,3 GB por incluir safetensors y ONNX.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16, incluyendo RTX 3060, RTX 4060, RTX 4090, T4, A100 y H100; el modelo es holgado en todas ellas.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más; el autor publica un notebook de demo para Google Colab T4.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, endpoints compatibles de Hugging Face; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a ASR).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 456 M de parámetros, se espera inferencia en tiempo real o más rápida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto / audio | Disponibilidad |
|---|---|---|---|---|---|
| saostad/cohere-transcribe-2.0-nano-fa | 456 M | Persa | Apache 2.0 | clips de 30 s con troceado automático | Hugging Face, ONNX |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | Multilingue (segun modelo base) | Apache 2.0 | no disponible | Hugging Face |
| Whisper (variantes small/medium) | 244 M / 769 M | Multilingue, incluye persa | MIT | 30 s por ventana | Hugging Face, múltiples runtimes |

La comparación con Whisper es la más directa por categoría y tamaño, pero no se dispone de resultados de benchmarks de Whisper en persa dentro de la información proporcionada, por lo que no se puede establecer una comparación numérica rigurosa. El modelo base de Cohere sirve como referencia de partida, y el autor documenta la mejora respecto a la versión anterior del ajuste (de 8,5 % a 5,2 % de WER en Neyshekar).

## Limitaciones y advertencias

- Especializado exclusivamente en persa: no transcribe otros idiomas ni realiza tareas de lenguaje general.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El conjunto Neyshekar presenta fuga de frases entre splits (64 % de clips de test comparten frase con entrenamiento); las cifras deben interpretarse con esa cautela.
- El WER estándar en Common Voice 26 empeora respecto a la versión anterior (de 15,75 % a 19,50 %) por diferencias en el tratamiento de espacios y semiespacios; la métrica normalizada es más favorable.
- El rendimiento en Common Voice 22 (29,82 % de WER estándar) indica dificultad con audio de dominio diverso y posiblemente ruidoso.
- Riesgo de alucinación y de errores en nombres propios, términos técnicos y números, habitual en modelos ASR.
- Sesgos potenciales derivados de la composición del corpus: 70 h provienen de un único hablante de Mana-TTS y una parte de Common Voice no está validada por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias diversas (CC0, CC-BY-4.0 de FLEURS, condiciones de Common Voice) que conviene revisar para usos sensibles.
- No se documentan requisitos de atribución específicos más allá de los de la licencia base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saostad/cohere-transcribe-2.0-nano-fa
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Demo interactiva (Space): https://huggingface.co/spaces/saostad/cohere-transcribe-2.0-nano-fa
- Notebook de demo en Colab: https://huggingface.co/saostad/cohere-transcribe-2.0-nano-fa/blob/main/colab_demo.ipynb
- Revisión anterior del modelo: https://huggingface.co/saostad/cohere-transcribe-2.0-nano-fa/tree/042872a0f01b611de90593a021e0aa2e497249f3
- Dataset Neyshekar: https://huggingface.co/datasets/shekar-ai/Neyshekar
- Dataset Mana-TTS: https://huggingface.co/datasets/MahtaFetrat/Mana-TTS
- Dataset Common Voice 26 Persian Clean: https://huggingface.co/datasets/pymmdrza/Common-Voice-Speech-26.0-Persian-Clean
- Dataset Common Voice 22: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC-BY-4.0 (FLEURS): https://creativecommons.org/licenses/by/4.0/
