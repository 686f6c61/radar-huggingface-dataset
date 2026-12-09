# vanshnawander/sapc2-moonshine-m3g

## Resumen

Moonshine student m3g es un modelo de reconocimiento automático del habla (ASR) en inglés, ajustado específicamente para el habla disártrica, es decir, la producida por personas con condiciones neurológicas como ELA, parálisis cerebral, síndrome de Down, párkinson o ictus. Lo desarrolla el usuario vanshnawander en el contexto del Speech Accessibility Project Challenge 2 (SAPC2), una competición orientada a mejorar la accesibilidad de los sistemas de voz para hablantes con diversidad funcional. El modelo parte de la familia Moonshine y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones adicionales.

Se trata de un modelo compacto: cuenta con 4.232.448 parámetros reales según los pesos en safetensors, lo que lo sitúa en la gama ultraligera, apta para despliegue en dispositivos con recursos limitados. La arquitectura es del tipo encoder-decoder de Moonshine, cargable mediante `MoonshineForConditionalGeneration` o `CohereAsrForConditionalGeneration` en transformers. El entrenamiento combina destilación de conocimiento desde un modelo profesor de mayor tamaño (m15s2) con un ajuste fino balanceado por etiología sobre el conjunto de datos SAPC2.

Su relevancia radica en que aborda un nicho poco cubierto por los ASR comerciales: el habla atípica. Los resultados publicados en la model card muestran un WER del 65,14% con beam search sobre el conjunto de desarrollo completo (47.929 grabaciones), lo que refleja la dificultad extrema de la tarea pero también establece una referencia reproducible para futuras mejoras en accesibilidad del habla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo Moonshine (transformers) |
| Parámetros totales | 4.232.448 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de decodificación de 200 s en evaluación) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato Hugging Face con config.json y tokenizer/processor) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine, un diseño encoder-decoder para reconocimiento de voz que procesa audio en bruto y genera transcripciones token a token. El checkpoint inicial se obtuvo recortando un modelo mayor de la familia (m3g_cut_from_m5g) y se ajustó mediante destilación de conocimiento desde un profesor más grande (m15s2) con un peso de destilación de 0,5. El ajuste fino se realizó durante una época con un learning rate máximo de 5e-05, muestreo balanceado por etiología con un máximo de dos repeticiones por ítem, y un optimizador SOAP por bloques (Adam en una base eigen de Shampoo) con pesos en FP32 y autocast BF16.

La receta de entrenamiento incluye políticas de empaquetado dinámico: hasta 768 ítems por lote, 4.608 segundos acolchados, un coste de atención de 60.000 y 98.304 tokens de decodificación, con acumulación de gradientes de 2 y semilla 20261030. El conjunto de datos es el del Speech Accessibility Project, compuesto por grabaciones en inglés de hablantes con ELA, parálisis cerebral, síndrome de Down, párkinson e ictus. El código de entrenamiento, destilación, RL y evaluación está disponible en el paquete `moonshine` del repositorio del proyecto, con checkpoints reanudables.

## Capacidades

- Reconocimiento automático del habla en inglés, con especial énfasis en habla disártrica y atípica.
- Transcripción de grabaciones de duración variable, desde 1-2 segundos hasta más de 35 segundos, aunque con degradación progresiva del WER en audios largos.
- Decodificación greedy y beam search (beam 4), con diferencias significativas de rendimiento entre ambas.
- Integración con la librería transformers mediante las clases `MoonshineForConditionalGeneration` y `CohereAsrForConditionalGeneration`.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue como servicio.
- No se documentan capacidades de tool calling, agentes, visión, audio multilingüe ni modo de razonamiento extendido.

## Casos de uso

- Subtitulación accesible para personas con habla disártrica: el modelo puede transcribir audio de hablantes con ELA o párkinson en entornos asistenciales, aprovechando su ajuste específico sobre estas etiologías y su licencia MIT para integrarse en productos de accesibilidad sin coste de licencia.
- Investigación en ASR para habla atípica: sirve como línea base reproducible para comparar nuevas técnicas de destilación o aumento de datos, dado que la model card publica métricas detalladas por duración y etiología sobre el conjunto de desarrollo oficial.
- Herramientas de comunicación aumentativa y alternativa (AAC): el modelo puede transcribir mensajes cortos de usuarios con parálisis cerebral o síndrome de Down, donde el WER en audios de 1-3 segundos (44-53%) es relativamente más favorable que en audios largos.
- Evaluación de accesibilidad en pipelines de voz: permite auditar sesgos de rendimiento por etiología en sistemas de dictado o asistentes de voz, comparando el WER por subgrupo (ELA 70,00%, párkinson 72,95%, ictus 62,11%).
- Despliegue en dispositivos de borde: con solo 4,2 millones de parámetros, es viable ejecutarlo en hardware de bajo consumo para transcripción local sin conexión, siempre que se acepte su limitada precisión en habla disártrica.
- Docencia y divulgación sobre ASR inclusivo: el modelo y su receta de entrenamiento documentada permiten ilustrar técnicas de destilación de conocimiento y balanceo de datos en cursos de aprendizaje automático aplicado al habla.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo completo (47.929 grabaciones), con decodificación de grabaciones completas en ventanas de 200 s y el normalizador de la competición frente a la mejor de las dos referencias:

| Decodificación | WER | CER | Transcripciones vacías | Truncadas por límite de tokens |
|---|---:|---:|---:|---:|
| Greedy | 71,13% | 55,24% | 0 | 46 |
| Beam 4 | 65,14% | 50,60% | 0 | 82 |

Transcripciones exactas: 24,72%; sustituciones 54,49%, deleciones 8,94%, inserciones 14,83% de las palabras de referencia (WER sin límite 78,26%).

WER por duración (beam search):

| Tramo | Grabaciones | WER | Cuota de errores |
|---|---:|---:|---:|
| 1-2 s | 670 | 53,45% | 0,29% |
| 2-3 s | 4.354 | 44,06% | 2,18% |
| 3-5 s | 14.700 | 47,91% | 10,40% |
| 5-8 s | 14.739 | 59,83% | 18,33% |
| 8-12 s | 7.023 | 72,07% | 15,07% |
| 12-20 s | 3.867 | 81,24% | 15,34% |
| 20-35 s | 1.657 | 88,48% | 16,62% |
| >35 s | 919 | 91,30% | 21,76% |

WER por etiología (beam search):

| Etiología | Grabaciones | WER | Cuota de errores |
|---|---:|---:|---:|
| ELA | 10.232 | 70,00% | 21,82% |
| Parálisis cerebral | 11.472 | 73,46% | 20,09% |
| Síndrome de Down | 7.719 | 68,24% | 10,99% |
| Párkinson | 14.543 | 72,95% | 42,28% |
| Ictus | 3.963 | 62,11% | 4,83% |

Transcripciones desbocadas (hipótesis de más de 1,5 veces la longitud de referencia): 2.410, el 12,33% de todos los errores; transcripciones truncadas: 904. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño de 4,2 millones de parámetros; en la práctica, el cuello de botella es el procesador de audio y la longitud de las ventanas de decodificación, no los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; tarjetas de consumo como RTX 3060, RTX 4060 o RTX 4090 pueden ejecutarlo con holgura. También es viable en CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos con suficiente memoria para el runtime de transformers.
- Opciones de despliegue: transformers (nativo), endpoints compatibles según el tag del repositorio; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. Como referencia cualitativa, se puede situar frente a alternativas genéricas de ASR en inglés:

| Modelo | Parámetros | Contexto | WER en habla disártrica | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moonshine student m3g (SAPC2) | 4,2 M | No disponible | 65,14% (beam 4, Dev SAPC2) | MIT | Hugging Face |
| Whisper (variantes pequeñas) | No disponible en esta ficha | No disponible | No disponible | MIT | Hugging Face |
| Wav2Vec2 / HuBERT ajustados | No disponible en esta ficha | No disponible | No disponible | Variable | Hugging Face |

Los datos de los modelos alternativos no están disponibles en la información proporcionada; la comparación cuantitativa queda pendiente.

## Limitaciones y advertencias

- Precisión limitada: un WER del 65,14% con beam search implica que aproximadamente dos de cada tres palabras son incorrectas en el conjunto de desarrollo; no es apto para transcripción de producción sin revisión humana.
- Degradación con la duración: el WER sube del 44,06% en audios de 2-3 segundos al 91,30% en audios de más de 35 segundos, y los audios largos concentran la mayor parte de los errores.
- Problema de transcripciones desbocadas: el 12,33% de los errores corresponden a hipótesis que superan 1,5 veces la longitud de referencia, lo que puede generar salidas infladas o repetitivas.
- Solo inglés: no se documenta soporte multilingüe.
- Sesgos por etiología: el rendimiento varía entre subgrupos (ictus 62,11% frente a parálisis cerebral 73,46%), lo que exige validación específica antes de desplegar en una población concreta.
- Riesgo de alucinación: como todo modelo generativo de ASR, puede producir texto plausible no presente en el audio, especialmente en segmentos ruidosos o con habla muy atípica.
- Licencia MIT: permite uso comercial y modificación sin restricciones adicionales, pero no exime de validar el rendimiento en el dominio de aplicación.
- Contexto y ventanas de evaluación limitadas a 200 s: no se especifica la longitud máxima de audio soportada de forma nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/sapc2-moonshine-m3g
- Speech Accessibility Project Challenge 2 (SAPC2): no disponible en la información proporcionada.
- Repositorio del proyecto con el paquete `moonshine`: no disponible en la información proporcionada.
- Paper o blog del modelo: no disponible en la información proporcionada.
