# XinWang123/pls-deepfake-detection-checkpoints

## Resumen

`XinWang123/pls-deepfake-detection-checkpoints` es un repositorio de checkpoints para deteccion de deepfakes de voz (antispoofing) desarrollado por Xin Wang y colaboradores (Hoan My Tran, Xuechen Liu), asociado a un articulo aceptado en NeurIPS 2026. El metodo propuesto, Progressive Layer-wise Supervision (PLS), aplica una cabeza lineal compartida a cada estado oculto del backbone auto-supervisado y aneala la supervision desde las capas profundas hacia las superficiales, de modo que las representaciones de capas bajas adquieren capacidad discriminativa sin necesidad de fine-tuning clasico solo en la ultima capa.

El repositorio agrupa checkpoints reentrenados para multiples backbones de la familia wav2vec2, HuBERT, UniSpeech-SAT, WavLM, mHuBERT, MMS y omniASR-W2V, en tamanos que van de base (~95M) a large (~300M-1B). La tarea es clasificacion binaria de audio (spoof frente a bona fide) sobre el dataset ASVspoof 2019. El repositorio ocupa 192,3 GB, lo que refleja la acumulacion de decenas de variantes de checkpoint mas que un unico modelo.

Es relevante porque propone una receta de entrenamiento reproducible (codigo en GitHub, scripts de inferencia y reentrenamiento) para un problema de seguridad en aumento: la deteccion de audio sintetico generado por TTS y voice cloning. La licencia CC-BY-SA 4.0 permite uso comercial con atribucion y share-alike.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbones transformer auto-supervisados para speech (wav2vec2, HuBERT, UniSpeech-SAT, WavLM, mHuBERT-147, MMS, omniASR-W2V) con cabeza lineal clasificadora compartida entre capas |
| Parametros totales | Variable segun checkpoint: ~95M (base), ~300M-317M (large/xls-r-300m), hasta ~1B (xls-r-1b, mms-1b, omniASR-W2V-1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de audio; la ventana depende de la entrada de waveform y del backbone, no se especifica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en` en la model card); algunos backbones base (XLS-R, MMS, mHuBERT) son multilingues por preentrenamiento |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | Checkpoints PyTorch para la libreria `transformers` (no se detalla si safetensors o bin; el repo pesa 192,3 GB) |

## Arquitectura y entrenamiento

El metodo PLS parte de un backbone SSL de speech preentrenado y le anade una unica cabeza lineal compartida que se aplica a los estados ocultos de todas las capas. Durante el entrenamiento se alterna entre dos regimenes de perdida: en epocas pares se optimiza solo la capa final (perdida clasica), y en epocas impares se optimiza una combinacion ponderada de las perdidas de todas las capas, con pesos exponenciales `w_l(e) = (l+1)^rho(e) / sum_j (j+1)^rho(e)` donde `rho(e) = M * exp(-k*e)`. Con `M=1.5` y `k=0.05` por defecto, el peso se desplaza progresivamente de las capas profundas hacia las superficiales a lo largo del entrenamiento (annealing deep-to-shallow). La entropia cruzada usa pesos de clase `[0.1, 0.9]` para spoof (0) y bona fide (1).

El entrenamiento se realiza sobre ASVspoof 2019 (dataset `LanceaKing/asvspoof2019`) y se implementa con PyTorch y Lightning; parte del computo se ejecuto en el supercomputador TSUBAME 4.0 del Institute of Science Tokyo. El repositorio incluye variantes "standard" y "aligned" (alineadas con ASVspoof 5, SpoofCeleb y SpeechFake, aunque estas ultimas aparecen marcadas como pendientes de subida en la model card). No se detallan en la informacion disponible el numero de tokens/segundos de audio de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF/DPO (no aplica en clasificacion).

## Capacidades

- Clasificacion binaria de audio: distingue voz bona fide (real) de voz spoof (sintetica o manipulada).
- Deteccion de deepfakes de voz generados por TTS y tecnicas de voice conversion / clonacion.
- Antispoofing para sistemas de verificacion de locutor (integrado en pipelines ASV).
- Inferencia sobre waveforms con backbones SSL de speech de distintos tamanos (base, large, 1B).
- Soporte multi-backbone: wav2vec2, HuBERT, UniSpeech-SAT, WavLM, mHuBERT-147, MMS y omniASR-W2V.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo puramente de clasificacion de audio.
- Capacidades multilingues: la model card declara solo `en`, aunque los backbones XLS-R, MMS y mHuBERT son multilingues por preentrenamiento; no se confirma evaluacion multilingue del detector.

## Casos de uso

- Verificacion de locutor en banca y telefonia: el detector se interpone como modulo antispoofing antes de aceptar una muestra de voz, rechazando audios sinteticos generados por TTS o clonacion para evitar fraude por suplantacion.
- Moderacion de contenido en plataformas de audio: clasificar automaticamente clips subidos por usuarios para marcar posibles voces sinteticas antes de su publicacion o monetizacion.
- Analisis forense de audio: peritaje de grabaciones aportadas como evidencia, usando los checkpoints de mayor tamano (large, 1B) para obtener mayor sensibilidad en muestras dificiles.
- Filtrado de datasets de entrenamiento ASR/TTS: descartar muestras sinteticas o manipuladas antes de entrenar modelos de reconocimiento o sintesis de voz, evitando contaminacion del corpus.
- Investigacion en seguridad de biometria: reproducir y comparar los resultados del articulo NeurIPS con los scripts `submit_table_xx.sh infer` sobre ASVspoof 2019 y otros conjuntos.
- Deteccion en call centers y atencion al cliente automatizada: analizar grabaciones de llamadas para identificar intentos de fraude con voz sintetica antes de escalar a operaciones sensibles.
- Evaluacion comparativa de backbones SSL: usar el repositorio como banco de pruebas para medir que arquitectura (wav2vec2, HuBERT, WavLM, MMS) generaliza mejor en deteccion de deepfakes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas del articulo NeurIPS 2026 (OpenReview `kmOSYc5cfb`) para las metricas por sistema, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; orientativamente, un backbone base (~95M) en fp32 requiere del orden de 1-2 GB de VRAM para inferencia por lotes pequenos, y un backbone de 1B en fp32 del orden de 4-8 GB, pero estos valores no estan confirmados en la documentacion.
- GPU recomendadas: el autor indica que la inferencia se lanza como job a una "GPU grid" mediante `scripts/submit_table_xx.sh infer`; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no confirmado; los checkpoints base probablemente si, los de 1B requieren GPU con mas VRAM o cuantizacion (no documentada).
- Opciones de despliegue: la libreria es `transformers` (PyTorch/Lightning); el flujo de inferencia documentado usa los scripts del repositorio GitHub `hoanmyTran/pls-deepfake-detection`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a clasificacion de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este repositorio ni de modelos comparables en la informacion proporcionada. A modo estructural, los backbones incluidos (wav2vec2-base, HuBERT-base, WavLM-base, XLS-R-300m/1b, MMS-1b) son los habituales en la literatura de antispoofing, pero no se aportan cifras comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PLS deepfake detection (este repo) | 95M-1B segun checkpoint | No disponible | No disponible | CC-BY-SA 4.0 | Hugging Face + GitHub |
| Backbones base (wav2vec2, HuBERT, WavLM) | ~95M | No disponible | No disponible (son preentrenados, no detectores) | Distintas (MIT/Apache en su mayoria) | Hugging Face |
| Alternativas de deteccion de deepfake de voz | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento se limita a ASVspoof 2019 en ingles, por lo que el rendimiento fuera de ese dominio (otros idiomas, codecs, canales telefonicos) es incierto.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; la model card no reporta tasas de error.
- Limitaciones de contexto o idioma: solo se declara ingles; los backbones multilingues no garantizan deteccion multilingue sin evaluacion.
- Restricciones de licencia: CC-BY-SA 4.0 permite uso comercial con atribucion y obliga a compartir derivados bajo la misma licencia; hay que revisar implicaciones para modelos propietarios.
- Caveats para produccion: el repositorio pesa 192,3 GB y contiene decenas de checkpoints; no hay version cuantizada ni formato GGUF/ONNX documentado; la inferencia depende de scripts especificos del proyecto GitHub; los checkpoints "aligned" de las tablas 8 (ASVspoof 5, SpoofCeleb, SpeechFake) aun no estan subidos; el repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria.
- La model card incluye una insignia que menciona NeurIPS 2025 y un enlace a NeurIPS 2026; la cita indica NeurIPS 2026, lo que conviene verificar antes de citar.

## Enlaces

- Hugging Face: https://huggingface.co/XinWang123/pls-deepfake-detection-checkpoints
- Repositorio GitHub (codigo, scripts de inferencia y reentrenamiento): https://github.com/hoanmyTran/pls-deepfake-detection
- Articulo (OpenReview): https://openreview.net/forum?id=kmOSYc5cfb
- Pagina NeurIPS: https://neurips.cc/virtual/2026/loc/sydney/poster/150091
- Dataset: https://huggingface.co/datasets/LanceaKing/asvspoof2019
