# super-libre/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF es una conversión a formato GGUF de Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, un modelo de síntesis de voz (text-to-speech) desarrollado por el equipo Qwen de Alibaba Cloud. La conversión la realiza el usuario super-libre y no está afiliada al equipo original. El modelo base emplea una arquitectura de tipo talker (modelo de texto) acoplada a un predictor de códigos y un decodificador de códec (code2wav) que opera a 12 Hz, con 1.733.157.888 parámetros totales.

La variante CustomVoice dispone de nueve voces integradas (serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan) que se seleccionan mediante tokens de hablante y una instrucción opcional. La relevancia de esta conversión radica en que permite ejecutar el modelo con llama.cpp (herramienta `llama-tts`) en hardware modesto, algo imposible con los pesos originales en BF16.

El repositorio ocupa 2,8 GB e incluye dos ficheros GGUF: el talker cuantizado en Q4_K_M (1.035.971.520 bytes) y un `mmproj` en BF16 (676.507.680 bytes) con el predictor de códigos y el decodificador de códec. Ambos son necesarios para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker (modelo de texto tipo transformer) + code predictor + codec decoder (code2wav), TTS a 12 Hz |
| Parametros totales | 1.733.157.888 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (talker); mmproj en BF16 (con capas F16/F32 forzadas en conv kernels y ffn_down del code predictor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalle de la cuantizacion del talker: 169 tensores Q4_K, 113 F32 y 29 Q6_K. Q4_K se aplica a las matrices y a `token_embd` (tabla de texto con `text_projection` plegada por el conversor, seguida de la tabla del códec con 155.008 filas); Q6_K se aplica a `attn_v`, `ffn_down` en las capas seleccionadas por `use_more_bits` de llama.cpp y a `output` (cabeza del códec); F32 se usa en las normas. El `mmproj` contiene 171 tensores F32, 102 BF16 y 29 F16.

## Arquitectura y entrenamiento

El modelo es un sistema de síntesis de voz que combina un talker (modelo de texto) con un predictor de códigos y un decodificador de códec que produce audio a 12 Hz. La variante CustomVoice no incluye speaker encoder (a diferencia de otras variantes como VoiceDesign), por lo que la identidad de voz se controla mediante tokens de hablante presentes en el vocabulario (por ejemplo, `<|spk_vivian|>`), con los identificadores de códec desplazados respecto al vocabulario de texto.

La conversión a GGUF se realizó con llama.cpp en el commit `b8d32bd`, aplicando un parche a `conversion/qwen3tts.py` para escribir únicamente el lado de generación (code predictor + codec decoder) en checkpoints sin speaker encoder. La cuantizacion Q4_K_M se aplicó con `llama-quantize` sin overrides ni importance matrix; se probó una versión con imatrix derivada de texto genérico y se descartó porque empeoraba el habla (mayor word error rate y frases corruptas), dado que el talker procesa texto y tokens de habla de forma conjunta. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés (verificado en las pruebas del autor).
- Selección entre nueve voces integradas: serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan.
- Control de estilo mediante instrucción opcional junto con la elección de hablante.
- Generación de audio en formato WAV mediante `llama-tts`.
- Inferencia en CPU (verificada) y con el `mmproj` en GPU.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Narración de contenido en local: generar locuciones en inglés con una de las nueve voces integradas usando `llama-tts` en CPU, sin depender de servicios en la nube, gracias a que el talker Q4_K_M ocupa aproximadamente 1 GB.
- Prototipado de asistentes de voz: integrar el modelo en un pipeline que convierta texto en audio para pruebas de experiencia de usuario, seleccionando el token de hablante adecuado para cada personaje o rol.
- Generación de audiolibros o podcasts con múltiples voces: alternar entre los nueve hablantes para diferenciar narrador y personajes en una misma producción.
- Sistemas de accesibilidad: convertir texto a voz en aplicaciones de lectura para personas con discapacidad visual, ejecutando el modelo en hardware consumer sin GPU dedicada.
- Pruebas de calidad de TTS en investigación: comparar el word error rate del audio generado (transcrito con faster-whisper large-v3-turbo o Qwen3-ASR-1.7B) frente a los pesos originales, como hizo el autor de la conversión.
- Integración en aplicaciones de escritorio o embebidas: desplegar el modelo con llama.cpp en entornos sin acceso a frameworks de deep learning pesados, gracias al formato GGUF y a la licencia Apache 2.0.
- Evaluación de cuantizacion: usar los ficheros como referencia para estudiar el impacto de Q4_K_M frente a BF16 en modelos TTS, dado que el autor documenta tensor a tensor el esquema de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor documenta dos comprobaciones cualitativas: (1) `llama-tts` en CPU con una frase en inglés produjo una transcripción palabra por palabra exacta con Qwen3-ASR-1.7B; (2) un runtime separado con los bloques del talker en CPU y el `mmproj` en GPU generó 30 frases en inglés cuyo word error rate con faster-whisper large-v3-turbo coincidió con el de los pesos originales dentro del margen de ruido, y la voz coincidió por similitud de speaker embedding.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el talker Q4_K_M y unos 0,7 GB para el `mmproj` BF16; en total alrededor de 1,7-2 GB de memoria.
- GPU recomendadas: no se especifican; el autor verificó ejecución en CPU para el talker y GPU para el `mmproj`. Cualquier GPU consumer con 2-4 GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4 GB o más (no verificado por el autor en modelos concretos).
- Opciones de despliegue: llama.cpp (`llama-tts`), con el talker y el `mmproj` como dos ficheros obligatorios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF (este) | 1.733.157.888 | no disponible | WER equivalente al original en 30 frases (autor) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (original) | 1.733.157.888 | no disponible | referencia | Apache 2.0 | pesos originales en Hugging Face |
| ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF | no disponible | no disponible | no disponible | Apache 2.0 (según modelo base) | GGUF en Hugging Face |

La diferencia principal frente al original es el formato (GGUF frente a pesos HF) y la cuantizacion Q4_K_M; frente a la variante Base de ggml-org, la CustomVoice añade nueve voces integradas y control por instrucción.

## Limitaciones y advertencias

- La conversión no está hecha ni respaldada por el equipo Qwen; posibles errores de conversión no son responsabilidad del autor original.
- En el commit de llama.cpp usado, `llama-tts` no ofrece opción para seleccionar uno de los hablantes integrados; sin inserción manual de tokens de hablante, el modelo elige una voz propia.
- El modelo no incluye speaker encoder, por lo que no puede clonar voces arbitrarias; solo dispone de las nueve voces integradas.
- La cuantizacion con importance matrix empeoró la calidad del habla en las pruebas del autor; no se recomienda regenerar con imatrix de texto genérico.
- Solo se ha verificado inglés en las comprobaciones del autor; el soporte de otros idiomas no está documentado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el fichero LICENSE (Copyright 2026 Alibaba Cloud) y documentar los cambios (conversión y cuantizacion).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente sin validación comunitaria amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/super-libre/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Conversión de referencia Base GGUF: https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Repositorio Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Licencia: https://github.com/QwenLM/Qwen3-TTS/blob/main/LICENSE
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b8d32bd4fb5af838843a6616776b9a44dc3ac0b3
