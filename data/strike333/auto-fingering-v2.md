# strike333/auto-fingering-v2

## Resumen

Auto-Fingering V2.9 Local Service Ensemble (`strike333/auto-fingering-v2`) es un conjunto de modelos de aprendizaje profundo para la asignación automática de digitación de piano (piano fingering). No es un modelo de lenguaje: es un sistema de etiquetado de secuencias que predice qué dedo (1-5) debe pulsar cada nota en una partitura, combinando potenciales neuronales con un solver ergonómico escrito en TypeScript. Lo desarrolla el usuario `strike333` y se distribuye como cuatro checkpoints PyTorch que suman 37,5 MiB.

El sistema emplea CRF de cadena lineal de segundo orden (rejilla de 125 estados trigrama) con cabezas de PMI pairwise intra-acorde, y se sirve mediante un servidor FastAPI + PyTorch (`server/fingering_service.py`) que se combina con el solver `src/solver/solveFingering.ts`. La relevancia de este lanzamiento radica en que supera a su línea base `sequence-v1.bin` en todos los benchmarks principales, con mejoras de hasta +10,82 puntos porcentuales en repertorio de Chopin, y en que está diseñado para ejecutarse en hardware modesto (el autor documenta un despliegue en Mac mini con iPad en LAN).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 3 BiLSTM (2 capas) y 1 Conformer (4 capas) con CRF de cadena lineal de orden 2 y cabezas pairwise PMI intra-acorde |
| Parametros totales | no disponible (tamaño de checkpoints: 37,5 MiB en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana por secuencia de notas, no especificada) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `.pt`, sin cuantización documentada) |
| Idiomas soportados | no disponible (modelo musical, no lingüístico) |
| Licencia | other |
| Formato de pesos | PyTorch (`.pt`) |

Detalle de los cuatro checkpoints del ensemble:

| Checkpoint | Arquitectura | `in_dim` | `d_model` | Capas | Temperatura | Peso | Tamaño |
|---|---|---:|---:|---:|---:|---:|---:|
| `v26_s3_bilstm192_o2_pure_scratch.pt` | BiLSTM | 176 | 192 | 2 | 1,35 | 1,0 | 7,55 MiB |
| `v27_bilstm192_d224_o2_hand_ft.pt` | BiLSTM | 192 | 224 | 2 | 1,70 | 1,0 | 10,12 MiB |
| `v28w_bilstm240_d224_L2_hand.pt` | BiLSTM | 240 | 224 | 2 | 1,35 | 1,0 | 10,45 MiB |
| `v29_pre_conf240_d192_L4_wide.pt` | Conformer | 240 | 192 | 4 | 1,35 | 1,0 | 9,34 MiB |

Pesos calibrados del solver (`structured_weights` en `manifest.json`): `unary = 1.0`, `transition = 0.0`, `intraChord = 0.25`, `chordTuple = 0.0`, `ergonomic = 0.008`.

## Arquitectura y entrenamiento

El ensemble combina tres BiLSTM de dos capas (con dimensiones de entrada 176, 192 y 240 y `d_model` de 192, 224 y 224) y un Conformer de cuatro capas (`d_model = 192`, `in_dim = 240`). Todos los checkpoints se entrenan con CRF de cadena lineal de segundo orden (`crf_order = 2`, 125 estados trigrama) y cabezas de PMI pairwise intra-acorde. En inferencia se aplica test-time augmentation con simetría D4 (`use_tta = true`), marginales exactas forward-backward (`use_marginals = true`), pesos de ensemble uniformes (1,0), `motif_pool = 0.0` y `ar_alpha = 0.0`. Las predicciones neuronales se combinan con el solver ergonómico y de formas de acorde en TypeScript (`src/solver/solveFingering.ts`).

El corpus de entrenamiento es el split V2.8/V2.9 sin fuga de datos: 2.802 piezas limpias, 3.623 manos y 491.853 notas etiquetadas procedentes de 15 fuentes públicas y derivadas, entre ellas Mutopia CC0-1.0, RANOTE CC BY 4.0, PDMX v9 CC BY 4.0, ediciones Humdrum de Chopin del NIFC, PianoVAM, PIG, PageMarks, OpenScores y Lumikey. El pipeline de higiene elimina partituras solapadas con el holdout, pentagramas de dúo fusionados y acordes con monotonicidad corrupta; además, el preentrenamiento de la etapa 1 aplica `--mask-noisy-repeats` para neutralizar el sesgo de repetición automática con el mismo dedo.

## Capacidades

- Predicción de digitación de piano nota a nota (mano derecha e izquierda) mediante etiquetado de secuencias.
- Modelado de restricciones ergonómicas y de forma de acorde combinando potenciales neuronales con un solver determinista.
- Modo con anclajes (`--locks`): permite fijar la digitación de notas concretas (por ejemplo, cada cuarta nota) y completar el resto.
- Evaluación robusta mediante test-time augmentation con simetría D4 (reflejo de mano).
- Marginales exactas por forward-backward en el CRF, útiles para calibrar confianza por nota.
- Soporte de múltiples ediciones de una misma obra (el benchmark `abc` usa el máximo multi-edición de Beringer).
- No dispone de generación de texto, visión, audio ni tool calling: es un modelo especializado de etiquetado musical.

## Casos de uso

- Asistente de estudio de piano: el modelo sugiere digitación completa para una partitura MIDI o MusicXML y el intérprete la revisa; es adecuado porque combina restricciones ergonómicas (solver) con aprendizaje de corpus reales (491.853 notas etiquetadas).
- Generación de anotaciones de digitación para bibliotecas de partituras: procesar lotes de obras y añadir dedos a cada nota; el modo `--locks` permite respetar digitaciones editoriales existentes.
- Integración en editores de partituras (tipo MuseScore o web): el servidor FastAPI expone el modelo por HTTP y el solver TypeScript se integra en el frontend, de modo que el usuario ve la digitación sugerida en tiempo real.
- Corrección de digitaciones inconsistentes en corpus: el modelo detecta notas cuya digitación propuesta difiere de la anotada, útil para control de calidad de datasets como PDMX o RANOTE.
- Enseñanza y análisis pedagógico: comparar la digitación del alumno con la del modelo para señalar pasajes con cruces de dedos o estiramientos poco ergonómicos, gracias al término `ergonomic` del solver.
- Despliegue local de bajo coste: el ensemble completo ocupa 37,5 MiB y el autor documenta ejecución en un Mac mini con acceso desde un iPad en LAN, lo que permite usarlo sin GPU dedicada.
- Investigación en etiquetado de secuencias musicales: la combinación CRF de orden 2 + TTA D4 + solver determinista sirve como línea base reproducible para nuevos métodos de digitación.

## Benchmarks y rendimiento

Resultados publicados en la model card (hiperparámetros congelados):

| Benchmark | Etiquetas | V1 Baseline (`sequence-v1.bin`) | V2.9 Ensemble + TS Solver | Delta | `chordPairs` |
|---|---:|---:|---:|---:|---:|
| `dev_v2` (sin anclajes) | 8.697 | 65,34 % | **70,06 %** (6.093) | +4,72 pp | 0 |
| `test_v2` (holdout sin anclajes) | 7.994 | 67,64 % / 67,70 % | **71,80 %** (5.740) | +4,16 pp | 0 |
| `test_v2` (`--locks`, cada 4.ª nota) | 6.038 | 73,48 % (4.437) | **78,68 %** (4.751) | +5,20 pp | 0 |
| `mut` (Burgmüller Op. 100 + Czerny Op. 840) | 2.047 | 72,0 % (1.473) | **77,09 %** (1.578) | +5,09 pp | 0 |
| `chopin` (Op. 10/1, 25/2, 35/4, 69/2) | 2.254 | 64,6 % (1.456) | **75,42 %** (1.700) | +10,82 pp | 0 |
| `abc` (Beringer, máximo multi-edición) | 8.757 | 85,1 % (7.452) | **84,81 %** (7.427, 276 enteras) | -0,29 pp | 0 |

Desglose en `test_v2` sin anclajes: el modo heurístico clásico obtiene 60,3 % (4.820 / 7.994); el ensemble V2.9 alcanza 70,46 % en mano derecha (3.840 / 5.450) y 74,69 % en mano izquierda (1.900 / 2.544). Por fuente, `ranote` obtiene 72,51 % (3.244 / 4.474) y `pdmx` 70,91 % (2.496 / 3.520).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los cuatro checkpoints suman 37,5 MiB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos cientos de MiB libres; también en CPU.
- Opciones de despliegue: servidor FastAPI + PyTorch (`server/fingering_service.py`) según la documentación del autor, con el solver TypeScript (`src/solver/solveFingering.ts`) en el cliente. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.
- Instalación documentada: `python3 -m pip install -r server/requirements-service.txt`, descarga de pesos con `python3 scripts/fingering/download_weights.py --target-dir models/local-service` y arranque con `./scripts/start-mac-mini.sh`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Auto-Fingering V2.9 Ensemble (`strike333/auto-fingering-v2`) | Ensemble BiLSTM + Conformer con CRF | no disponible (37,5 MiB en pesos) | no disponible | 71,80 % en `test_v2` sin anclajes; 78,68 % con `--locks` | other | Hugging Face |
| Auto-Fingering V1 (`sequence-v1.bin`) | Línea base del mismo autor | no disponible | no disponible | 67,64 % / 67,70 % en `test_v2` | no disponible | Referenciado en la model card |
| Modo heurístico clásico | Reglas deterministas | no aplica | no aplica | 60,3 % en `test_v2` | no disponible | Integrado en el proyecto |

No se han encontrado en la información proporcionada otros modelos comparables de digitación de piano de terceros.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los términos exactos; es imprescindible revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar subidos al propio repo de Hugging Face y se descarguen mediante el script del autor.
- La evaluación se realiza sobre benchmarks propios del autor (`dev_v2`, `test_v2`, `mut`, `chopin`, `abc`); no hay comparación independiente con otros sistemas.
- En el benchmark `abc` el ensemble pierde 0,29 pp frente a la línea base, por lo que la mejora no es universal.
- El modelo está especializado en digitación de piano; no es un modelo de lenguaje y no debe evaluarse con métricas de NLP.
- No se documentan sesgos, riesgos de alucinación ni cobertura de repertorio fuera del corpus de entrenamiento (obras contemporáneas, microtonales o de otras tradiciones podrían degradar el rendimiento).
- El despliegue depende de dos componentes (servidor PyTorch y solver TypeScript); un fallo de integración entre ambos puede alterar las predicciones.
- No se especifican requisitos de versión de PyTorch ni de Python más allá del archivo `requirements-service.txt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strike333/auto-fingering-v2
- Servidor de inferencia (referenciado en la model card): `server/fingering_service.py`
- Solver TypeScript (referenciado en la model card): `src/solver/solveFingering.ts`
- Script de descarga de pesos: `scripts/fingering/download_weights.py`
- Script de arranque: `scripts/start-mac-mini.sh`
- Fuentes del corpus citadas: Mutopia (CC0-1.0), RANOTE (CC BY 4.0), PDMX v9 (CC BY 4.0), ediciones Humdrum de Chopin del NIFC, PianoVAM, PIG, PageMarks, OpenScores, Lumikey.
