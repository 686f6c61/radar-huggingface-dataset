# vanshnawander/sapc2-moonshine-m10s

## Resumen

El modelo `vanshnawander/sapc2-moonshine-m10s` es un sistema de reconocimiento automático del habla (ASR) en inglés, afinado específicamente para transcribir habla disártrica, es decir, la producida por personas con condiciones neurológicas como ELA, parálisis cerebral, síndrome de Down, párkinson o secuelas de ictus. Lo publica el usuario vanshnawander en Hugging Face bajo licencia MIT y está pensado para el Speech Accessibility Project Challenge 2 (SAPC2), una competición centrada en mejorar la accesibilidad del habla atípica.

Técnicamente se trata de un derivado de la familia Moonshine: parte de un checkpoint de 15 millones de parámetros (m15s2) y se reduce a 10,7 millones mediante una escalera de compresión, empleando destilación de conocimiento desde el modelo profesor con un peso de 0,5. El entrenamiento usa el optimizador blocked SOAP con pesos en FP32 y autocast BF16, dos épocas y balanceo de datos limitado a dos repeticiones por ítem.

Su relevancia radica en que aborda un nicho desatendido por los ASR comerciales: el habla disártrica, donde los sistemas genéricos fallan sistemáticamente. El modelo reporta un WER del 38,49% con beam search de 4 sobre el conjunto Dev completo (47.929 grabaciones), con un rendimiento notablemente mejor en grabaciones cortas (2-3 s: 27,06%) que en largas (más de 35 s: 55,39%).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Moonshine (encoder-decoder para ASR), destilado desde un checkpoint mayor |
| Parámetros totales | 10.746.112 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (decodificación con ventanas de hasta 200 s) |
| Tipos de cuantización | no disponible (pesos safetensors; se puede cuantizar con herramientas estándar de transformers, pero no se documentan variantes) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato Hugging Face con config.json y ficheros de tokenizer/processor) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine, un transformer encoder-decoder diseñado para ASR que procesa audio de duración variable. El checkpoint se inicializa desde una versión recortada del modelo m15s2 y se afina durante dos épocas con un learning rate máximo de 3e-05, usando destilación de conocimiento desde el propio m15s2 como profesor (`kd_weight: 0.5`). El entrenamiento aplica balanceo de datos con un máximo de dos repeticiones por ítem y una política de empaquetado que limita a 768 ítems por lote, 4.608 segundos rellenados, coste de atención de 60.000 y 98.304 tokens de decodificador, con acumulación de gradientes de 2.

La innovación técnica principal es el uso de blocked SOAP (una variante de Adam en una base propia de Shampoo) como optimizador, con pesos en FP32 y autocast BF16. El código de entrenamiento, destilación, RL y evaluación está disponible en el paquete `moonshine` del repositorio del proyecto, con checkpoints reanudables. No se documenta la composición exacta del dataset de entrenamiento ni el número total de tokens de audio utilizados.

## Capacidades

- Reconocimiento automático del habla en inglés, con especial énfasis en habla disártrica (ELA, parálisis cerebral, síndrome de Down, párkinson, ictus).
- Decodificación greedy y beam search (beam 4 documentado).
- Procesamiento de grabaciones de duración variable, desde 1-2 segundos hasta más de 35 segundos, con ventanas de decodificación de hasta 200 segundos.
- Generación de transcripciones con normalización de competición y comparación contra dos referencias.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada más allá del ASR ni modo thinking.
- Capacidad monolingüe: solo inglés.

## Casos de uso

- **Transcripción asistiva para usuarios con ELA o párkinson**: el modelo está afinado sobre habla disártrica y puede integrarse en aplicaciones de dictado o comunicación aumentativa, donde los ASR genéricos fallan; su WER del 39,99% en ELA y 41,68% en párkinson sobre el Dev set lo hace viable para entornos controlados con revisión humana.
- **Subtitulado de vídeos y reuniones con hablantes con parálisis cerebral**: con un WER del 52,37% en parálisis cerebral, es adecuado para generar borradores de subtítulos que luego se corrigen, reduciendo el esfuerzo manual frente a partir de cero.
- **Investigación en accesibilidad del habla**: sirve como baseline reproducible para el SAPC2 y para comparar técnicas de destilación y compresión en ASR de habla atípica, dado que el recetario de entrenamiento está documentado en formato JSON.
- **Prototipado de interfaces de voz para clínicas y rehabilitación**: el tamaño reducido (10,7 M de parámetros) permite desplegarlo en dispositivos de borde o en servidores modestos para transcribir sesiones de terapia y generar registros automáticos.
- **Evaluación de pipelines de ASR en producción**: al estar disponible en formato transformers con `MoonshineForConditionalGeneration` o `CohereAsrForConditionalGeneration`, se puede integrar en pipelines existentes de Hugging Face para medir el impacto de la disartria en la calidad de transcripción.
- **Generación de datos sintéticos o aumentados para entrenar otros ASR**: sus transcripciones, aunque imperfectas, pueden servir para preetiquetar corpus de habla atípica y acelerar el etiquetado humano posterior.

## Benchmarks y rendimiento

Resultados sobre el conjunto Dev completo (47.929 grabaciones), decodificación de grabación completa con ventanas de 200 s y scorer rápido de competición (normalizador de competición, mejor de las dos referencias):

| Decodificación | WER | CER | Transcripciones vacías | Truncadas por límite de tokens |
|---|---:|---:|---:|---:|
| Greedy | 43,60% | 29,39% | 0 | 38 |
| Beam 4 | 38,49% | 25,78% | 0 | 87 |

Transcripciones exactas: 38,48%; sustituciones: 32,67%; deleciones: 5,59%; inserciones: 7,31% de las palabras de referencia (WER sin tope: 45,57%).

WER por duración (beam 4):

| Duración | Grabaciones | WER | Porcentaje de errores totales |
|---|---:|---:|---:|
| 1-2 s | 670 | 40,32% | 0,34% |
| 2-3 s | 4.354 | 27,06% | 2,25% |
| 3-5 s | 14.700 | 27,93% | 10,09% |
| 5-8 s | 14.739 | 35,99% | 18,34% |
| 8-12 s | 7.023 | 45,95% | 15,96% |
| 12-20 s | 3.867 | 51,96% | 16,13% |
| 20-35 s | 1.657 | 53,43% | 15,92% |
| >35 s | 919 | 55,39% | 20,97% |

WER por etiología (beam 4):

| Etiología | Grabaciones | WER | Porcentaje de errores totales |
|---|---:|---:|---:|
| ELA | 10.232 | 39,99% | 20,26% |
| Parálisis cerebral | 11.472 | 52,37% | 23,47% |
| Síndrome de Down | 7.719 | 46,42% | 12,48% |
| Párkinson | 14.543 | 41,68% | 39,23% |
| Ictus | 3.963 | 37,93% | 4,56% |

Transcripciones desbocadas (hipótesis de más de 1,5 veces la longitud de referencia): 926, el 5,43% de todos los errores; transcripciones truncadas: 402. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 10,7 M de parámetros, los pesos en FP32 ocupan aproximadamente 43 MB y en BF16 unos 21 MB; la VRAM real depende del tamaño de los lotes de audio y de las ventanas de decodificación de hasta 200 s, que dominan el consumo.
- GPU recomendadas: cualquier GPU moderna con al menos 4-8 GB de VRAM es suficiente; una RTX 4090, A100 o H100 no son necesarias para este tamaño, pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: transformers (`MoonshineForConditionalGeneration` o `CohereAsrForConditionalGeneration`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de modelo ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (Dev SAPC2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sapc2-moonshine-m10s | 10,7 M | no disponible | 38,49% (beam 4) | MIT | Hugging Face |
| Modelo profesor m15s2 | ~15 M (estimado por el nombre) | no disponible | no disponible en esta ficha | no disponible | no disponible |
| Whisper (variantes pequeñas) | 39 M - 244 M | 30 s por ventana | no disponible para SAPC2 | MIT | Hugging Face / OpenAI |

No se dispone de datos de benchmarks de los modelos alternativos sobre el conjunto SAPC2 en la información proporcionada, por lo que la comparación de rendimiento no puede cuantificarse.

## Limitaciones y advertencias

- El WER global es elevado (38,49% con beam 4), especialmente en grabaciones largas (55,39% en >35 s) y en parálisis cerebral (52,37%), lo que limita su uso sin revisión humana.
- El 5,43% de los errores corresponden a transcripciones desbocadas (hipótesis de más de 1,5 veces la referencia) y 402 transcripciones quedaron truncadas, lo que puede producir salidas anómalas en producción.
- Solo soporta inglés; no se documenta ningún otro idioma.
- Riesgo de alucinación y de sustituciones (32,67% de las palabras de referencia) en habla muy degradada.
- No se documentan sesgos demográficos específicos más allá de la distribución por etiología del Dev set; el rendimiento varía notablemente entre condiciones.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y con muy pocas descargas (20) y ningún like, por lo que no hay validación comunitaria.
- El repo tiene un tamaño de 0,0 GB según los metadatos, lo que puede indicar que los pesos no están completamente subidos o que el tamaño se redondea; conviene verificar la integridad de los ficheros antes de usarlo.
- No se documenta el proceso de RLHF/DPO ni la composición exacta del dataset de entrenamiento, lo que dificulta evaluar su robustez fuera del dominio SAPC2.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/sapc2-moonshine-m10s
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
