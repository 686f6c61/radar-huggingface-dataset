# sabiyarn/sabiyarn-abl-m5_s025

## Resumen

sabiyarn-abl-m5_s025 es un modelo de lenguaje de tipo GPT con 50.868.736 parámetros, entrenado por el autor sabiyarn como parte de un experimento de ablación sobre datos de entrenamiento en lengua africana. El modelo procesa de forma conjunta swahili (sw), yoruba (yo) y luganda (lg), y su propósito declarado es comparar de forma controlada el efecto de usar texto humano frente a texto traducido por traductores propios del autor. Se entrenó durante 1.000 millones de tokens, repartidos en 7.629 pasos de 131.072 tokens, con semilla 0 tanto para la inicialización como para el orden de los datos y la evaluación.

El modelo es relevante porque documenta de forma transparente la composición exacta del corpus por lengua y origen (humano frente a traducido), algo poco habitual, y publica métricas de bits por byte desglosadas por conjunto y por fuente. La arquitectura es un transformer causal de tipo GPT con tokenizador BPE a nivel de byte de 24.576 piezas entrenado sobre el texto humano de las tres lenguas. No se especifica la longitud de contexto en la model card.

Por su tamaño reducido (50,87 M de parámetros), el modelo no está pensado para producción generalista: sus propios resultados en benchmarks de comprensión (Belebele, AfriMMLU) están en torno al azar, y su valor principal es metodológico, como referencia reproducible de ablación. La licencia es "other" y el modelo arrastra condiciones derivadas de los términos de Gemma por el uso de traductores basados en Gemma para generar datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT (familias de transformers, no MoE) |
| Parametros totales | 50.868.736 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors/precisión original) |
| Idiomas soportados | sw (swahili), yo (yoruba), lg (luganda) |
| Licencia | other (sujeta a los Gemma Terms of Use; revisión legal pendiente) |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un GPT de 50.868.736 parámetros entrenado sobre 1.000 millones de tokens durante 7.629 pasos de 131.072 tokens por paso. El tokenizador es un BPE a nivel de byte de 24.576 piezas, entrenado exclusivamente sobre el texto humano de las tres lenguas. La semilla 0 se fijó para la inicialización, el orden de los datos y la evaluación.

La composición del corpus en la fase 2 (tokens) es la siguiente, separando texto traducido y texto humano:

| Idioma | Traducido | Humano |
|---|---|---|
| swh | 21.482.940 | 64.493.052 |
| yor | 36.076.268 | 108.228.804 |
| lug | 40.078.374 | 120.235.122 |

El texto humano proviene de FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400 y Wikipedia, cada uno bajo sus propios términos (los términos de MADLAD no estaban confirmados en la fecha de la model card). El corpus se descontaminó frente a FLORES+, Belebele, SIB-200, AfriXNLI, MasakhaNEWS, AfriMMLU, XNLI, XCOPA y XStoryCloze. El texto traducido se generó con traductores propios ajustados por el autor a partir de corpora en inglés (FineWeb, FineWeb-Edu, DCLM, C4, Wikipedia, Cosmopedia y colecciones de relatos); según la model card no se empleó traducción automática de terceros ni texto escrito por LLM.

## Capacidades

- Generación de texto autoregresiva en swahili, yoruba y luganda con un único modelo multilingüe.
- Clasificación y probabilización de secuencias, evaluada mediante bits por byte y precisión en tareas como SIB-200, MasakhaNEWS y AfriXNLI.
- Comprensión lectora de opción múltiple, evaluada en Belebele pero con resultados en torno al azar (0,220–0,249 frente a 0,25 de azar).
- Clasificación de noticias por tema en las tres lenguas: MasakhaNEWS alcanza 0,863 en swahili, 0,917 en yoruba y 0,937 en luganda, frente a 0,14/0,20/0,20 de azar.
- Afirmaciones/NLI básico (AfriXNLI) con 0,377–0,397 frente a 0,33 de azar.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, modo "thinking", visión ni audio.
- El contexto máximo no está declarado en la model card.

## Casos de uso

- Experimento reproducible de ablación de datos: reproducción del diseño `cpt_2026-11/translation_ablation/DESIGN.md` para cuantificar el impacto de sustituir texto humano por traducciones en lenguas africanas con recursos limitados.
- Evaluación de bits por byte por fuente: el desglose por fuente (FineWeb-2, GlotCC, HPLT 2, MADLAD-400, Wikipedia, FLORES+) permite a investigadores comparar la dificultad intrínseca de cada corpus y lengua.
- Clasificación de noticias en swahili, yoruba y luganda: con precisión de 0,863–0,937 en MasakhaNEWS, es útil como línea base para prototipos de etiquetado temático en lenguas con poca cobertura.
- Línea base de investigación en lenguas africanas: sirve como referencia de un modelo de 50,87 M para calibrar si una mejora posterior en datos o arquitectura aporta ganancia real.
- Pruebas de tokenización y fertibilidad: al disponer de un BPE de 24.576 piezas entrenado solo con texto humano de las tres lenguas, sirve para estudiar el comportamiento del tokenizador por lengua.
- Estudio de sesgo de corpus traducido: comparando el bits por byte en texto traducido (0,7954–1,0457 en test) frente al humano (1,1804–2,1245 en test), se puede analizar hasta qué punto el modelo "aprende" la distribución del traductor más que la de la lengua humana.

## Benchmarks y rendimiento

Bits por byte (menor es mejor):

| Conjunto | swh | yor | lug |
|---|---|---|---|
| Test humano retenido | 1,1804 | 1,3660 | 2,1245 |
| Dev humano retenido | 1,0580 | 1,2884 | 1,2954 |
| Test traducido retenido | 1,0435 | 0,7954 | 1,0457 |
| FLORES+ (dev+devtest) | 1,4200 | 1,8577 | 1,9022 |

Precisión en benchmarks (una sola semilla; el autor advierte que, con este tamaño, se espera rendimiento cercano al azar en la mayoría de tareas):

| Tarea | Precisión | Azar | n |
|---|---|---|---|
| belebele_swh | 0,246 | 0,25 | 900 |
| afrimmlu_swh | 0,236 | 0,25 | 500 |
| belebele_yor | 0,226 | 0,25 | 900 |
| afrimmlu_yor | 0,234 | 0,25 | 500 |
| belebele_lug | 0,249 | 0,25 | 900 |
| afrimmlu_lug | 0,220 | 0,25 | 500 |
| xcopa_swh | 0,510 | 0,50 | 500 |
| xstorycloze_swh | 0,561 | 0,50 | 1511 |
| sib200_swh | 0,819 | 0,14 | 204 |
| masakhanews_swh | 0,863 | 0,14 | 476 |
| afrixnli_swh | 0,397 | 0,33 | 600 |
| sib200_yor | 0,647 | 0,14 | 204 |
| masakhanews_yor | 0,917 | 0,20 | 411 |
| afrixnli_yor | 0,393 | 0,33 | 600 |
| sib200_lug | 0,647 | 0,14 | 204 |
| masakhanews_lug | 0,937 | 0,20 | 223 |
| afrixnli_lug | 0,377 | 0,33 | 600 |
| xnli_swh | 0,505 | 0,33 | 5010 |

Vistas adicionales de bits por byte por fuente:

| Vista | Bits por byte |
|---|---|
| FL_swh | 1,4200 |
| HT_swh_H/fineweb2 | 1,1810 |
| HT_swh_H/glotcc | 1,1907 |
| HT_swh_H/wikipedia | 1,1399 |
| FL_yor | 1,8577 |
| HT_yor_H/fineweb2 | 1,3345 |
| HT_yor_H/glotcc | 1,2969 |
| HT_yor_H/hplt2 | 1,4060 |
| HT_yor_H/madlad | 1,1509 |
| HT_yor_H/wikipedia | 1,5593 |
| FL_lug | 1,9022 |
| HT_lug_H/fineweb2 | 1,3031 |
| HT_lug_H/hplt2 | 2,4361 |
| HT_lug_H/madlad | 1,3367 |
| HT_lug_H/wikipedia | 1,2990 |

No se han publicado resultados de benchmarks en la información disponible más allá de los incluidos aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: con 50,87 M de parámetros, los pesos en fp32 ocupan aproximadamente 200 MB; en fp16/bf16 unos 100 MB; en cuantización de 8 bits unos 50 MB. Las métricas de memoria del runtime (KV cache, activaciones) dependerán de la longitud de contexto, que no está declarada.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer, incluidas RTX 3050/3060, GTX 1660 o incluso en CPU; no requiere A100 ni H100. GPUs de gama alta como RTX 4090 apenas se aprovecharían por el reducido tamaño.
- Cabe en GPU consumer: sí, en todas las actuales, y muy probablemente en CPU con latencias aceptables para su tamaño.
- Opciones de despliegue: al ser un GPT de transformers en safetensors con `library_name: pytorch`, es compatible con PyTorch/transformers; no se confirma en la model card el soporte en vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput estimados: no disponibles; no se publican datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| sabiyarn-abl-m5_s025 | 50.868.736 | no disponible | sw, yo, lg | other (Gemma Terms of Use) | Belebele ~0,22–0,25 (azar); MasakhaNEWS 0,86–0,94 |
| Modelo GPT-2 124M (referencia) | 124 M | 1.024 | inglés principalmente | MIT (según implementación) | no disponible en la información proporcionada |
| Modelos de la familia AfriBERTa / AfroLM (referencia) | no disponible | no disponible | lenguas africanas | no disponible | no disponible |

No se proporcionan en la información disponible tablas comparativas con modelos de misma tarea y tamaño; los modelos anteriores son referencias de contexto, no comparaciones publicadas en la model card. No se han publicado comparativas de benchmark con modelos similares en la información disponible.

## Limitaciones y advertencias

- Tamaño muy reducido: el propio autor advierte que un modelo de esta escala se espera cerca del azar en la mayoría de tareas; Belebele y AfriMMLU lo confirman (0,220–0,249 frente a 0,25).
- Entrenado con una única semilla (seed 0): los resultados no permiten estimar varianza ni significación estadística.
- Longitud de contexto no declarada: no puede garantizarse el comportamiento más allá de secuencias cortas.
- El modelo se entrenó con texto traducido por traductores propios derivados de Gemma; según el aviso legal, el modelo está sujeto a los Gemma Terms of Use y la revisión legal sobre su redistribución está pendiente.
- El conjunto de test humano en luganda está dominado por unos pocos hosts de HPLT: el autor advierte que se deben leer las filas por fuente (HT_lug_H/hplt2 con 2,4361) antes de generalizar sus métricas.
- Riesgo de alucinación: no se documenta explícitamente, pero es esperable en un modelo de 50 M y 1 B de tokens; no debe usarse para generación factual sin verificación.
- Licencia "other" con términos de MADLAD-400 no confirmados: existen incertidumbres sobre los datos de entrenamiento.
- Uso comercial: no hay autorización explícita en la model card; la revisión legal está pendiente, por lo que no se recomienda su uso en producción comercial sin aclaración del titular.
- No se documentan sesgos por idioma ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/sabiyarn/sabiyarn-abl-m5_s025
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Diseño del experimento (referenciado en la model card, sin URL pública): `cpt_2026-11/translation_ablation/DESIGN.md`
