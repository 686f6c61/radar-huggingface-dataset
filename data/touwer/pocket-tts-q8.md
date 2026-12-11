# touwer/pocket-tts-q8

## Resumen

Pocket TTS Q8 es una versión cuantizada a 8 bits del modelo de síntesis de voz Pocket TTS de Kyutai, publicada por el usuario touwer en formato GGUF. El modelo original es un sistema de text-to-speech multilingüe ligero, con 100,3 millones de parámetros, diseñado para funcionar en dispositivos con recursos limitados, incluido el navegador. Esta variante reduce el tamaño de cada checkpoint de idioma de 219 MB (bf16) a aproximadamente 130 MB (q8_0) y está pensada para inferencia on-device.

La cuantización afecta únicamente a las capas lineales del transformer del flow LM, que pasan a q8_0; el resto de pesos permanece en bf16. El codificador Mimi, utilizado exclusivamente para clonación de voz, se ha omitido, por lo que esta versión no soporta clonación de voz. No se ha reentrenado ningún componente: se trata de una conversión pura de formato.

El modelo cubre siete idiomas (inglés, francés, alemán, español, italiano, portugués y neerlandés) y se distribuye bajo licencia CC BY 4.0, la misma que el modelo original. Su relevancia radica en facilitar el despliegue de TTS de calidad en entornos con memoria restringida, como aplicaciones web o dispositivos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (flow LM) con codec neural Mimi; TTS basado en modelado de flujo |
| Parametros totales | 100.277.410 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 en capas lineales del transformer; resto en bf16 |
| Idiomas soportados | en, fr, de, es, it, pt, nl |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (model.q8.gguf por idioma) |

## Arquitectura y entrenamiento

El modelo base Pocket TTS de Kyutai emplea un flow LM (transformer) que genera representaciones latentes de audio a partir de texto, las cuales son decodificadas por el codec neural Mimi en forma de onda. La variante Q8 conserva esta arquitectura y solo modifica el tipo de dato de las capas lineales del transformer a q8_0, manteniendo el resto de pesos en bf16. El codificador Mimi, necesario para clonación de voz, no se incluye en este repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original dentro de la información proporcionada. La conversión se realizó con el ejemplo `quantize` de gradium-ai/xn en el commit `cb660fe745bf`, mediante el script `tools/pocket-q8/convert.sh`. No hubo reentrenamiento. Los tokenizers y los estados de voz no se copian en este repositorio y deben tomarse del repositorio de Kyutai sin modificaciones.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en siete idiomas: inglés, francés, alemán, español, italiano, portugués y neerlandés.
- Generación de audio a partir de texto con voces predefinidas (los estados de voz se cargan desde el repositorio original de Kyutai).
- Inferencia on-device optimizada para entornos con memoria limitada, incluido el navegador.
- No soporta clonación de voz: el codificador Mimi ha sido omitido en esta conversión.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión en la información disponible.
- No se documenta un modo de razonamiento (thinking mode) ni procesamiento de audio de entrada.

## Casos de uso

- Lectura de artículos y contenido web en el navegador: el modelo puede integrarse mediante GGUF en aplicaciones web para convertir texto en audio en tiempo real, aprovechando su reducido consumo de memoria (458 MB medidos en neerlandés) y su tamaño de checkpoint de ~130 MB por idioma.
- Asistentes de voz en dispositivos embebidos: su huella de memoria contenida permite desplegarlo en hardware con recursos limitados, como Raspberry Pi o dispositivos IoT, para respuestas habladas en varios idiomas.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de texto en siete idiomas europeos con una calidad medida de 5,2 % de errores de palabra en neerlandés, adecuada para interfaces de lectores de pantalla.
- Generación de audiolibros y pódcasts: síntesis por lotes de textos largos con voces consistentes, usando los estados de voz del repositorio original.
- Localización de contenido multimedia: conversión de guiones a voz en inglés, francés, alemán, español, italiano, portugués y neerlandés para doblaje o subtitulado automatizado.
- Prototipado rápido de interfaces conversacionales: al ser un GGUF ligero, permite iterar en entornos de desarrollo sin GPU dedicada, reduciendo el coste de infraestructura frente a modelos TTS de mayor tamaño.
- Aplicaciones de aprendizaje de idiomas: generación de pronunciaciones de referencia en los siete idiomas soportados para ejercicios de escucha y repetición.

## Benchmarks y rendimiento

| Metrica | Pocket TTS Q8 | Pocket TTS original |
|---|---|---|
| Tasa de errores de palabra (neerlandés, 12 frases × 3 voces, transcripción con Whisper small) | 5,2 % | 5,8 % |
| Memoria del motor (neerlandés) | 458 MB | 854 MB |
| Tamano del checkpoint por idioma | ~130 MB (q8_0) | 219 MB (bf16) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de síntesis de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la memoria del motor medida en neerlandés es de 458 MB, lo que sugiere requisitos muy bajos.
- GPU recomendadas: no se especifican; por su tamaño, puede ejecutarse en CPU y en GPUs de consumo.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del checkpoint (~130 MB por idioma) y la memoria del motor inferior a 500 MB.
- Opciones de despliegue: formato GGUF compatible con llama.cpp y ecosistema GGUF; la model card menciona uso en navegador. No se documentan integraciones con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Pocket TTS Q8 (este) | 100,3 M | 7 | GGUF q8_0 + bf16 | CC BY 4.0 | Cuantizado, sin clonación de voz, memoria 458 MB |
| Pocket TTS original (Kyutai) | 100,3 M | 7 | safetensors bf16 | CC BY 4.0 | Incluye codificador Mimi para clonación, memoria 854 MB |
| Otros modelos TTS de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No soporta clonación de voz: el codificador Mimi ha sido eliminado en esta conversión.
- Los tokenizers y estados de voz no están incluidos; deben obtenerse del repositorio original de Kyutai, lo que añade una dependencia externa para el despliegue.
- Solo se han publicado métricas de calidad en neerlandés; el rendimiento en los otros seis idiomas no está documentado en la información disponible.
- Riesgo de errores de pronunciación y de alucinación de audio inherente a los sistemas TTS; la tasa medida de 5,2 % de errores de palabra en neerlandés indica que persisten fallos.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria a Kyutai y al autor de la cuantización.
- Al ser una cuantización a 8 bits, puede existir una degradación sutil de calidad frente al modelo en bf16 en algunos idiomas o voces, aunque la medición disponible en neerlandés muestra una mejora marginal.
- No se documentan sesgos específicos del modelo en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/touwer/pocket-tts-q8
- Modelo base en Hugging Face: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Repositorio gradium-ai/xn (herramienta de cuantización): https://github.com/gradium-ai/xn
