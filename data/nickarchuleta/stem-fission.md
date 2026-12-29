# nickarchuleta/stem-fission

## Resumen

Stem Fission es un modelo de separación de fuentes musicales que descompone una canción en cuatro pistas (voces, batería, bajo y otros instrumentos). Lo publica el usuario nickarchuleta en Hugging Face junto con el repositorio de inferencia facebookresearch/stem-fission y un artículo en arXiv (2612.27694) titulado "Stem Fission: Source Separation Using Pre-learned Embeddings", firmado por Reuben Dunn, Labinot Polisi, Zhentian Qian, Jiahui Cheng y Gene-Ping Yang. El aviso de la model card afirma que, en el momento de la publicación, el modelo es estado del arte y que oyentes humanos puntúan sus salidas a la altura de las pistas de referencia (ground truth) en promedio.

El repositorio pesa 9,5 GB y contiene tres variantes: `v1-Large` (modelo por defecto, 1034M parámetros), `v1-Small` (444M) y `dereverb-v1-Large` (909M), una variante de eliminación de reverberación que opera sobre voces aisladas. La licencia es MIT tanto para el código como para los pesos, y los codificadores de audio derivan de PupuM2D, también MIT. Es relevante ahora porque ofrece calidad de referencia con 4,1 GB de almacenamiento para el modelo grande y 7 GB de VRAM en bf16, dentro del alcance de tarjetas gráficas de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de separación basada en embeddings preaprendidos (codificadores de audio derivados de PupuM2D); detalles internos no disponibles |
| Parametros totales | 1034M (`v1-Large`), 444M (`v1-Small`), 909M (`dereverb-v1-Large`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | bf16 documentado (VRAM indicada en bf16); no se detallan otras cuantizaciones |
| Idiomas soportados | No disponibles (aplica a contenido vocal, sin lista declarada) |
| Licencia | MIT (código y pesos); codificadores de audio bajo MIT de PupuM2D |
| Formato de pesos | `.pt` (PyTorch); los codificadores se identifican como `stem-fission-*-encoder-*.pt` |

Detalle por variante:

| Variante | Entrada | Pistas de salida | Parametros | Almacenamiento | VRAM en bf16 |
|---|---|---|---|---|---|
| `v1-Large` (por defecto) | Canción completa | `vocals`, `drums`, `bass`, `other` | 1034M | 4,1 GB | 7 GB |
| `v1-Small` | Canción completa | `vocals`, `drums`, `bass`, `other` | 444M | 1,8 GB | 4 GB |
| `dereverb-v1-Large` | Voces aisladas | `vocals`, `reverb` | 909M | 3,6 GB | 7 GB |

## Arquitectura y entrenamiento

La model card describe un modelo de separación de fuentes que emplea embeddings preaprendidos, según el título del artículo de arXiv. Los codificadores de audio (`stem-fission-*-encoder-*.pt`) derivan del proyecto PupuM2D y están cubiertos por su licencia MIT. No se han proporcionado en la información disponible datos sobre el tipo exacto de bloque (transformer, convolutional, híbrido), la estrategia de máscaras o estimación espectral, ni la duración de las ventanas de audio procesadas.

Tampoco se detallan el número de tokens o de horas de audio de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. La única afirmación de rendimiento es cualitativa: en el momento de la publicación el modelo es estado del arte y los oyentes humanos puntúan sus salidas a la altura de la referencia en promedio. No se describe ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Separación de fuentes en cuatro pistas (voces, batería, bajo, otros) a partir de una mezcla musical estéreo o mono.
- Variante de eliminación de reverberación (`dereverb-v1-Large`) que separa voces limpias y reverberación a partir de una pista vocal aislada.
- Procesamiento offline mediante CLI (`stem-fission song.wav`), integrable en scripts por lotes.
- Despliegue local con descarga automática de pesos en el primer uso.
- Tamaño reducido (`v1-Small`, 444M parámetros, 1,8 GB) para entornos con menos memoria.
- No es un modelo de texto ni de visión: no tiene tool calling, agentes, razonamiento multi-paso ni generación de código.
- Capacidades multilingües: no disponibles como dato; el modelo opera sobre señales de audio, sin detalle sobre cobertura de idiomas vocales.

## Casos de uso

- Producción de remixes y karaokes: el modelo separa las voces en `vocals` y deja el acompañamiento en `drums`, `bass` y `other`, lo que permite generar versiones instrumentales o vocales sin necesidad de las mezclas originales.
- Reamasterización y limpieza de archivos antiguos: con `v1-Large` se pueden aislar pistas para ecualizarlas o reprocesarlas por separado antes de recomponer la mezcla.
- Edición y samples en producción musical: extraer batería y bajo por separado facilita construir bancos de samples o reemplazar un instrumento sin afectar al resto de la pista.
- Restauración de grabaciones con reverberación: la variante `dereverb-v1-Large` permite obtener voces secas a partir de pistas vocales reverberadas, útil en locuciones y directos.
- Análisis y catalogación musical: pipelines que clasifican o indexan canciones según la presencia y el nivel de cada pista, usando las salidas del separador como entrada de modelos de análisis.
- I+D en separación de fuentes: el artículo y los pesos MIT sirven como línea base reproducible para comparar codificadores de audio o estrategias de embeddings preaprendidos.
- Aplicaciones de accesibilidad y entrenamiento: aislar voces para transcribir o subtitular canciones, o para generar versiones sin voz en gimnasios y eventos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card solo indica cualitativamente que el modelo es estado del arte en el momento de su publicación y que los oyentes humanos valoran las salidas a la altura de las pistas de referencia en promedio. No hay cifras de SDR, SI-SNR ni comparaciones numéricas con modelos similares.

| Benchmark | Resultado |
|---|---|
| SDR / SI-SNR | No disponible |
| Evaluación humana | Valoración equivalente a ground truth en promedio (sin cifras) |
| Comparativa con otros separadores | No disponible |

## Requisitos de hardware

- VRAM en bf16 declarada por el autor: 7 GB para `v1-Large` y `dereverb-v1-Large`; 4 GB para `v1-Small`.
- Almacenamiento por modelo: 4,1 GB (`v1-Large`), 1,8 GB (`v1-Small`), 3,6 GB (`dereverb-v1-Large`); el repositorio completo ocupa 9,5 GB.
- Cabe en GPU de consumo: con 7 GB, tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o RTX 5080 ejecutan `v1-Large`; la variante `v1-Small` (4 GB) entra en GPUs de 6-8 GB.
- Para servicios con alta concurrencia se recomienda A100, H100 o L40S, si bien el autor no publica requisitos de producción.
- Opciones de despliegue: inferencia oficial mediante `pip install git+https://github.com/facebookresearch/stem-fission` y CLI `stem-fission song.wav`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La comparativa se limita a las tres variantes publicadas:

| Modelo | Parametros | Entrada | Pistas | VRAM bf16 | Licencia |
|---|---|---|---|---|---|
| Stem Fission `v1-Large` | 1034M | Canción | vocals, drums, bass, other | 7 GB | MIT |
| Stem Fission `v1-Small` | 444M | Canción | vocals, drums, bass, other | 4 GB | MIT |
| Stem Fission `dereverb-v1-Large` | 909M | Voces aisladas | vocals, reverb | 7 GB | MIT |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La afirmación de calidad "estado del arte" procede de la model card y no se respalda con cifras de benchmarks en la información disponible; conviene validarla con métricas propias.
- Modelo de recién publicación (0 descargas, 0 likes en Hugging Face al momento de la consulta), sin evidencia pública de uso en producción.
- Solo separa cuatro pistas (`vocals`, `drums`, `bass`, `other`); si se necesitan fuentes más finas (guitarra, piano) no hay salida dedicada.
- `dereverb-v1-Large` requiere voces ya aisladas: no elimina reverberación desde una mezcla completa sin pasar antes por `v1-Large` o `v1-Small`.
- Sesgos conocidos en estilos musicales o idiomas no declarados en la model card: no disponibles.
- Riesgo de artefactos o alucinación de contenido en pasajes instrumentales, silencios o mezclas con bajo ratio voz/instrumento: no evaluado en la documentación.
- La licencia MIT permite uso comercial y redistribución con atribución; los codificadores derivan de PupuM2D y deben conservar su aviso MIT.
- El proyecto de inferencia es una instalación desde GitHub (no un paquete PyPI versionado), por lo que la reproducibilidad de la CLI depende del estado del repositorio.
- Requiere descarga de pesos en el primer uso (hasta 9,5 GB si se instalan las tres variantes), un paso que en entornos sin red bloquea la ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/nickarchuleta/stem-fission
- Repositorio de inferencia: https://github.com/facebookresearch/stem-fission
- Artículo (arXiv:2612.27694): https://arxiv.org/abs/2612.27694
- Codificadores PupuM2D: https://github.com/sizigi/PupuM2D
