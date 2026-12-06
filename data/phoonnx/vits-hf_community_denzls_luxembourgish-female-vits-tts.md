# Phoonnx/vits-hf_community_denZLS_luxembourgish-female-vits-tts

## Resumen

El modelo `vits-hf_community_denZLS_luxembourgish-female-vits-tts` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por denZLS y empaquetado por Phoonnx para su librería ONNX de TTS. Su propósito es convertir texto en luxemburgués (`lb-LU`) en audio con una voz femenina, empleando una entrada basada en grafemas (caracteres del texto) en lugar de fonemas. El repositorio pesa aproximadamente 0,1 GB y se distribuye en formato ONNX, lo que facilita su ejecución en entornos de inferencia ligeros.

Este modelo resulta relevante para la comunidad de código abierto por dos motivos. Primero, cubre un idioma con escasos recursos tecnológicos como el luxemburgués, facilitando aplicaciones de accesibilidad y asistentes de voz en esa lengua. Segundo, su integración con el ecosistema phoonnx y OVOS permite desplegarlo como plugin de TTS en asistentes de voz open source sin necesidad de infraestructura pesada.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplicable en TTS) ni los detalles del corpus de entrenamiento en la documentación proporcionada. La ficha se limita a los datos verificables de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplicable a TTS) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | luxemburgues (`lb-LU`) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | grafemas (caracteres) |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx |
| Autor original | denZLS |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz condicional variacional que combina un codificador de texto, un prior normalizing flow, un decodificador generativo y un discriminador adversarial multiperiodo. Permite generar audio de forma end-to-end a partir de texto, con un modelo de duración estocástico que mejora la naturalidad prosódica. En este caso, la entrada se realiza a nivel de grafemas mediante el `GraphemePhonemizer` de la librería scriptconv, sin conversión fonética explícita.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino. El modelo se distribuye ya exportado a ONNX para inferencia, y la model card no documenta el proceso de entrenamiento más allá de atribuir la autoría a denZLS.

## Capacidades

- Síntesis de voz a partir de texto en luxemburgués (`lb-LU`) con voz femenina.
- Entrada basada en grafemas: acepta texto en caracteres, sin requerir transcripción fonética manual.
- Generación de audio en formato WAV mediante la API de phoonnx (`voice.synthesize_wav`).
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable vía `mycroft.conf`.
- Ejecución en Python a través de `TTSModelManager` con gestión de voces.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento (es un modelo exclusivamente TTS).
- Capacidad multilingüe limitada al luxemburgués.

## Casos de uso

- Asistentes de voz en luxemburgués: integrado en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permite dotar a un asistente doméstico open source de respuestas habladas en `lb-LU` con una voz femenina.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de textos, noticias o documentos en luxemburgués, aprovechando que la entrada es a nivel de grafemas y no requiere preprocesado fonético.
- Señalización y anuncios públicos: generación de avisos pregrabados en estaciones, aeropuertos o comercios de Luxemburgo, donde el luxemburgués es lengua oficial.
- Aplicaciones educativas de aprendizaje de idiomas: producción de audio de referencia para estudiantes de luxemburgués, con pronunciación sintetizada a partir de texto escrito.
- Localización de contenidos digitales: conversión de artículos, blogs o subtítulos en luxemburgués a audio para podcasts o versiones accesibles de sitios web.
- Prototipado de interfaces conversacionales: al ser un modelo ligero (~0,1 GB en ONNX), permite iterar rápidamente en el desarrollo de chatbots de voz para nichos lingüísticos sin grandes recursos de GPU.
- Generación de audiolibros o narraciones: síntesis por lotes de textos largos en luxemburgués con una voz consistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; por el tamaño del repositorio (~0,1 GB en ONNX), la huella de memoria es reducida y probablemente inferior a 1 GB en inferencia.
- GPU recomendadas: no especificadas; al ser un modelo ONNX ligero, puede ejecutarse en CPU y en GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria, aunque no se documenta oficialmente.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; al estar en ONNX, es compatible con runtimes ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-hf_community_denZLS_luxembourgish-female-vits-tts | VITS | lb-LU | ONNX | CC-BY-NC-4.0 | Hugging Face (Phoonnx) |
| denZLS/luxembourgish-female-vits-tts (upstream) | VITS | lb-LU | no disponible | CC-BY-NC-4.0 | Hugging Face (denZLS) |
| Otros modelos VITS de la colección Phoonnx | VITS | varios | ONNX | variable | Hugging Face (Phoonnx) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; cualquier despliegue en producto o servicio de pago requiere autorización expresa del titular.
- Idioma único: solo soporta luxemburgués (`lb-LU`); no es multilingüe y no se debe esperar calidad en otras lenguas.
- Entrada por grafemas: al no usar fonemas, la pronunciación de palabras irregulares o extranjeras puede ser incorrecta.
- Voz única femenina: no hay variedad de voces ni control de estilo o emoción documentado.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos, prosodia anómala o pronunciaciones erróneas en textos fuera de dominio.
- Sin datos de sesgos: no se documenta la composición del corpus de entrenamiento, por lo que no se puede evaluar el sesgo demográfico o dialectal.
- Documentación escasa: no hay información sobre parámetros, dataset ni benchmarks, lo que dificulta la evaluación rigurosa antes de producción.
- Dependencia del ecosistema phoonnx/scriptconv: la integración está ligada a estas librerías, lo que puede limitar la portabilidad a otros frameworks.
- Repositorio con pocas descargas (85) y sin likes: comunidad reducida, menor probabilidad de mantenimiento o soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_denZLS_luxembourgish-female-vits-tts
- Modelo upstream: https://huggingface.co/denZLS/luxembourgish-female-vits-tts
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
