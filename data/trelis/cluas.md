# Trelis/Cluas

## Resumen

Cluas es un modelo de reconocimiento automático del habla (ASR) para irlandés (Gaeilge) e inglés, desarrollado por Trelis Research. Se trata de un ajuste fino del modelo `Qwen/Qwen3-ASR-1.7B`, con un total de 2.038.052.480 parámetros en BF16, publicado bajo licencia Apache 2.0. Su objetivo es cubrir una laguna importante: el irlandés es una lengua con pocos recursos y una ortografía compleja (fadas, mutaciones iniciales, mayúsculas), y los modelos ASR multilingües generalistas rinden de forma notablemente peor en esta lengua.

El modelo destaca por producir ortografía irlandesa completa y correcta, manteniendo al mismo tiempo una precisión sólida en inglés con detección automática de idioma entre ambos. Incorpora etiquetas de control para gestionar la preservación o supresión de muletillas y el formato de los números (dígitos o palabras), lo que resulta útil en flujos de transcripción profesional. Se sirve de forma nativa en `transformers` (a partir de la versión 5.26) y en `vLLM` (a partir de 0.34.0 con soporte de audio).

La relevancia actual radica en su rendimiento frente a alternativas de mayor tamaño: supera a modelos de 7B en varios conjuntos de evaluación irlandeses, incluyendo habla dialectal, audio con ruido de micrófono y grabaciones de archivo del Gaeltacht, con un throughput muy superior en `vLLM`. Es, por tanto, una opción práctica para desplegar transcripción irlandesa de calidad en producción con costes de cómputo contenidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de audio y texto (Qwen3-ASR, ajuste fino) |
| Parámetros totales | 2.038.052.480 (2,0B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de servicio usa `--max-model-len 4096`) |
| Tipos de cuantización | BF16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | Irlandés (ga) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Cluas se construye mediante ajuste fino supervisado del modelo base `Qwen/Qwen3-ASR-1.7B`, un modelo de la familia Qwen3 orientado a reconocimiento de voz que combina un codificador de audio con un decodificador de lenguaje. El modelo procesa audio PCM a 16 kHz y genera la transcripción como texto autorregresivo, empleando tokens especiales de audio (`<|audio_start|>`, `<|audio_pad|>`, `<|audio_end|>`) y un prellenado del asistente con la etiqueta de idioma (`language Irish<asr_text>`) o vacío para detección automática.

El ajuste fino se orienta específicamente a la ortografía irlandesa completa y a la retención del inglés. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí describe la metodología de evaluación con el normalizador BlasBench y suites multi-dialecto propias de Trelis Research (Connacht, Munster, Ulster e irlandés estándar moderno). No se menciona el uso de RLHF o DPO. Una innovación destacable es el sistema de etiquetas de control: `<digits>`/`<nodigits>` para el formato de números, `<filler>`/`<nofiller>` para retener o suprimir hesitaciones y `<verbatim>` para transcripción literal, lo que permite adaptar la salida al formato de referencia deseado sin reentrenar.

## Capacidades

- Reconocimiento automático del habla en irlandés con ortografía completa (fadas, mutaciones, mayúsculas y puntuación).
- Reconocimiento de habla en inglés con detección automática de idioma irlandés/inglés.
- Control de formato de números: dígitos o palabras en irlandés mediante `<digits>`/`<nodigits>`.
- Control de muletillas y hesitaciones mediante `<filler>`/`<nofiller>`.
- Modo de transcripción literal mediante la etiqueta `<verbatim>`.
- Manejo de habla dialectal (Connacht, Munster, Ulster) e irlandés estándar moderno.
- Robustez ante ruido de micrófono, ecualización y reverberación simulados.
- Procesamiento de habla de archivo del Gaeltacht.
- Servicio nativo en `transformers` y `vLLM` con soporte de audio.
- No se documentan capacidades de visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de medios en irlandés: el modelo genera ortografía completa con fadas y mutaciones, adecuado para subtitular programas de radio y televisión en gaélico sin post-edición ortográfica intensiva.
- Archivado y digitalización del Gaeltacht: con un WER del 58,50% en habla de archivo, permite indexar y hacer buscables grabaciones históricas que de otro modo quedarían inaccesibles.
- Atención al cliente bilingüe irlandés/inglés: la detección automática de idioma permite transcribir conversaciones mixtas sin configurar el idioma manualmente.
- Transcripción en vivo desde micrófono: la robustez ante ruido y reverberación simulados (36,81% WER) lo hace apto para captura en portátil o entornos no acondicionados.
- Generación de subtítulos para accesibilidad: el control `<nofiller>` elimina hesitaciones para obtener subtítulos limpios y legibles.
- Normalización de cifras en documentos hablados: con `<nodigits>` convierte cifras a palabras en irlandés, útil para referencias que requieren numerales escritos.
- Pipelines de transcripción por lotes: el throughput de 389,1x en tiempo real con `vLLM` a concurrencia 32 permite procesar grandes volúmenes de audio con coste contenido.
- Investigación lingüística: la salida literal (`<verbatim>`) preserva hesitaciones y formas habladas, útil para estudios de corpus orales.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con el normalizador BlasBench y las suites de Trelis Research. WER (y CER entre paréntesis) cuanto más bajo, mejor.

| Benchmark | blas-m3-lm (minúsculas) | omniASR-LLM-7B (7B) | Cluas v0 (greedy) | Cluas v0 (num_beams=4) |
|---|---:|---:|---:|---:|
| BlasBench FLEURS `ga_ie` (n=842) | 48,36% (23,98%) | 39,09% (18,63%) | 36,48% (19,39%) | 34,54% (17,97%) |
| BlasBench Common Voice 17 (n=517, `<nodigits>`) | 15,88% (6,84%) | 30,6% (14,6%) | 20,30% (10,66%) | 18,88% (9,61%) |
| BlasBench Common Voice 22 (n=527, `<nodigits>`) | 17,51% (7,39%) | — | 20,54% (10,53%) | 18,93% (9,48%) |
| Irlandés multi-dialecto moderno (n=49) | 33,46% (18,56%) | — | 32,64% (17,55%) | 31,31% (16,68%) |
| Micrófono en vivo simulado (n=49) | 42,76% (26,21%) | — | — | 36,81% (20,52%) |
| Habla irlandesa fuera de dominio (n=300) | 32,56% (17,04%) | — | 27,64% (13,75%) | 26,12% (12,69%) |
| Habla de archivo del Gaeltacht (n=263) | 73,43% (60,91%) | — | 58,50% (35,59%) | 60,02% (36,77%) |
| Retención de inglés (n=100, CV17 EN) | N/A (solo irlandés) | — | 10,89% (100/100 LID) | 9,29% (100/100 LID) |

Datos adicionales de control y servicio:

| Métrica | Valor |
|---|---|
| Supresión de muletillas (`<nofiller>`) | 100,0% (57 → 0 tokens de muletilla) |
| Conversión de dígitos a palabras (`<nodigits>`) | 94–100% |
| Throughput en L40S (`vLLM` 0.34.0, BF16, greedy) | 389,1x tiempo real a concurrencia 32 |
| Latencia p50 a concurrencia 32 | 236,6 ms |
| Latencia p50 a concurrencia 1 | 99,1 ms |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 4,1 GB para los pesos (tamaño del repo), más memoria para el codificador de audio y el contexto; se recomienda al menos 8–10 GB para un uso cómodo.
- GPU recomendadas: NVIDIA L40S (medida en la model card), A100, H100 para producción de alto throughput; RTX 4090 y RTX 3090 para desarrollo y despliegue individual.
- Cabe en GPU de consumo: sí, con 8 GB o más de VRAM en BF16; con cuantización a FP16/INT8 el requisito se reduce, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: `transformers` (>= 5.26) con `AutoModelForMultimodalLM` y `AutoProcessor`; `vLLM` con `vllm[audio] >= 0.34.0` (`vllm serve Trelis/Cluas --dtype bfloat16 --max-model-len 4096 --max-num-seqs 128`).
- Latencia y throughput: 389,1x tiempo real en L40S a concurrencia 32 (p50 236,6 ms) y 99,1 ms a concurrencia 1; 28x más rápido que las líneas base multilingües de 7B según el autor.
- No se documenta soporte explícito para llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Rendimiento irlandés (FLEURS ga_ie) | Disponibilidad |
|---|---|---|---|---|---|
| **Trelis/Cluas** | 2,0B | ga, en | Apache 2.0 | 34,54% WER (beam=4) | HF, vLLM, transformers |
| jyoutir/blas-m3-lm | No disponible | ga | No disponible | 48,36% WER | HF |
| omniASR-LLM-7B | 7B | Multilingüe | No disponible | 39,09% WER | HF |

Cluas ofrece el mejor WER en FLEURS irlandés de los tres, con un tamaño de 2,0B frente a los 7B de omniASR, y una licencia Apache 2.0 permisiva. En Common Voice 17, sin embargo, `blas-m3-lm` obtiene mejor WER (15,88% frente a 18,88%), por lo que la elección depende del dominio de despliegue. No se dispone de datos de licencia ni de parámetros de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- El WER en habla de archivo del Gaeltacht es alto (58,50%), lo que limita su uso directo en grabaciones históricas sin revisión humana.
- El rendimiento en Common Voice 17 es inferior al de `blas-m3-lm` (18,88% frente a 15,88%), por lo que no domina en todos los dominios.
- El modelo está especializado en irlandés e inglés; no soporta otras lenguas y puede degradarse ante audio multilingüe con terceros idiomas.
- Riesgo de alucinación en audio ruidoso o con habla solapada; no se documentan mecanismos de detección de confianza.
- No se documentan sesgos específicos, pero al entrenarse sobre corpus de habla irlandesa puede reflejar sesgos dialectales o demográficos de esos datos.
- La versión es "v0"; el autor no garantiza estabilidad de API ni de comportamiento entre versiones.
- Las etiquetas de control (`<digits>`, `<nofiller>`, `<verbatim>`) requieren seguir el formato exacto del prompt; un uso incorrecto puede alterar la salida.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` por posibles atribuciones adicionales del modelo base.
- El contexto máximo real no está documentado; el ejemplo de `vLLM` fija 4096, lo que puede limitar audios muy largos sin segmentación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/Cluas
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Demo en Spaces: https://huggingface.co/spaces/Trelis/Cluas
- API de transcripción por lotes de Trelis: https://trelis.com/api/batch-transcription/
- API de ASR en streaming de Trelis: https://trelis.com/api/streaming-asr/
- BlasBench (repositorio de evaluación): https://github.com/jyoutir/blasbench
