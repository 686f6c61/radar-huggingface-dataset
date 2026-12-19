# strangelab/Irodori-TTS-v5-PDD2-w384-48k-GGUF

## Resumen

Irodori-TTS-v5-PDD2-w384-48k-GGUF es un paquete GGUF cuantizado en Q4_K del modelo de síntesis de voz japonesa Irodori-TTS-v5-Small-PDD-2step, desarrollado originalmente por dena-ai y empaquetado por strangelab para su uso con la librería speech.cpp. El modelo resuelve la generación local de respuestas habladas cortas en japonés sobre Apple Silicon mediante Metal, con un enfoque orientado a baja latencia: 106 ms de mediana hasta el primer audio y 272 ms hasta completar la frase en un Apple M4.

El paquete conserva únicamente el decodificador rápido w384-48k, lo que reduce el archivo a 878 MB (338 MB menos que el Q4_K original de 1.216 MB) manteniendo salidas PCM idénticas en las 96 peticiones evaluadas. El modelo base tiene 1.220.483.476 parámetros y una arquitectura de dos pasos (PDD-2) con decodificador de audio Semantic-DACVAE-Japanese-32dim-Distilled-Decoder. La licencia es MIT y el idioma soportado es exclusivamente japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos pasos (PDD-2) con decodificador de audio Semantic-DACVAE-Japanese-32dim-Distilled-Decoder |
| Parametros totales | 1.220.483.476 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (archivo principal publicado); el modelo base dispone de Q8_0 |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantización Q4_K de Irodori-TTS-v5-Small-PDD-2step, un sistema de text-to-speech en dos pasos que genera audio a partir de texto japonés con un decodificador de voz destilado (Semantic-DACVAE-Japanese-32dim-Distilled-Decoder). El paquete publicado elimina los decodificadores alternativos y fija el decodificador w384-48k, lo que reduce el tamaño del archivo sin alterar la salida PCM respecto al Q4_K original con ese mismo decodificador seleccionado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco documenta innovaciones técnicas concretas más allá del esquema de dos pasos y el decodificador destilado. El paquete está pensado para ejecutarse con speech.cpp 0.20.0 en macOS arm64 con Metal.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés para respuestas y frases cortas.
- Control de voz mediante etiqueta de texto (`--voice-caption`), por ejemplo para solicitar un tono calmado y brillante, sin necesidad de grabación de referencia.
- Control de semilla (`--seed`) y velocidad (`--speed`) en la generación.
- Ejecución local en Apple Silicon con aceleración Metal.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Anuncios de estación y megafonía: el modelo genera frases cortas en japonés con latencia de 106 ms al primer audio, adecuado para avisos de cambio de tren o andén en tiempo real.
- Asistentes de voz locales en macOS: integrado en una aplicación de escritorio para leer respuestas breves sin enviar texto a servicios en la nube.
- Sistemas de atención en kioscos o terminales: respuestas habladas cortas a consultas frecuentes en japonés, con despliegue en un Mac con Apple Silicon.
- Pruebas de accesibilidad: lectura en voz alta de notificaciones o mensajes breves en aplicaciones para usuarios con discapacidad visual.
- Prototipado de interfaces conversacionales: generación rápida de audio para validar flujos de diálogo antes de pasar a un TTS en producción.
- Demostraciones y evaluación de speech.cpp: el paquete sirve como referencia reproducible para medir latencia y calidad con el decodificador w384-48k en hardware Apple.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre 48 frases cortas de JSUT BASIC5000 con dos semillas cada una, en un Apple M4 con speech.cpp 0.20.0 Metal y tiempos en caliente. La métrica de calidad es un proxy ASR (ediciones de kana frente a 2.736 caracteres de referencia en 96 peticiones).

| Configuracion | Tamano | Primer audio (ms) | Fin (ms) | Ediciones de kana |
|---|---:|---:|---:|---:|
| Este paquete PDD2 Q4_K w384 | 878 MB | 106,11 | 272,10 | 20 |
| PDD2 Q4_K original, w384 seleccionado | 1.216 MB | 104,23 | 272,36 | 20 |
| PDD2 Q4_K original, decodificador por defecto | 1.216 MB | 168,31 | 698,72 | 24 |
| PDD2 Q8_0 integrado, decodificador por defecto | 1.760 MB | 162,46 | 696,72 | 23 |
| PDD4 Q4_K compacto, w384 | 878 MB | 173,27 | 342,97 | 23 |

Datos adicionales del model-index: el archivo compacto ocupa 877.933.888 bytes frente a 1.215.816.864 bytes del origen, con 337.882.976 bytes ahorrados; las salidas PCM coinciden con el Q4_K original con w384 en 96 de 96 peticiones.

## Requisitos de hardware

- VRAM/almacenamiento: el archivo Q4_K ocupa 878 MB; el modelo base Q8_0 ocupa 1.760 MB. La inferencia se ejecuta en memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con Metal (el autor probó en un Apple M4). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en equipos consumer: sí, en Mac con chip de la serie M; no hay datos de compatibilidad con GPU consumer de escritorio.
- Opciones de despliegue: speech.cpp 0.20.0 para macOS arm64 Metal. La descarga debe ser manual; el nombre integrado `irodori-tts-v5-pdd2` descarga un archivo distinto. El paquete rechaza la opción `--codec-decoder`.
- Latencia y throughput: mediana de 106 ms hasta el primer audio y 272 ms hasta completar la frase en Apple M4 con 4 hilos, en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Primer audio (ms) | Licencia |
|---|---|---:|---:|---:|---|
| Este paquete (PDD2 Q4_K w384) | 1.220.483.476 | GGUF | 878 MB | 106,11 | MIT |
| Irodori-TTS-v5-Small-PDD-2step-GGUF (original) | 1.220.483.476 | GGUF | 1.216 MB (Q4_K) / 1.760 MB (Q8_0) | 104,23 (w384) / 168,31 (defecto) | MIT |
| Irodori-TTS-v5-PDD4-w384-48k-GGUF (compacto) | No disponible | GGUF | 878 MB | 173,27 | MIT |

No se dispone de comparación con otros modelos TTS de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo admite japonés; no hay soporte multilingüe.
- El autor advierte de palabras arrastradas al continuar pasajes largos; recomienda usar peticiones cortas y separadas.
- Riesgo de errores en nombres y números: hay que escuchar la salida antes de usarla en anuncios. Ejemplo documentado: para "8 p.m." debe escribirse `夜8時`; `夜はちじ` produjo よるわちじ en ambas semillas.
- El paquete fija el decodificador w384-48k y rechaza `--codec-decoder`; para otros decodificadores hay que usar el paquete original.
- La descarga debe ser manual: el nombre integrado en speech.cpp descarga un archivo diferente.
- La evaluación de calidad es un proxy ASR y no una valoración perceptual humana.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y del decodificador destilado.
- No se documentan sesgos específicos ni tasas de alucinación más allá de los errores de pronunciación señalados.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Irodori-TTS-v5-PDD2-w384-48k-GGUF
- Archivo Q4_K: https://huggingface.co/strangelab/Irodori-TTS-v5-PDD2-w384-48k-GGUF/resolve/main/Irodori-TTS-v5-PDD2-w384-48k-Q4_K.gguf
- Modelo base: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-2step
- GGUF original: https://huggingface.co/sakasegawa/Irodori-TTS-v5-Small-PDD-2step-GGUF
- Decodificador: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Paquete PDD4 compacto: https://huggingface.co/strangelab/Irodori-TTS-v5-PDD4-w384-48k-GGUF
- speech.cpp 0.20.0: https://github.com/nyosegawa/speech.cpp/releases/tag/v0.20.0
