# zenlm/zen3-tts-0.6B

## Resumen

Zen TTS 0.6B (slug de repositorio `zenlm/zen-tts-0.6b`, preservado por compatibilidad de enlaces) es un modelo compacto de síntesis de voz (text-to-speech) de pesos abiertos y caracter multilingüe, desarrollado dentro de la suite de especialistas independientes Zen LM por Hanzo AI, Inc. y Zoo Labs Foundation. Su problema objetivo es la generación de habla de baja latencia en entornos con recursos limitados, con soporte para inglés y chino.

El modelo se distribuye con la librería `transformers` y una arquitectura declarada como `qwen3_tts` en los metadatos del Hub, con 914.643.008 parámetros de pesos completos (unos 0,91B, comercializado como "0.6B") y un repositorio de 2,5 GB en formato `safetensors`. La etiqueta `12hz` sugiere una tasa de tramas de audio de 12 Hz, coherente con el enfoque de baja latencia que promociona el autor, aunque la model card no detalla el códec ni el tokenizador de audio.

Es relevante ahora por su licencia Apache-2.0 sin restricciones conocidas para uso comercial, su tamaño reducido, que permite despliegue en GPU de consumo, y su integración en el ecosistema Zen LM junto a variantes mayores y de diseño de voz. Los datos disponibles sobre arquitectura interna, entrenamiento y evaluación son escasos; esta ficha marca explícitamente como "no disponible" todo lo que la información proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_tts` (según etiqueta del Hub); detalles internos no disponibles |
| Parametros totales | 914.643.008 (según metadatos de pesos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo publica `safetensors`; no se listan cuantizaciones precalculadas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`transformers`), tamaño de repositorio 2,5 GB |

## Arquitectura y entrenamiento

La model card solo identifica la arquitectura mediante la etiqueta `qwen3_tts` y el pipeline `text-to-speech`, sin describir el diseño interno (codificador de texto, backbone, decodificador de audio o códec vocacional). La etiqueta `12hz` apunta a una representación de audio muestreada a 12 tramas por segundo, pero no se especifica el códec utilizado ni la tasa de muestreo final del audio generado. Tampoco se detalla si el modelo emplea decodificación especulativa, atención lineal ni otras optimizaciones.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre la procedencia de los datos de voz en inglés y chino. El modelo se presenta como parte de una suite de especialistas de Zen LM, junto a variantes como Zen TTS 1.7B, Zen Custom Voice y Zen Voice Design, pero no se documentan capacidades de clonación de voz ni de diseño de voz en esta variante concreta.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, en inglés (`en`) y chino (`zh`).
- Orientación a baja latencia y ejecución en el borde ("edge"), según las etiquetas del modelo.
- Compatibilidad con el pipeline `text-to-speech` de `transformers` y con endpoints compatibles (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico.
- No se documentan capacidades de visión, audio de entrada, diálogo multi-turno ni modo de razonamiento.
- No se documenta control de estilo, emoción, hablante o prosodia.

## Casos de uso

- Narración de contenidos en inglés y chino: el modelo puede sintetizar texto largo en aplicaciones de lectura por voz, podcasts generados o audiolibros, aprovechando su tamaño compacto para ejecución local.
- Asistentes de voz en el borde: su etiqueta `edge` y baja latencia lo hacen adecuado para respuestas habladas en dispositivos con GPU limitada.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces de aplicaciones en inglés y chino.
- Generación de locuciones para vídeo y demostraciones: producción de pistas de voz a partir de guiones en pipelines de creación de contenido.
- Prototipado de interfaces conversacionales: integración vía `transformers` en entornos de desarrollo para validar experiencias de voz antes de pasar a un modelo mayor de la suite.
- Sistemas de aviso y notificación hablada: mensajes cortos sintetizados en entornos empotrados o servidores de recursos moderados.
- Evaluación y benchmarking interno de TTS en dos idiomas: base ligera para comparar latencia y calidad frente a alternativas de mayor tamaño de Zen LM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y los metadatos del Hub no incluyen métricas de MOS, WER/CER, latencia ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con 914.643.008 parámetros en `safetensors` (tamaño de repositorio 2,5 GB), se estiman en torno a 2 GB en FP16/BF16 para los pesos; el consumo total dependerá del códec de audio, no documentado.
- GPU recomendadas: no se indican; por tamaño, cabe en GPU de consumo como RTX 4090, RTX 4080 o incluso RTX 3090/4070, y también en aceleradores profesionales A100, H100 o L4.
- Ejecución en CPU: no confirmada en la información disponible, aunque el tamaño reducido lo hace plausible.
- Opciones de despliegue: `transformers` (librería declarada), descarga con `hf download zenlm/zen-tts-0.6b`, y endpoints compatibles según el tag `endpoints_compatible`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se promete baja latencia mediante etiquetas, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen TTS 0.6B | 914.643.008 | no disponible | sin datos publicados | Apache-2.0 | Hugging Face (`zenlm/zen3-tts-0.6B`) |
| Zen TTS 1.7B | no disponible (nombre indica 1.7B) | no disponible | no disponible | no disponible en esta ficha | Hugging Face (`zenlm/zen-tts-1.7b`) |
| Zen Custom Voice | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face (`zenlm/zen-custom-voice`) |
| Zen Voice Design | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face (`zenlm/zen-voice-design`) |

No hay datos suficientes para comparar con modelos TTS de terceros de tamaño comparable; la información proporcionada se limita a las variantes de la suite Zen LM.

## Limitaciones y advertencias

- Cobertura lingüística limitada a inglés y chino; no se documenta soporte de castellano.
- Ausencia total de métricas de calidad y latencia publicadas; no es posible validar las afirmaciones de "baja latencia" sin pruebas propias.
- Riesgo de alucinación en textos largos o ambiguos no evaluado; en TTS esto se manifiesta como errores de pronunciación o prosodia, sin datos de WER/CER.
- No se documenta el códec de audio ni la tasa de muestreo del audio de salida, lo que complica la integración en pipelines de producción.
- La discrepancia entre el nombre comercial (0.6B) y los parámetros del Hub (0,91B) debe tenerse en cuenta al estimar memoria y rendimiento.
- Licencia Apache-2.0 con `LICENSE` y `NOTICE` en el repositorio; conviene revisar el `NOTICE` para atribuciones adicionales antes de uso comercial.
- No se documentan sesgos conocidos, pero la ausencia de información sobre el dataset de entrenamiento impide evaluar sesgos vocales o de pronunciación.
- El slug del modelo en el Hub (`zenlm/zen3-tts-0.6B`) difiere del slug citado en la model card (`zenlm/zen-tts-0.6b`), lo que puede provocar confusión en scripts de descarga.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen3-tts-0.6B
- Sitio de Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen TTS: https://huggingface.co/collections/zenlm/zen-3-tts-speech-and-voice-design
- Zen TTS 1.7B: https://huggingface.co/zenlm/zen-tts-1.7b
- Zen Custom Voice: https://huggingface.co/zenlm/zen-custom-voice
- Zen Voice Design: https://huggingface.co/zenlm/zen-voice-design
