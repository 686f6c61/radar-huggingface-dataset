# qnaug/Hojo-TTS-Light-V2-Vietnamese

## Resumen
Hojo-TTS-Light-V2-Vietnamese es un ajuste fino en vietnamita de HojoAI/Hojo-TTS-Light-V2, un modelo de sintesis de voz (text-to-speech) pequeno con clonacion de voz zero-shot a 24 kHz. Lo publica el usuario qnaug sobre el modelo base de HojoAI, que solo cubria ingles y chino; este fine-tune anade lectura de vietnamita, vietnamita con palabras en ingles (code-switching) e ingles. La clonacion se hace copiando la voz de unos pocos segundos de audio de referencia sin necesitar su transcripcion.

El modelo emplea una arquitectura de flow matching con una cabeza de difusion destilada de pocos pasos (por defecto 4, con opcion de 2), y una variante "Tiny" de 98 MB publicada aparte. El repositorio ocupa 1,0 GB e incluye tanto los pesos en safetensors como dos motores de inferencia (`hojo_vi` y `hojo_rt`) y un reconocedor auxiliar de 33M parametros para filtrar lecturas fallidas.

Es relevante porque ofrece TTS vietnamita con clonacion de voz de calidad competitiva (WER medio de 1,15% sobre 249 frases del conjunto de evaluacion del Open TTS Leaderboard) con requisitos de hardware muy bajos: funciona en GPUs consumer y hasta en CPU mediante `hojo_rt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching con cabeza de difusion destilada (text-to-speech) |
| Parametros totales | No disponible; el repositorio ocupa 1,0 GB (existe variante Tiny de 98 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de referencia limitado a los primeros 8 segundos) |
| Tipos de cuantizacion | No disponibles; pesos en safetensors |
| Idiomas soportados | Vietnamita, vietnamita con palabras en ingles, ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un TTS de clonacion de voz zero-shot basado en flow matching, con una cabeza de difusion destilada que genera audio a 24 kHz en 4 pasos por defecto (2 pasos en modo rapido). La clonacion toma como referencia los primeros 8 segundos de un audio sin necesidad de transcripcion. El modelo base HojoAI/Hojo-TTS-Light-V2 cubria solo ingles y chino; este fine-tune extiende la cobertura a vietnamita y a vietnamita con palabras extranjeras.

Los datos de entrenamiento citados en la model card incluyen DongLaoAudio-Vi-5000h, DongLaoAudio-Vi-En-2000h, LSVSC, fpt_fosd, ViMedCSS y libritts_r. La card no detalla el numero de tokens, la composicion exacta del dataset ni si se uso RLHF o DPO. Como innovaciones del pipeline de inferencia destacan: normalizacion automatica de numeros, fechas y unidades a texto hablado; hasta 9 lecturas por frase en frases cortas (<= 8 palabras) o con palabras extranjeras, filtradas mediante un reconocedor de 33M parametros (`cuda/listener.safetensors`) y el propio speaker encoder; reintentos con nuevo ruido cuando una lectura no termina de forma adecuada (reduccion del 21% al 5,5% en pares bloqueados sobre 16 pruebas); y un segundo motor (`hojo_rt`) escrito especificamente para estos pesos.

## Capacidades
- Sintesis de voz en vietnamita, vietnamita con cambios de codigo a ingles e ingles.
- Clonacion de voz zero-shot a partir de unos segundos de audio de referencia, sin transcripcion.
- Normalizacion automatica de numeros, fechas y unidades de medida a texto hablado.
- Streaming de audio con latencia de 4 ms en NVIDIA L4 y 7 ms en T4 tras registrar la voz de referencia (motor `hojo_rt`).
- Generacion por lotes (batching) de muchas frases en una GPU y ejecucion en CPU.
- Voz sintetica por defecto incluida en el paquete para sintesis sin referencia.
- Mecanismos de control de calidad: multiple lectura por frase y reintentos automaticos.

## Casos de uso
- Audiolibros y narracion en vietnamita: el modelo lee textos largos en vietnamita con lectura natural de numeros, fechas y unidades, y permite clonar la voz de un narrador concreto con unos segundos de muestra.
- Asistentes de voz y atencion al cliente en vietnamita: con `hojo_rt` en modo streaming se puede integrar en pipelines de voz con latencia inicial de 4-7 ms, manteniendo la voz de marca registrada clonada.
- Contenido de video y locuciones con code-switching: admite frases vietnamitas con palabras en ingles, util para productos tecnicos, marcas y terminos no traducidos, con el manejo especial de frases con palabras extranjeras.
- Accesibilidad y lectura de pantalla: la sintesis en CPU y el bajo consumo de memoria (1360 MB en L4 con `hojo_rt`) permiten desplegar TTS en entornos con recursos limitados, incluidos dispositivos sin GPU.
- Localizacion de material formativo y e-learning: la lectura fiable de cifras, unidades y fechas (WER de 1,15% medio en el conjunto de evaluacion) es adecuada para cursos tecnicos y sanitarios.
- Prototipado rapido de productos TTS: el repositorio incluye dos motores (`hojo_vi` y `hojo_rt`) con API identica salvo el import, lo que permite pasar de prototipo a produccion sin reescribir codigo.

## Benchmarks y rendimiento
Resultados medidos por el autor con el codigo del Open TTS Leaderboard (ASR: Qwen3-ASR-1.7B; SIM: WavLM-Large + ECAPA-TDNN), clonacion de voz, en una NVIDIA L4, con los ajustes por defecto (3 o 9 lecturas por frase, se conserva una). No son resultados oficiales del leaderboard.

| Conjunto (vietnamita) | Frases | WER ↓ voz clonada | SIM ↑ voz clonada | WER ↓ voz incluida |
|---|---:|---:|---:|---:|
| MiniMax multilingual | 100 | 0,45% | 74,85 | 0,31% |
| ZTTS2-Eval Mini, clean | 149 | 1,84% | 78,14 | 2,03% |
| **Media** | 249 | **1,15%** | **76,50** | **1,17%** |

Rendimiento de los motores (160 frases, 32 por llamada, todas las lecturas incluidas):

| Hardware | `hojo_vi` | `hojo_rt` |
|---|---|---|
| NVIDIA L4 | 187,3 s, 1519 MB | 19,6 s, 1360 MB |
| NVIDIA T4 | 279,1 s, 2023 MB | 37,8 s, 1404 MB |

En 559 frases de desarrollo el WER fue 2,05% con `hojo_rt` y 1,99% con `hojo_vi` (diferencia dentro del error de medida: intervalo del 95% de -0,13 a +0,25 puntos). Con 32 frases por lote en L4, el modelo tarda un segundo de computo por cada 3,6 segundos de habla, incluidas todas las lecturas. La model card menciona tambien tablas de conjuntos de prueba propios con WER y SIM medios de tres semillas, pero los valores detallados no aparecen completos en la informacion proporcionada.

## Requisitos de hardware
- Con `hojo_rt`: 1360 MB de VRAM en NVIDIA L4 y 1404 MB en NVIDIA T4 para lotes de 32 frases.
- Con `hojo_vi`: 1519 MB en L4 y 2023 MB en T4, aproximadamente 10 veces mas lento que `hojo_rt` en los mismos lotes.
- Cabe en cualquier GPU consumer con al menos unos 2 GB de VRAM libres, asi como en CPUs (segun indica la documentacion de `hojo_rt`).
- GPUs recomendadas: NVIDIA L4 o T4 para despliegue en servidor; GPUs consumer para uso local.
- Opciones de despliegue: `hojo_vi` (basado en transformers 4.57.3, peft, lightning 2.6.6) y `hojo_rt` (motor propio con streaming, batching en una GPU y soporte de CPU). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia en streaming con `hojo_rt`: 4 ms hasta el primer sonido en L4 y 7 ms en T4 una vez registrada la voz de referencia.
- Rendimiento: un segundo de computo por 3,6 segundos de habla con 32 frases por lote en L4 (todas las lecturas).

## Comparativa con modelos similares
No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia interna, la model card alude a una columna "WER of the base model" en sus tablas de test sets propios, pero los valores no estan disponibles en el material suministrado. La variante Tiny (Hojo-TTS-Light-V2-Vietnamese-Tiny, 98 MB) es la unica alternativa comparable de la misma familia y no se aportan sus metricas.

## Limitaciones y advertencias
- Los resultados del leaderboard estan medidos por el autor y no son oficiales; los conjuntos de prueba propios se puntuaron tras varias rondas de iteracion y pueden estar parcialmente sobreajustados.
- El reconocedor auxiliar comete errores sobre grabaciones reales, especialmente con terminos medicos, por lo que las metricas pueden estar sesgadas.
- La voz de referencia se limita a los primeros 8 segundos de audio; no se aprovecha audio mas largo.
- Las frases de hasta 8 palabras y las frases vietnamitas con palabras extranjeras se leen entre 3 y 9 veces, con coste de computo, porque fallan con mas frecuencia; `readings=1` elimina este mecanismo y mejora la velocidad a costa de la calidad de los resultados publicados.
- Algunas lecturas pueden no terminar o resultar implausiblemente largas; el sistema reintenta hasta cuatro veces, pero el problema no esta eliminado del todo (5,5% de reintentos fallidos en las pruebas realizadas).
- Las referencias muy bajas en volumen (< -28 dBFS) se normalizan automaticamente a unos -20 dBFS, salvo que se desactive con `level_refs=False`.
- Faltan datos sobre sesgos linguisticos y sobre el comportamiento del modelo con dialectos vietnamitas no representados en los datasets de entrenamiento.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datasets de origen antes de redistribuir derivados.

## Enlaces
- Hugging Face: https://huggingface.co/qnaug/Hojo-TTS-Light-V2-Vietnamese
- Modelo base: https://huggingface.co/HojoAI/Hojo-TTS-Light-V2
- Variante Tiny: https://huggingface.co/qnaug/Hojo-TTS-Light-V2-Vietnamese-Tiny
- Open TTS Leaderboard: https://github.com/huggingface/open-tts-leaderboard
