# WenjaDebug/whisper-large-v3-schweizerdeutsch

## Resumen

Whisper large-v3 Schweizerdeutsch es un ajuste fino (fine-tuning) mediante LoRA del modelo openai/whisper-large-v3, desarrollado por WenjaDebug, especializado en reconocimiento automático del habla (ASR) para dialectos del alemán suizo (Schweizerdeutsch) con salida en alemán estándar (Hochdeutsch). El modelo parte de la arquitectura encoder-decoder transformer de Whisper large-v3, con aproximadamente 1.500 millones de parámetros, y añade 57,7 millones de parámetros entrenables (3,6 % del total) mediante LoRA con rango 64 sobre todas las capas de atención y MLP.

La relevancia del modelo reside en el problema que aborda: los dialectos suizos presentan una variabilidad enorme entre cantones y los modelos Whisper originales rinden notablemente peor sobre ellos que sobre alemán estándar. Este ajuste reduce la tasa de error de palabras (WER) en un 18 % sobre el conjunto de test dialectal FHNW (de 0,241 a 0,198) y hasta un 40 % en el subconjunto del Gran Consejo de Berna (de 0,180 a 0,108). El modelo se publica bajo licencia MIT y los datos de entrenamiento provienen de fuentes con licencias permisivas (corpus parlamentario SPC_R y el conjunto dialectal FHNW).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (encoder-decoder transformer) con fine-tuning LoRA |
| Parametros totales | 1.500 millones (modelo base); 57,7 millones entrenados con LoRA (3,6 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de 30 segundos por chunk) |
| Tipos de cuantizacion | int8 (version CTranslate2/faster-whisper); cuantizaciones estandar de Whisper segun runtime |
| Idiomas soportados | gsw (alsaciano suizo / Schwyzerdütsch), de (aleman estandar como salida) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); CTranslate2 en el repositorio -ct2 |

## Arquitectura y entrenamiento

El modelo se basa en openai/whisper-large-v3, un transformer encoder-decoder de tipo seq2seq para ASR con 1.500 millones de parámetros. El ajuste se realizó con LoRA (r=64, alpha=16) aplicado a todas las capas de atención y MLP, entrenando 57,7 millones de parámetros que posteriormente se fusionaron en los pesos base. El entrenamiento empleó una tasa de aprendizaje de 1e-4 y un tamaño de batch de 16, con el mejor checkpoint en el paso 1200 de 1600, seleccionado por validación. Se ejecutó en una única NVIDIA A40 durante aproximadamente 2,5 horas.

Los datos de entrenamiento incluyen el corpus SPC_R (79 horas del Gran Consejo de Berna), el conjunto de entrenamiento del test dialectal FHNW (2210 grabaciones de 71 personas, 4,8 horas, ponderado 3x) y 17 minutos de grabaciones propias con vocabulario cotidiano (293 frases con 62 palabras cotidianas, ponderado 6x, no publicado). La división del conjunto FHNW se hizo por personas, garantizando que los hablantes de test no aparecen en entrenamiento (la partición está en `data/dialekt_split.tsv` del repositorio de código).

## Capacidades

- Reconocimiento automático del habla (ASR) sobre dialectos del alemán suizo, con transcripción a alemán estándar.
- Traducción implícita de dialecto a Hochdeutsch durante la transcripción (por ejemplo, convierte formas de perfecto dialectales al pretérito estándar, siguiendo el estilo de los textos de referencia).
- Procesamiento de audio en ventanas de 30 segundos mediante `chunk_length_s=30` en el pipeline de transformers.
- Compatibilidad con la API estándar de `transformers` (`pipeline("automatic-speech-recognition")`) y con `faster-whisper` mediante el repositorio CTranslate2 asociado.
- Soporte de inferencia en CPU con cuantización int8 (aproximadamente el doble de rápido que transformers, según la model card).
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de actas parlamentarias y debates políticos: el modelo se entrenó con el corpus SPC_R (Gran Consejo de Berna) y reduce el WER un 40 % en ese dominio, por lo que es adecuado para transcribir sesiones parlamentarias y generar actas en alemán estándar.
- Subtitulado y transcripción de medios audiovisuales en alemán suizo: permite generar subtítulos en Hochdeutsch a partir de contenido hablado en cualquier dialecto de la Suiza germanófona, con un WER medio de 0,198 en el conjunto FHNW de 17 cantones.
- Atención al cliente y call centers en Suiza: transcripción de llamadas telefónicas en dialecto suizo para su posterior análisis o registro, aunque la model card advierte de que la calidad telefónica no se ha evaluado sistemáticamente.
- Archivado y búsqueda de contenido oral: digitalización de grabaciones históricas o institucionales en dialecto para hacerlas indexables en alemán estándar.
- Investigación lingüística y dialectología: análisis comparativo de variantes cantonales, con métricas desglosadas por cantón (VS, FR, GR, TG, SO, ZG, BE, BL, AG, SG, ZH, LU, UR, SH, NW, SZ, GL) que permiten evaluar el rendimiento por región.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contextos donde el hablante usa dialecto suizo.
- Integración en pipelines de ASR en producción mediante `faster-whisper` con CTranslate2 e int8, adecuado para despliegues en CPU con requisitos de latencia moderados.

## Benchmarks y rendimiento

| Testset | Whisper large-v3 (original) | Este modelo | Reduccion de error |
|---|---|---|---|
| Todas las regiones dialectales (FHNW, 2900 grabaciones, 17 cantones) | WER 0,241 · BLEU 58,1 | WER 0,198 · BLEU 65,8 | −18 % |
| Gran Consejo de Berna (SPC_R-Test, 100 fragmentos) | WER 0,180 | WER 0,108 | −40 % |

Rendimiento por canton (WER, original → Lauf 5, version inmediatamente anterior con la misma metodologia):

| Canton | Grabaciones | Original | Lauf 5 | Reduccion |
|---|---|---|---|---|
| Wallis (VS) | 100 | 0,333 | 0,266 | −20 % |
| Freiburg (FR) | 50 | 0,320 | 0,244 | −24 % |
| Graubunden (GR) | 40 | 0,310 | 0,173 | −44 % |
| Thurgau (TG) | 80 | 0,280 | 0,234 | −16 % |
| Solothurn (SO) | 200 | 0,271 | 0,240 | −12 % |
| Zug (ZG) | 80 | 0,267 | 0,214 | −20 % |
| Bern (BE) | 780 | 0,247 | 0,195 | −21 % |
| Basel-Land (BL) | 80 | 0,246 | 0,216 | −12 % |
| Aargau (AG) | 330 | 0,243 | 0,192 | −21 % |
| St. Gallen (SG) | 320 | 0,231 | 0,186 | −19 % |
| Zurich (ZH) | 510 | 0,216 | 0,176 | −18 % |
| Luzern (LU) | 110 | 0,214 | 0,195 | −9 % |
| Uri (UR) | 100 | 0,209 | 0,183 | −12 % |
| Schaffhausen (SH) | 10 | 0,202 | 0,223 | +11 % (solo 10 grabaciones) |
| Nidwalden (NW) | 10 | 0,182 | 0,172 | −6 % |
| Schwyz (SZ) | 60 | 0,163 | 0,129 | −21 % |
| Glarus (GL) | 40 | 0,136 | 0,119 | −12 % |

Los cantones con solo 10 grabaciones (SH, NW) no son estadísticamente significativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la informacion proporcionada. Como referencia general de Whisper large-v3 (1.500 millones de parametros), la inferencia en fp16 requiere aproximadamente 3-4 GB de VRAM, pero este dato no esta confirmado en la model card.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA A40; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el modelo base Whisper large-v3 suele caber en GPU consumer con cuantizacion, pero no hay dato explicito para este fine-tuning.
- Opciones de despliegue: `transformers` (pipeline de automatic-speech-recognition con `chunk_length_s=30`), `faster-whisper` con CTranslate2 e int8 (repositorio `WenjaDebug/whisper-large-v3-schweizerdeutsch-ct2`), y ejecucion en CPU con int8.
- Latencia y throughput: la model card indica que faster-whisper es "aproximadamente el doble de rapido, tambien en CPU", pero no se proporcionan cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (FHNW) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper large-v3 (original) | 1.500 M | Ventanas de 30 s | 0,241 | MIT | Hugging Face (openai/whisper-large-v3) |
| Whisper large-v3 Schweizerdeutsch (este modelo) | 1.500 M (57,7 M entrenados con LoRA) | Ventanas de 30 s | 0,198 | MIT | Hugging Face (WenjaDebug) |
| Whisper large-v3 Schweizerdeutsch CT2 (int8) | 1.500 M | Ventanas de 30 s | No disponible | MIT | Hugging Face (WenjaDebug) |

No se dispone en la informacion proporcionada de otros modelos comparables especificos para ASR de dialectos suizos.

## Limitaciones y advertencias

- La salida es siempre en aleman estandar (Hochdeutsch), no en ortografia dialectal. El modelo traduce al escribir (por ejemplo, convierte perfecto dialectal al preterito), lo que explica parte de la mejora en el test dialectal pero puede diferir de traducciones alternativas igualmente validas.
- Pocos datos de entrenamiento para algunas regiones: los datos parlamentarios son casi exclusivamente bernes, y Wallis, Freiburg, Thurgau y Solothurn siguen siendo las regiones mas dificiles.
- Los conjuntos de test son pequenos o cercanos al entrenamiento: el test SPC_R tiene 100 fragmentos de la misma fuente que el entrenamiento (Gran Consejo de Berna) y el test dialectal consiste en frases leidas en voz alta. No se ha evaluado sistematicamente lenguaje cotidiano libre, ruido, calidad telefonica ni lenguaje tecnico.
- En habla libre se pueden fusionar fragmentos de frases; nombres propios, numeros y palabras poco frecuentes pueden ser incorrectos.
- Como todo modelo Whisper, puede inventar texto ante silencio o ruido.
- No esta pensado para aplicaciones donde los errores tengan consecuencias graves (medicina, derecho) sin supervision humana.
- Restricciones de licencia: MIT permite uso comercial, pero se debe conservar el aviso de copyright y la licencia.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo tiene 24 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WenjaDebug/whisper-large-v3-schweizerdeutsch
- Version CTranslate2/faster-whisper (int8): https://huggingface.co/WenjaDebug/whisper-large-v3-schweizerdeutsch-ct2
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/WenjaDebug/schweizerdeutsch-demo
- Codigo (entrenamiento, evaluacion, demo): https://github.com/WenjaDebug/schweizerdeutsch-whisper
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset SPC_R: https://huggingface.co/datasets/i4ds/spc_r
- Referencia: Radford et al. (2022), Robust Speech Recognition via Large-Scale Weak Supervision.
