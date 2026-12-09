# vanshnawander/sapc2-moonshine-m2s

## Resumen

Moonshine student m2s es un modelo de reconocimiento automático del habla (ASR) de tipo encoder-decoder, afinado específicamente para el Speech Accessibility Project Challenge 2 (SAPC2). El objetivo del reto es transcribir habla en inglés de personas con condiciones que afectan a la producción vocal: esclerosis lateral amiotrófica (ALS), parálisis cerebral, síndrome de Down, enfermedad de Parkinson y accidente cerebrovascular. El modelo lo publica el usuario vanshnawander sobre la arquitectura Moonshine y se distribuye con licencia MIT.

Se trata de un modelo muy pequeño: 2.025.120 parámetros totales según los pesos en safetensors. Es un estudiante destilado de un profesor mayor (m2s_cut_from_m3g como inicialización y un checkpoint m15s2 como teacher), entrenado una sola época con destilación de conocimiento. Su relevancia es doble: por un lado, aborda un dominio infravalorado como es el habla atípica o disártrica; por otro, demuestra que un modelo de dos millones de parámetros puede desplegarse en entornos con recursos muy limitados.

Los resultados publicados son modestos: WER del 88,37 % en el conjunto Dev completo (47.929 grabaciones), con una tasa de transcripciones exactas del 6,86 %. Es, por tanto, un checkpoint de investigación y de punto de partida, no un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo Moonshine (transformer) |
| Parametros totales | 2.025.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de decodificación de 200 s en evaluación) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP32/BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato Hugging Face, compatible con transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine, una familia de modelos ASR encoder-decoder concebida para ser ligera y eficiente en inferencia. El checkpoint se carga con `transformers` mediante `MoonshineForConditionalGeneration` o `CohereAsrForConditionalGeneration`. Con 2,03 millones de parámetros, el encoder procesa el audio y el decoder genera la transcripción de forma autorregresiva.

El entrenamiento consistió en una única época de destilación de conocimiento desde un modelo profesor mayor, con un peso de destilación (`kd_weight`) de 0,5 y un learning rate máximo de 5e-5. Se aplicó un muestreo balanceado por etiología con un máximo de dos repeticiones por ítem (`balanced: true`, `balance_max_repeats: 2`), una política de lotes de 768 ítems, 4.608 segundos con padding, 98.304 tokens de decoder y acumulación de gradiente de 2. El optimizador fue SOAP bloqueado (Adam en una eigenbase de Shampoo) con pesos en FP32 y autocast en BF16, semilla 20261030. El código de entrenamiento, destilación, RL y evaluación está en el paquete `moonshine` del repositorio del proyecto, con checkpoints reanudables.

## Capacidades

- Reconocimiento automático del habla en inglés, orientado específicamente a habla disártrica.
- Transcripción de grabaciones de hablantes con ALS, parálisis cerebral, síndrome de Down, Parkinson y accidente cerebrovascular.
- Procesamiento de audio de duración variable, desde 1-2 segundos hasta más de 35 segundos por grabación.
- Salida de texto plano mediante decodificación greedy.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documenta visión, audio adicional ni modo de razonamiento explícito.

## Casos de uso

- Investigación en ASR para habla atípica: sirve como línea base reproducible para comparar técnicas de destilación y aumento de datos en el dominio SAPC2, dado que el checkpoint, la receta y el código de evaluación están publicados.
- Prototipado de accesibilidad en entornos con pocos recursos: con 2 millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja para experimentar con interfaces de voz-a-texto en dispositivos embebidos.
- Generación de transcripciones preliminares para revisión humana: en flujos donde un transcriptor humano corrige la salida, el modelo puede reducir el tiempo de tecleado, aunque su WER elevado exige revisión completa.
- Evaluación de destilación de conocimiento: el par profesor-estudiante documentado permite estudiar cuánto rendimiento se retiene al comprimir un modelo ASR grande en uno de 2 M de parámetros.
- Análisis por etiología: el desglose de WER por condición (Parkinson 90,62 %, ALS 88,61 %, parálisis cerebral 87,66 %, síndrome de Down 84,85 %, accidente cerebrovascular 81,76 %) permite identificar subgrupos donde hace falta más datos o ajuste fino.
- Docencia y experimentación con `transformers`: al cargarse con la API estándar de Hugging Face, es útil para demostrar pipelines de ASR y ajuste fino en cursos y talleres.

## Benchmarks y rendimiento

Evaluación sobre el conjunto Dev completo (47.929 grabaciones), decodificación por grabación completa con ventanas de 200 s y scorer rápido de la competición (normalizador propio, mejor de las dos referencias; diferencia de ~0,1 puntos respecto al scorer oficial SCTK).

| Decodificación | WER | CER | Transcripciones vacías | Truncadas por límite de tokens |
|---|---:|---:|---:|---:|
| greedy | 88,37 % | 76,86 % | 85 | 466 |

Desglose de errores: transcripciones exactas 6,86 %; sustituciones 62,89 %, deleciones 18,51 %, inserciones 45,51 % de las palabras de referencia (WER sin límite 126,91 %). Transcripciones desbocadas (hipótesis superior a 1,5 veces la longitud de referencia): 4.976, el 47,79 % de todos los errores; truncadas: 4.559.

WER por duración:

| Duración | Grabaciones | WER | Cuota de errores |
|---|---:|---:|---:|
| 1-2 s | 670 | 75,84 % | 0,28 % |
| 2-3 s | 4.354 | 74,44 % | 2,41 % |
| 3-5 s | 14.700 | 76,65 % | 10,59 % |
| 5-8 s | 14.739 | 82,68 % | 15,98 % |
| 8-12 s | 7.023 | 88,70 % | 11,84 % |
| 12-20 s | 3.867 | 92,98 % | 12,35 % |
| 20-35 s | 1.657 | 97,26 % | 18,25 % |
| >35 s | 919 | 99,31 % | 28,29 % |

WER por etiología:

| Etiología | Grabaciones | WER | Cuota de errores |
|---|---:|---:|---:|
| ALS | 10.232 | 88,61 % | 22,52 % |
| Parálisis cerebral | 11.472 | 87,66 % | 17,64 % |
| Síndrome de Down | 7.719 | 84,85 % | 9,49 % |
| Parkinson | 14.543 | 90,62 % | 46,23 % |
| Accidente cerebrovascular | 3.963 | 81,76 % | 4,12 % |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (2,03 M de parámetros, ~8 MB de pesos), más el coste de activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada son suficientes.
- Cabe en cualquier GPU de consumo e incluso en CPU; el cuello de botella será el procesado de audio, no el modelo.
- Opciones de despliegue: `transformers` (carga con `MoonshineForConditionalGeneration` o `CohereAsrForConditionalGeneration`); no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Dado el tamaño, se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, la familia Moonshine incluye variantes mayores (el checkpoint inicial procede de un modelo m3g y el profesor de un m15s2), pero no se han publicado sus métricas en esta ficha. Tampoco hay comparación con Whisper u otros ASR en el material disponible.

| Modelo | Parámetros | Contexto | WER (SAPC2 Dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine student m2s | 2,03 M | no disponible | 88,37 % | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo para uso real: WER del 88,37 % y solo un 6,86 % de transcripciones exactas en el conjunto Dev. No es apto para producción sin revisión humana.
- Alto porcentaje de transcripciones desbocadas (47,79 % de todos los errores) y truncadas (4.559), lo que indica problemas de control de longitud en la decodificación.
- El WER empeora con la duración: del 75,84 % en grabaciones de 1-2 s al 99,31 % en las de más de 35 s, con el 28,29 % de los errores concentrados en este último tramo.
- Diferencias notables por etiología: Parkinson concentra el 46,23 % de los errores, con un WER del 90,62 %.
- Solo inglés; no hay soporte multilingüe documentado.
- Entrenado únicamente sobre el dominio SAPC2 (habla disártrica); su comportamiento en habla típica no está documentado y probablemente sea deficiente.
- Licencia MIT: permite uso comercial, pero el rendimiento no justifica su uso en producción sin un ajuste fino adicional.
- Riesgo de alucinación y de salidas repetitivas o desbocadas, evidenciado por las métricas de inserciones (45,51 %) y transcripciones runaway.
- Sin datos publicados sobre sesgos demográficos más allá del desglose por etiología.
- Modelo de investigación con 32 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/sapc2-moonshine-m2s
- Speech Accessibility Project Challenge 2 (SAPC2): no disponible en la información proporcionada
- Repositorio del proyecto con el paquete `moonshine`: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
