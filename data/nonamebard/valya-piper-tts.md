# nonamebard/valya-piper-tts

## Resumen

Valya Piper TTS (también conocida como «Валя, сестра Леоры») es una voz sintética de un solo hablante para síntesis de voz local, distribuida en formato Piper VITS ONNX por el usuario de Hugging Face nonamebard. Resuelve el problema de disponer de una voz TTS rápida y ligera que se ejecuta íntegramente en CPU, sin consumir GPU, lo que permite reservar el acelerador gráfico para modelos de lenguaje u otras cargas.

El componente disponible en la actualidad es el modelo ruso `ru_RU-valya-medium`, con un tamaño de unos 63,5 MB, frecuencia de muestreo de 22050 Hz y una velocidad de síntesis aproximada de 8 segundos de habla en 0,25 segundos (RTF ~0,03) sobre CPU. La variante inglesa `en_US-valya-medium` está anunciada como «próximamente» y en entrenamiento, por lo que todavía no se ofrece como archivo descargable.

La relevancia del proyecto reside en su huella mínima (repositorio de 0,1 GB), su licencia MIT sobre el modelo y su integración directa con la herramienta Piper, lo que facilita desplegar asistentes de voz en entornos domésticos, servidores sin GPU o aplicaciones embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper), sintetizador extremo a extremo texto-a-voz con codificador, prior/acoplador normalizing flow y decodificador HiFi-GAN |
| Parametros totales | no disponible (tamaño del archivo ONNX: 63 509 601 bytes, ~63,5 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo texto-a-voz; entrada por fonemas/texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en un único archivo ONNX en precisión no especificada |
| Idiomas soportados | ruso (ru_RU) disponible; ingles (en_US) anunciado como «coming soon» |
| Licencia | MIT (modelo); la voz base rusa `ru_RU-irina-medium` es CC BY 4.0 |
| Formato de pesos | ONNX (`ru_RU-valya-medium.onnx`) con configuración JSON asociada (`ru_RU-valya-medium.onnx.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS tal como la implementa Piper: un sintetizador texto-a-voz extremo a extremo de un solo hablante con 22050 Hz de muestreo y calidad media. Piper utiliza espeak-ng para la fonemización de la entrada; en la variante rusa se emplea la voz `ru` de espeak-ng, según indica la model card.

El entrenamiento de la voz rusa consistió en un ajuste fino (fine-tune) de 100 épocas a partir de la voz base `ru_RU-irina-medium` de Piper. El mejor checkpoint se alcanzó en la época 86 con una pérdida mel de `val_mel=0.4123`. No se especifica el número de tokens, el volumen ni la composición del dataset de audio empleado, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo TTS de estas características). La variante inglesa se entrenará a partir de la voz base `en_US-amy-medium` (CC BY 4.0), según la model card.

## Capacidades

- Síntesis de voz de un solo hablante en ruso con frecuencia de muestreo de 22050 Hz y calidad media.
- Ejecución exclusiva en CPU: 0 % de GPU, lo que libera la tarjeta gráfica para otros modelos.
- Síntesis rápida: aproximadamente 8 segundos de audio generados en ~0,25 segundos en CPU (RTF ≈ 0,03).
- Huella en disco mínima: ~63,5 MB por modelo ONNX más su archivo JSON de configuración.
- Integración directa con la CLI de Piper mediante tuberías de texto.
- Variante en inglés anunciada pero no disponible todavía.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales: es un modelo puramente texto-a-voz.
- No se documentan modos especiales como clonación de voz, control emocional ni etiquetas de razonamiento.

## Casos de uso

- Asistente de voz local en escritorio Linux: integrar Piper con un LLM local para leer en voz alta las respuestas del asistente sin ocupar la GPU dedicada a la inferencia del modelo de lenguaje, aprovechando el 0 % de uso de GPU y el RTF de ~0,03.
- Lectura de notificaciones y alertas en servidores: generar avisos hablados en ruso cuando un servicio falla o finaliza una tarea, con bajo consumo de CPU en máquinas sin acelerador gráfico.
- Sistemas de accesibilidad: convertir texto en voz para usuarios con discapacidad visual en aplicaciones que requieran una voz rusa, con una huella de disco de 63,5 MB compatible con equipos modestos.
- Automatización doméstica (smart home): anuncios por megafonía o altavoces conectados cuando se detecta un evento, usando la CLI de Piper desde scripts y cron.
- Generación de contenido de audio para prototipos: narración rápida de guiones o avisos en entornos de desarrollo y pruebas sin depender de servicios TTS en la nube.
- Integración en pipelines de CI o herramientas internas: mensajes hablados de estado de build o despliegues en entornos con recursos limitados, gracias a la naturaleza autocontenida del archivo ONNX y su configuración JSON.
- Chat de voz con latencia baja: combinado con reconocimiento de voz local y un LLM, el tiempo de síntesis (~0,25 s para 8 s de habla) permite conversaciones fluidas en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de entrenamiento (mejor checkpoint con `val_mel=0.4123` en la época 86) y de inferencia (RTF ≈ 0,03, ~0,25 s para 8 s de habla en CPU con 0 % de GPU).

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecutarse exclusivamente en CPU.
- GPU recomendadas: no aplica; no requiere GPU. Funciona en cualquier máquina con CPU moderna.
- Cabe en GPU de consumo: sí, aunque no es necesario; puede ejecutarse en CPU de portátiles, Raspberry Pi u ordenadores de sobremesa.
- Opciones de despliegue: CLI de Piper (`piper --model ru_RU-valya-medium.onnx --output_file salida.wav`), con el archivo `.onnx.json` en la misma ruta y con el mismo nombre base que el `.onnx`; integrable mediante tubería de texto estándar desde Python, Bash u otros lenguajes que invoquen el binario.
- Latencia y throughput estimados: ~0,25 s para generar ~8 s de audio en CPU (RTF ~0,03), según la model card.
- Almacenamiento: ~63,5 MB por modelo ONNX, más el JSON de configuración; el repositorio ocupa 0,1 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros / tamaño | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valya Piper TTS (`ru_RU-valya-medium`) | TTS VITS, 1 hablante | ~63,5 MB (ONNX) | 22050 Hz | MIT (modelo); base `ru_RU-irina-medium` CC BY 4.0 | Disponible en Hugging Face |
| Piper base `ru_RU-irina-medium` | TTS VITS, 1 hablante | no disponible en la información | 22050 Hz (según Piper) | CC BY 4.0 | Disponible como voz base de Piper |
| Piper base `en_US-amy-medium` | TTS VITS, 1 hablante | no disponible en la información | 22050 Hz (según Piper) | CC BY 4.0 | Disponible como voz base de Piper |
| Valya Piper TTS inglés (`en_US-valya-medium`) | TTS VITS, 1 hablante | no disponible | no disponible | MIT (anunciada) | Próximamente, en entrenamiento |

No se han proporcionado resultados de benchmarks comparativos con otros sistemas TTS en la información disponible.

## Limitaciones y advertencias

- La variante en inglés anunciada no está disponible todavía; solo existe el modelo ruso `ru_RU-valya-medium`.
- No se documenta si el modelo mantiene alucinaciones o artefactos de audio, ni tampoco sesgos específicos de la voz; la model card no ofrece análisis de calidad subjetiva (MOS) ni de sesgos.
- La calidad declarada es «medium» en Piper: no se garantiza naturalidad equivalente a modelos TTS de gran tamaño.
- La fonemización depende de espeak-ng (voz `ru`), por lo que palabras extranjeras o nombres propios pueden pronunciarse de forma imperfecta.
- Licencia del modelo MIT, pero la voz base rusa `ru_RU-irina-medium` es CC BY 4.0 y requiere mantener la atribución, según la model card.
- El archivo presenta un SHA-256 documentado (`3c15435c312238b0d787e1d08369c75b3950d06d39b991ee79b604e2d3ec4de7`); conviene verificarlo tras la descarga para uso en producción.
- La etiqueta del modelo en Hugging Face indica pipeline «no disponible», y el repositorio tiene 0 descargas y 0 likes: el proyecto es reciente y no cuenta todavía con validación de la comunidad.
- Las afirmaciones sobre la personalidad de la voz («calm, sharp», «warm») provienen del texto promocional del autor y no constituyen una evaluación técnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nonamebard/valya-piper-tts
- Piper (repositorio oficial): https://github.com/rhasspy/piper
