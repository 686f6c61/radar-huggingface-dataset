# strangelab/clap-htsat-unfused-fp16-storage

## Resumen

clap-htsat-unfused-fp16-storage es una versión cuantizada del modelo CLAP (Contrastive Language-Audio Pretraining) de LAION, publicada por el usuario strangelab. Se trata de un modelo de extracción de características (feature-extraction) que proyecta audio y texto a un espacio de embeddings compartido, lo que permite buscar clips de audio mediante descripciones textuales. El modelo completo incluye tanto el codificador de audio como el codificador de texto, y deriva del checkpoint original `laion/clap-htsat-unfused`.

La aportación principal de esta versión es la reducción del tamaño de descarga de los pesos: pasa de 614,5 MB en el modelo original a 311,3 MB, manteniendo las matrices principales en almacenamiento FP16 mientras las posiciones, proyecciones y tensores de escala conservan la precisión original. El autor declara que esta compactación no introduce pérdida de recall en la recuperación de audio por texto en su conjunto de pruebas.

El modelo es relevante para desarrolladores que necesitan desplegar búsqueda semántica de audio en entornos con recursos limitados, incluidos CPU, sin renunciar a la calidad de recuperación del modelo base. Cuenta con 153.543.196 parámetros y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLAP (HTSAT audio encoder + text encoder, transformer contrastivo) |
| Parámetros totales | 153.543.196 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de hasta 10 segundos según la model card) |
| Tipos de cuantización | FP16 en almacenamiento (matrices principales); posiciones, proyecciones y escalas en precisión original; cómputo en float32 en el loader de CPU probado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,3 GB |
| Modelo base | laion/clap-htsat-unfused |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLAP (Contrastive Language-Audio Pretraining), que combina un codificador de audio basado en HTSAT (Hierarchical Token-Semantic Audio Transformer) y un codificador de texto, entrenados de forma contrastiva para alinear embeddings de audio y de texto en un espacio común. Esta versión concreta es una cuantización del checkpoint `laion/clap-htsat-unfused` de LAION, en la que la mayoría de las matrices se almacenan en FP16 mientras que las posiciones, proyecciones y tensores de escala mantienen la precisión del modelo fuente.

No se dispone de información detallada sobre el dataset de entrenamiento original, el número de tokens o si hubo fases de RLHF o DPO. La model card se centra en la validación de la cuantización: el autor probó el modelo con Transformers 4.44.2 y Torch 2.3.1, usando el primer segmento de diez segundos de cada grabación a 48 kHz. El loader de CPU probado computa en float32.

## Capacidades

- Extracción de embeddings de audio y de texto en un espacio compartido (audio-text retrieval).
- Búsqueda de clips de audio mediante descripciones textuales (text-to-audio retrieval).
- Recuperación inversa: dado un audio, encontrar descripciones o clips similares (audio-to-text y audio-to-audio).
- Procesamiento de audio mono a 48 kHz con ventanas de hasta diez segundos.
- Ejecución en CPU, según las pruebas del autor.
- Integración con la aplicación Semantic Audio Search mediante la variable de entorno `CLAP_MODEL`.
- Uso como componente auxiliar para seleccionar o priorizar salidas de modelos de separación de audio (por ejemplo, SAM Audio).
- No es un modelo generativo: no produce texto ni audio, solo representaciones vectoriales.

## Casos de uso

- Búsqueda semántica de audio: indexar una biblioteca de grabaciones (efectos de sonido, música, podcasts) calculando sus embeddings con el codificador de audio y recuperar los clips más relevantes a partir de consultas en lenguaje natural, gracias al espacio compartido audio-texto.
- Selección de salidas en pipelines de separación de audio: cuando un modelo como Meta SAM Audio genera dos ficheros candidatos (por ejemplo, `mix.wav` y `residual.wav`), CLAP permite decidir cuál audicionar primero comparando el embedding de la descripción del sonido solicitado con el de cada fichero. El autor reporta que, en sus pruebas con ESC-10, la elección coincidió con el modelo original en 40/40 peticiones.
- Organización automática de archivos de sonido: generar etiquetas o clusters a partir de los embeddings de audio para clasificar grabaciones sin metadatos, usando similitud coseno entre vectores normalizados.
- Detección de duplicados y contenido similar: comparar embeddings de audio para identificar grabaciones casi idénticas o versiones de un mismo sonido dentro de un catálogo.
- Sistemas de recomendación de audio: construir un motor de recomendación basado en similitud de embeddings entre clips, sin necesidad de etiquetas manuales.
- Despliegue en entornos con recursos limitados: al reducir la descarga de pesos a 311,3 MB y funcionar en CPU, es adecuado para prototipos, servidores sin GPU o aplicaciones de escritorio que necesiten búsqueda de audio por texto.
- Evaluación de calidad de separación de fuentes: usar la distancia entre el embedding del audio separado y el de la descripción objetivo como métrica auxiliar en experimentos de separación de sonido.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index declarado por el autor (no verificados de forma independiente):

| Prueba | Métrica | Valor |
|---|---|---|
| Clotho subset (128 grabaciones, primeros 10 s, 640 captions humanas) | Descarga de pesos | 311,3 MB (referencia: 614,5 MB) |
| Clotho subset | Consultas de texto que devuelven el mismo primer audio que el modelo original | 640/640 |
| Clotho subset | Pérdida de recall en ranks 1 y 5 (ambas direcciones de recuperación) | Ninguna en las cuatro combinaciones consulta/índice |
| ESC-10 (20 mezclas de dos sonidos de 5 s, 40 peticiones con SAM Audio Small Q8 en audio.cpp Metal y CLAP en CPU) | Misma elección que CLAP original | 40/40 |
| ESC-10 | Objetivo SAM Audio más cercano a la fuente solicitada | 29/40 |
| ESC-10 | Objetivo SAM Audio mejor que la mezcla de entrada | 12/40 |
| ESC-10 | SI-SDR mediano del objetivo SAM Audio | -5,56 dB |
| ESC-10 | Fichero más ruidoso más cercano a la fuente solicitada | 15/40 |
| ESC-10 | Fichero más ruidoso mejor que la mezcla de entrada | 9/40 |
| ESC-10 | SI-SDR mediano del fichero más ruidoso | -9,74 dB |
| ESC-10 | CLAP compacto más cercano a la fuente solicitada | 36/40 |
| ESC-10 | CLAP compacto mejor que la mezcla de entrada | 17/40 |
| ESC-10 | SI-SDR mediano del CLAP compacto | -0,82 dB |
| ESC-10 | Filtrado con objetivo más cercano a la fuente solicitada | 28/40 |
| ESC-10 | Filtrado con objetivo mejor que la mezcla de entrada | 28/40 |
| ESC-10 | SI-SDR mediano del filtrado con objetivo | 3,9 dB |
| ESC-10 | Filtrado con CLAP compacto más cercano a la fuente solicitada | 35/40 |
| ESC-10 | Filtrado con CLAP compacto mejor que la mezcla de entrada | 35/40 |
| ESC-10 | SI-SDR mediano del filtrado con CLAP compacto | 5,77 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es generativo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 153,5 millones de parámetros y pesos en FP16 (311,3 MB de descarga), la huella en memoria es reducida y compatible con GPU de gama media.
- GPU recomendadas: no se especifican en la información disponible. El autor ha probado la ejecución en CPU.
- Cabe en GPU de consumo: sí, por tamaño (311,3 MB de pesos), aunque no se detallan modelos concretos probados.
- Opciones de despliegue: Transformers 4.44.2 con Torch 2.3.1 (loader de CPU probado por el autor); integración con Semantic Audio Search; uso junto a audio.cpp en Apple Silicon para el pipeline de SAM Audio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/clap-htsat-unfused-fp16-storage | 153,5 M | Audio de hasta 10 s a 48 kHz | 640/640 coincidencias top-1 en Clotho frente al original; sin pérdida de recall | Apache 2.0 | Hugging Face (82 descargas, 0 likes) |
| laion/clap-htsat-unfused (modelo base) | no disponible en la información | Audio de hasta 10 s a 48 kHz | Referencia de comparación | Apache 2.0 (según el modelo derivado) | Hugging Face |
| Otros modelos CLAP o de audio-text retrieval | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es frente al modelo base `laion/clap-htsat-unfused`: la versión compacta reduce la descarga de pesos a aproximadamente la mitad (311,3 MB frente a 614,5 MB) sin pérdida de recall top-1 ni top-5 en las pruebas del autor.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; no han sido reproducidos de forma independiente.
- No es un modelo generativo: no produce texto, etiquetas ni audio, solo embeddings. Cualquier tarea de generación requiere modelos adicionales.
- La ventana de audio está limitada a diez segundos por clip según las pruebas del autor; grabaciones más largas deben segmentarse.
- Se recomienda audio mono a 48 kHz; no se documenta el comportamiento con otras frecuencias de muestreo o canales.
- No se dispone de información sobre sesgos, cobertura idiomática del codificador de texto ni evaluación multilingüe.
- El cómputo en el loader de CPU probado es en float32, por lo que la ganancia de la cuantización se limita al almacenamiento y la descarga de pesos, no necesariamente a la velocidad de inferencia.
- Las métricas de ESC-10 proceden de un conjunto muy pequeño (20 mezclas, 40 peticiones) y de un protocolo específico con SAM Audio Small Q8; no deben generalizarse a otros escenarios.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datasets utilizados (Clotho, ESC-10) si se emplea en productos comerciales.
- El repositorio tiene un uso muy bajo (82 descargas, 0 likes) y fue creado en noviembre de 2026; la comunidad y el mantenimiento son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/clap-htsat-unfused-fp16-storage
- Modelo base: https://huggingface.co/laion/clap-htsat-unfused/tree/8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a
- Aplicación Semantic Audio Search: https://github.com/TaaroBravo/semantic-audio-search
- Datos de evaluación Clotho: https://zenodo.org/records/4783391
- Meta SAM Audio: https://github.com/facebookresearch/sam-audio
- audio.cpp (release v0.9.8-mr3-acemusic): https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- SAM Audio Small Q8 (GGUF): https://huggingface.co/audio-cpp/SAM-Audio-GGUF/tree/d429aa7d3a8a5a41ad05d83a57177a98e596ee7f
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/clap-htsat-unfused-fp16-storage/blob/eaf82ed279461fc81cf5ce9e0da01c946ca705e4/README.md
