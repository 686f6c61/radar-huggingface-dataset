# ngiemboon/tts-ngiemboon

## Resumen

TTS Ngiemboon es un modelo de texto a voz (text-to-speech) multi-hablante basado en la arquitectura VITS, desarrollado por el usuario de Hugging Face ngiemboon dentro del proyecto MENKIN. Fue entrenado desde cero, sin preentrenamiento previo, para el idioma ngiemboon (código ISO nnh), una lengua de baja dotación de recursos hablada en Camerún, lo que lo convierte en una aportación notable en el campo del TTS para idiomas minoritarios.

El modelo se entrenó sobre el corpus MENKIN TTS, compuesto por 14.061 clips de audio (30,6 horas en total) procedentes de 28 hablantes, con preprocesado a 22,05 kHz y filtrado mediante ASR para verificar la correspondencia texto-audio. Tiene aproximadamente 83 millones de parámetros y genera formas de onda a 22,05 kHz a partir de texto en ortografía canónica del ngiemboon.

Su relevancia actual radica en la honestidad de su model card: la prosodia y los tonos del idioma son correctos y fluidos, pero la fidelidad al contenido (que el audio diga exactamente el texto de entrada) es todavía baja según una verificación independiente con ASR. Esto lo posiciona como una herramienta de investigación sobre TTS de baja dotación de recursos y de experimentación con aumento de voz y datos, no como un modelo apto para producción de narración. Los autores han publicado audios de muestra en el repositorio para que cualquier revisor pueda evaluarlo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS multi-hablante, basado en grafemas |
| Parametros totales | ~83 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (típica de tareas locales de audio, no aplica como LLM) |
| Tipos de cuantizacion | no disponible (entrenado en fp16) |
| Idiomas soportados | Ngiemboon (nnh) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (tamaño de repo: 1,0 GB; framework coqui TTS/transformers) |

## Arquitectura y entrenamiento

El modelo emplea VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una arquitectura end-to-end que combina un flujo normalizador con un decodificador adversarial y genera la forma de onda de forma directa, sin necesidad de vocoders separados. Es una variante multi-hablante, lo que le permite sintetizar voz con características de los 28 hablantes del corpus. La entrada se procesa a nivel de grafemas (no de fonemas), es decir, directamente sobre la ortografía canónica del ngiemboon, y la salida es una forma de onda de 22,05 kHz.

El entrenamiento se realizó desde cero (sin preentrenamiento) sobre el corpus MENKIN TTS: 14.061 clips, 30,6 horas de audio y 28 hablantes (1 narrador, 17 voces de Common Voice y 10 voces de estudio). Los clips fueron filtrados mediante ASR para garantizar que el texto coincidiera con el audio. El proceso constó de 55 epocas (unas 72.000 iteraciones), en fp16, sobre una única RTX 3060 de 6 GB de VRAM, guardando checkpoints cada 4.000 pasos y conservando el mejor según la pérdida de evaluación. Las versiones de framework usadas fueron torch 2.14.1+cu126, transformers 5.22.2, peft 0.21.2, datasets 5.2.0 y coqui TTS (implementación de VITS). Una innovación destacable del proyecto es el bucle de corrección MENKIN y las futuras rondas de datos, motivadas por la baja fidelidad de contenido detectada en la evaluación.

## Capacidades

- Sintesis de voz a partir de texto en ngiemboon (ortografía canónica), con salida de audio a 22,05 kHz.
- Sintesis multi-hablante: puede representar las características vocales de hasta 28 hablantes del corpus de entrenamiento.
- Prosodia fluida y tonos del ngiemboon correctamente reproducidos, algo valioso en lenguas tonales.
- Utilidad para experimentos de aumento de voz y de datos (data augmentation) en proyectos de TTS y ASR.
- Audios de muestra incluidos en el repositorio (`sample_*.wav`) para evaluación directa por terceros.

No se ha documentado soporte de tool calling, agentes, razonamiento ni capacidades de visión o audio de entrada: es un modelo exclusivo de TTS.

## Casos de uso

- Investigación en TTS de baja dotación de recursos: sirve como línea base reproducible para comparar arquitecturas (VITS frente a Tacotron, FastSpeech, etc.) en lenguas con datos escasos como el ngiemboon.
- Aumento de datos para ASR: las salidas sintéticas pueden usarse para generar pares texto-audio adicionales y mejorar modelos de reconocimiento de voz en ngiemboon, aunque con cautela por la fidelidad de contenido.
- Experimentos de clonación de estilo de voz por corpus: al ser multi-hablante, permite estudiar cómo la mezcla de voces de estudio y voces de Common Voice afecta a la calidad sintetizada.
- Documentación lingüística y preservación: puede apoyar iniciativas de revitalización del ngiemboon generando material de audio de apoyo, siempre revisado por hablantes nativos.
- Evaluación de corpus: los audios generados permiten detectar problemas de alineación texto-audio en el propio corpus MENKIN, retroalimentando el bucle de corrección MENKIN.
- Benchmark educativo y de reproducibilidad: con 83 M de parámetros y entrenamiento en una RTX 3060 de 6 GB, es un caso de estudio accesible para laboratorios y estudiantes sin acceso a grandes clústeres de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluación documentada en la model card es cualitativa: prosodia fluida y tonos correctos, pero baja fidelidad de contenido según una verificación independiente con ASR. Se incluyen audios de muestra (`sample_*.wav`) en el repositorio para que los revisores juzguen la calidad directamente.

## Requisitos de hardware

- VRAM para inferencia: no disponible; dada la talla del modelo (~83 M de parámetros, repo de 1,0 GB), debería ser factible en GPUs de consumo con 4-6 GB de VRAM, aunque es una estimación no confirmada por los autores.
- Entrenamiento de referencia: se completó en una única NVIDIA RTX 3060 de 6 GB en fp16, lo que indica que el modelo completo es manejable en hardware de consumo.
- GPUs recomendadas: cualquier GPU moderna de consumo (RTX 3060, 4060, 4090) es suficiente para inferencia; no se requieren A100 ni H100.
- Opciones de despliegue: coqui TTS (framework original del entrenamiento) y la librería transformers de Hugging Face (versión 5.22.2 usada en el proyecto); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay alternativas publicadas específicas para el idioma ngiemboon en la informacion disponible, por lo que la comparación se hace con modelos VITS multi-hablante de referencia:

| Modelo | Idioma | Parametros | Datos | Licencia | Notas |
|---|---|---|---|---|---|
| ngiemboon/tts-ngiemboon | Ngiemboon (nnh) | ~83 M | 30,6 h, 28 hablantes (desde cero) | CC BY 4.0 | Fidelidad de contenido baja; prosodia correcta |
| VITS de MMS-TTS (Facebook) | >1.100 lenguas (incluye muchas de baja dotación) | no disponible | Corpus MMS masivo (preentrenado) | CC BY-NC 4.0 | Cubre muchas lenguas, pero no necesariamente con calidad de hablantes locales |
| Coqui VITS (VCTK multi-speaker) | Inglés | ~80-110 M | VCTK (~44 h, 109 hablantes) | Licencia coqui (no comercial en algunas versiones) | Referencia clásica de VITS multi-hablante |

El modelo de ngiemboon destaca por ser específico de una lengua minoritaria y por la transparencia de su model card; su principal desventaja frente a alternativas es la fidelidad de contenido aún no fiable.

## Limitaciones y advertencias

- Fidelidad de contenido baja: la verificación independiente con ASR muestra que el modelo no dice de forma fiable el texto de entrada; es la limitación documentada más importante y excluye su uso en narración de producción.
- Riesgo de alucinación de contenido: dado lo anterior, el audio generado puede no corresponder al texto solicitado; cualquier uso debe pasar revisión humana o por ASR.
- Sesgo de hablantes y de datos: el corpus mezcla 1 narrador, 17 voces de Common Voice y 10 voces de estudio; la calidad por hablante puede ser desigual y no se han publicado métricas de variabilidad por voz.
- Cobertura limitada de idioma: solo ngiemboon (nnh), con entrada restringida a la ortografía canónica; no admite otros idiomas ni entradas fonémicas.
- Escasez de datos: 30,6 horas es un corpus pequeño para TTS, lo que limita la generalización a textos fuera del dominio del corpus.
- Licencia: CC BY 4.0 permite uso comercial con atribución, pero debe citarse el proyecto MENKIN conforme a la cita indicada en la model card.
- El paper del proyecto está en preparación, por lo que aún no hay publicación revisada por pares que respalde los resultados.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/ngiemboon/tts-ngiemboon
- Paper del proyecto MENKIN: en preparación (sin enlace disponible)
- Audios de muestra: incluidos en el repositorio (`sample_*.wav`)
