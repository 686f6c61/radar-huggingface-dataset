# shinshin86/miko-voice-piper-plus

## Resumen

Miko Voice es un modelo de síntesis de voz (TTS) en japonés desarrollado por shinshin86 (Yuki Shindo) para el proyecto AITuber OnAir. Su función es generar la voz del personaje oficial "Miko", un avatar virtual de tipo AITuber, a partir de texto escrito en japonés. El modelo se distribuye como un artefacto ONNX compatible con el motor piper-plus, una variante del conocido motor Piper de TTS ligero orientado a ejecución en CPU.

Técnicamente no es un modelo de lenguaje ni un transformer de gran escala, sino un modelo acústico de TTS derivado de piper-plus `zs-v1` (licencia MIT) mediante fine-tuning. El entrenamiento se realizó con audio sintetizado por Irodori-TTS a partir de una voz diseñada, sin grabaciones de personas reales, y con frases escritas específicamente para el modelo más oraciones del corpus ITA de dominio público. El resultado es un modelo compacto que cabe en el repositorio con un tamaño declarado de 0.0 GB (artefacto ONNX de pocos megabytes).

Su relevancia radica en que permite a desarrolladores de AITubers y aplicaciones de voz en japonés integrar una voz de personaje concreta en pipelines de CPU o incluso en el navegador, con un modelo de licencia permisiva para uso comercial pero con restricciones claras sobre la redistribución del artefacto como material aislado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo acústico TTS de piper-plus (base `zs-v1`), exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; sin ventana de contexto definida) |
| Tipos de cuantización | no disponible (se distribuye como ONNX; el runtime piper-plus puede aplicar optimizaciones propias) |
| Idiomas soportados | japonés (ja) |
| Licencia | miko-character-usage-guidelines (license: other), con componente base MIT |
| Formato de pesos | ONNX (`miko-voice-v2.onnx` + `miko-voice-v2.onnx.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de piper-plus, un motor de TTS neuronal ligero pensado para inferencia en CPU. Se parte del modelo base `zs-v1` de piper-plus (licencia MIT) y se realiza un fine-tuning sobre él. El artefacto distribuido es un grafo ONNX acompañado de un fichero de configuración JSON que define el mapping de fonemas, el diccionario y los parámetros del sintetizador.

Los datos de entrenamiento son íntegramente sintéticos: el audio se generó con Irodori-TTS a partir de una voz diseñada para el personaje, y las transcripciones provienen de frases redactadas específicamente para el modelo y de oraciones del corpus ITA, de dominio público. No se emplearon grabaciones de personas reales. El fichero se distribuye con el nombre `miko-voice-v2.onnx`, derivado del `sample-voice-v2.onnx` documentado en el aviso de procedencia del modelo. No se han publicado detalles sobre número de pasos de entrenamiento, horas de audio ni hiperparámetros.

## Capacidades

- Síntesis de voz en japonés a partir de texto plano, con salida en formato WAV.
- Ejecución en CPU mediante piper-plus (`pip install "piper-plus[cpu]"`), sin necesidad de GPU.
- Ejecución en navegador mediante el runtime web de piper-plus y el motor PiperPlusEngine de AITuber OnAir.
- Integración con el ecosistema AITuber OnAir para avatares virtuales con voz de personaje.
- Control de prosodia y entonación limitado a lo que expone la CLI de piper-plus (no se documentan controles avanzados de emoción o estilo).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- AITubers y avatares virtuales: el modelo está diseñado específicamente para dar voz al personaje Miko en retransmisiones y demos interactivas, integrándose con el motor PiperPlusEngine de AITuber OnAir para generar respuestas habladas en tiempo real.
- Aplicaciones web de voz en japonés: al disponer de runtime de navegador, permite sintetizar voz en el cliente sin servidor, útil para asistentes o demos interactivas que deben funcionar sin backend de inferencia.
- Prototipado rápido de interfaces de voz: con una única dependencia de Python y ejecución en CPU, sirve para validar flujos de TTS en japonés antes de invertir en infraestructura mayor.
- Contenido audiovisual de personajes: generación de locuciones para vídeos, podcasts o cortinillas donde se requiera la voz del personaje Miko, respetando las guías de uso del personaje.
- Sistemas embebidos y de bajo consumo: al ser un modelo ONNX compacto ejecutable en CPU, encaja en dispositivos sin GPU o en entornos con recursos limitados.
- Pruebas de accesibilidad y localización: generación de audio en japonés para lectores de pantalla o material formativo, siempre que el uso encaje en las condiciones de la licencia del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el modelo está pensado para CPU (piper-plus CPU).
- GPU recomendadas: no aplica; no se documenta soporte GPU específico para este artefacto.
- Compatibilidad con GPU de consumo: irrelevante, ya que la inferencia se realiza en CPU.
- Opciones de despliegue: piper-plus (CLI de Python, `pip install "piper-plus[cpu]"`), runtime web de piper-plus para navegador, e integración con AITuber OnAir (PiperPlusEngine).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Miko Voice (este modelo) | TTS piper-plus fine-tuned | ja | ONNX | miko-character-usage-guidelines (base MIT) | Hugging Face |
| piper-plus `zs-v1` | TTS base piper-plus | multilingüe (según modelo) | ONNX | MIT | Repositorio piper-plus |
| Piper original (rhasspy) | TTS ligero | multilingüe | ONNX | MIT | GitHub / Hugging Face |
| Irodori-TTS | TTS usado para generar el audio de entrenamiento | ja (diseño de voz) | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües.
- El audio de entrenamiento es sintético, por lo que la naturalidad y expresividad pueden ser inferiores a las de modelos entrenados con voz humana real.
- No se han publicado métricas objetivas (MOS, WER, latencia) que permitan evaluar su calidad de forma cuantitativa.
- La licencia no es estándar: se rige por las guías de uso del personaje Miko. El uso comercial y la modificación son gratuitos, pero se prohíbe la redistribución del modelo como material aislado, su inclusión en colecciones de assets y cualquier distribución cuyo objetivo principal sea proveer el asset.
- Se prohíbe usar la voz generada para simular declaraciones oficiales de Miko o AITuber OnAir, hacerse pasar por la voz de una persona real o engañar a terceros.
- La versión japonesa de las guías es la autoritativa; las traducciones no prevalecen.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- Al depender de piper-plus, la calidad final depende también de la versión del runtime y de los diccionarios empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinshin86/miko-voice-piper-plus
- Guías de uso del personaje Miko: https://miko.aituberonair.com/#terms
- Repositorio piper-plus: https://github.com/ayutaz/piper-plus
- Demo PiperPlusEngine en AITuber OnAir: https://github.com/shinshin86/aituber-onair/tree/main/demo/mesh-avatar-chat
- Aviso de procedencia del modelo: miko-voice-NOTICE.md (incluido en el repositorio)
- Licencia MIT del modelo base: piper-plus-base-model-MIT.txt (incluido en el repositorio)
- Procedencia del modelo base: piper-plus-base-model-NOTICE.md (incluido en el repositorio)
