# sk4l/GovorBG-Parakeet-0.6B-MLX

## Resumen

GovorBG-Parakeet-0.6B-MLX es un modelo de reconocimiento automatico del habla (ASR) para bulgaro, desarrollado por el usuario sk4l y afinado a partir de nvidia/parakeet-tdt-0.6b-v3. Su proposito es transcribir bulgaro hablado natural, incluyendo el cambio de codigo frecuente bulgaro-ingles que aparece en podcasts, reuniones de ingenieria y charlas tecnicas, donde terminos en ingles se insertan en frases bulgaras con sufijos gramaticales bulgaros.

El modelo tiene 627 millones de parametros en una arquitectura FastConformer-TDT (Token-and-Duration Transducer) y se distribuye en formato MLX con pesos en bfloat16 para Apple Silicon, lo que permite inferencia local y privada con velocidades de 51x a 77x tiempo real en chips M-series. Ademas del publico bulgaro, el repositorio cubre fines de transcripcion con licencia CC-BY-4.0 y viene acompanado de un checkpoint gemelo para NeMo/PyTorch/CUDA y un modelo TTS complementario.

Su relevancia actual reside en que la mayoria de modelos ASR abiertos para bulgaro estan entrenados sobre locucion leida y limpia; este ajuste corrige especificamente la transliteracion defectuosa de terminos tecnicos en ingles y mejora la precision en bulgaro estandar, con una reduccion del 42,5% en errores de palabra sobre un conjunto de evaluacion inedito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.052.166 (0,627B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; la model card menciona grabaciones de mas de 5 minutos sin detallar la ventana) |
| Tipos de cuantizacion | bfloat16 (formato MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | bulgaro (bg), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (MLX, bfloat16, ~1,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/parakeet-tdt-0.6b-v3, un FastConformer de 600M parametros con decodificacion TDT (Token-and-Duration Transducer). El ajuste se realizo sobre mas de 400 horas de audio diverso en hablantes, segun indica la model card, con el objetivo de cubrir bulgaro coloquial, cambio de codigo bulgaro-ingles y condiciones de microfono imperfectas propias de podcasts y salas en directo. La evaluacion se hizo sobre dos conjuntos estrictamente no vistos: gold_v0_5 (84 clips verificados por humanos, 21,8 minutos, canales y hablantes completamente nuevos) y google/fleurs bg_bg/test (658 clips, 111,4 minutos).

Entre las innovaciones destacables, la model card cita el uso de hotwords de terminos de TI en modo de decodificacion tsbeam4, que eleva el F1 de terminos en latin de 74,81% a 77,27% y reduce la tasa de ingles cirilizado de 3,05% a 2,29%. El modelo tambien se compara favorablemente con un ensemble profesor de 90B en GPU multi-etapa (12,28% WER limpio), superandolo en mas de 2,2 puntos de WER gracias al promedio sobre 400+ horas de hablantes diversos.

## Capacidades

- Transcripcion de voz a texto en bulgaro, con soporte de cambio de codigo bulgaro-ingles en la misma frase.
- Recuperacion de marcas y terminos tecnicos en latin (por ejemplo, Claude, data center, developer) en lugar de su transliteracion a cirilico.
- Preservacion de sufijos gramaticales bulgaros adjuntos a prestamos ingleses (deploy-на, developer-ски, meeting-а).
- Reconocimiento de bulgaro coloquial: contracciones (ше, кво, тва) y particulas discursivas (нали, ами, такова).
- Deteccion de terminos tecnicos mediante hotwords de TI en decodificacion beam (tsbeam4).
- Ejecucion local y privada en Apple Silicon mediante la libreria parakeet-mlx.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de podcasts tecnicos en bulgaro: el modelo mantiene los nombres de productos y terminos de ingenieria en latin, evitando las transliteraciones rotas tipicas de modelos entrenados solo con bulgaro leido, lo que reduce la correccion manual posterior.
- Actas de reuniones de ingenieria: reuniones donde se mezclan bulgaro y jerga de software (deploy, feature, data center) se transcriben con F1 de terminos en latin del 77,27% en modo tsbeam4 con hotwords.
- Subtitulado de charlas y meetups en directo: con 51x-77x tiempo real en Apple Silicon, una hora de audio se procesa en torno a 50 segundos, lo que permite generar subtitulos casi inmediatos en portatiles con chip M-series.
- Archivado de soporte al cliente en bulgaro: la mejora del 22,4% en WER sobre FLEURS bg_bg/test (de 13,73% a 10,66%) hace al modelo adecuado para transcribir grabaciones de atencion al cliente en bulgaro estandar limpio.
- Investigacion linguistica sobre habla coloquial: la recuperacion de particulas discursivas (нали, ами) pasa de 28,12% a 50,00%, util para estudios de discurso oral y corpus conversacionales.
- Pipeline de voz local y privada: al ejecutarse integramente en Apple Silicon sin envio a la nube, encaja en entornos con requisitos de confidencialidad, emparejado con el modelo TTS complementario sk4l/GovorBG-TTS-ZONOS3-Mini para flujos de voz completos.

## Benchmarks y rendimiento

Evaluacion nativa en Apple Silicon (M5 Pro, bfloat16) sobre dos conjuntos no vistos:

| Benchmark y metrica | Parakeet stock | GovorBG (greedy) | GovorBG (tsbeam4 + hotwords TI) | Mejora vs. stock |
|---|---:|---:|---:|---:|
| gold_v0_5 Clean WER (charlas BG+EN no vistas) | 17,47% | 10,36% | 10,04% | -7,43 pts (42,5% menos errores) |
| gold_v0_5 Clean CER | 8,50% | 4,93% | 4,72% | -3,78 pts (44,5% menos errores de caracter) |
| gold_v0_5 Latin F1 (terminos EN en BG) | 43,48% | 74,81% | 77,27% | +33,79 pts |
| Tasa de ingles cirilizado (menor es mejor) | 25,95% | 3,05% | 2,29% | -91% palabras EN deformadas |
| Recuperacion de particulas discursivas | 28,12% | 46,88% | 50,00% | +21,88 pts |
| Tokens en latin espurios en bulgaro puro | 0 | 0 | 0 | sin regresiones |
| FLEURS bg_bg/test Strict WER (658 clips) | 13,73% | 10,77% | 10,66% | -3,07 pts (22,4% menos errores) |
| FLEURS bg_bg/test Strict CER | 3,94% | 3,05% | 3,00% | -23,9% menos errores de caracter |
| Velocidad en Apple Silicon (M5 Pro) | 80,9x RTFx | 77,0x RTFx | 51,3x-73,7x RTFx | ~1 hora de audio en ~50 s |

Segun la model card, sobre gold_v0_5 el estudiante afinado de 0,6B supera al ensemble profesor de 90B en GPU (12,28% Clean WER) en mas de 2,2 puntos de WER.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MLX en bfloat16 ocupa ~1,2 GB (tamano del repo 1,3 GB), por lo que la memoria necesaria es del orden de unos pocos GB, adecuada para memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series); las pruebas reportadas se hicieron en M5 Pro. No se documentan requisitos para GPU NVIDIA en este checkpoint; para CUDA/PyTorch se ofrece el repositorio gemelo sk4l/GovorBG-Parakeet-0.6B-NeMo.
- Cabe en GPU de consumo: si, en chips Apple Silicon de gama portatil; el modelo esta empaquetado especificamente para MLX en Apple Silicon.
- Opciones de despliegue: libreria parakeet-mlx (pip install -U parakeet-mlx), carga con from_pretrained("sk4l/GovorBG-Parakeet-0.6B-MLX", dtype=mx.bfloat16) y llamada a model.transcribe; para Linux/PyTorch/CUDA, el checkpoint NeMo companion.
- Latencia y throughput: 77,0x RTFx en modo greedy y 51,3x-73,7x RTFx con tsbeam4 + hotwords en M5 Pro; aproximadamente 1 hora de audio en unos 50 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GovorBG-Parakeet-0.6B-MLX | 627M | no disponible | gold_v0_5 WER 10,04%; FLEURS WER 10,66% | CC-BY-4.0 | Hugging Face (MLX) |
| nvidia/parakeet-tdt-0.6b-v3 | ~600M | no disponible | gold_v0_5 WER 17,47%; FLEURS WER 13,73% | CC-BY-4.0 | Hugging Face (modelo base) |
| sk4l/GovorBG-Parakeet-0.6B-NeMo | ~600M | no disponible | checkpoint gemelo para NeMo; resultados no detallados en la informacion disponible | no disponible en la informacion | Hugging Face |
| sk4l/GovorBG-TTS-ZONOS3-Mini | no disponible | no disponible | modelo TTS complementario a 44,1 kHz, no comparable en tarea ASR | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo cubre solo dos idiomas (bulgaro e ingles) y esta orientado a ASR; no realiza traduccion ni otras tareas multimodales.
- El checkpoint MLX esta pensado para Apple Silicon; en Linux o GPU NVIDIA debe usarse el repositorio NeMo companion.
- La evaluacion principal (gold_v0_5) es un conjunto pequeno (84 clips, 21,8 minutos), por lo que las cifras pueden no generalizar a todos los dominios.
- La recuperacion de particulas discursivas alcanza el 50,00% con tsbeam4 + hotwords, de modo que la mitad de esos elementos coloquiales aun puede perderse.
- La tasa de ingles cirilizado es baja pero no nula (2,29%), por lo que persiste un riesgo residual de deformacion de terminos tecnicos.
- No se documentan sesgos especificos; como en todo ASR, es esperable peor rendimiento con acentos fuertes, ruido elevado o hablantes fuera de la distribucion de entrenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; conviene revisar los terminos de la licencia al redistribuir.
- El modelo tiene 60 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto reciente con poca validacion comunitaria independiente.
- Las etiquetas think no aparecen en esta model card por tratar de un modelo ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sk4l/GovorBG-Parakeet-0.6B-MLX
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Checkpoint NeMo companion: https://huggingface.co/sk4l/GovorBG-Parakeet-0.6B-NeMo
- Modelo TTS complementario: https://huggingface.co/sk4l/GovorBG-TTS-ZONOS3-Mini
- Coleccion GovorBG Voice Stack: https://huggingface.co/collections/sk4l/govorbg-open-source-bulgarian-voice-stack-stt-tts-6b304092036a54bfc0f29b6a
- Libreria parakeet-mlx: https://github.com/senstella/parakeet-mlx
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
