# palmaunai/fabra-stt-ca-conformer-transducer-large-v1

## Resumen
FABRA STT v1 es un modelo de reconocimiento automatico del habla (ASR) en catalan desarrollado por Unai Palma (palmaunai) y publicado en Hugging Face bajo el identificador `palmaunai/fabra-stt-ca-conformer-transducer-large-v1`. Se trata de un ajuste fino (fine-tuning) del modelo `projecte-aina/stt_ca-es_conformer_transducer_large`, de arquitectura Conformer-Transducer (RNNT) con aproximadamente 120 millones de parametros, pensado para ofrecer transcripcion de audio en catalan con un WER muy bajo tanto en conjuntos estandar como en dominios institucionales.

La relevancia del modelo radica en que mejora el WER del modelo base en todos los conjuntos catalanes evaluados: Common Voice catalan (2,29 % frente a 2,59 %), FLEURS ca (3,32 % frente a 3,57 %), Parlament de Catalunya y Corts Valencianes. Ademas, introduce una penalizacion del token blank (delta = 1,0) que reduce eliminaciones y evita que el modelo emita palabras inventadas en silencios o ruido. Su tamano compacto permite ejecucion en CPU y alta velocidad en GPU, lo que lo hace apto para despliegues en produccion con costes moderados.

El modelo se distribuye con licencia CC BY 4.0, esta orientado exclusivamente al catalan (aunque conserva cierta capacidad residual en castellano del modelo base) y esta en evaluacion en el Catalan ASR Arena del BSC. La informacion disponible no detalla la longitud de contexto, los tipos de cuantizacion ni el formato GGUF, por lo que estos campos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-Transducer (RNNT), segun model card (NeMo) |
| Parametros totales | ~120 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clips de hasta 30 s en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Catalan (ca); capacidad residual en castellano heredada del modelo base |
| Licencia | CC BY 4.0 |
| Formato de pesos | Formato nativo NeMo (`.nemo`); no se menciona GGUF ni safetensors |

## Arquitectura y entrenamiento
Se trata de un modelo Conformer-Transducer (RNNT) implementado con NVIDIA NeMo, derivado del modelo base `projecte-aina/stt_ca-es_conformer_transducer_large` (revision `1443963569fb64b5f24b758a6106b9279f9d4aed`). Comparte arquitectura y tokenizador con el modelo base; unicamente cambian los pesos. El modelo fue entrenado (ajustado) con aproximadamente 53,5 horas de audio: Common Voice catalan (CC0), equilibrado por variante dialectal (central, balear, valenciano, noroccidental, septentrional), y FLEURS ca train (CC BY 4.0). Se empleo audio original, sin datos sinteticos.

La receta de afinamiento consistio en AdamW con learning rate 2e-5 y planificador coseno, BatchNorm congelado, clips de hasta 30 segundos, entrenamiento sobre 2 x T4 y promedio (checkpoint averaging) de los 5 ultimos checkpoints. Como innovacion destacable, se aplica una penalizacion implicita del token blank: al sesgo (bias) del blank en la capa final del joint se le resta 1,0. Este es un cambio de pesos, no de arquitectura, y equivale a una blank penalty en la decodificacion, reduciendo las eliminaciones (deletions) sin modificar el entrenamiento posterior. El autor lo declara explicitamente para que terceros puedan interpretar correctamente las evaluaciones.

## Capacidades
- Reconocimiento automatico del habla (ASR) en catalan sobre audio mono a 16 kHz.
- Transcripcion de audio de hasta 30 segundos por clip; genera texto en minusculas y sin puntuacion (igual que el modelo base).
- Penalizacion de blank integrada que evita la generacion de palabras inventadas en silencios o ruido (−50 a −30 dBFS), con 0 palabras inventadas reportadas por el autor.
- Capacidad residual de transcripcion en castellano heredada del modelo base (WER 4,09 % en Common Voice es y 3,92 % en FLEURS es_419, segun medidas propias no oficiales).
- No incluye soporte nativo de streaming; para aplicaciones en tiempo real debe segmentarse el audio manualmente.
- No soporta tool calling, function calling ni agentes: es un modelo puramente ASR.

## Casos de uso
- Transcripcion de reuniones y actas institucionales: el modelo logra un WER del 11,80 % en el Parlament de Catalunya (dev, clean), lo que lo hace adecuado para transcripcion de sesiones parlamentarias con revision humana posterior.
- Subtitulado y accesibilidad: generar transcripciones de audio en catalan para produccion audiovisual, con las limitaciones de puntuacion (el modelo no genera signos), que habria que posprocesar.
- Atencion al cliente en catalan: transcripcion de llamadas o mensajes de voz para analitica y busqueda de texto, aprovechando el bajo WER en Common Voice catalan (2,29 %) y la ejecucion en CPU.
- Evaluacion de calidad del servicio en centralitas: procesamiento por lotes de llamadas grabadas para extraer temas recurrentes y automatizar reportes.
- Investigacion linguistica y dialectologia: el modelo esta equilibrado por variante dialectal y puede emplearse en corpus como CV y FLEURS; tambien se observa cierta tendencia a normalizar formas dialectales hacia el estandar central.
- Prototipado y educcion en entornos educativos: al ser de ~120 M de parametros y ejecutarse en CPU, permite experimentar con ASR en catalan sin GPU de altas prestaciones.
- Subtitulacion de contenidos en patrimonio y archivos audiovisuales (Corts Valencianes, RTVV, etc.): WER de 5,54 % en clips cortos de Corts Valencianes.

## Benchmarks y rendimiento

Datos declarados por el autor (medidas propias, no oficiales; replicacion de la metodologia del Catalan ASR Arena del BSC). El autor indica que los resultados oficiales estan pendientes de publicacion en el Arena.

| Conjunto | Modelo base AINA | FABRA STT v1 | Cambio |
|---|---|---|---|
| Common Voice catalan, test por acentos (WER %) | 2,59 | 2,29 | −12 % |
| FLEURS ca, test (WER %) | 3,57 | 3,32 | −7 % |
| Parlament de Catalunya (dev, clean) WER % | 12,27 | 11,80 | −4 % |
| Parlament de Catalunya (dev, dificil) WER % | 14,50 | 13,33 | −8 % |
| Corts Valencianes (dev, clips cortos) WER % | 6,02 | 5,54 | −8 % |
| Palabras inventadas en silencio o ruido (−50 a −30 dBFS) | — | 0 | — |

Medidas adicionales del autor (no oficiales): Common Voice 17.0 espanol (3.000 clips de test): 4,09 % FABRA frente a 3,93 % AINA; FLEURS es_419: 3,92 % FABRA frente a 5,83 % AINA. En fragmentos de 15 s cortados a mitad de frase: WER 12,55 (FABRA) frente a 12,49 (AINA). En un dev propio con hablantes no vistos: WER 2,18 (AINA) frente a 1,72 (FABRA).

## Requisitos de hardware
- VRAM estimada para inferencia con ~120 M de parametros: no disponible con cifras exactas, aunque el propio model card destaca que es "prou petit per funcionar en CPU i molt ràpid en GPU".
- GPU recomendadas: no disponibles datos especificos; el modelo fue entrenado con 2 x T4, lo que sugiere que funciona bien en GPU de gama media.
- Cabe en GPU de consumo: no se proporciona una lista de tarjetas verificada, pero por tamano (~120 M de parametros, repo de 0,5 GB) cabe previsiblemente en cualquier GPU de consumo con al menos 2-4 GB de VRAM. No obstante, no hay datos oficiales que lo confirmen.
- Opciones de despliegue: NeMo (`nemo.collections.asr.models.EncDecRNNTBPEModel.restore_from`) y Hugging Face Hub (`hf_hub_download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se proporciona formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FABRA STT v1 (palmaunai) | ~120 M | No disponible (clips 30 s) | Catalan (residual es) | CC BY 4.0 | HF |
| projecte-aina/stt_ca-es_conformer_transducer_large | No disponible | No disponible | Catalan y espanol | CC BY 4.0 | HF |
| Otros ASR catalanes (p. ej. modelos Whisper en catalan) | No disponible | No disponible | Catalan | No disponible | No disponible en la informacion proporcionada |

La comparacion mas directa es con el modelo base `projecte-aina/stt_ca-es_conformer_transducer_large`: FABRA v1 reduce el WER entre un 4 % y un 12 % en los conjuntos catalanes evaluados, aunque en espanol el modelo base mantiene una ventaja ligera en Common Voice es (3,93 % frente a 4,09 %). No hay informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgo dialectal: el modelo puede normalizar formas dialectales hacia el estandar central; en valenciano y otras variantes, ciertos rasgos pueden perderse o traducirse a la forma estandar.
- Riesgo de alucinacion bajo: se declara 0 palabras inventadas en silencio o ruido (entre −50 y −30 dBFS), pero no hay garantias fuera de ese rango ni en audio real con habla superpuesta.
- Castellano residual: aunque orientado al catalan, en frases cortas puede transcribir palabras castellanas como catalanas; el rendimiento en espanol (4,09 % CV es) es ligeramente peor que el modelo base AINA (3,93 %).
- Datos de entrenamiento y transparencia: aunque no se usaron clips ni frases de test para entrenar, si se usaron otros clips de Common Voice de hablantes que tambien aparecen en el test del Arena; por tanto, el resultado en Common Voice puede estar ligeramente favorecido. En un dev propio con hablantes no vistos, la mejora se mantiene (2,18 → 1,72 WER).
- Convenciones de transcripcion: los numeros se escriben en letras con guion ("noranta-cinc"), segun convenciones FLEURS/CV; otras convenciones pueden contar como error.
- Fragmentos truncados: en audio cortado a mitad de frase (15 s), el rendimiento es equivalente al modelo base (WER 12,55 frente a 12,49).
- No soporta streaming: para aplicaciones en tiempo real hay que segmentar el audio manualmente.
- Licencia: CC BY 4.0 permite uso comercial con atribucion, pero exige citar este modelo y el modelo base `projecte-aina/stt_ca-es_conformer_transducer_large` (CC BY 4.0), ademas de reconocer Mozilla Common Voice (CC0) y Google FLEURS (CC BY 4.0).
- Resultados no oficiales: los WER publicados son mediciones propias del autor y no estan verificados por el Arena; el model-index los marca como `verified: false`. Los resultados oficiales estan pendientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/palmaunai/fabra-stt-ca-conformer-transducer-large-v1
- Modelo base (Projecte AINA / BSC): https://huggingface.co/projecte-aina/stt_ca-es_conformer_transducer_large
- Catalan ASR Arena (BSC-LT): https://huggingface.co/spaces/BSC-LT/CATALAN-ASR-ARENA
- Mozilla Common Voice: https://commonvoice.mozilla.org
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
