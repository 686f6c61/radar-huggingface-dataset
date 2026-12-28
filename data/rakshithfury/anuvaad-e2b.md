# RakshithFury/Anuvaad-e2b

## Resumen
Anuvaad E2B es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-E2B-it orientado a traduccion de ingles a las 22 lenguas indic oficiales de la India. Lo publica el usuario independiente RakshithFury el 25 de diciembre de 2026 y se distribuye bajo licencia Apache 2.0 en formato safetensors para la libreria transformers.

El autor parte del texto base de Gemma 4 E2B IT y aplica un LoRA en BF16 sobre 344.000 pares de frases extraidos del dataset ai4bharat/BPCC. Tras el entrenamiento elimina las torres de vision y audio heredadas del modelo base, de modo que el resultado es un modelo solo de texto, mas ligero que otros ajustes comparables del ecosistema indic (Vaani T2T de ARTPARK-IISc, Sarvam Translate).

Su relevancia radica en el coste declarado: unos 55 dolares de computo en modal (una H100 y posteriormente una H200) con el motor de entrenamiento Surogate. El autor reporta un macro chrF++ de 50,30 en FLORES+ frente a 50,81 de Vaani y 53,80 de Sarvam Translate, medido sobre 1.495 ejemplos en seis lenguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma4_text), solo texto; torres de vision y audio eliminadas tras el fine-tune |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento uso secuencias de 1.024 tokens; la generacion de ejemplo fija max_new_tokens=1024) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el modelo base admite cuantizacion pero no se documenta para este repo) |
| Idiomas soportados | 22: en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mr, mni, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | Apache 2.0 (los subconjuntos de BPCC mantienen su propia atribucion y licencia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se construye sobre google/gemma-4-E2B-it (linea Gemma 4, familia indicada como gemma4_text en los tags). El ajuste se realizo con LoRA en BF16 sobre el backbone de texto, con vision desactivada: rank 16, alpha 32, dropout 0, aplicado a q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se uso optimizador 8-bit AdamW, learning rate inicial 2e-4 con schedule lineal y 15% de warmup, weight decay 0 y gradient clipping 1.0. Batch efectivo de 8 en una GPU (batch 1 x acumulacion 8), longitud de secuencia 1.024 y semilla 1234.

El autor declara una fase de continuacion con schedule lineal extendido, reescalado para preservar aproximadamente 4,278075e-5 en el paso 22.500, tambien con 15% de warmup. El entrenamiento se ejecuto en H100 y luego H200 con el motor C++ Surogate, sobre 344.000 ejemplos cubriendo las 22 lenguas oficiales constitucionales de la India extraidos de ai4bharat/BPCC; no se menciona RLHF ni DPO. La seleccion del punto de control se hizo mediante chrF++ sobre el conjunto elegido con una semilla especifica. Tras el ajuste se retiraron las torres de vision y audio del modelo base.

## Capacidades
- Traduccion de frases de ingles a 22 lenguas indic (assamese, bengali, bodo, dogri, gujarati, hindi, kannada, kashmiri, konkani, maithili, malayalam, marathi, manipuri, nepalí, oriya, punyabí, sanscrito, sánthali, sindhi, tamil, telugu y urdu).
- Generacion de texto conversacional con plantilla de chat (apply_chat_template) y modo de razonamiento desactivable mediante enable_thinking=False.
- Instrucciones de traduccion en prompt en lenguaje natural ("Translate the following text from English to Hindi").
- Generacion greedy reproducible (do_sample=False, num_beams=1) con parada por token EOS.
- No dispone de capacidades de vision ni audio: las torres correspondientes fueron eliminadas.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues adicionales a la traduccion (p. ej. generacion de codigo, matematicas): no documentadas en la informacion disponible.

## Casos de uso
- Traduccion automatica de contenido editorial en ingles hacia alguna de las 22 lenguas indic: el modelo traduce frases con un prompt explicito y decodificacion greedy, y su chrF++ de 46,97 a 54,01 en las seis lenguas evaluadas lo hace adecuado para borradores que despues revisa un hablante nativo.
- Localizacion de titulares y articulos de Wikinews/Wikivoyage/Wikibooks: la evaluacion se hizo sobre ese dominio, por lo que el modelo encaja en catálogos de edicion comunitaria con revision humana.
- Preprocesado multilingue en pipelines de datos: traduccion de ingles a indic como paso previo a clasificacion, indexacion o analisis de sentimiento, aprovechando que el modelo es solo de texto y pesa menos que los fine-tunes multimodales comparables.
- Atencion al cliente en lenguas indic: generar respuestas o avisos traducidos desde un texto en ingles con generacion determinista (do_sample=False) para evitar variabilidad en mensajes repetitivos.
- Generacion de subtitulos o descripciones breves en aplicaciones educativas con bajo presupuesto: el modelo fue entrenado con ~55 dolares de computo y sustituye a alternativas de mayor coste en tareas de frase corta.
- Investigacion en traduccion indic de bajo presupuesto: sirve como referencia reproducible (semilla 1234, hiperparametros publicados, conjunto de evaluacion con SHA-256 fijado) para comparar tecnicas de fine-tuning LoRA en lenguas de bajos recursos.

## Benchmarks y rendimiento
Evaluacion chrF++ (SacreBLEU, word_order=2) sobre 1.495 ejemplos completados de FLORES+ development, traduciendo de ingles a la lengua destino, decodificacion greedy y limite de 1.024 tokens nuevos:

| Lengua destino | N | Anuvaad BF16 | Source FP32 extendido | Vaani T2T | Sarvam Translate |
|---|---:|---:|---:|---:|---:|
| Hindi | 250 | 54,01 | 53,85 | 54,33 | 55,62 |
| Kannada | 250 | 46,97 | 46,98 | 48,50 | 51,23 |
| Tamil | 248 | 50,80 | 50,56 | 51,66 | 54,31 |
| Telugu | 250 | 50,59 | 50,59 | 52,12 | 54,35 |
| Malayalam | 249 | 48,67 | 48,78 | 48,83 | 52,62 |
| Gujarati | 248 | 50,74 | 50,60 | 49,44 | 54,67 |
| **Macro** | **1.495** | **50,30** | **50,23** | **50,81** | **53,80** |

El autor indica que el conjunto congelado tiene SHA-256 d1617f1a231464cc99f878a1593d2cb4ae48192c2433a2e6a4f19c9ba74680e4 y se derivo de 250 ejemplos por lengua repartidos entre Wikinews (84), Wikivoyage (83) y Wikibooks (83). Van por delante en tres lenguas (hindi, kannada, tamil, telugu y malayo, con Gujarati como excepcion) respecto a Vaani y en ninguna respecto a Sarvam.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repo ocupa 9,3 GB y los pesos se publican en BF16, pero el recuento de parametros no esta verificado y no se documenta cuantizacion para este repo.
- GPU recomendadas: el autor realizo entrenamiento en H100 y H200 en modal; no se especifican requisitos de inferencia.
- GPU de consumo: el autor uso una RTX 5070 Ti para pruebas locales pero no reporta datos de inferencia; no disponible.
- Opciones de despliegue: transformers con AutoModelForCausalLM y AutoTokenizer; el tag endpoints_compatible indica compatibilidad con Inference Endpoints de Hugging Face.
- El ejemplo de uso precisa attn_implementation="eager" y dtype=torch.bfloat16, con device_map="auto".
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Anuvaad E2B | google/gemma-4-E2B-it | no disponible | no disponible | chrF++ macro 50,30 (6 lenguas) | Apache 2.0 | Hugging Face (RakshithFury/Anuvaad-e2b) |
| Vaani T2T | Gemma 4 E2B multimodal | no disponible | no disponible | chrF++ macro 50,81 | no disponible | Hugging Face (ARTPARK-IISc/gemma4-e2b-vaani-t2t) |
| Sarvam Translate | no disponible | no disponible | no disponible | chrF++ macro 53,80 | no disponible | Hugging Face (sarvamai/sarvam-translate) |

La ventaja diferencial de Anuvaad es ser solo texto (sin torres de vision y audio) y publicar su licencia Apache 2.0 junto con los hiperparametros de entrenamiento; en calidad reportada se situa por detras de Sarvam Translate en las seis lenguas y ligeramente por debajo de Vaani en la media macro.

## Limitaciones y advertencias
- Es un fine-tune de traduccion de frases: no garantiza consistencia a nivel de documento ni la preservacion completa de nombres, cifras, significado o formato.
- La evaluacion cubre solo seis lenguas (hindi, kannada, tamil, telugu, malayo y gujarati); el rendimiento en las otras 16, en direcciones distintas de ingles destino o en dominios fuera de FLORES+ no esta verificado.
- Los datos y las salidas se filtraron de forma automatica, no por revisores bilingües exhaustivos; no se puede descartar solapamiento semantico con los benchmarks.
- Riesgo de alucinacion y de generaciones incompletas: el script de ejemplo comprueba el token EOS y lanza error si se alcanza el limite de tokens.
- No usar como unica fuente en decisiones medicas, legales, financieras o de seguridad critica; revisar con un hablante fluente.
- El modelo deriva de Gemma 4 publicado bajo Apache 2.0, pero los subconjuntos de BPCC tienen su propia atribucion y requisitos de licencia que deben consultarse.
- Se eliminaron las torres de vision y audio: no soporta entradas multimodales aunque el modelo base si lo hiciera.
- Longitud de contexto no documentada; el entrenamiento uso 1.024 tokens y la generacion de referencia limita a 1.024 tokens nuevos, por lo que textos largos pueden verse truncados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RakshithFury/Anuvaad-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset BPCC: https://huggingface.co/datasets/ai4bharat/BPCC
- Motor de entrenamiento Surogate: https://github.com/invergent-ai/surogate
- Comparativa Vaani T2T: https://huggingface.co/ARTPARK-IISc/gemma4-e2b-vaani-t2t
- Comparativa Sarvam Translate: https://huggingface.co/sarvamai/sarvam-translate
