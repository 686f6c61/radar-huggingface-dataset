# voxmosa/hakka-zipformer-round3-5-bpe6000

## Resumen

El modelo `voxmosa/hakka-zipformer-round3-5-bpe6000` es un sistema de reconocimiento automático del habla (ASR) desarrollado por el usuario voxmosa, especializado en hakka taiwanés (`hak`) con soporte secundario para chino (`zh`). Se trata de un fine-tuning del modelo `voxmosa/hakka-zipformer-round3-bpe6000`, etiquetado como "round3.5", lo que sugiere una iteración de mejora sobre una ronda anterior de entrenamiento. El modelo emplea la arquitectura Zipformer2, una evolución del transformer eficiente para audio introducida en el ecosistema icefall/k2 de Next-gen Kaldi.

La relevancia de este modelo radica en su especialización en una lengua de bajos recursos como el hakka taiwanés, para la que existen pocos sistemas ASR públicos. Incorpora un vocabulario BPE de 6000 tokens, un decodificador RNN-T podado (`pruned-rnnt`) y una salida CTC en alfabeto fonético internacional (`ipa-ctc`), lo que lo hace útil tanto para transcripción directa como para investigación fonética. El repo pesa 0,7 GB y se distribuye bajo licencia Apache 2.0, aunque con acceso restringido (gated) que requiere aceptar condiciones en Hugging Face.

El modelo se enmarca en el ecosistema FormoSpeech (tag `formospeech`), orientado a lenguas de Taiwán, y está pensado para integrarse en pipelines de ASR con PyTorch. Con 167 descargas y sin likes, es un modelo de nicho, orientado a investigadores y desarrolladores que trabajan con lenguas sinóticas minoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transformer eficiente para ASR) con decodificador RNN-T podado y cabeza CTC IPA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan GGUF ni otras) |
| Idiomas soportados | hak (hakka taiwanés), zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint nativo; tamano del repo 0,7 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer2, una variante del transformer diseñada para reducir coste computacional en tareas de audio mediante atención con ventanas y estructuras de downsampling jerárquico. Sobre esta base se añade un decodificador RNN-T podado (`pruned-rnnt`), técnica que reduce el tamaño del predictor y del joiner sin degradar sustancialmente la precisión, y una cabeza auxiliar CTC que emite fonemas en IPA (`ipa-ctc`). Esta combinación permite decodificación conjunta RNN-T + CTC, habitual en recetas de icefall/k2.

El vocabulario es BPE con 6000 tokens (`bpe6000`), lo que sugiere un equilibrio entre cobertura léxica y tamaño del modelo para una lengua de bajos recursos. El sufijo "round3.5" indica que es una iteración de refinamiento sobre `voxmosa/hakka-zipformer-round3-bpe6000` (modelo base declarado), probablemente con ajuste fino adicional o corrección de datos. La etiqueta `lodr` (likely "low-resource data refinement" o similar en el contexto del autor) aparece en los tags, aunque no se documenta su significado exacto en la información disponible. No se especifican el número de horas de audio, la composición del dataset ni si hubo técnicas de aumento de datos o regularización específicas.

## Capacidades

- Reconocimiento automático del habla (ASR) end-to-end para hakka taiwanés y chino.
- Decodificación híbrida RNN-T + CTC, con salida CTC en alfabeto fonético internacional (IPA) para análisis fonético.
- Transcripción de audio a texto con vocabulario BPE de 6000 tokens.
- Soporte multilingüe limitado a `hak` y `zh` (no se documentan otros idiomas).
- Capacidad de fine-tuning posterior sobre el checkpoint (modelo base declarado en los tags).
- No se documenta soporte de tool calling, agentes, visión ni audio más allá del ASR.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Transcripción de archivos de audio en hakka taiwanés: el modelo convierte grabaciones de habla hakka en texto escrito, útil para archivar entrevistas, programas de radio o material etnográfico en esta lengua minoritaria.
- Investigación fonética: la cabeza CTC IPA permite obtener secuencias de fonemas, lo que facilita estudios de pronunciación, variación dialectal y análisis acústico del hakka.
- Subtitulado automático de contenido audiovisual en hakka: integrable en pipelines de generación de subtítulos para medios de comunicación taiwaneses que emiten en esta lengua.
- Preservación lingüística: digitalización y transcripción de corpus orales de hakka para su inclusión en archivos lingüísticos y bases de datos de lenguas en peligro.
- Sistemas de atención al ciudadano en Taiwán: transcripción de consultas habladas en hakka para su derivación a servicios administrativos, dado el soporte bilingüe hak/zh.
- Evaluación comparativa de ASR en lenguas de bajos recursos: sirve como baseline para experimentos con Zipformer2 en hakka, al ser un checkpoint público con licencia permisiva.
- Fine-tuning para variantes dialectales del hakka: al estar disponible el checkpoint y el modelo base, se puede adaptar a subdialectos concretos con datos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo pesa 0,7 GB, por lo que en fp32 el checkpoint ocupa del orden de 0,7 GB y en fp16 aproximadamente la mitad, aunque el consumo real depende del grafo de decodificación RNN-T y del tamaño del vocabulario.
- GPU recomendadas: no se documentan; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: el modelo es un checkpoint PyTorch del ecosistema icefall/k2/FormoSpeech; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR de este tipo). El despliegue típico sería con scripts de decodificación de icefall o mediante Sherpa-onnx si se exportara, aunque esto no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voxmosa/hakka-zipformer-round3-5-bpe6000 | no disponible | no disponible | hak, zh | Apache 2.0 | Hugging Face (gated) |
| voxmosa/hakka-zipformer-round3-bpe6000 (modelo base) | no disponible | no disponible | hak, zh | no disponible | Hugging Face |
| Whisper (OpenAI) | 39M–1.55B según variante | 30 s de audio | multilingüe (incluye zh, no hak específico) | MIT | Abierto, ampliamente disponible |
| Wav2Vec2 / XLS-R (Meta) | 300M–2B | no aplica (audio) | multilingüe | MIT / CC-BY-NC según variante | Abierto |

La comparación con Whisper y XLS-R es orientativa: ninguno de ellos está especializado en hakka taiwanés, por lo que el modelo de voxmosa ofrece una cobertura lingüística que los modelos generalistas no garantizan. No se dispone de métricas comparativas de WER en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso automatizado en pipelines.
- Idioma limitado a hakka taiwanés y chino; no se documenta rendimiento en otros idiomas ni en code-switching.
- No se han publicado métricas de WER ni benchmarks, por lo que no es posible evaluar su precisión real frente a alternativas.
- Riesgo de alucinación y errores de transcripción inherente a todo sistema ASR, especialmente en lenguas de bajos recursos con datos de entrenamiento limitados.
- Sesgos potenciales derivados de la composición del corpus de entrenamiento (no documentada): posible sesgo hacia determinados acentos, hablantes o registros.
- No se especifican limitaciones de longitud de audio ni de contexto; el comportamiento en grabaciones largas no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que conviene revisar antes de producción.
- No se documentan herramientas de despliegue estándar (ONNX, GGUF, etc.), lo que puede complicar la integración en producción fuera del ecosistema icefall/k2.
- El significado exacto de la etiqueta `lodr` y del sufijo "round3.5" no se documenta, lo que dificulta conocer las mejoras concretas respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/voxmosa/hakka-zipformer-round3-5-bpe6000
- Modelo base: https://huggingface.co/voxmosa/hakka-zipformer-round3-bpe6000
- Repositorio icefall (Next-gen Kaldi): https://github.com/k2-fsa/icefall
- Repositorio k2: https://github.com/k2-fsa/k2
- Documentación de Zipformer: https://github.com/k2-fsa/icefall/tree/master/egs/librispeech/ASR/zipformer
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
