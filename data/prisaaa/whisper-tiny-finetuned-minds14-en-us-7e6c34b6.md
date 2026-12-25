# prisaaa/whisper-tiny-finetuned-minds14-en-us-7e6c34b6

## Resumen

`whisper-tiny-finetuned-minds14-en-us-7e6c34b6` es un ajuste fino de `openai/whisper-tiny`, el modelo de reconocimiento automatico del habla de codigo abierto de OpenAI, realizado por el usuario `prisaaa`. El modelo esta especializado en la transcripcion de consultas bancarias en ingles estadounidense, tomando como base el conjunto de datos MInDS-14 de PolyAI (configuracion `en-US`). Con 37.760.640 parametros y un tamano de repositorio de 0,2 GB, se trata de un modelo pequeno orientado a despliegues ligeros.

El ajuste se ha realizado sobre las primeras 450 grabaciones del split de entrenamiento y se ha evaluado sobre las 113 restantes. El resultado declarado por el autor es un WER normalizado de 0,311 y un WER ortografico de 0,341 sobre ese subconjunto de evaluacion. Es relevante como ejemplo de adaptacion de bajo coste de Whisper Tiny a un dominio muy concreto (atencion bancaria telefónica), pero sus metricas no permiten extrapolar su rendimiento fuera de ese dominio.

La ficha se publica con fines de evaluacion tecnica; la informacion disponible es escasa y se limita a la model card y a los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; entrada de audio de hasta 30 segundos a 16 kHz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-tiny`, un transformer encoder-decoder para reconocimiento automatico del habla que procesa espectrogramas Mel de audio y genera transcripciones token a token. Los pesos originales de Whisper Tiny tienen 37.760.640 parametros, coherente con los metadatos del Hub. No se ha documentado en la informacion disponible ningun cambio estructural sobre la arquitectura base.

El ajuste fino se realizo con `generated_from_trainer` (Transformers) usando el conjunto `PolyAI/minds14`, configuracion `en-US`. Se emplearon las primeras 450 grabaciones del split de entrenamiento para entrenar y las 113 restantes para evaluacion y seleccion de checkpoint. El audio se remuestreo a 16 kHz y se relleno o trunco a 30 segundos. La configuracion de entrenamiento indicada en la model card es: tasa de aprendizaje maxima de 1e-05, 6 epocas, semilla 42, tamano de lote efectivo de 16 en una sola GPU y checkpoint restaurado `checkpoint-145`. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Reconocimiento automatico del habla en ingles (audio a texto) sobre grabaciones de hasta 30 segundos a 16 kHz.
- Especializacion declarada por el autor en consultas bancarias en ingles estadounidense (dominio MInDS-14, configuracion `en-US`).
- Generacion de transcripciones con texto normalizado o conservando ortografia, mayusculas y puntuacion originales (segun el autor, la metrica `wer_ortho` preserva estos elementos).
- Integracion con la libreria `transformers` mediante el pipeline `automatic-speech-recognition`.
- Compatible con endpoints del Hub (`endpoints_compatible` en los tags).
- No se declara soporte de tool calling, agentes, vision, audio de entrada multimodal ni modos de razonamiento extendido.
- Multilingue: no; el modelo declara unicamente ingles.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente bancaria: el modelo se ha ajustado sobre grabaciones de consultas bancarias de MInDS-14, por lo que puede emplearse para pasar a texto llamadas de clientes sobre saldos, transferencias o productos financieros en ingles estadounidense, siempre dentro de segmentos de audio de hasta 30 segundos.
- Generacion de subtitulos o actas de contact center: al integrarse via pipeline de `transformers`, permite transcribir locuciones cortas en tiempo cuasi real en entornos con recursos limitados gracias a sus 37,7 millones de parametros.
- Prototipado rapido de pipelines ASR: la arquitectura Whisper Tiny y el peso de 0,2 GB permiten desplegar en CPU o GPUs de gama baja para validar flujos de transcripcion antes de invertir en modelos mayores.
- Analisis de encuestas de voz internas: util para transcribir respuestas abiertas registradas en el dominio bancario en ingles, con la advertencia de que el rendimiento fuera de ese dominio no esta garantizado.
- Clasificacion y enrutado de llamadas: la transcripcion resultante puede alimentar un clasificador posterior de intenciones (el modelo solo genera texto; el enrutado se haria con un componente adicional).
- Evaluacion comparativa de ajustes finos: su model-index declarado y el particionado 450/113 lo convierten en un punto de referencia dentro de experimentos de fine-tuning de Whisper Tiny sobre MInDS-14.
- Despliegue en dispositivos con memoria reducida: con 0,2 GB de repositorio, es viable ejecutarlo en entornos donde no caben modelos Whisper mayores (small, medium, large).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card, sobre el subconjunto de evaluacion (113 grabaciones, `train[450:]` del split de entrenamiento de MInDS-14, configuracion `en-US`). Ninguno de los valores esta marcado como verificado (`verified: false`).

| Metrica | Valor | Dataset / split | Notas |
|---|---|---|---|
| WER (normalizado con BasicTextNormalizer de Whisper) | 0,3111 | MInDS-14 `en-US`, split `train[450:]` | No verificado |
| WER ortografico (`wer_ortho`) | 0,3411 | MInDS-14 `en-US`, split `train[450:]` | No verificado; conserva ortografia, mayusculas y puntuacion originales |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 37,76 millones de parametros (aproximadamente 0,15 GB en fp32 solo de pesos; el repositorio ocupa 0,2 GB), el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer, aunque no se han publicado mediciones de memoria.
- GPU recomendadas: no disponible como recomendacion del autor. Por tamano, cabe en cualquier GPU de consumo actual, desde integradas hasta RTX 4090, y tambien en CPU.
- Cabe en GPU consumer: si, por tamano; no se indican modelos concretos probados.
- Opciones de despliegue: `transformers` con pipeline `automatic-speech-recognition` (declarado en la model card); compatibilidad con endpoints del Hub (`endpoints_compatible`). Otras opciones como `llama.cpp`, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `prisaaa/whisper-tiny-finetuned-minds14-en-us-7e6c34b6` | 37,76 M | Audio hasta 30 s a 16 kHz | WER 0,311; WER ortografico 0,341 en MInDS-14 `en-US` (evaluacion de 113 muestras, no verificado) | no disponible | Hub de Hugging Face |
| `openai/whisper-tiny` (modelo base) | 37,76 M | Audio hasta 30 s | No disponible en la informacion proporcionada para MInDS-14 | no disponible | Hub de Hugging Face |
| Otros modelos Whisper (small, medium, large) | no disponible | Audio hasta 30 s | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de cifras de otros modelos ajustados a MInDS-14 para una comparativa cuantitativa completa.

## Limitaciones y advertencias

- Dominio muy restringido: el autor advierte explicitamente de que los resultados sobre este pequeno conjunto especifico pueden no generalizarse a otros tipos de habla. El modelo no debe usarse como ASR general sin validacion previa.
- Evaluacion no verificada: las metricas del model-index tienen `verified: false` y provienen de un unico subconjunto de 113 muestras, lo que reduce su fiabilidad estadistica.
- Riesgo de alucinacion y errores de transcripcion: con un WER del 31 % en su propio dominio de evaluacion, se esperan errores frecuentes en palabras y entidades (nombres, numeros de cuenta, importes), por lo que no es adecuado para tareas donde la exactitud literal sea critica.
- Idioma: solo ingles (`en`), y el ajuste se realizo sobre la configuracion `en-US` de MInDS-14; no hay soporte declarado para otros idiomas o acentos.
- Longitud de audio: la entrada se trunca o rellena a 30 segundos, por lo que grabaciones mas largas deben segmentarse manualmente.
- Licencia no disponible: no se indica licencia del ajuste ni del modelo base en la informacion proporcionada; antes de un uso comercial o en produccion es imprescindible verificar las condiciones de ambos.
- Popularidad y mantenimiento: el modelo tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-25), lo que sugiere un artefacto experimental sin soporte ni mantenimiento documentado.
- Cuantizaciones y herramientas de despliegue: no se declara soporte de formatos GGUF ni de cuantizaciones, por lo que no hay garantias sobre su uso con `llama.cpp` u otros motores.
- Sin fase de alineamiento documentada: no consta RLHF/DPO ni evaluacion de sesgos; no se han publicado analisis de sesgos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prisaaa/whisper-tiny-finetuned-minds14-en-us-7e6c34b6
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset MInDS-14 (PolyAI/minds14): https://huggingface.co/datasets/PolyAI/minds14
