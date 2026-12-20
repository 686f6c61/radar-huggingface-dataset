# Trelis/streaming-multispeaker-transcription-1

## Resumen

Trelis Streaming Multi-Speaker Transcription 1 es un modelo de reconocimiento automático del habla (ASR) en streaming, de tipo causal y multihablante, desarrollado por Trelis. Su propuesta principal es transcribir audio en directo con separación de hablantes (diarización) integrada, soportando hasta 14 hablantes simultáneos con una latencia de chunk de 480 ms y un retardo mediano de 1,5 a 1,6 s desde el fin de la palabra hasta la etiqueta final de hablante en la API alojada.

El modelo se publica con arquitectura Qwen3-ASR (según el tag `qwen3_asr` del Hub) y aproximadamente 2.038 millones de parámetros totales (2,04 B), con pesos en formato safetensors y un repositorio de 8,3 GB. Cubre nueve idiomas declarados para streaming multihablante (inglés, español, portugués, francés, alemán, árabe, hindi, japonés y mandarín) y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque combina en un único modelo dos tareas que tradicionalmente se resolvían con pipelines separados (ASR y diarización), manteniendo estabilidad de etiquetas de hablante durante el streaming (100,0 % de estabilidad parcial de hablante según el autor) y ofreciendo un conmutador en tiempo de ejecución entre transcripción literal (`verbatim`) y limpia (`clean`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (tag `qwen3_asr`), modelo causal de streaming con diarización integrada |
| Parametros totales | 2.038.052.480 (≈ 2,04 B, según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | en, es, pt, fr, de, ar, hi, ja, zh (streaming multihablante); paridad en 20 idiomas para streaming de un solo hablante según el autor |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo con la familia Qwen3-ASR y lo describe como un sistema causal de streaming para transcripción multihablante, con capacidad de diarización en línea. El diseño procesa el audio por chunks de 480 ms y produce etiquetas de hablante de forma incremental, lo que permite mantener hasta 14 hablantes concurrentes sin esperar al final de la grabación. Incluye un modo `verbatim` (conserva muletillas y vacilaciones) y un modo `clean` (transcripción depurada), conmutables en tiempo de ejecución en el mismo endpoint.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas más allá del esquema causal de streaming y la diarización integrada. Tampoco se especifica si el modelo emplea decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Reconocimiento automático del habla en streaming causal con chunks de 480 ms.
- Diarización multihablante en línea con hasta 14 hablantes simultáneos.
- Estabilidad parcial de etiquetas de hablante del 100,0 % según las mediciones del autor.
- Conmutación en tiempo de ejecución entre modo `verbatim` y modo `clean`.
- Cobertura multilingüe en streaming multihablante para inglés, español, portugués, francés, alemán, árabe, hindi, japonés y mandarín.
- Paridad en 20 idiomas para streaming de un solo hablante (según la model card).
- Integración mediante API WebSocket alojada en Trelis.com.
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en directo: el modelo procesa audio por chunks de 480 ms y asigna etiquetas de hablante en línea, lo que permite generar actas con atribución de intervenciones sin post-procesado de diarización.
- Atención al cliente con análisis en tiempo real: con hasta 14 hablantes concurrentes y 1,5-1,6 s de retardo mediano hasta la etiqueta final, es adecuado para supervisión de llamadas y detección de turnos de palabra en contact centers.
- Subtitulado y accesibilidad en streaming: la latencia de chunk de 480 ms y la salida incremental permiten alimentar subtítulos en vivo en eventos, clases o retransmisiones.
- Sistemas de grabación legal o sanitaria con separación de intervinientes: la diarización integrada y el modo `verbatim` facilitan transcripciones literales con atribución de hablante en entornos con varios participantes.
- Pipelines de análisis de audio multilingüe: la cobertura de nueve idiomas en modo multihablante permite procesar grabaciones mixtas (por ejemplo, español-inglés) sin cambiar de modelo.
- Integración en aplicaciones WebSocket: la API alojada permite conectar clientes en tiempo real (navegador, móvil, backend) para transcripción continua con conmutación de modo `verbatim`/`clean` según el caso de uso.
- Evaluación comparativa de sistemas ASR: los benchmarks públicos (NOTSOFAR-1, AMI+ICSI, AppTek-28) permiten usar el modelo como referencia en estudios de diarización en streaming.

## Benchmarks y rendimiento

Métricas publicadas por el autor en modo streaming causal de 480 ms sobre 178/178 grabaciones completas. La métrica principal es Weighted cpWER (menor es mejor): 0,35 × NOTSOFAR-1 + 0,35 × AMI+ICSI + 0,30 × AppTek-28.

| Sistema | Weighted cpWER | NOTSOFAR-1 (129 llamadas) | AMI+ICSI (21 llamadas) | AppTek-28 (28 llamadas) | Word-to-Diarized p50 | Estabilidad parcial de hablante |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Trelis streaming-multispeaker-transcription-1 (`verbatim`) | 19,89 % | 28,11 % | 16,67 % | 14,07 % | 1,5-1,6 s | 100,0 % |
| Trelis streaming-multispeaker-transcription-1 (`clean`) | 19,93 % | 28,14 % | 16,65 % | 14,17 % | 1,5-1,6 s | 100,0 % |
| ElevenLabs Scribe v3 Live (`diarize=true`) | 24,60 % | 41,75 % | 19,32 % | 10,62 % | 12,5-16,9 s | 93,0 %-99,5 % |

Benchmarks internos (Zero Data Retention): sobre 35 grabaciones multihablante multilingües (de 2 a 12 hablantes, en inglés, español, portugués, árabe, hindi y japonés), el modelo completa 35/35 llamadas con 100,0 % de estabilidad parcial de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 2,04 B parámetros en safetensors (repositorio de 8,3 GB) requiere del orden de 4-5 GB en FP16/BF16 y menos en cuantizaciones de 8 o 4 bits, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponible. No se especifican GPU concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la model card promociona la API WebSocket alojada en Trelis.com; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 480 ms de latencia de chunk y 1,5-1,6 s de retardo mediano desde fin de palabra hasta etiqueta final de hablante en la API alojada. No se publica throughput (por ejemplo, factor de tiempo real) para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Weighted cpWER) | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Trelis streaming-multispeaker-transcription-1 | ≈ 2,04 B | No disponible | 19,89 % (`verbatim`) / 19,93 % (`clean`) | Apache 2.0 | Pesos en Hugging Face + API alojada |
| ElevenLabs Scribe v3 Live (`diarize=true`) | No disponible | No disponible | 24,60 % | No disponible (servicio comercial) | API comercial |
| Otras alternativas de ASR multihablante | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparador con datos en la información disponible es ElevenLabs Scribe v3 Live. Trelis obtiene mejor Weighted cpWER global (19,89 % frente a 24,60 %), mejor NOTSOFAR-1 (28,11 % frente a 41,75 %) y mejor AMI+ICSI (16,67 % frente a 19,32 %), mientras que ElevenLabs es mejor en AppTek-28 (10,62 % frente a 14,07 %). Trelis también presenta menor latencia hasta la etiqueta de hablante (1,5-1,6 s frente a 12,5-16,9 s) y mayor estabilidad parcial de hablante (100,0 % frente a 93,0-99,5 %).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de robustez ante audio ruidoso o silencios largos.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; la cobertura multihablante se limita a nueve idiomas declarados, y la paridad de 20 idiomas se refiere solo a streaming de un solo hablante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la API alojada de Trelis, que se rige por su propia política de precios y servicio.
- Despliegue: no se documentan instrucciones de inferencia local ni requisitos de hardware; el uso en producción parece orientado a la API WebSocket alojada.
- Caveats para producción: los benchmarks son mediciones del autor sobre conjuntos concretos (178 grabaciones) y no se han verificado de forma independiente en la información disponible; el rendimiento en dominios distintos (audio telefónico de baja calidad, acentos no cubiertos, solapamiento severo de hablantes) no está documentado.
- El modelo se publica con 182 descargas y 8 likes en el Hub, por lo que la validación comunitaria es todavía limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/streaming-multispeaker-transcription-1
- API alojada, documentación y precios: https://trelis.com/api/streaming-multispeaker-transcription/
- Sitio de Trelis: https://trelis.com
