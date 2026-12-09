# ThakiCloud/Thaki-KSpeech-KO-30B-A4B-LoRA-v1

## Resumen

Thaki-KSpeech-KO-30B-A4B-LoRA-v1 es un adaptador LoRA para reconocimiento automatico del habla (ASR) en coreano, desarrollado por ThakiCloud sobre el modelo base NVIDIA Nemotron 3.5 Transcribe 30B-A4B. El adaptador especializa el modelo base en transcripcion de audio coreano de un solo hablante, a nivel de enunciado, incluyendo conversaciones de reunion y habla espontanea. Se distribuye junto con un mecanismo de decodificacion denominado guarded-dg-v1, que el autor declara obligatorio para reproducir los resultados publicados.

El modelo resuelve la baja precision del ASR generico en coreano espontaneo y conversacional. El adaptador tiene 36,9 millones de parametros entrenables (LoRA r=32 mas el proyector multimodal) y se carga sobre el modelo base en bf16 sin fusionar. La ventana de trabajo es de enunciados de hasta 45 segundos por llamada, y el modelo no incluye diarizacion de hablantes ni marcas de tiempo por palabra.

Es relevante porque demuestra una estrategia de adaptacion eficiente (LoRA sobre un modelo grande) para una lengua con recursos limitados como el coreano, con metricas de reduccion de WER y CER medidas sobre conjuntos de validacion de AI Hub. La licencia es OpenMDW 1.1, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32) sobre transformer multimodal de NVIDIA Nemotron 3.5 Transcribe; incluye `multi_modal_projector` |
| Parametros totales | 36,9 M entrenables en el adaptador; el modelo base no se distribuye en este repositorio |
| Parametros activos | no disponible (el modelo base es A4B, pero el desglose MoE no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible como ventana de tokens; limite operativo de 45 s de audio por llamada y `max_new_tokens` calculado como `min(8192, ceil(2.0 × (16 + 7.58 × segundos)))` |
| Tipos de cuantizacion | no disponible (el pipeline verificado usa bf16) |
| Idiomas soportados | coreano (ko) y ingles (en) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (adaptador PEFT, no fusionado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre NVIDIA Nemotron 3.5 Transcribe 30B-A4B, un modelo base multimodal de transcripcion de audio. El adaptador LoRA tiene rango 32 y se complementa con el `multi_modal_projector`, sumando 36,9 millones de parametros entrenables. Se carga mediante `PeftModel` en precision bf16 y no se fusiona con el modelo base, por lo que la ruta de inferencia requiere el adaptador y el modelo base por separado.

El entrenamiento utilizo los conjuntos AI Hub «회의 음성» (Meeting Speech, #132) y «한국어 음성» (Korean Speech, #123); los datos no se incluyen en el repositorio. La decodificacion es greedy (`do_sample=False`) con un prompt fijo que instruye transcripcion literal, con puntuacion y mayusculas. El mecanismo guarded-dg-v1 detiene la generacion cuando los ultimos 40 o mas tokens consisten en una unidad de 1 a 64 tokens repetida al menos 4 veces, y clasifica cada salida como `ok`, `empty` o `unverified`; en este ultimo caso devuelve texto vacio para revision humana. El post-procesado aplica `cleanup_generation_loops` de NVIDIA y elimina tokens especiales y etiquetas de hablante solo sobre salidas `ok`.

## Capacidades

- Transcripcion de audio coreano de un solo hablante a nivel de enunciado, con puntuacion y mayusculas.
- Transcripcion en ingles (evaluada sobre FLEURS en_us).
- Manejo de habla espontanea y conversacional, incluyendo muletillas y repeticiones (el prompt pide transcripcion literal).
- Deteccion de bucles de repeticion y marcado de salidas no verificadas mediante guarded-dg-v1.
- Procesamiento de segmentos de audio de hasta 45 segundos por llamada.
- No incluye diarizacion de hablantes, marcas de tiempo por palabra ni transcripcion en streaming.

## Casos de uso

- Transcripcion de reuniones corporativas en coreano: el modelo esta entrenado sobre el conjunto AI Hub de reunion y reduce el WER del modelo base del 28,08 % al 25,78 % en el conjunto de validacion, por lo que es adecuado para generar actas preliminares que despues revisa un humano.
- Subtitulado y documentacion de entrevistas: con segmentacion previa en cortes de hasta 45 s, permite transcribir audio espontaneo coreano con CER del 6,78 % en el conjunto de test, util para archivos de investigacion cualitativa.
- Atencion al cliente basada en voz: la transcripcion literal con puntuacion facilita el analisis posterior de llamadas, aunque requiere un paso externo de diarizacion si hay varios interlocutores.
- Pipelines de evaluacion de calidad ASR: el marcado `unverified` permite derivar automaticamente segmentos dudosos a revision humana, lo que encaja en flujos de control de calidad con intervencion manual.
- Transcripcion bilingue coreano-ingles: el soporte de ambos idiomas permite procesar contenido mixto, como clases o webinars con terminologia en ingles.
- Generacion de datos de entrenamiento: las transcripciones pueden alimentar corpus de texto coreano para ajuste de otros modelos, siempre que se respete la licencia OpenMDW 1.1.

## Benchmarks y rendimiento

Resultados medidos con el adaptador y guarded-dg-v1, comparados con el modelo base decodificado con el mismo pipeline:

| Conjunto (enunciados) | Rol | WER base | WER adaptador | CER base | CER adaptador | No verificados (base → adaptador) |
|---|---|---|---|---|---|---|
| dev_132: AI Hub #132 held-out (798) | seleccion de checkpoint | 28,08 % | 25,78 % | 11,14 % | 9,59 % | 0 → 2 |
| dev_gen: AI Hub #123 eval_clean (800) | seleccion de checkpoint | 24,47 % | 20,95 % | 10,32 % | 7,24 % | 0 → 0 |
| test_gen: AI Hub #123 eval_clean, disjunto (800) | solo reporte | 25,63 % | 21,29 % | 9,99 % | 6,78 % | 0 → 0 |

Puertas de regresion pre-registradas (la columna base se midio sin el guard, por lo que no es una comparacion en igualdad de condiciones):

| Conjunto (enunciados) | Metrica | Base (sin guard) | Adaptador (guarded-dg-v1) | Umbral | Supera |
|---|---|---|---|---|---|
| Zeroth-Korean test (457) | CER | 2,91 % | 3,28 % | ≤ 3,91 % | si |
| Zeroth-Korean test (457) | WER | 21,01 % | 18,99 % | ≤ 22,01 % | si |
| HiKE test, todos los niveles (1.121) | MER / PIER | 29,68 / 46,99 | 19,56 / 31,84 | ≤ 24,68 / ≤ 41,99 | si |

Los resultados de FLEURS en_us aparecen truncados en la informacion disponible; el autor indica que el ingles se mantiene dentro del limite pre-registrado, pero no se dispone de las cifras exactas.

## Requisitos de hardware

- VRAM: al menos 80 GB para el modelo base en bf16 mas el adaptador.
- GPU verificada: NVIDIA H200 NVL, con reproduccion exacta de las salidas. B200 no verificado.
- GPU consumer: no cabe en tarjetas consumer (RTX 4090, 3090, etc.) en la configuracion bf16 verificada.
- Despliegue: `transformers` en el commit `66f51e76efd8542232b8bdd40ade7d1edbaac46f`, `peft>=0.17`, `soundfile`, `librosa` y `accelerate`; se ejecuta con el script `infer_guarded.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Thaki-KSpeech-KO-30B-A4B-LoRA-v1 | 36,9 M entrenables (sobre base 30B-A4B) | 45 s por llamada | ko, en | OpenMDW 1.1 | Requiere guarded-dg-v1 |
| NVIDIA Nemotron 3.5 Transcribe 30B-A4B (base) | 30B (A4B) | no disponible | no disponible | OpenMDW 1.1 | Sin adaptador coreano; WER superior en los conjuntos evaluados |
| Alternativas ASR coreano de proposito general | no disponible | no disponible | ko | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El adaptador sin guarded-dg-v1 puede entrar en bucles de repeticion; el autor rechazo el checkpoint en esa configuracion. No se debe esperar que la inferencia solo con adaptador reproduzca los resultados.
- No incluye diarizacion de hablantes, marcas de tiempo por palabra ni streaming.
- Limite de 45 segundos por llamada; el audio largo debe segmentarse antes de invocar `transcribe`.
- Las salidas marcadas como `unverified` devuelven texto vacio y deben enviarse a revision humana; nunca usarse como evidencia.
- Las puertas de regresion comparan el adaptador con un baseline medido sin el guard, por lo que no constituyen una comparacion en igualdad de condiciones.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada.
- Licencia OpenMDW 1.1: conviene revisar sus terminos antes de uso comercial, ya que se trata de una licencia "other" con nombre propio.
- Solo se han verificado resultados en H200 NVL; el comportamiento en otras GPUs no esta confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-KSpeech-KO-30B-A4B-LoRA-v1
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Articulo tecnico (ingles): https://thakicloud.com/tech-blog/en/agentops/nemotron-transcribe-korean-lora/
- Articulo tecnico (coreano): https://thakicloud.com/tech-blog/ko/agentops/nemotron-transcribe-korean-lora/
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/Thaki-KSpeech-KO-30B-A4B-LoRA-v1/blob/main/MODEL_CARD.ko.md
