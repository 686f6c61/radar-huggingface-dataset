# yutengz/guobao-rvc

## Resumen
`yutengz/guobao-rvc` es un repositorio de modelos de conversion de voz (voice conversion) basados en RVC v2 y entrenados con Applio, publicados por el usuario yutengz. Contiene varios modelos de timbre de personajes de la serie de animacion china 果宝特攻 (Guobao Tegong), con un directorio por personaje. No es un modelo de lenguaje: es un conjunto de checkpoints de RVC v2 a 40 kHz pensados para transformar una voz de entrada en la voz de un personaje concreto, manteniendo el contenido linguistico.

El repositorio incluye dos personajes con versiones: 陆小果 v1 (150 epoch, 11 100 pasos) y 菠萝吹雪 v1 (300 epoch, 24 000 pasos) y v2 (300 epoch, 28 200 pasos). Cada modelo va acompanado de su archivo `.index` de recuperacion (contentvec) y de checkpoints intermedios cada 50 epoch. El tamano total del repositorio es de 1,3 GB.

Su relevancia es acotada: se trata de un proyecto de aficionado, sin descargas ni likes en el momento de la consulta, orientado a covers y entretenimiento, no a produccion. La model card documenta con detalle el pipeline de limpieza de audio (separacion, dereverberacion, denoising y filtrado por similitud de voz) y los parametros de inferencia recomendados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (voice conversion, no es un LLM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino) |
| Licencia | other (uso solo para entretenimiento / no comercial, segun la model card) |
| Formato de pesos | `.pth` (checkpoints PyTorch) e `.index` (indice de recuperacion) |

Datos adicionales de la model card: frecuencia de muestreo de 40 kHz, entrenamiento con Applio, extractor de pitch rmvpe, encoder contentvec, batch 8, chunk de 3 s y preentrenamiento HiFi-GAN 40k.

## Arquitectura y entrenamiento
Los modelos son checkpoints de RVC (Retrieval-based Voice Conversion) v2, una arquitectura de conversion de voz que combina un encoder de contenido (contentvec), un extractor de pitch (rmvpe) y un decoder generativo tipo HiFi-GAN a 40 kHz, con un indice de recuperacion que permite sustituir caracteristicas acusticas por las del hablante objetivo. No hay informacion sobre el numero de parametros ni sobre la arquitectura interna exacta en la documentacion proporcionada.

El entrenamiento se realizo con Applio. Para 陆小果 v1 se partio de 373 segmentos (25,0 minutos) del dataset `yutengz/guobao-tegong-7chars-voice-dataset`, reprocesados con BS-Roformer para separar voz, `dereverb_mel_band_roformer_anvuew_sdr_19.1729` para quitar reverberacion y `denoise_mel_band_roformer_aufr33_sdr_27.9959` para reducir ruido. Se filtraron segmentos por similitud de voz CAM++ (umbral 0,45), margen frente a otros personajes (0,03), CER de Paraformer (>0,8) y musica residual (>-8 dB), quedando 326 segmentos y 21,2 minutos. Para 菠萝吹雪 v2 se uso una version con anotacion manual por frase (562 segmentos, 23,3 minutos) y se publico el dataset `yutengz/guobao-voice-data`. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Conversion de voz de un hablante de entrada al timbre de un personaje concreto (陆小果 o 菠萝吹雪), manteniendo el contenido del habla.
- Control de tono mediante extraccion de pitch con rmvpe y ajuste de semitonos para adaptar la voz a la tesitura del original.
- Ajuste de parametros de inferencia: `index rate`, `protect` y `volume envelope`.
- Uso con checkpoints intermedios para comparar comportamiento de subajuste y sobreajuste.
- Soporte limitado al chino (idioma `zh`); no se documentan capacidades multilingues.
- No es un modelo de texto: no tiene generacion de texto, razonamiento, codigo, tool calling ni capacidad de agentes.

## Casos de uso
- Covers musicales de aficionado: transformar una voz cantada al timbre de un personaje aplicando el desplazamiento de semitonos recomendado (por ejemplo, bajar 11-12 semitonos para 陆小果 si el original es voz femenina) y ajustando la tonalidad del acompanamiento.
- Doblaje amateur de escenas de la serie: convertir la voz de un actor de doblaje aficionado al timbre de un personaje para practicas de doblaje o proyectos personales no comerciales.
- Prototipado de personajes de voz para proyectos de animacion independiente: generar muestras de voz de un personaje antes de contratar una voz real, siempre que el uso sea no comercial.
- Experimentos academicos de conversion de voz: usar los checkpoints y los indices como referencia para comparar tecnicas de separacion, dereverberacion y filtrado de datos.
- Evaluacion de pipelines de limpieza de audio: la model card documenta en detalle el proceso de separacion con BS-Roformer, dereverberacion y denoising, util como caso practico reproducible.
- Creacion de contenido de entretenimiento en redes: generar clips de voz de personajes para videos de humor o parodias, respetando la restriccion de uso no comercial de la licencia.

## Benchmarks y rendimiento
No hay benchmarks convencionales publicados. La model card aporta metricas especificas de similitud de voz (CAM++):

| Modelo | Similitud con el hablante en 4 canciones de prueba | Epoch |
|---|---|---|
| 陆小果 v1 | 0,52-0,60 | 150 |
| 陆小果 v1 | 0,47-0,53 | 50 |
| 菠萝吹雪 v2 | comparable a 陆小果 v1 en el mismo conjunto de prueba | 300 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares, porque no es un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; los modelos RVC v2 a 40 kHz suelen ejecutarse en GPUs de consumo, pero el autor no publica cifras.
- GPU recomendadas: no disponible; no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado en la documentacion, aunque el formato de checkpoints RVC es ligero y el tamano total del repositorio es de 1,3 GB.
- Opciones de despliegue: Applio (herramienta de entrenamiento e inferencia mencionada) y el ecosistema RVC; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| yutengz/guobao-rvc | RVC v2 (voice conversion) | 40 kHz | other (no comercial) | Hugging Face, 0 descargas |
| RVC v2 base / Applio | Voice conversion generico | configurable | segun proyecto | publico |
| Otros modelos RVC de personajes | Voice conversion | variable | variable | Hugging Face / comunidades |

No hay datos comparativos de rendimiento con alternativas en la informacion disponible. La comparacion se limita a tipo de modelo y licencia.

## Limitaciones y advertencias
- Licencia `other` con restriccion explicita de uso solo para entretenimiento y no comercial; no se detallan condiciones adicionales.
- Entrenado exclusivamente con habla en chino; el rendimiento en otros idiomas no esta documentado.
- Los datasets de origen presentan residuos de musica y ruido pese al reprocesado; la model card reporta musica residual en algunos segmentos.
- Riesgo de artefactos y perdida de naturalidad en voces de entrada muy distintas a la tesitura del personaje; el autor recomienda ajustes de semitonos concretos.
- No es un modelo de texto: no soporta generacion, razonamiento, codigo ni tool calling.
- Sin descargas ni validacion comunitaria en el momento de la consulta; proyecto de aficionado sin soporte.
- Los personajes pertenecen a una serie de animacion; el uso comercial de las voces puede vulnerar derechos de terceros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/yutengz/guobao-rvc
- Dataset de voces (7 personajes): https://huggingface.co/datasets/yutengz/guobao-tegong-7chars-voice-dataset
- Dataset de voces anotado manualmente: https://huggingface.co/datasets/yutengz/guobao-voice-data
- Covers de ejemplo: https://huggingface.co/yutengz/rvc-fun-covers/tree/main/covers/菠萝吹雪_v2
- Covers de ejemplo (v1): https://huggingface.co/yutengz/rvc-fun-covers/tree/main/covers/菠萝吹雪
