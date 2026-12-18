# super-libre/Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF es una conversión a formato GGUF del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice de Alibaba (Qwen), publicada por el usuario super-libre. Se trata de un modelo text-to-speech de 602.341.376 parámetros que genera audio a partir de texto en una variante "CustomVoice" con nueve voces integradas (serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan), seleccionables mediante tokens de hablante y una instrucción opcional.

La relevancia de esta ficha radica en que permite ejecutar un TTS de Qwen en llama.cpp, sin necesidad de GPU de gran tamaño ni de infraestructura propietaria, gracias a una cuantización Q4_K_M del componente "talker" y a un archivo mmproj en BF16 que contiene el predictor de códigos y el decodificador de códec (code2wav). El paquete completo ocupa 1,3 GB en el repositorio y se distribuye bajo licencia Apache 2.0.

La conversión no está afiliada al equipo de Qwen y fue realizada con llama.cpp en el commit b8d32bd, incorporando un parche local al script de conversión para checkpoints sin speaker encoder. La información disponible no especifica el número de idiomas soportados ni datos de entrenamiento del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz (text-to-speech) con componente talker (modelo de texto) y mmproj (predictor de códigos + decodificador de códec code2wav); arquitectura interna no detallada |
| Parámetros totales | 602.341.376 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M para el talker (169 tensores Q4_K, 29 Q6_K, 113 F32); mmproj en BF16/F16/F32 |
| Idiomas soportados | No disponible (el ejemplo de uso emplea `--tts-lang english`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: talker y mmproj) |

## Arquitectura y entrenamiento

El modelo se compone de dos artefactos GGUF que deben cargarse conjuntamente: un archivo "talker" que contiene el modelo de texto y un archivo `mmproj` que contiene el predictor de códigos y el decodificador de códec (code2wav). El talker cuantizado a Q4_K_M ocupa 361.028.704 bytes y el mmproj en BF16 ocupa 603.103.328 bytes. La cuantización del talker sigue el esquema estándar de `llama-quantize` con Q4_K_M: Q4_K para las matrices y para `token_embd` (con `text_projection` plegado por el conversor, seguido de la tabla de códec de 155.008 filas), Q6_K para `attn_v`, `ffn_down` (según `use_more_bits`) y `output` (cabeza de códec), y F32 para las normas. El mmproj se mantiene en precisión completa (170 tensores F32, 101 BF16, 29 F16), forzando F16 o F32 en kernels de convolución y en `ffn_down` del predictor de códigos.

La conversión se realizó con llama.cpp master en el commit b8d32bd, aplicando un parche a `conversion/qwen3tts.py` para escribir únicamente el lado de generación (predictor de códigos + decodificador de códec) en checkpoints sin speaker encoder, como CustomVoice y VoiceDesign. Se probó una versión con importance matrix (imatrix) que fue descartada porque, al leer el talker texto y tokens de habla conjuntamente, empeoraba el habla (mayor tasa de error de palabra y frases corruptas). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con salida en audio WAV.
- Nueve voces integradas: serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan, seleccionables mediante tokens de hablante en el vocabulario (`<|spk_vivian|>` y similares, con ids de códec desplazados respecto al vocabulario de texto).
- Control opcional mediante instrucción adicional junto a la elección de hablante.
- Generación a 12 Hz (según el nombre del modelo).
- Ejecución en CPU mediante `llama-tts` de llama.cpp, con la posibilidad de cargar el mmproj en GPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Narración de contenidos en local: generar audio a partir de artículos o guiones usando `llama-tts` en CPU, sin depender de servicios en la nube, gracias al tamaño reducido del talker cuantizado (361 MB).
- Asistentes de voz embebidos en aplicaciones de escritorio: integrar el modelo en un runtime que inserte los tokens de hablante en el prompt para seleccionar una de las nueve voces y producir respuestas habladas en tiempo de ejecución local.
- Prototipado de interfaces conversacionales: usar las voces integradas para probar distintos perfiles de hablante en un asistente antes de decidir una voz definitiva, sin entrenar un modelo de voz propio.
- Generación de audiolibros o material accesible: convertir texto largo a audio con una voz consistente, aprovechando la naturaleza offline del despliegue en llama.cpp.
- Pruebas de calidad de ASR: generar frases de referencia con el modelo y transcribirlas con sistemas como Qwen3-ASR-1.7B o faster-whisper para evaluar pipelines de reconocimiento de voz, tal como se hizo en las comprobaciones del autor.
- Integración en pipelines de CI/CD de audio: automatizar la generación de clips de prueba con texto fijo y voz determinada para validar cambios en aplicaciones de voz sin coste de API.
- Investigación sobre cuantización de modelos TTS: comparar el rendimiento del Q4_K_M frente a los pesos originales en términos de tasa de error de palabra y similitud de embedding de hablante, como reporta el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente comprobaciones cualitativas y comparativas: con `llama-tts` en CPU y una frase en inglés, Qwen3-ASR-1.7B transcribió la salida palabra por palabra; en un runtime separado que carga estos archivos (bloques del talker tal cual, mmproj en GPU) se generaron 30 frases en inglés cuya tasa de error de palabra con faster-whisper large-v3-turbo coincidió con la de los pesos originales dentro del margen de ruido, y la voz coincidió por similitud de embedding de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: el talker Q4_K_M ocupa 361 MB y el mmproj BF16 603 MB; el total de pesos ronda 1 GB, por lo que la inferencia cabe en CPU o en GPU de gama baja.
- GPU recomendadas: no se especifican; el autor probó `llama-tts` en CPU y un runtime separado con el mmproj en GPU.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos (aproximadamente 1 GB en disco); no se detallan modelos concretos de GPU.
- Opciones de despliegue: llama.cpp (`llama-tts` con `-m` para el talker y `--mmproj` para el archivo mmproj); también es posible un runtime propio que cargue los bloques del talker y el mmproj.
- Latencia y throughput estimados: no disponibles. El autor indica que `llama-tts` en este commit no tiene opción para seleccionar uno de los hablantes integrados; sin inserción de tokens de hablante, el modelo habla con una voz elegida por él mismo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF (este) | 602.341.376 | No disponible | WER comparable a los pesos originales según el autor | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (original) | No disponible en la información | No disponible | Referencia de comparación | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen3-TTS-12Hz-1.7B-Base-GGUF (ggml-org) | No disponible en la información | No disponible | No disponible | No disponible en la información | GGUF en Hugging Face |
| mradermacher 0.6B Base i1-Q4_K_M | No disponible en la información | No disponible | No disponible | No disponible en la información | GGUF en Hugging Face |

La información proporcionada solo permite comparar el tamaño y el esquema de cuantización con la variante 1.7B Base de ggml-org y con la cuantización i1-Q4_K_M de mradermacher, cuya colocación de tensores coincide tensor a tensor con la de este talker.

## Limitaciones y advertencias

- La conversión no está hecha ni afiliada por el equipo de Qwen; es una conversión de terceros de los pesos originales.
- `llama-tts` en el commit b8d32bd no ofrece opción para elegir uno de los hablantes integrados; sin un runtime que inserte los tokens de hablante, la voz resultante es la que el modelo elija.
- La versión con importance matrix fue descartada por empeorar el habla (mayor WER y frases corruptas), por lo que no se recomienda reproducir ese esquema con datos genéricos de texto.
- Los archivos GGUF actuales escriben las formas de tensor con las 4 dimensiones (con unos finales); el lector debe descartarlas.
- No se dispone de información sobre sesgos, idiomas soportados más allá del ejemplo en inglés, longitud de contexto ni riesgos de alucinación específicos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el archivo LICENSE se copió de QwenLM/Qwen3-TTS (Copyright 2026 Alibaba Cloud) y los cambios respecto al original son la conversión a GGUF y la cuantización.
- No se documentan restricciones de uso comercial adicionales en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/super-libre/Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio de referencia ggml-org: https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Repositorio QwenLM/Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Licencia: https://github.com/QwenLM/Qwen3-TTS/blob/main/LICENSE
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b8d32bd4fb5af838843a6616776b9a44dc3ac0b3
