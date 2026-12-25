# uabbas79/mutqin-phoneme

## Resumen
Mutqin (مُتقِن) es un modelo de reconocimiento fonemico del Coran para la recitacion Hafs 'an 'Asim, desarrollado por el usuario de Hugging Face uabbas79. Se trata de un fine-tune sobre facebook/wav2vec2-xls-r-1b (967 millones de parametros) con una cabeza CTC que transcribe la locucion a 43 simbolos fonemicos —incluidas vocales cortas, longitud vocalica y sukun— sin recibir el texto del aya como entrada.

El problema que resuelve es concreto: detectar errores de recitacion (tajweed) palabra a palabra. Dado el texto del aya, el sistema puede senalar la palabra recitada de forma distinta a cualquier lectura legal. El modelo se presenta como una release de investigacion (v0.8) que incorpora "flag relocation": una pequena cabeza sobre las capas medias de un modelo auxiliar reasigna la palabra marcada en grabaciones con un error detectado.

Es relevante en la interseccion de ASR fonemico especializado y evaluacion automatizada de recitacion religiosa, un nicho con pocos recursos abiertos bajo licencia Apache-2.0. El repositorio pesa 16,5 GB e incluye varios modelos auxiliares (phone/, phone_v422/, rvc_head/, add_h1c/) ademas del modelo principal.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (wav2vec2-xls-r-1b): 48 capas Transformer, anchura 1280, cabeza CTC con conv estrideada (20 ms -> 40 ms), GELU, LayerNorm, dropout 0.1 y lineal de 43 clases |
| Parametros totales | 967,47 M (encoder + cabeza CTC); el ecosistema incluye ademas phone_v422/ (w2v-BERT 2.0, 606 M), add_h1c/ (606 M) y una cabeza rvc_head/ de 6,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en fp32; no se documentan bucles de cuantizacion) |
| Idiomas soportados | ar (arabe coranico, Hafs 'an 'Asim) |
| Licencia | apache-2.0 (uabbas79/quran-phoneme-w2v-bert auxiliar bajo MIT) |
| Formato de pesos | safetensors (fp32, model.safetensors de 3,9 GB), pickle de transformers; acompanado de config.json, enc_ctc.py, inference.py, vocab.json y reloc_head.json |

## Arquitectura y entrenamiento
El modelo es un encoder Transformer profundo (48 capas, dimensión 1280) que parte de facebook/wav2vec2-xls-r-1b. Sobre la secuencia de features del encoder (frames de 20 ms) se aplica una convolución con stride que reduce a 40 ms, seguida de GELU, LayerNorm, dropout 0.1 y una capa lineal a 43 símbolos fonémicos definidos en vocab.json, con el token blank igual a [PAD] (índice 0). La entrada es audio mono a 16 kHz con la forma de onda cruda normalizada por fragmento (media cero, varianza unidad). Las vocales largas se representan como letra madd repetida. Los símbolos fonémicos coinciden con los de otro desarrollo del mismo autor (quran-phoneme-w2v-bert).

El entrenamiento se apoya en tres dataset de la comunidad: obadx/muaalem-annotated-v3, tarteel-ai/tlog y fawazahmed0/quran-audio. La versión v0.8 añade una cabeza CTC de 6,3 M de parámetros sobre las capas medias de phone_v422/ y un modelo logístico de 10 rasgos que reasigna la marca de error a otra palabra; no añade ni elimina marcas, de modo que las grabaciones señaladas son las mismas que en v0.6. El sistema completo enruta por banda de audio: aplica la ensemble de teléfono cuando log10(E>4 kHz / E 0.1–4 kHz) < -3,47, emitiendo una marca solo si ambos modelos consideran la palabra como probable error. No se documentan datos sobre RLHF, DPO ni número total de tokens de entrenamiento.

## Capacidades
- Reconocimiento de fonemas coránicos en grabaciones de recitación, con vocales cortas, longitud vocálica y sukun.
- Transcripción sin conocer el texto del aya (transcripción ciega).
- Detección de errores de tajweed sobre la recitación recibida, comparando con el texto esperado.
- Reasignación de marca ("flag relocation") hacia la palabra más probable como error en grabaciones con al menos una marca.
- Añadido de una marca de vocal o longitud vocálica faltante (vía add_h1c/) en grabaciones sin otras marcas.
- Enrutado y ensemble para audio de banda telefónica, con dos modelos en paralelo y un tercero en grabaciones sin marca.
- Reconocimiento de habla automático en árabe coránico (pipeline_tag: automatic-speech-recognition).
- No documenta tool calling, agentes, visión ni modo de pensamiento (thinking).

## Casos de uso
- Corrección automática de recitación de estudiantes: a partir de una grabación y del texto del aya, el sistema marca la palabra recitada de forma distinta y la reasigna si hay una lectura más probable como error.
- Plataformas de memorización (hifz) y seguimiento: el modelo puede evaluar sesiones repetidas de un recitador y generar feedback palabra a palabra, con la ventaja de que no necesita un reconocedor generalista de árabe.
- Auditoría y QA de grabaciones de produccion (recitación de "studio"): la ensemble con phone_v422/ permite validar recitaciones con un coste de falsos positivos medido (7,98 % en Tajweed Value sobre grupo de test).
- Transcripción fonética de corpus coránicos para investigación lingüística, obteniendo una anotación automática consistente con vocab.json de muaalem.
- Evaluación de recitación por telefonía o voz comprimida: el enrutado de banda y el ensemble están específicamente entrenados para grabaciones en banda telefónica, con accuracy medida en datasets de prueba.
- Detección de errores de vocal o longitud vocálica en recitaciones "limpias": add_h1c/ añade una marca en grabaciones donde los demás modelos no marcan nada.
- Desarrollo de modelos downstream: los ficheros phone_v422/ (w2v-BERT 2.0, 606 M) y enc_ctc.py / inference.py sirven como base para otros trabajos de fonética coránica.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (no verificados por terceros):

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| Quran Tajweed Benchmark, correct_t1p_test | Phoneme error rate (%) | 0,54 | No |

Datos adicionales de la model card (no presentes en el model-index):
- **Errores reales (test):** Tajweed Value 51,90 (v0.6: 48,71), phone 43,48 (41,70), unseen phone 41,42 (39,52); board score 79,13 (77,30), 72,65 (71,70), 71,68 (70,61). Falsos positivos sobre recitaciones correctas del test: sin cambios respecto a v0.6.
- **Errores plantados (desarrollo):** Tajweed Value +0,2; en la simulación de phone no vista, la marca se alejó del error plantado en 2 grabaciones más que se acercó, sobre 867.
- **Proxy de errores plantados (v0.6):** Tajweed Value +12,1 (IC 95 %: +10,9 a +13,3), pero sesgado a favor de v0.6 porque el modelo se entrenó con errores plantados de la misma forma.
- **Test de errores reales (QuranMB, v0.6):** Studio Tajweed Value 48,71 (v0.4.2: 48,78), phone 41,70 (41,39), unseen phone 39,52 (39,28); falsos positivos 7,98 % (7,75 %), phone 8,43 % (7,87 %), unseen phone 10,62 % (9,83 %).
- **PER (v0.4.2, phone_v422/):** studio test 0,54 % frente a 0,86 % de la versión previa; phone test 1,88 % frente a 4,73 %.
- **Test de teléfono (v0.4 sobre grabaciones simuladas por llamada):** board score 71,16 (v0.3 67,84; v4.2.2 69,41); falsos positivos 7,9 % (v0.3 16,4 %; v4.2.2 11,2 %). Simulación de phone no vista: board 70,33 (v0.3 63,59; v4.2.2 67,95).

No se han publicado en la información proporcionada resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo especializado en ASR fonémico.

## Requisitos de hardware
- VRAM estimada: el sistema completo son cuatro modelos que suman unos 12,6 GB en fp32; la model card indica una GPU con al menos 16 GB para grabaciones normales y más memoria para grabaciones largas.
- El modelo principal (967 M, 3,9 GB fp32) cabe en GPU consumer de gama alta con cuantización o fp16; la grafo de inferencia de transformers para CTC debe evaluarse por separado.
- GPUs recomendadas: A100 40 GB, H100 80 GB para el sistema completo con gradaciones largas; RTX 4090 (24 GB) es suficiente para el ensemble completo si el audio no es muy largo.
- Despliegue: inference.py y enc_ctc.py propios, transformers; no se mencionan vLLM, TGI, llama.cpp ni Ollama (no es un modelo de generación de texto y no dispone de pesos GGUF documentados).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El aviso "long recordings more" sugiere que la memoria crece con la duración del audio.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| mutqin-phoneme v0.8 (este) | 967 M (principal), ensemble ~2,6 B en total | no disponible | PER 0,54 % en correct_t1p_test; board 79,13 | Apache-2.0 |
| uabbas79/quran-phoneme-w2v-bert v4.2.2 | 606 M (w2v-BERT 2.0) | no disponible | PER 0,54 % (studio), 1,88 % (phone); board test 74,80 | MIT |
| facebook/wav2vec2-xls-r-1b (base) | 1,0 B | no disponible | ASR multilingüe genérico, sin fine-tune coránico | Apache-2.0 |
| obadx/muaalem-model-v3_2 | no disponible | no disponible | Referencia de vocab fonémico (43 símbolos) | no disponible |

Nota: el autor no publica comparativas contra otras herramientas de tajweed automático; las cifras de quran-phoneme-w2v-bert provienen de la misma model card y se citan como contexto, no como evaluación independiente.

## Limitaciones y advertencias
- Estado "research release": los números de test se eligieron tras comparar variantes en las mismas grabaciones (post-hoc), por lo que su evidencia es más débil que una lectura de primera mano.
- Los falsos positivos son apreciables: 7,98 % en Tajweed Value, 8,43 % en phone y 10,62 % en phone no vista sobre grabaciones correctas del test; el sistema puede marcar como error recitaciones correctas.
- La reasignación de marca ("flag relocation") es aproximada: sobre 867 grabaciones con error plantado, se alejó del error en 2 más de las que se acercó.
- Las métricas están en el dominio de Hafs 'an 'Asim; no hay evidencia de que el modelo Generalice a otras riwayat, dialectos o recitación libre fuera de Corán.
- El texto del aya se requiere para dar el veredicto por palabra; el modelo no produce por sí solo la comparación contra el texto.
- Consumo de memoria alto (12,6 GB en fp32, GPU de 16 GB o más) y tamaño de repo de 16,5 GB, lo que dificulta el despliegue en entornos embebidos.
- La ruta de banda telefónica (`log10(E>4 kHz / E 0.1–4 kHz) < -3.47`) depende de una constante fijada a mano; grabaciones con filtros o ecualizaciones diferentes pueden caer en el modelo incorrecto.
- La licencia Apache-2.0 permite uso comercial con atribución; el modelo auxiliar w2v-BERT 2.0 está bajo MIT, lo que exige mantener avisos de copyright.

## Enlaces
- Hugging Face: https://huggingface.co/uabbas79/mutqin-phoneme
- Modelo auxiliar: https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-1b
- Vocab de referencia: https://huggingface.co/obadx/muaalem-model-v3_2
- Datasets citados: obadx/muaalem-annotated-v3, tarteel-ai/tlog, fawazahmed0/quran-audio (Hugging Face)
- Benchmark de referencia: https://huggingface.co/Quran-Lab/quran-tajweed-benchmark (dataset de tajweed, tipo no confirmado)
- No se han proporcionado enlaces a paper, blog ni demo; no disponibles.
