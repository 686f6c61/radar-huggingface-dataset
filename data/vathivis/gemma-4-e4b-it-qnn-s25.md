# Vathivis/gemma-4-e4b-it-qnn-s25

## Resumen

Gemma 4 E4B IT QNN S25 es una conversión cuantizada del modelo google/gemma-4-E4B-it de Google, publicada por el usuario Vathivis, orientada específicamente a la ejecución local en el chip Snapdragon 8 Elite (SM8750, Hexagon v79) del Samsung Galaxy S25 Ultra. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: pesos convertidos a formato W4A16 (pesos de 4 bits, activaciones de 16 bits) y compilados como cuatro grafos de decodificador QAIRT 2.52 para el motor de resumen de reuniones SimpleScribe.

El propósito concreto es habilitar inferencia de texto en dispositivo (on-device) para la generación de resúmenes de reuniones, con una ventana de contexto recortada a 6.144 tokens y bloques de prefill de 128 tokens. El repositorio ocupa 10 GB e incluye datos del modelo, dos tablas de embeddings, ficheros de tokenizer y avisos legales, pero no contiene runtime ejecutable: el usuario debe aportar el motor de inferencia compatible con QNN.

La relevancia de esta ficha es acotada: se trata de un artefacto de validación en dispositivo, con cero descargas y cero likes en el momento de la consulta, y el propio autor lo describe como candidato para validación, no como un modelo listo para producción. Su interés radica en documentar el flujo de conversión de Gemma 4 a Qualcomm AI Hub y las restricciones prácticas de ejecutar un modelo de este tamaño en hardware móvil.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4), convertido a grafos QNN para Hexagon v79 |
| Parametros totales | no disponible (modelo base: Gemma 4 E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 6.144 tokens (recortada respecto al modelo base) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | cs (checo), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos QNN compilados (QAIRT 2.52), tablas de embeddings y ficheros de tokenizer; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-E4B-it, un transformer decoder de la familia Gemma 4 en su variante instruct. Esta publicación no entrena ni afina el modelo: aplica una conversión de Qualcomm AI Hub a W4A16 y compila cuatro grafos de decodificador con QAIRT 2.52 para el Hexagon v79 del Snapdragon 8 Elite. Los datos de entrada provienen de la exportación calibrada v4 y de las tablas de embeddings v0.64.0.

La innovación técnica relevante es la integración de embeddings rotatorios proporcionales corregidos, requisito explícito del runtime según el autor, y el uso de raíz cuadrada recíproca nativa en la conversión de 6.144 tokens. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y resumen de reuniones (uso principal declarado: motor SimpleScribe).
- Comprensión y generación en inglés y checo.
- Conversación multi-turno dentro de la ventana de 6.144 tokens.
- Ejecución local en dispositivo sin conexión a red.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en esta conversión.
- El autor advierte que el modelo puede omitir o declarar erróneamente hechos, por lo que la capacidad de fidelidad factual es limitada.

## Casos de uso

- Resumen de reuniones en local: el motor SimpleScribe usa el modelo para condensar transcripciones en el propio Galaxy S25 Ultra, sin enviar audio ni texto a la nube, gracias a la ventana de 6.144 tokens.
- Procesamiento de voz a texto con resumen posterior: integrado en pipelines de captura de audio del dispositivo, el modelo genera actas a partir de transcripciones ya existentes.
- Asistencia offline en dispositivos móviles: útil en entornos sin conectividad o con requisitos de privacidad estrictos, al ejecutarse sobre el NPU Hexagon.
- Validación de hardware para desarrolladores: sirve como referencia para probar el flujo de conversión de Qualcomm AI Hub y QAIRT en SM8750.
- Extracción de puntos clave y compromisos de una reunión: el autor recomienda revisar nombres de ponentes, citas y compromisos generados contra la transcripción original.
- Prototipado de aplicaciones de resumen en checo e inglés sobre Android de gama alta.
- Evaluación comparativa de cuantización W4A16 frente a otras conversiones del mismo modelo base en el mismo dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Snapdragon 8 Elite (SM8750) con NPU Hexagon v79, específicamente Samsung Galaxy S25 Ultra.
- Almacenamiento: 9.976.263.161 bytes para la descarga del ZIP y 19.952.524.002 bytes si se conservan tanto el archivo comprimido como los datos extraídos.
- Runtime: QAIRT 2.52 con cuatro grafos de decodificador; el archivo no incluye runtime ejecutable.
- No es compatible con GPU de escritorio (A100, H100, RTX 4090) ni con vLLM, llama.cpp, Ollama o TGI, al estar compilado para QNN.
- VRAM estimada: no aplica; el consumo se produce en memoria del dispositivo y NPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B IT QNN S25 (este) | no disponible | 6.144 | Grafos QNN W4A16 | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it | no disponible | no disponible | safetensors (modelo base) | Apache 2.0 | Hugging Face |
| Conversión Qualcomm AI Hub de Gemma 4 E4B IT | no disponible | no disponible | QNN W4A16 | Sujeta a términos de uso de Qualcomm AI Hub | Qualcomm AI Hub |

La comparación con alternativas de la misma categoría (modelos de ~4B para móvil) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo puede omitir o declarar erróneamente hechos; requiere revisión humana de resúmenes, nombres de ponentes, citas y compromisos.
- Es un candidato para validación en dispositivo, no un artefacto listo para producción.
- Contexto limitado a 6.144 tokens, inferior al del modelo base.
- Idiomas limitados a checo e inglés según la model card.
- El uso está sujeto a los términos de uso de Qualcomm AI Hub (GenerativeAIUsageTerms), además de la licencia Apache 2.0 del modelo base.
- El runtime debe usar los embeddings rotatorios proporcionales corregidos; un runtime incorrecto producirá resultados inválidos.
- El archivo no incluye runtime ejecutable; el usuario debe aportar la infraestructura QNN compatible.
- No se documentan sesgos específicos en la información proporcionada.
- El repositorio tiene cero descargas y cero likes, sin evidencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vathivis/gemma-4-e4b-it-qnn-s25
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Conversión Qualcomm AI Hub: https://aihub.qualcomm.com/mobile/models/gemma_4_e4b_it
- Términos de uso de Qualcomm AI Hub: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/GenerativeAIUsageTerms.txt
