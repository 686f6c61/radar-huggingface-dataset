# TujiaNLP/tujia-xlsr53-v07f

## Resumen

tujia-xlsr53-v07f es un codificador wav2vec2 especializado en tujia (tji), una lengua sinítico-tibetana hablada en la región de Hunan, China. Lo desarrolla el proyecto TujiaNLP y no es un modelo de reconocimiento de voz autónomo: se trata exclusivamente del extractor de características que consume el reconocedor de sílabas `tujia-ctc v0.7`. Sin el cabezal CTC correspondiente no produce transcripción alguna.

El modelo parte de `facebook/wav2vec2-xlsr-53-espeak-cv-ft` (Apache-2.0) y se inicializa desde `TujiaNLP/tujia-xlsr53-v03f`, tras lo cual se ajustan las 24 capas del transformer sobre la mezcla de entrenamiento v0.7, que cubre las áreas de encuesta del tujia septentrional y meridional. Con 315 millones de parámetros en fp32 y un único fichero `model.safetensors` de aproximadamente 1,26 GB, mantiene la interfaz exacta del modelo base: características de 1024 dimensiones a 50 Hz.

Su relevancia es acotada pero clara: el tujia es una lengua de bajos recursos con escasa representación en los sistemas ASR multilingües, y este codificador forma parte de una cadena de herramientas abierta para su documentación y reconocimiento. La advertencia principal del autor es que los codificadores de las distintas versiones no son intercambiables entre sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + 24 capas transformer, encoder) |
| Parametros totales | 315.438.720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en bruto; salida a 50 Hz) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | tujia (tji) |
| Licencia | research-use-only (pesos ajustados); modelo base Apache-2.0 |
| Formato de pesos | safetensors (un unico `model.safetensors`, ~1,26 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de wav2vec2: un extractor convolucional que convierte la forma de onda en representaciones latentes, seguido de 24 capas transformer que producen características contextualizadas de 1024 dimensiones a una frecuencia de 50 Hz. El modelo se inicializa desde `TujiaNLP/tujia-xlsr53-v03f` y se ajustan las 24 capas sobre la mezcla de entrenamiento v0.7, que abarca las áreas de encuesta del tujia septentrional y meridional. El punto de partida original es `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, un XLSR-53 ajustado con fonemas espeak.

No se detalla en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en un encoder de características). La innovación destacable no es arquitectónica sino de empaquetado: el modelo se distribuye como pieza de un pipeline mayor, con un script `fetch_encoder.sh` en el archivo de la release `tujia-ctc-v0.7` que descarga el repositorio en `models/tujia-xlsr53-v07f` y apunta la variable `TUJIA_XLSR` hacia él.

## Capacidades

- Extracción de características de audio: genera representaciones de 1024 dimensiones a 50 Hz a partir de forma de onda en bruto.
- Interfaz idéntica a la del modelo base `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, lo que permite sustituirlo en código existente que use `Wav2Vec2Model`.
- Soporte específico para tujia septentrional y meridional, según las áreas de encuesta cubiertas en el entrenamiento.
- Integración con el reconocedor de sílabas `tujia-ctc v0.7` como extractor requerido.
- No realiza reconocimiento de voz por sí mismo: no emite transcripciones.
- No dispone de tool calling, capacidades de agente, visión ni audio generativo.
- No se documentan capacidades multilingües más allá del tujia.

## Casos de uso

- Documentación lingüística del tujia: extraer representaciones acústicas de grabaciones de campo para su análisis fonético y para alimentar el reconocedor de sílabas `tujia-ctc v0.7`, que es su consumidor previsto.
- Reconocimiento de voz en cadena: usar el codificador junto con el cabezal CTC v0.7 para transcribir audio de tujia en proyectos de preservación de lenguas de bajos recursos.
- Investigación en ASR de lenguas minoritarias: servir como punto de partida o referencia para ajustar codificadores sobre otras variedades sinítico-tibetanas con pocos datos.
- Extracción de embeddings para búsqueda y alineamiento de audio: generar vectores de 50 Hz para tareas de comparación o segmentación de grabaciones en tujia.
- Evaluación comparativa de codificadores: al mantener la interfaz del modelo base, permite medir el efecto del ajuste específico frente a XLSR-53 en corpus de tujia.
- Reproducción de pipelines de investigación: el script `fetch_encoder.sh` facilita reconstruir el entorno exacto del release v0.7 para replicar experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,3-1,5 GB para los pesos, más el margen de activaciones según la duración del audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 son holgadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `Wav2Vec2Model` (uso documentado); vLLM, llama.cpp, Ollama y TGI no son aplicables a un encoder de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tujia-xlsr53-v07f | 315,4 M | no disponible | Encoder de características para tujia | research-use-only | Hugging Face |
| facebook/wav2vec2-xlsr-53-espeak-cv-ft | ~315 M (XLSR-53) | no disponible | Encoder multilingüe con fonemas espeak | Apache-2.0 | Hugging Face |
| TujiaNLP/tujia-xlsr53-v03f | no disponible | no disponible | Encoder para tujia (versiones v0.3/v0.4/v0.6) | no disponible | Hugging Face |

La comparación con el modelo base es la más directa: misma arquitectura e interfaz, pero el ajuste específico sobre tujia hace que las características no sean intercambiables con las del XLSR-53 original ni con las de otras versiones del proyecto.

## Limitaciones y advertencias

- No es un modelo ASR: sin el cabezal `tujia-ctc v0.7` no genera transcripciones.
- Los codificadores del proyecto no son intercambiables; mezclar cabezales y codificadores de versiones distintas degrada sustancialmente el reconocimiento.
- Licencia research-use-only para los pesos ajustados: no se concede derecho alguno sobre las grabaciones ni transcripciones de entrenamiento, que no se distribuyen. El uso comercial requiere revisión legal y atribución al modelo base Apache-2.0.
- Cobertura lingüística limitada al tujia (septentrional y meridional); no se documenta rendimiento en otras lenguas.
- Sesgos y tasas de alucinación no documentados en la información disponible.
- Proyecto con nulo seguimiento en Hugging Face (0 descargas, 0 likes) en el momento de la consulta; conviene verificar la vigencia del release v0.7 antes de integrarlo en producción.
- No se especifican requisitos de normalización de audio, muestreo ni preprocesado más allá de la interfaz estándar de `Wav2Vec2FeatureExtractor`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TujiaNLP/tujia-xlsr53-v07f
- Proyecto padre en GitHub: https://github.com/ibaibing/TujiaNLP
- Página del proyecto ASR: https://github.com/ibaibing/tujia-asr
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Codificador previo: https://huggingface.co/TujiaNLP/tujia-xlsr53-v03f
