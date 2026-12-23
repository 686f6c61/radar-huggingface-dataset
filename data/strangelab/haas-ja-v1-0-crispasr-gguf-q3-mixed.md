# strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed

## Resumen

Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed es una cuantización en formato GGUF (Q3 mixta) de un modelo de reconocimiento automático del habla (ASR) especializado en japonés, publicado por el usuario strangelab y derivado de cstr/Haas-ja-v1.0-GGUF. El modelo está orientado a la transcripción de audio en japonés y a la generación de subtítulos en formato SRT, y se distribuye específicamente para su uso con CrispASR, una herramienta de transcripción y subtitulado basada en la librería ggml.

La propuesta principal de esta variante es reducir el tamaño de descarga de los pesos un 23,6 % respecto a la cuantización Q4_K de referencia (295,1 MB frente a 386,4 MB), manteniendo una calidad de transcripción muy cercana en términos de ediciones de caracteres sobre varios conjuntos de prueba en japonés. Con 615.896.096 parámetros de pesos completos según los metadatos del Hub y un repositorio de 0,3 GB, es un modelo compacto pensado para ejecutarse en hardware modesto, incluso en CPU, lo que lo hace relevante para flujos de subtitulado local sin depender de servicios en la nube.

La ficha se centra en lo que el autor declara en la model card y en los metadatos del Hub; no se dispone de información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR en formato ggml/GGUF; arquitectura interna no declarada) |
| Parametros totales | 615.896.096 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3 mixta (esta variante); el modelo base dispone de Q4_K y Q8_0 según los benchmarks declarados |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería ggml) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (tipo de red, mecanismo de atención, encoder/decoder) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo único que indican los metadatos es que se trata de un modelo de reconocimiento automático del habla en formato GGUF, derivado mediante cuantización de cstr/Haas-ja-v1.0-GGUF, y que esta variante concreta aplica una cuantización Q3 mixta.

La innovación destacable de esta publicación es precisamente la estrategia de cuantización mixta en Q3, que reduce el tamaño de descarga un 23,6 % respecto a Q4_K (295,1 MB frente a 386,4 MB) con una degradación mínima en las métricas de edición de caracteres declaradas por el autor. El modelo está empaquetado para CrispASR, una herramienta que genera subtítulos SRT a partir de audio, con soporte para división de líneas por puntuación (por ejemplo, a 50 caracteres) y tolerancia de cobertura de 250 ms en las pruebas declaradas.

## Capacidades

- Reconocimiento automático del habla en japonés (pipeline automatic-speech-recognition).
- Generación de subtítulos en formato SRT a partir de audio, con división de líneas por puntuación configurable.
- Transcripción de audio de conversaciones multi-turno y de lecturas continuas (según los conjuntos de prueba declarados: FM Amagasaki, J-WAVE, IngCrowd, LibriVox y clips de lectura y actuación).
- Ejecución local mediante la librería ggml, sin dependencia de servicios en la nube.
- No se declara soporte de tool calling, function calling, agentes, visión, audio de entrada más allá del ASR, ni modo de razonamiento.

## Casos de uso

- Subtitulado automático de vídeo en japonés: el modelo genera archivos SRT directamente desde el audio, con opciones de división de líneas por puntuación (50 caracteres en las pruebas declaradas) y control de duración de las cues, lo que lo hace adecuado para canales de vídeo, podcasts o material educativo en japonés.
- Transcripción de programas de radio y emisiones en directo: los conjuntos de prueba declarados incluyen emisiones de FM Amagasaki y J-WAVE, por lo que el modelo está evaluado en audio de radio real con ruido y locución continua.
- Actas y transcripciones de conversaciones: las pruebas sobre conversaciones de IngCrowd (dos conversaciones continuas, 1969 caracteres de referencia) indican que el modelo está pensado para diálogo multi-turno, útil para actas de reuniones o entrevistas en japonés.
- Audiolibros y lecturas: las pruebas sobre dos lecturas continuas de LibriVox (1109 caracteres de referencia) muestran que el modelo también se ha evaluado en locución leída, útil para transcribir audiolibros o material narrado.
- Procesamiento por lotes en servidores modestos: con 295,1 MB de pesos en Q3 mixta, el modelo puede ejecutarse en CPU o en GPU de gama baja para pipelines de transcripción masiva sin coste de API.
- Integración en herramientas de edición de subtítulos: al estar empaquetado para CrispASR, se puede usar como motor de transcripción dentro de flujos de edición que necesiten cues con límites de caracteres y duración (por ejemplo, cues de más de 24 caracteres o más de 6 segundos según las métricas declaradas).
- Transcripción de clips cortos de lectura y actuación: las pruebas sobre 48 + 48 clips de lectura y actuación (1809 y 1844 caracteres de referencia) indican un uso adecuado para material de locución corta, como anuncios o fragmentos de doblaje.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index de la model card (no verificados). Las métricas de ediciones de caracteres son recuentos absolutos contra transcripciones de referencia; menor es mejor. La comparación es entre esta variante Q3 mixta y la cuantización Q4_K de referencia.

| Conjunto de prueba | Caracteres de referencia | Ediciones Q3 mixta | Ediciones Q4_K | Diferencia |
|---|---|---|---|---|
| FM Amagasaki | 2540 | 201 | 217 | -16 |
| J-WAVE | 2266 | 163 | 154 | +9 |
| IngCrowd (dos conversaciones) | 1969 | 558 | 565 | -7 |
| Primeros 48 clips de lectura y actuación | 1809 | 78 | 76 | +2 |
| 48 clips adicionales de lectura y actuación | 1844 | 73 | 70 | +3 |
| Dos lecturas continuas de LibriVox | 1109 | 194 | 186 | +8 |

| Métrica | Q3 mixta | Q4_K |
|---|---|---|
| Descarga de pesos (MB) | 295,1 | 386,4 |
| Reducción de descarga vs Q4_K (%) | 23,6 | — |

Evaluación adicional declarada sobre cinco extractos de conversación en japonés (IngCrowd/japanese-themed-dialogue, CrispASR 0.8.59 en macOS, división por puntuación a 50 caracteres, tolerancia de cobertura de 250 ms): 5 conversaciones, 581,26 s de audio, 3597 caracteres de referencia normalizados, 99 turnos de referencia de hasta un segundo. Resultados declarados:

| Configuración | Ediciones de caracteres | Turnos cortos sin cue | Habla sin cubrir (s) |
|---|---|---|---|
| Compacta | 1089 | 7 | 36,16 |
| Q4_K original | 1105 | 9 | 40,67 |
| Q4_K diálogo | 1225 | 16 | 61,43 |
| Q8_0 diálogo | 1189 | 14 | 57,29 |

Métricas de cues declaradas para la CLI compacta sin flags de división: 89 cues totales, 46 cues de más de 24 caracteres, 39 cues de más de 6 segundos y 12 cues de menos de 1 segundo. Para el editor compacto estándar: 125 cues totales, 55 de más de 24 caracteres, 35 de más de 6 segundos y 18 de menos de 1 segundo.

No se han publicado resultados de benchmarks estándar (WER/CER sobre corpus públicos como Common Voice o JSUT) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 295,1 MB de pesos en Q3 mixta, la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU con unos pocos GB de VRAM es suficiente, y también es viable la ejecución en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en hardware integrado.
- Opciones de despliegue: CrispASR (herramienta objetivo declarada), y en general cualquier runtime compatible con GGUF/ggml (llama.cpp y derivados). No se declara soporte específico de vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única comparación disponible es interna, entre esta variante Q3 mixta y las cuantizaciones Q4_K y Q8_0 del mismo modelo base (ver sección de benchmarks). No se han facilitado datos de otros modelos ASR en japonés (por ejemplo, Whisper o modelos especializados) para establecer una comparativa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed | 615.896.096 | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Haas-ja-v1.0-GGUF (Q4_K) | no disponible | no disponible | Apache 2.0 (según modelo base) | Hugging Face (GGUF) |
| Haas-ja-v1.0-GGUF (Q8_0) | no disponible | no disponible | Apache 2.0 (según modelo base) | Hugging Face (GGUF) |

## Limitaciones y advertencias

- Sesgos conocidos: no se declaran sesgos específicos en la información disponible.
- Riesgo de alucinación: no se cuantifica; en ASR, el riesgo se traduce en sustituciones, omisiones e inserciones de texto, reflejadas en las métricas de ediciones de caracteres declaradas (por ejemplo, 558 ediciones sobre 1969 caracteres de referencia en IngCrowd).
- Limitaciones de idioma: el modelo solo declara soporte de japonés (ja); no se garantiza su funcionamiento en otros idiomas.
- Limitaciones de cobertura temporal: en las pruebas declaradas sobre conversaciones, quedan 36,16 s de habla sin cubrir con la configuración compacta (40,67 s con Q4_K original y 61,43 s con Q4_K diálogo), lo que indica que pueden perderse fragmentos de audio en conversaciones densas.
- Limitaciones de formato de subtítulos: la CLI compacta sin flags de división genera 46 cues de más de 24 caracteres y 39 cues de más de 6 segundos sobre 89 cues totales, por lo que puede requerir ajuste de parámetros de división para cumplir normas de subtitulado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se declaran restricciones adicionales.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados; el modelo está empaquetado específicamente para CrispASR y su uso con otros runtimes GGUF no está documentado; no se dispone de información sobre la arquitectura ni sobre el modelo base más allá de su identificador.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed
- Modelo base: https://huggingface.co/cstr/Haas-ja-v1.0-GGUF
- Model card y mediciones del autor: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed/blob/5443dc277a8e93e4f7297cba46ffd20ea561b652/README.md
- Dataset de evaluación declarado: https://huggingface.co/datasets/IngCrowd/japanese-themed-dialogue
