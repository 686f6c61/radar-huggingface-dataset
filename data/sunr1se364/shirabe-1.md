# SuNR1sE364/Shirabe-1

## Resumen

Shirabe-1 es un modelo neuronal de generacion de cartas (charts) para juegos de ritmo, desarrollado por SuNR1sE364. Toma como entrada audio en bruto y una constante objetivo de carta (`1.0`–`12.0`, equivalente a nivel de dificultad) y produce ficheros `.aff` jugables, un formato habitual en juegos de ritmo como Arcaea. El problema que resuelve es la generacion automatica de contenido jugable y coherente con el audio, una tarea que tradicionalmente requiere autores humanos o disenadores de niveles.

El modelo no es un unico transformer, sino un pipeline de tres etapas con un total de 85,93 millones de parametros: un frontend congelado de deteccion de onsets (Rhythm-V3, 1,11M), un planificador de sostenidos (SustainPlannerModel, 34,37M) y un generador autorregresivo de colocacion de notas a nivel de cancion completa (ShirabeModel, 50,45M). Todo el pipeline opera sobre una rejilla alineada al beat de 24 ticks por beat y 96 ticks por compas.

La relevancia actual es la especializacion: a diferencia de modelos genericos de audio o de musica, Shirabe-1 se centra en una tarea concreta con restricciones fisicas (dos manos, binds de sostenidos) y decodificacion restringida por gramatica, lo que lo hace directamente desplegable en un flujo de generacion de niveles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 3 etapas: Rhythm-V3 (frontend congelado) + Conformer multi-escala con decodificador pointer + transformer encoder-decoder RoPE con Audio-SSM |
| Parametros totales | 85,93M (sin contar los extractores de caracteristicas congelados htdemucs y m-a-p/MERT-v1-95M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de cancion completa; autorregresivo a nivel de cancion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en |
| Licencia | MIT (pesos y codigo; Rhythm-V3 y los encoders de audio upstream mantienen sus respectivas licencias) |
| Formato de pesos | PyTorch (`rhythm.pt`, `planner.pt`, `placement.pt`) |

## Arquitectura y entrenamiento

Shirabe-1 descompone la generacion de cartas en tres etapas sobre una rejilla alineada al beat (24 ticks/beat, 96 ticks/compas). La representacion de audio combina una rama acustica de 96 frames por compas (Demucs `htdemucs` a 44,1 kHz con 4 stems y STFT con `n_fft=2048`, `hop_length=256`) y una rama semantica de 48 frames por compas a partir de `m-a-p/MERT-v1-95M` (24 kHz, capas ocultas `[6, 9, 12]`, procesado en ventanas de 30 s con margenes de 3 s), junto con meta-caracteristicas como BPM local, fase de beat/compas, progreso de cancion, mascaras de validez y la constante objetivo de carta. Un Audio-SSM sin parametros calcula similitud a nivel de compas, a nivel de frase de 4 compases y un resumen estructural macro de 10 dimensiones.

La etapa 1 (Rhythm-V3, 1,11M, cedida por Rosemoe) opera a 10 ms por frame condicionada a la constante objetivo y produce probabilidades de onset por cabeza y densidad local de onsets, que se sommeten a peak-picking y snapping a la rejilla para construir el `SongRhythmPlan`. La etapa 2 (`SustainPlannerModel`, 34,37M, `d_model=384`, `nhead=6`, `dim_feedforward=1536`) planifica intervalos anonimos de Arc y Hold a nivel de cancion con un Conformer bidireccional local de 4 capas (ventana de desplazamiento de 384 frames = 16 compases, kernel 15), un Conformer global de 2 capas a 4 frames por compas, fusion FPN top-down y un decodificador pointer autorregresivo de 4 capas que genera spans en orden canonico `(start_tick, kind ∈ {Arc, Hold}, end_tick)` hasta `STOP`, con sesgos de duracion relativa a resolucion de cuarto de beat, condicionamiento de estado de manos y features de eco historico del Audio-SSM (14 dimensiones). La etapa 3 (`ShirabeModel`, 50,45M) es un transformer encoder-decoder con RoPE a nivel de cancion, Audio-SSM y Echo-Mirror Attention que genera tokens discretos de carta (vocabulario de 350 tokens) de forma autorregresiva bajo restricciones fisicas, seguida de decodificacion restringida por gramatica, guardas fisicas de dos manos y binding de sostenidos, postprocesado y exportacion a `.aff` (con `2.aff`, `base.ogg` y `2_report.json`).

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de cartas de juego de ritmo completas a nivel de cancion en formato `.aff`.
- Condicionamiento por constante de carta objetivo (`1.0`–`12.0`) para controlar la dificultad.
- Deteccion de onsets a nivel de frame (10 ms) mediante el frontend Rhythm-V3.
- Planificacion de intervalos de sostenido (Arc y Hold) anonimos antes de la colocacion espacial.
- Generacion autorregresiva de tokens discretos de carta con vocabulario de 350 tokens.
- Decodificacion restringida por gramatica y guardas fisicas de dos manos y binding de sostenidos.
- Extraccion de caracteristicas acusticas con Demucs (`htdemucs`) y semanticas con `m-a-p/MERT-v1-95M`.
- Analisis estructural sin parametros (Audio-SSM) para reconocer secciones repetidas (estrofa/estribillo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: etiquetas zh y en; el modelo es principalmente de audio a carta.

## Casos de uso

- Generacion automatica de niveles para juegos de ritmo: dado un audio nuevo y una constante objetivo, el pipeline produce un `.aff` jugable y un informe de validacion (`2_report.json`), lo que permite prototipar contenido sin autor humano.
- Ajuste de dificultad: variando la constante entre `1.0` y `12.0` se obtienen cartas de distinta densidad y complejidad sobre el mismo audio, util para generar variantes de una misma cancion.
- Herramientas de autor asistido: el planificador de sostenidos y el generador de colocacion pueden usarse como punto de partida que un disenador edita, reduciendo el tiempo de creacion de niveles.
- Generacion en lote para catalogos musicales: el modelo opera a nivel de cancion completa y con ventana de desplazamiento local de 16 compases, lo que permite procesar pistas largas de forma escalable.
- Validacion y control de calidad: la decodificacion restringida por gramatica y las guardas fisicas de dos manos y binding de sostenidos filtran combinaciones invalidas antes de exportar, reduciendo la necesidad de revision manual.
- Investigacion en generacion condicionada por audio: la arquitectura de tres etapas con Audio-SSM y pointer decoder sirve como base para experimentos de secuenciacion condicionada por senal de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 0,3 GB y el pipeline suma 85,93M de parametros, por lo que la huella de pesos es pequena; hay que anadir la de los extractores congelados `htdemucs` y `m-a-p/MERT-v1-95M`, cuyo coste no esta cuantificado en la informacion disponible.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye como checkpoints PyTorch (`rhythm.pt`, `planner.pt`, `placement.pt`) con un CLI de inferencia en el repositorio `SuNR1sE364/shirabe`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shirabe-1 | 85,93M (pipeline completo) | No disponible (nivel de cancion) | Sin benchmarks publicados | MIT | Hugging Face + repo GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria (generacion de cartas de juegos de ritmo) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no disponible de forma explicita; al generar secuencias de tokens bajo gramatica y guardas fisicas, el riesgo principal es producir cartas validas formalmente pero poco musicales o mal alineadas con el audio.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: las etiquetas de idioma son zh y en; el modelo trabaja sobre audio y no se documenta cobertura de otros idiomas para metadatos o texto.
- Restricciones de licencia: el codigo y los pesos de Shirabe-1 son MIT, pero Rhythm-V3 (de Rosemoe) y los encoders de audio upstream (`htdemucs`, `m-a-p/MERT-v1-95M`) mantienen sus respectivas licencias, que deben revisarse para uso comercial.
- Caveats para produccion: el modelo depende de extractores congelados externos cuyo coste y requisitos de hardware no se detallan; la etapa 1 es un frontend de terceros integrado solo como punto de entrada de inferencia; no hay benchmarks publicados que respalden calidad objetiva; el pipeline incluye varios pasos de postprocesado y validacion independiente, lo que anade complejidad operativa.

## Enlaces

- Hugging Face: https://huggingface.co/SuNR1sE364/Shirabe-1
- Repositorio de codigo e inferencia CLI: https://github.com/SuNR1sE364/shirabe
- Repositorio de Rhythm-V3 (colaborador): https://github.com/Rosemoe
- Modelo upstream MERT: https://huggingface.co/m-a-p/MERT-v1-95M
- Modelo upstream Demucs (`htdemucs`): no disponible en la informacion proporcionada
- README en chino: README.zh.md (referenciado en la model card, sin URL directa en la informacion disponible)
