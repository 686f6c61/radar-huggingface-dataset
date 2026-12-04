# OzzyGT/htdemucs_custom_blocks

## Resumen

HTDemucs Modular Diffusers es un paquete de bloques modulares para la libreria diffusers que implementa HTDemucs (Demucs v4), el modelo de separacion de fuentes musicales desarrollado por Meta AI Research (antes Facebook AI) y publicado originalmente por Alexandre Defossez. El modelo separa una mezcla musical en cuatro pistas (voces, bateria, bajo y otros) mas una pista de acompañamiento (`no_vocals`) a 44,1 kHz en estereo. Este repositorio concreto, publicado por el usuario OzzyGT, no contiene pesos: aporta el codigo de inferencia empaquetado como bloques de `ModularPipelineBlocks` y carga los pesos desde el repositorio `OzzyGT/htdemucs_diffusers`.

La relevancia de esta ficha es practica: permite usar HTDemucs dentro del ecosistema diffusers sin depender del repositorio original de Demucs ni de su interfaz de linea de comandos, lo que facilita integrarlo en pipelines de Python con control explicito sobre parametros como `overlap`, `shifts` y `seed`. Ademas, el pipeline devuelve metadatos utiles sobre la actividad vocal (tramos donde la pista de voces supera -40 dBFS), algo que el modelo original no expone de forma directa.

Conviene subrayar que se trata de un modelo de audio, no de lenguaje: no genera texto ni razona, y sus especificaciones no incluyen parametros en el sentido de los LLM ni ventana de contexto. La ficha siguiente adapta la estructura habitual a esa realidad, indicando "no disponible" o "no aplica" donde corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (Demucs v4): red hibrida con ramas temporal y espectral (transformer sobre espectrograma + convoluciones sobre forma de onda) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; procesa segmentos con solapamiento configurable) |
| Tipos de cuantizacion | no disponible; el ejemplo de uso carga en `torch.float32` |
| Idiomas soportados | no aplica (procesa audio, no texto) |
| Licencia | bloques: Apache-2.0; pesos: CC BY-NC 4.0 (no comercial) |
| Formato de pesos | no disponible en este repositorio; los pesos se cargan desde `OzzyGT/htdemucs_diffusers` |
| Frecuencia de muestreo | 44,1 kHz estereo |
| Pistas de salida | vocals, drums, bass, other y no_vocals (acompañamiento) |
| Parametros de inferencia | `overlap` (0,25 por defecto), `shifts` (0 por defecto), `seed`, `on_progress` |

## Arquitectura y entrenamiento

HTDemucs es la cuarta iteracion de la familia Demucs. Combina un codificador-decodificador convolucional que opera sobre la forma de onda con una rama que trabaja sobre el espectrograma y aplica atencion tipo transformer (de ahi la "T" de HTDemucs) para capturar dependencias de largo alcance entre componentes musicales. La salida son cuatro pistas independientes que, sumadas, reconstruyen la mezcla; la pista `no_vocals` se obtiene como la mezcla menos la pista de voces.

El entrenamiento original lo realizo Meta AI sobre datos musicales, pero esta informacion no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de ajuste fino con preferencias humanas, por lo que esos datos deben considerarse "no disponible". Lo que si documenta el autor es la innovacion de empaquetado: los bloques `ModularPipelineBlocks` permiten cargar el codigo con `trust_remote_code=True`, inicializar el pipeline y ejecutarlo con una unica llamada que acepta una ruta de fichero o una forma de onda. El parametro `shifts` promedia sobre desplazamientos aleatorios de la señal (equivalente a la CLI de demucs), mientras que `shifts=0` garantiza determinismo.

## Capacidades

- Separacion de fuentes musicales en cuatro pistas (vocals, drums, bass, other) y acompañamiento (`no_vocals`) a 44,1 kHz estereo.
- Acepta entrada como ruta de fichero legible por libsndfile (WAV, FLAC, OGG, MP3) o como tensor `[channels, samples]` con `sampling_rate`.
- Control de calidad/velocidad mediante `overlap` (solapamiento entre segmentos) y `shifts` (promediado sobre desplazamientos aleatorios).
- Determinismo opcional: con `shifts=0` la misma entrada produce siempre las mismas pistas.
- Deteccion de actividad vocal: devuelve `voices` con tramos donde la pista de voces supera -40 dBFS, incluyendo `start`, `end`, `peak_dbfs` y `vs_mix_db`.
- Callback de progreso (`on_progress`) con el segmento actual y el total.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de audio.

## Casos de uso

- Creacion de karaokes y pistas de acompañamiento: basta con extraer `no_vocals` y exportarla como FLAC o WAV; el pipeline devuelve directamente esa pista sin necesidad de restar manualmente.
- Remezclas y produccion musical: obtener stems separados permite aplicar procesado independiente (EQ, compresion, reverb) a voces, bateria, bajo y otros antes de recomponer la mezcla.
- Transcripcion y analisis vocal: la lista `voices` con marcas temporales y niveles en dBFS sirve para segmentar automaticamente las partes cantadas y alimentar un transcriptor o un analizador de tono.
- Limpieza de grabaciones para podcast o video: separar voces del fondo musical permite aplicar reduccion de ruido o normalizacion de loudness solo a la pista vocal.
- Investigacion en music information retrieval (MIR): generar stems etiquetados para entrenar modelos de deteccion de instrumentos, estimacion de tempo o analisis armonico.
- Datasets de entrenamiento para modelos generativos de audio: producir pares (mezcla, stems) a escala usando `shifts` y `overlap` configurables segun el equilibrio calidad/tiempo deseado.
- Integracion en pipelines de Python con diffusers: al ser bloques modulares, se puede encadenar con otros componentes del ecosistema sin salir del mismo entorno de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (SDR, SIR, SAR) ni comparaciones numericas con otros separadores.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El ejemplo oficial ejecuta en `cuda` con `dtype=torch.float32`.
- GPU recomendadas: no especificadas por el autor. Por el tipo de modelo (audio, segmentos con solapamiento) es razonable esperar que funcione en GPU consumer, pero no hay dato confirmado.
- Compatibilidad con GPU consumer: no confirmada en la documentacion.
- Opciones de despliegue: el pipeline oficial es via `diffusers` con `ModularPipelineBlocks.from_pretrained(..., trust_remote_code=True)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Pistas de salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HTDemucs (este paquete) | Hibrido tiempo-espectro | 4 + no_vocals | 44,1 kHz estereo | Apache-2.0 (codigo) / CC BY-NC 4.0 (pesos) | Hugging Face, diffusers |
| Demucs v3 | Convolucional | 4 | 44,1 kHz estereo | MIT (codigo) | GitHub de Meta AI |
| Spleeter (Deezer) | U-Net sobre espectrograma | 2 o 4 | 44,1 kHz estereo | MIT | GitHub de Deezer |
| Open-Unmix | Red densa sobre espectrograma | 4 | 44,1 kHz estereo | MIT | GitHub de SigSep |

La comparativa se limita a caracteristicas estructurales; no hay datos de rendimiento en la informacion disponible para establecer diferencias cuantitativas de calidad de separacion.

## Limitaciones y advertencias

- Los pesos del modelo son CC BY-NC 4.0, lo que prohibe el uso comercial. Solo el codigo de los bloques es Apache-2.0. Verificar la licencia antes de cualquier despliegue en produccion.
- El repositorio no contiene pesos: depende de `OzzyGT/htdemucs_diffusers`, por lo que la disponibilidad y la licencia del modelo final quedan ligadas a ese segundo repositorio.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo de terceros; conviene auditar `htdemucs_model.py` y `separate.py` antes de usarlo en entornos sensibles.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- La deteccion de voces se basa en un umbral fijo de -40 dBFS; puede fallar en mezclas con coros muy bajos o instrumentos con contenido armonico en el rango vocal.
- El rendimiento en generos poco representados en el entrenamiento original (por ejemplo, musica tradicional o grabaciones de baja calidad) no esta documentado.
- No se especifican sesgos conocidos ni tasas de alucinacion (no aplica), pero si existe el riesgo de artefactos de separacion en pasajes con instrumentos solapados espectralmente.
- El autor no documenta requisitos minimos de hardware ni tiempos de ejecucion, lo que dificulta planificar capacidad.

## Enlaces

- Repositorio de los bloques: https://huggingface.co/OzzyGT/htdemucs_custom_blocks
- Repositorio de pesos: https://huggingface.co/OzzyGT/htdemucs_diffusers
- Modelo base: https://huggingface.co/adefossez/HTDemucs
- Repositorio original de Demucs: https://github.com/adefossez/demucs
- Libreria julius: https://github.com/adefossez/julius
- Licencia del codigo adaptado (Demucs y julius): https://huggingface.co/OzzyGT/htdemucs_custom_blocks/blob/main/LICENSE-DEMUCS
- Licencia Apache-2.0 de los bloques: https://huggingface.co/OzzyGT/htdemucs_custom_blocks/blob/main/LICENSE
