# ngovanphuoc2006/simulst-envi-12e2d-ct2-int8

## Resumen

`simulst-envi-12e2d-ct2-int8` es un modelo de traducción simultánea inglés-vietnamita desarrollado por el usuario ngovanphuoc2006 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un estudiante compacto de arquitectura transformer asimétrica tipo M2M100 (12 capas de encoder y 2 de decoder, 896 de dimensión y 14 cabezas de atención) con aproximadamente 181 millones de parámetros, entrenado desde inicialización aleatoria mediante destilación de conocimiento a nivel de secuencia con conciencia de prefijo (PA-SeqKD) a partir de `google/translategemma-12b-it`.

El modelo está cuantizado en INT8 con CTranslate2 4.9.4 y ocupa 183,01 MB en disco (178,9 MB para `model.bin`), lo que lo hace apto para inferencia en CPU pura con 4 hilos a 48,1 tokens por segundo y para dispositivos edge de baja VRAM. Su relevancia radica en combinar traducción simultánea en streaming (con control de registro y memoria de pronombres, ProMem-Stream) con un coste computacional propio de un modelo de ~180M, algo poco habitual en el par EN-VI, donde la mayoría de alternativas de calidad son modelos de 500M a 12B.

Incluye innovaciones específicas para la dirección EN-VI: una etiqueta de control de registro/pronombres (`[REG:... | SPK:... | AUD:...]`) y una estrategia de espera basada en sintagmas nominales vietnamitas (VI-NP-Wait) que reduce la latencia de emisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer asimétrico pre-LN tipo M2M100 (12 capas encoder / 2 capas decoder, d_model=896, 14 cabezas, ffn=3584) |
| Parametros totales | ~181 M |
| Parametros activos | No es MoE (no aplica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (CTranslate2 4.9.4, M2M100Loader) |
| Idiomas soportados | Inglés (en) y vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (`model.bin`, tokenizer y ficheros de configuración) |

## Arquitectura y entrenamiento

La arquitectura es un transformer asimétrico tipo M2M100 con 12 capas en el encoder y solo 2 en el decoder, d_model de 896, 14 cabezas de atención y capa feed-forward de 3584. Esta asimetría 6:1 busca reducir el coste del decoder autoregresivo, que es el cuello de botella en traducción en streaming. El tokenizador es un BPE byte-level propio de 48.000 tokens con los tokens especiales `<s>`, `<pad>`, `</s>` y `<unk>`.

El entrenamiento combinó 606.970 pares EN-VI deduplicados procedentes de PhoST, IWSLT 2015 y PhoMT (500K), con eliminación estricta de solapamiento con el test por coincidencia exacta y por n-gramas de orden 8. Sobre esa base se generaron 25.000 pares monótonos y con prefijo mediante el profesor `google/translategemma-12b-it` (sobre-muestreados 4 veces hasta 100K) dentro del esquema PA-SeqKD. La fase de aumento con ruido de ASR (NoiseBridge-ST) elevó el conjunto a 681.970 filas, de las que 341.152 eran ruidosas simulando streaming y 340.818 limpias. El entrenamiento se realizó en una NVIDIA RTX PRO 6000 Blackwell de 96 GB de VRAM durante 6 épocas, más 2 épocas de reanudación para corregir la señal de fin de secuencia.

Las innovaciones técnicas declaradas por el autor incluyen la decodificación con sesgo de prefijo (`FastPrefix-CT2`, con `prefix_bias_beta=0.30`), que aporta una aceleración incremental de 1,49 veces, y el esquema VI-NP-Wait, una política de espera en streaming basada en sintagmas nominales del vietnamita. La decodificación es 2,88 veces más rápida que una línea base de igual número de parámetros con arquitectura 6E-6D. Todo el flujo de entrenamiento incluyó la etiqueta de control ProMem-Stream (`[REG:... | SPK:... | AUD:...]`), lo que debe tenerse en cuenta al evaluar variantes sin etiqueta.

## Capacidades

- Traducción directa inglés a vietnamita, tanto en modo offline sobre frase completa como en modo streaming (simultánea) con políticas de espera configurables.
- Traducción simultánea con control explícito de registro y pronombres mediante etiquetas `[REG:... | SPK:... | AUD:...]`, con cinco registros predefinidos (TED, WORK, MEETING, CASUAL, ACADEMIC).
- Procesamiento robusto de entrada ruidosa procedente de ASR, gracias al entrenamiento con 341.152 pares incrementados con ruido de reconocimiento de voz.
- Políticas de streaming integradas en el entrenamiento: VI-NP-Wait (espera por sintagma nominal) y ProMem-Stream (memoria de registro y pronombre a lo largo de la conversación).
- Inferencia en CPU pura con cuantización INT8 vía CTranslate2, sin necesidad de GPU.
- No dispone de visión, audio ni otras modalidades. No se documenta soporte de tool calling ni agentes.

## Casos de uso

- Subtitulado simultáneo en directo de charlas y conferencias: el modelo traduce fragmentos parciales emitidos por un motor ASR con una latencia media de 0,902 s (LAAL) y un P95 de 2,474 s en la configuración S4, lo que permite generar subtítulos en vietnamita con retraso menor de un segundo sobre 4 hilos de CPU.
- Traducción en tiempo real integrada en videollamadas y reuniones corporativas: la etiqueta `[REG:MEETING | SPK:tôi | AUD:anh/chị]` fija el par de pronombres de tratamiento, algo crítico en vietnamita, y reduce la tasa de flicker (cambios inconsistentes en traducciones parciales) hasta 0,759 en entorno de streaming.
- Atención al cliente y centros de contacto con idioma inglés entrante: el modelo se despliega en una CPU de 2 o más núcleos por instancia, gestiona diálogos cortos de servicio al cliente con el registro `[REG:WORK | SPK:em | AUD:anh/chị]` y evita costes de GPU frente a alternativas de 500M o más.
- Doblaje automático y transcripción bilingüe editorial: en modo offline, sobre los 1.976 enunciados de PhoST test, obtiene BLEU de 32,75 y chrF++ de 51,29 ejecutándose en CPU con 4 hilos, un coste asumible para procesar catálogos de vídeo sin infraestructura GPU.
- Despliegue en dispositivos edge y sistemas embebidos: los 183 MB de pesos INT8 y la ejecución con CTranslate2 permiten integrar traducción EN-VI en raspberry, mini-PCs o pasarelas de voz sin tarjeta gráfica.
- Investigación y ablación de políticas de streaming: el modelo está entrenado con las políticas VI-NP-Wait y ProMem-Stream, y el autor publica ablaciones comparativas con STACL Wait-5 y LocalAgreement-2, por lo que sirve como referencia reproducible para experimentos de latencia-calidad en traducción simultánea.
- Traducción presencial asistida en educación y administración: el registro `[REG:ACADEMIC | SPK:chúng tôi | AUD:quý vị]` sustituye la atención pronominal manual que normalmente hace inviable la traducción automática directa EN-VI en contextos formales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index del modelo (`verified: false`). Conjunto de evaluación: `vinai/PhoST` split `test` (1.976 frases) y subconjunto de 50 frases para las ablaciones en streaming.

| Metrica | Configuracion | Valor |
|---|---|---:|
| BLEU | Offline CT2 INT8, CPU 4 hilos (1.976 frases) | 32,75 |
| chrF++ | Offline CT2 INT8, CPU 4 hilos (1.976 frases) | 51,29 |
| BLEU | Streaming S4, VI-NP-Wait + ProMem, 50 frases | 32,34 |
| chrF++ | Streaming S4, VI-NP-Wait + ProMem, 50 frases | 53,04 |

Ablaciones de streaming publicadas en la model card (subconjunto de 50 frases, CTranslate2 INT8 en CPU):

| Tipo | Configuracion | BLEU | chrF++ | LAAL (s) | CA-LAAL (s) | P95 (s) | NE (flicker) | PCR (%) | RTF CPU |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline | S0: STACL Wait-5 sin ProMem | 15,81 | 33,44 | 1,975 | 2,940 | 5,055 | 2,586 | 70,59 | 1,082 |
| Baseline | LA-2: LocalAgreement-2 (IWSLT) | 16,03 | 33,67 | 2,283 | 3,206 | 4,973 | 1,978 | 77,78 | 1,047 |
| Propio | S2: VI-NP-Wait (h_max=3) | 16,48 | 34,40 | 1,946 | 2,560 | 4,725 | 1,573 | 73,68 | 0,752 |
| Propio (mejor CPU) | S4: VI-NP-Wait + ProMem-Stream | 32,34 | 53,04 | 0,902 | 1,476 | 2,474 | 0,759 | 85,00 | 0,799 |
| Propio | S5: LA-2 + VI-NP-Wait + ProMem | 30,20 | 50,62 | 1,129 | 2,119 | 3,444 | 1,070 | 88,89 | 1,242 |

Metricas adicionales declaradas para el modo offline sobre PhoST test: consistencia de pronombres (PCR) del 71,6 % y velocidad de 48,1 tok/s con 731,7 ms por frase en CPU de 4 hilos. El autor advierte de que las configuraciones S0, LA-2 y S2 se ejecutan sin la etiqueta ProMem-Stream con la que se entrenó el modelo, por lo que la diferencia de BLEU frente a S4 recoge ese desajuste de formato.

## Requisitos de hardware

- VRAM estimada: no disponible como tal porque el modelo está cuantizado para CPU. En pesos INT8 ocupa 178,9 MB (`model.bin`) con un repo total de 183,0 MB, por lo que requiere menos de 1 GB de memoria de sistema para cargarse y ejecutarse.
- GPU recomendadas: no se han documentado pruebas específicas en GPU. El autor indica como hardware objetivo CPU pura de 2 o más núcleos y dispositivos edge de baja VRAM. En GPU, al tratarse de CTranslate2, funcionaría en cualquier tarjeta con soporte de INT8, aunque sin cifras publicadas.
- Tamaño y encaje: cabe ampliamente en GPU de consumo mediante CTranslate2 y equivale en memoria a un modelo de menos de 200 MB, viable en Raspberry Pi y mini-PC.
- Opciones de despliegue: CTranslate2 (`ctranslate2.Translator` con `device="cpu"` y `compute_type="int8"`), que es la librería declarada. El autor no documenta integración con vLLM, llama.cpp, Ollama ni TGI. Existe una demo web en Vercel y una API desplegada en Azure Container Apps.
- Latencia y rendimiento: 48,1 tok/s y 731,7 ms por frase de media en CPU de 4 hilos en modo offline. En streaming S4, LAAL de 0,902 s, CA-LAAL de 1,476 s, P95 de 2,474 s y RTF de 0,799 (por debajo de 1 implica ejecución más rápida que tiempo real). La resolución de encoder de la serie 6E-6D con igual número de parámetros es 2,88 veces más lenta y `FastPrefix-CT2` aporta 1,49 veces de aceleración incremental.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado (PhoST test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `simulst-envi-12e2d-ct2-int8` | ~181 M | No disponible | BLEU 32,75 / chrF++ 51,29 (offline, INT8, CPU) | Apache 2.0 | Hugging Face, demo web, API en Azure |
| `google/translategemma-12b-it` (profesor) | ~12 B | No disponible | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada |
| `EnViT5` | No disponible | No disponible | No disponible; el autor indica evaluación externa pendiente | No disponible | No disponible |
| `NLLB-200-600M` | 600 M | 512 tokens (dato no confirmado en la información proporcionada) | No disponible; el autor indica evaluación externa pendiente | CC-BY-NC 4.0 (no confirmado en la información proporcionada) | No disponible |

Nota: la model card menciona explícitamente que la comparación con EnViT5 y NLLB-200-600M está planificada pero no ejecutada, por lo que no hay cifras publicadas.

## Limitaciones y advertencias

- Direccionalidad única: el modelo está entrenado y evaluado solo para inglés a vietnamita. No se documenta soporte para vietnamita a inglés ni para otros pares de idiomas.
- Dependencia de la etiqueta ProMem-Stream: el 100 % de los ejemplos de entrenamiento incluía la etiqueta `[REG:... | SPK:... | AUD:...]`. Usar el modelo sin esa etiqueta introduce un desajuste de formato que degrada notablemente el BLEU (de 32,34 en S4 a 15,81 en S0 en las ablaciones del autor). El autor prevé publicar un checkpoint con un 15 % de dropout de la etiqueta.
- Ausencia de benchmarks verificados: todos los valores del model-index están marcados como `verified: false`. Las cifras de streaming proceden de un subconjunto de 50 frases, no del conjunto completo de 1.976, por lo que la varianza es alta y la comparación directa con las cifras offline no es equivalente.
- Riesgo de alucinación en streaming: la traducción parcial con decodificación incremental puede producir fragmentos que se revisan después; las métricas de flicker (NE = 0,759 en S4) cuantifican este fenómeno. En dominios muy específicos (técnico, legal) no hay evaluación publicada.
- Exposición a ruido ASR: el modelo está entrenado con ruido simulado, lo que puede afectar a la calidad sobre entradas limpias en algunos dominios, aunque los benchmarks oficiales son sobre texto limpio.
- Licencia Apache 2.0: permite uso comercial, pero el modelo destila de `google/translategemma-12b-it`, cuyos términos no se recogen en la información proporcionada. Conviene revisar las condiciones del profesor antes de usos comerciales.
- Repositorio sin tracción pública: 0 descargas y 0 likes en el momento de la consulta, con actualización reciente. La ausencia de validación externa implica que las cifras deben tomarse con cautela hasta que se repliquen.
- Modelo orientado exclusivamente a texto: no maneja audio directamente, y debe acompañarse de un motor ASR (entrenado con ruido de ASR) para los casos de uso de voz en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/ngovanphuoc2006/simulst-envi-12e2d-ct2-int8
- Demo web: https://voice-realtime-blue.vercel.app
- API en Azure Container Apps (endpoint de salud): https://voice-realtime-api.blackriver-7a8eb9a3.koreacentral.azurecontainerapps.io/health
- Datasets citados: vinai/PhoST, thainq107/iwslt2015-en-vi, ura-hcmut/PhoMT
- Modelo profesor: `google/translategemma-12b-it` (referenciado en la model card; no se ha proporcionado URL directa)
