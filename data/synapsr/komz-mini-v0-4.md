# Synapsr/komz-mini-v0.4

## Resumen

Komz Mini v0.4 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton, con soporte secundario de frances, desarrollado por Synapsr dentro de la familia Komz. Se trata de un ajuste fino del checkpoint NVIDIA FastConformer Hybrid (CTC + RNN-T) `nvidia/stt_fr_fastconformer_hybrid_large_pc`, reentrenado con un corpus dialectalmente equilibrado de 854,2 horas de audio en breton y bilingue. El modelo resuelve el problema de la transcripcion de una lengua minoritaria con seis dialectos y escasez de datos, un escenario donde los sistemas ASR genericos rinden de forma deficiente.

La relevancia practica del modelo esta en su empaquetado: se distribuye como bundle `sherpa-onnx` de 177,8 MB en INT8, pensado para ejecucion en CPU y dispositivos moviles, con un rendimiento declarado de 125,5x tiempo real sobre 4 hilos de CPU. Esto lo situa en la categoria de ASR desplegable en produccion sin GPU, algo poco habitual en modelos especializados en lenguas minoritarias.

Arquitectonicamente es un FastConformer Hybrid de aproximadamente 115 millones de parametros, con tokenizador BPE dedicado de 1.024 tokens para breton (Peurunvan) y frances, entrada de audio a 16 kHz mono con `feature_dim=80` y licencia CC-BY-4.0. La version v0.4 se presenta como la release de produccion recomendada de la familia Komz Mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | 115 M (aproximado, segun model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio por segmentos; el corpus de entrenamiento incluye 134,7 h de etiquetas de contexto largo) |
| Tipos de cuantizacion | INT8 (`per_channel=True`, solo MatMul) y BF16 |
| Idiomas soportados | Breton (br), frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder/decoder/joiner en INT8), NeMo para BF16 |
| Modelo base | nvidia/stt_fr_fastconformer_hybrid_large_pc |
| Tokenizador | BPE dedicado breton (Peurunvan) + frances, 1.024 tokens |
| Entrada de audio | 16 kHz mono PCM, `feature_dim=80` |
| Tamano del paquete INT8 | 177,8 MB |
| Runtime | sherpa-onnx / ONNX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint FastConformer Hybrid de NVIDIA para frances, que combina dos cabeceras de decodificacion sobre el mismo encoder: CTC y RNN-T. Synapsr reentrena este checkpoint con un corpus de 854,2 horas de audio en breton y bilingue, compuesto por 89,3 horas de audio humano "Gold" (procedente de Komzou, Treuz, BSDB, Common Voice 22 y ABC) y 586 horas de radio bretona de seis emisoras etiquetadas mediante consenso entre dos arquitecturas, incluyendo 134,7 horas de etiquetas de contexto largo generadas por Komz Max v0.4, mas 14,2 horas en frances.

El entrenamiento incorpora varias tecnicas destacables: SpeedPerturbation para aumentar la robustez frente a variaciones de velocidad del habla, BPE-dropout con tasa 0,1, un pulido Gold de 25 horas por emisora para equilibrar los seis dialectos (con refuerzo explicito de Gwenedeg/Vannetais mediante Radio Bro Gwened, Komzou y Treuzskrivyarduriou) y un SWA Soup entre fases de entrenamiento (Cross-Phase SWA Soup) para estabilizar los pesos finales.

La innovacion tecnica mas relevante del empaquetado es la exportacion QInt8 con `per_channel=True` restringida a operaciones MatMul, que segun el autor produce una perdida practicamente nula: el modelo INT8 iguala o supera ligeramente al BF16 en los tres conjuntos de evaluacion (44,48% vs 44,66% en Public Gold, 18,47% vs 18,51% en CV22, 18,26% vs 18,03% en Selaou). El bundle incluye los cinco ficheros necesarios (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`, `tokens.txt`, `config.json`) en la raiz del repositorio.

## Capacidades

- Transcripcion de voz a texto en breton con cobertura equilibrada de los seis dialectos, incluyendo Gwenedeg/Vannetais reforzado.
- Reconocimiento bilingue breton-frances, con capacidad de manejar cambios de codigo (code-switching) dentro de una misma locucion.
- Decodificacion dual CTC y RNN-T sobre el mismo encoder (hibrido FastConformer).
- Ejecucion en CPU y dispositivos moviles mediante `sherpa-onnx`, con bundle INT8 autonomo.
- Decodificacion greedy search configurable por numero de hilos.
- Robustez frente a silencios y musica cuando se combina con VAD externo (Silero VAD): el autor reporta 100% de exito en pruebas de estres con cero alucinaciones.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto: es un modelo puramente ASR.

## Casos de uso

- Subtitulado y transcripcion de archivo radiofonico en breton: el modelo puede procesar grabaciones de emisoras regionales a velocidad muy superior al tiempo real (125,5x RT en CPU de 4 hilos), lo que permite transcribir horas de archivo historico en minutos y alimentar repositorios de lengua hablada.
- Aplicaciones moviles de dictado en breton: el bundle INT8 de 177,8 MB cabe en el almacenamiento de un telefono y se ejecuta sin GPU mediante `sherpa-onnx`, permitiendo dictado offline con privacidad total y sin coste de inferencia en la nube.
- Accesibilidad para hablantes de breton: generacion de subtitulos en directo en eventos, reuniones o contenido audiovisual, aprovechando el soporte de code-switching breton-frances habitual en hablantes bilingues.
- Investigacion linguistica y corpus: transcripcion masiva de entrevistas y grabaciones dialectales para estudios sociolinguisticos, con la ventaja de un modelo entrenado especificamente para los seis dialectos y no derivado de un ASR generico.
- Digitalizacion de patrimonio oral: transcripcion de fondos de audio etnograficos y archivos de radio comunitaria, donde el rendimiento en CPU abarata el procesado por lotes frente a soluciones que requieren GPU.
- Integracion en asistentes de voz para servicios publicos en Bretaña: reconocimiento de comandos y consultas habladas en breton y frances dentro de un mismo turno de conversacion.
- Preservacion y ensenanza del idioma: generacion de material transcrito para plataformas de aprendizaje, con la ortografia Peurunvan cubierta por el tokenizador dedicado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre tres conjuntos de test estrictamente reservados sin solapamiento de hablantes ni episodios con el entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v0.4 (CPU INT8) | 177,8 MB | 125,5x RT CPU (4 hilos) | 18,26% / 9,84% | 44,48% / 24,49% | 18,47% / 7,79% | 0 |
| Komz Mini v0.4 (GPU BF16) | NeMo | 1376,5x RT GPU | 18,03% / 9,57% | 44,66% / 24,36% | 18,51% / 7,82% | 0 |
| Synapsr/bretagne-whisper-ct2 (referencia) | 1.620 MB | 2,6x CPU / 54,9x GPU | 15,10% / 8,51% | 52,21% / 29,79% | 17,14% / 11,79% | 1 |

Pruebas adicionales reportadas por el autor:

| Prueba | Resultado |
|---|---|
| Code-switching frances (20 clips de radio) | 10,33% WER |
| Estres de silencio y musica con Silero VAD | 100% PASS, cero alucinaciones |
| Mejora frente a Komz Mini v0.3 (Selaou WER) | -0,76 puntos |
| Mejora frente a Komz Mini v0.3 (Public Gold WER) | -1,52 puntos |
| Mejora frente a Komz Mini v0.3 (CV22 WER) | -4,05 puntos |
| Mejora de velocidad CPU frente a v0.3 | +45% (86x a 125,5x RT) |

## Requisitos de hardware

- VRAM para inferencia: no aplica en el bundle INT8, que esta disenado para CPU. En BF16 con NeMo se requiere GPU, aunque el modelo de 115 M de parametros ocupa una fraccion minima de memoria (del orden de unos pocos cientos de MB en BF16, sin cifra oficial publicada).
- GPU recomendadas para la variante BF16: cualquier GPU con soporte NeMo; el autor reporta 1376,5x RT sin especificar el modelo de GPU empleado.
- CPU: el bundle INT8 funciona en CPU de escritorio, servidor y movil con 4 hilos, alcanzando 125,5x tiempo real.
- Cabe en GPU de consumo: si, cualquier GPU consumer moderna puede ejecutar la variante BF16; la variante INT8 ni siquiera la necesita.
- Opciones de despliegue: `sherpa-onnx` (recomendado, con bindings Python y moviles), ONNX Runtime directamente, NeMo para la variante BF16.
- Latencia y throughput: 125,5x RT en CPU de 4 hilos y 1376,5x RT en GPU BF16, segun datos del autor.
- Almacenamiento: 177,8 MB para el bundle INT8 completo (cinco ficheros).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER Selaou | WER CV22 | Tamano | Licencia | Despliegue |
|---|---|---|---|---|---|---|---|
| Komz Mini v0.4 (INT8) | 115 M | br, fr | 18,26% | 18,47% | 177,8 MB | CC-BY-4.0 | sherpa-onnx CPU/movil |
| Synapsr/bretagne-whisper-ct2 | no disponible | br, fr | 15,10% | 17,14% | 1.620 MB | no disponible | CT2 |
| Komz Mini v0.3 | 115 M (aprox.) | br, fr | ~19,02% | ~22,52% | no disponible | CC-BY-4.0 | sherpa-onnx |
| nvidia/stt_fr_fastconformer_hybrid_large_pc | no disponible | fr | no disponible | no disponible | no disponible | no disponible | NeMo |

La comparativa muestra un compromiso claro: `bretagne-whisper-ct2` obtiene mejor WER en Selaou (15,10% frente a 18,26%) y en CV22 (17,14% frente a 18,47%), pero ocupa 9 veces mas espacio y es sustancialmente mas lento en CPU (2,6x frente a 125,5x RT). En Public Gold, Komz Mini v0.4 supera a Whisper con claridad (44,48% frente a 52,21%). El modelo base frances de NVIDIA no publica resultados en breton, por lo que la comparacion directa no esta disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; no hay evaluacion independiente publicada.
- El WER en Public Gold Dev es alto (44,48%), lo que indica que el rendimiento varia mucho segun el dominio y la calidad de la grabacion; no es un modelo uniformemente fiable.
- El modelo solo cubre breton y frances; no es multilingue fuera de ese par.
- Es exclusivamente ASR: no genera texto libre, no razona y no soporta agentes ni tool calling.
- El bundle principal es INT8 ONNX para `sherpa-onnx`; usarlo fuera de ese runtime requiere conversion o el checkpoint NeMo, cuya distribucion exacta no se detalla en la informacion disponible.
- Aunque la licencia CC-BY-4.0 permite uso comercial con atribucion, conviene revisar las condiciones del modelo base de NVIDIA y de los corpus de entrenamiento (radio, Common Voice) antes de un despliegue en produccion.
- El autor reporta cero alucinaciones en pruebas de silencio y musica, pero esas pruebas dependen de un VAD externo (Silero VAD); sin VAD el comportamiento en audio no vocal no esta garantizado.
- Riesgo de sesgo dialectal residual pese al equilibrio declarado: el refuerzo de Gwenedeg podria penalizar ligeramente otros dialectos, aunque no se publican desgloses por dialecto.
- El modelo tiene 19 descargas y 0 likes en el momento de la ficha, lo que implica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-mini-v0.4
- Sitio oficial de Komz: https://komz.synapsr.io
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base NVIDIA: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Modelo de referencia Whisper bretagne: https://huggingface.co/Synapsr/bretagne-whisper-ct2
