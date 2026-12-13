# rithsila/indextts-2.5-khmer

## Resumen

indextts-2.5-khmer es un ajuste fino completo (full fine-tune) del modelo de sintesis de voz IndexTTS-2.5, desarrollado por el usuario rithsila sobre la base publicada por IndexTeam. El objetivo del ajuste es incorporar el jemer (khmer, camboyano) como idioma de sintesis, manteniendo las capacidades originales de zero-shot TTS y clonacion de voz del modelo base. Se distribuye a traves de Hugging Face con acceso restringido (gated), lo que obliga a aceptar condiciones antes de la descarga.

El modelo hereda la arquitectura de IndexTTS-2.5, un sistema TTS neuronal de tipo autoregresivo con soporte de clonacion de voz a partir de una muestra corta de referencia. El repositorio ocupa 9,8 GB, lo que sugiere pesos en precision completa (fp32/fp16) sin cuantizar. La libreria declarada es `indextts`, y los idiomas soportados segun la model card son jemer, chino y ingles.

La relevancia de este ajuste radica en que el jemer es un idioma de bajos recursos con escasa cobertura en sistemas TTS comerciales y open source. Un fine-tune completo sobre un modelo multilingue consolidado permite obtener sintesis en jemer con clonacion de voz, algo poco habitual en el ecosistema abierto. No obstante, la ausencia de benchmarks publicados, de licencia explicita y de documentacion detallada limita seriamente su evaluacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal autoregresivo (base IndexTTS-2.5); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo de 9,8 GB, probablemente fp32/fp16) |
| Idiomas soportados | jemer (km), chino (zh), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (libreria `indextts`, probablemente PyTorch `.pt`/`.pth`) |

## Arquitectura y entrenamiento

El modelo es un full fine-tune del checkpoint IndexTeam/IndexTTS-2.5. La arquitectura subyacente corresponde a un sistema TTS de tipo zero-shot con clonacion de voz, disenado para sintetizar habla a partir de texto y una referencia de audio corta. No se dispone de informacion detallada sobre el numero de parametros, la composicion del dataset de ajuste ni el numero de tokens o horas de audio empleadas en el fine-tune.

No hay informacion publicada sobre el proceso de entrenamiento: no se especifica si se congelaron capas, que tasa de aprendizaje se uso, cuantas horas de audio jemer se emplearon ni si hubo etapas de alineamiento o ajuste con preferencias. Tampoco se documenta si se preservaron las capacidades originales en chino e ingles tras el ajuste o si se produjo olvido catastrofico. Toda esta informacion se considera no disponible.

## Capacidades

- Sintesis de voz (text-to-speech) en jemer, chino e ingles.
- Clonacion de voz zero-shot a partir de una muestra de referencia (heredada del modelo base).
- Generacion de habla condicionada por prompt de audio, segun la naturaleza de IndexTTS-2.5.
- Soporte multilingue limitado a los tres idiomas declarados.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se documenta control de emocion, prosodia avanzada ni marcas de estilo en esta ficha.
- No se documenta capacidad de vision ni audio de entrada mas alla de la referencia de voz.

## Casos de uso

- Locucion de contenido en jemer para medios digitales: el modelo permite generar narraciones en camboyano con una voz de referencia concreta, util para podcasts o articulos locutados donde no hay hablantes disponibles.
- Doblaje y subtitulado accesible: clonando la voz de un hablante original se puede generar una pista en jemer manteniendo el timbre, lo que facilita la localizacion de contenido educativo o divulgativo.
- Asistentes de voz para aplicaciones locales en Camboya: integracion en apps de informacion, transporte o servicios publicos que requieran respuestas habladas en jemer sin depender de APIs comerciales.
- Accesibilidad para personas con discapacidad visual: lectura de textos en jemer con una voz natural y personalizable mediante clonacion.
- Prototipado de interfaces conversacionales: al soportar zero-shot voice cloning, permite iterar rapidamente sobre distintos perfiles de voz para pruebas de usabilidad.
- Investigacion en TTS de bajos recursos: sirve como punto de partida para estudiar la transferencia de un modelo multilingue a un idioma con pocos datos, comparando calidad antes y despues del fine-tune.
- Generacion de audiolibros en jemer: la clonacion de voz permite mantener consistencia de timbre a lo largo de capitulos largos, siempre que la calidad del ajuste sea suficiente (no verificada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio de 9,8 GB sugiere que en fp16 se necesitarian al menos 10-12 GB solo para pesos, mas overhead de activaciones y vocoder.
- GPU recomendadas: no documentadas. Por tamano del repo, una GPU con 16-24 GB (RTX 4090, A10, L4) seria el minimo razonable; A100/H100 para lotes mayores o baja latencia.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) y posiblemente en RTX 3090; no confirmado por el autor.
- Opciones de despliegue: la libreria `indextts` es la via declarada; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS en la mayoria de casos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Clonacion de voz | Disponibilidad |
|---|---|---|---|---|---|---|
| rithsila/indextts-2.5-khmer | no disponible | no disponible | km, zh, en | no disponible | si (zero-shot) | gated en HF |
| IndexTeam/IndexTTS-2.5 (base) | no disponible | no disponible | zh, en (segun base) | no disponible | si (zero-shot) | HF |
| XTTS-v2 (Coqui) | ~467 M | no aplica | 17 idiomas (sin jemer) | CPML (no comercial) | si (zero-shot) | HF |
| F5-TTS | ~336 M | no aplica | zh, en | CC-BY-NC | si (zero-shot) | HF |

La comparativa es orientativa: no hay datos publicados de calidad (MOS, similitud de hablante) para el modelo ajustado, por lo que no puede afirmarse superioridad frente a alternativas. XTTS-v2 y F5-TTS no cubren jemer de forma nativa.

## Limitaciones y advertencias

- Ausencia de licencia explicita: no se especifica si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la evaluacion y al despliegue automatizado.
- Sin benchmarks ni evaluacion subjetiva publicada: se desconoce la calidad real de la sintesis en jemer (naturalidad, prosodia, inteligibilidad).
- Riesgo de olvido catastrofico: al ser un full fine-tune, las capacidades originales en chino e ingles pueden haberse degradado; no documentado.
- Sesgos y alucinaciones acusticas: los sistemas TTS pueden generar artefactos, pronunciaciones erroneas o prosodia incorrecta, especialmente en idiomas de bajos recursos como el jemer.
- Idiomas limitados a tres; no hay soporte documentado de code-switching ni de otros idiomas del sudeste asiatico.
- Repositorio de 9,8 GB sin cuantizaciones publicadas: dificulta el despliegue en entornos con VRAM limitada.
- Documentacion muy escasa (0 descargas, 0 likes en el momento de la consulta): no hay garantia de mantenimiento ni de soporte por parte del autor.
- Uso etico de la clonacion de voz: requiere consentimiento explicito del hablante cuya voz se clone; riesgo de suplantacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rithsila/indextts-2.5-khmer
- Modelo base: https://huggingface.co/IndexTeam/IndexTTS-2.5
- Repositorio IndexTTS (referencia del proyecto base): https://github.com/index-tts/index-tts
- Paper de IndexTTS (referencia): https://arxiv.org/abs/2502.05512
