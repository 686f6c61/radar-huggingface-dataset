# sabiyarn/sabiyarn-abl-m5_s100mix

## Resumen

`sabiyarn-abl-m5_s100mix` es un modelo de lenguaje tipo GPT de 50,87 millones de parámetros desarrollado por el usuario `sabiyarn` como parte de un experimento de ablación controlada sobre el uso de datos traducidos frente a texto humano en lenguas africanas. Cubre de forma conjunta swahili (sw), yoruba (yo) y luganda (lg) con un único modelo y tokenizador.

El entrenamiento consistió en 1.000 millones de tokens repartidos en 7.629 pasos de 131.072 tokens cada uno, con semilla fija (seed 0) para inicialización, orden de datos y evaluación. El propósito principal no es el despliegue en producción, sino comparar de forma reproducible el efecto de incorporar una proporción de texto traducido por traductores propios del autor (derivados de Gemma) frente a texto humano nativo.

Es relevante ahora porque documenta de forma transparente métricas de bits por byte y benchmarks de lenguas africanas de bajos recursos (Belebele, AfriMMLU, SIB-200, MasakhaNEWS, AfriXNLI, XNLI, XCOPA, XStoryCloze), un área con poca evidencia controlada sobre el impacto de datos sintéticos o traducidos. El repositorio se publicó el 30 de diciembre de 2026 y no registra descargas ni likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only), según la model card |
| Parámetros totales | 50.868.736 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en `safetensors`, sin variantes GGUF declaradas) |
| Idiomas soportados | sw (swahili), yo (yoruba), lg (luganda) |
| Licencia | other (sujeto a los Gemma Terms of Use; revisión legal pendiente según el autor) |
| Formato de pesos | safetensors (librería `pytorch`) |

Otros datos de la model card: tokenizador byte-level BPE de 24.576 piezas entrenado sobre el texto humano de las tres lenguas; tamaño del repositorio 0,1 GB; 1.000 millones de tokens de entrenamiento (7.629 pasos de 131.072 tokens); semilla 0.

## Arquitectura y entrenamiento

Se trata de un GPT de 50,87 M de parámetros con tokenizador byte-level BPE de 24.576 piezas, entrenado sobre las tres lenguas simultáneamente (sw, yo, lg). El presupuesto de cómputo en tokens es de 1.000 millones (7.629 pasos de 131.072 tokens), con semilla 0 fijada para inicialización, orden de datos y evaluación, lo que permite reproducibilidad del experimento de ablación.

Los datos humanos provienen de FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400 y Wikipedia (cada fuente bajo sus propios términos; los términos de MADLAD no estaban confirmados en el momento de la publicación). El conjunto se descontaminó frente a FLORES+, Belebele, SIB-200, AfriXNLI, MasakhaNEWS, AfriMMLU, XNLI, XCOPA y XStoryCloze. El texto traducido (presente solo en las ejecuciones con proporción de traducción mayor que cero) se generó con traductores propios afinados por el autor a partir de corpus en inglés (FineWeb, FineWeb-Edu, DCLM, C4, Wikipedia, Cosmopedia y colecciones de relatos); no se empleó traducción automática de terceros ni texto escrito por LLM. No se menciona en la información disponible el uso de RLHF ni de DPO.

## Capacidades

- Modelado autoregresivo de lenguaje en swahili, yoruba y luganda.
- Clasificación de secuencias y comprensión lectora de opción múltiple (evaluado en Belebele, AfriMMLU, SIB-200, MasakhaNEWS, AfriXNLI, XNLI).
- Razonamiento de sentido común y finalización de historias (evaluado en XCOPA y XStoryCloze).
- Inferencia de relación entre frases (AfriXNLI, XNLI).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multietapa: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo "thinking": no disponible.

## Casos de uso

- Investigación sobre datos traducidos frente a datos nativos: el modelo está diseñado explícitamente como un punto de comparación controlado (`m5_s100mix`) dentro de un experimento de ablación; se usaría para medir el efecto de la proporción de traducción sobre métricas de bits por byte y exactitud en tareas de sw, yo y lg.
- Reproducción de experimentos: con semilla 0 y diseño documentado (`cpt_2026-11/translation_ablation/DESIGN.md`), puede emplearse para replicar las curvas de pérdida y las métricas reportadas en este modelo base de 50 M.
- Línea base (baseline) de bajo cómputo para prototipos: su tamaño de 0,1 GB permite ejecutarlo en entornos con recursos limitados para validar tuberías de preprocesado, tokenización byte-level BPE de 24.576 piezas y evaluación en FLORES+, Belebele o SIB-200 antes de escalar a modelos mayores.
- Evaluación de tokenizadores de bajos recursos: el tokenizador se entrenó solo con texto humano de las tres lenguas, por lo que sirve para estudiar la cobertura de subpalabras en sw, yo y lg.
- Enseñanza y demostración de experimentos de ablación: útil como ejemplo pedagógico de un diseño experimental que fija semilla, orden de datos y presupuesto de tokens (1.000 M) para aislar una variable.
- Filtrado o puntuación de corpus por perplejidad (bits por byte): las métricas internas del modelo permiten puntuar documentos de las tres lenguas y ordearlos por probabilidad, aunque con la fiabilidad limitada de un modelo de 50 M parámetros.

## Benchmarks y rendimiento

Bits por byte (menor es mejor), según la model card:

| Conjunto | swh | yor | lug |
|---|---|---|---|
| Test humano reservado | 1,1587 | 1,3736 | 2,2439 |
| Dev humano reservado | 1,0346 | 1,3037 | 1,4296 |
| Test traducido reservado | 0,9810 | 0,7242 | 0,9682 |

Vistas adicionales de bits por byte (FLORES+ y test humano desglosado por fuente):

| Vista | Bits por byte |
|---|---|
| FL_swh | 1,3805 |
| HT_swh_H/fineweb2 | 1,1596 |
| HT_swh_H/glotcc | 1,1697 |
| HT_swh_H/wikipedia | 1,1001 |
| FL_yor | 1,8346 |
| HT_yor_H/fineweb2 | 1,3394 |
| HT_yor_H/glotcc | 1,3056 |
| HT_yor_H/hplt2 | 1,4131 |
| HT_yor_H/madlad | 1,1687 |
| HT_yor_H/wikipedia | 1,5423 |
| FL_lug | 1,9683 |
| HT_lug_H/fineweb2 | 1,3800 |
| HT_lug_H/hplt2 | 2,5527 |
| HT_lug_H/madlad | 1,4678 |
| HT_lug_H/wikipedia | 1,3907 |

Exactitud en benchmarks (una sola semilla; el autor indica que un modelo de este tamaño se espera cerca del azar en la mayoría):

| Tarea | Exactitud | Azar | n |
|---|---|---|---|
| belebele_swh | 0,241 | 0,25 | 900 |
| afrimmlu_swh | 0,254 | 0,25 | 500 |
| belebele_yor | 0,226 | 0,25 | 900 |
| afrimmlu_yor | 0,248 | 0,25 | 500 |
| belebele_lug | 0,268 | 0,25 | 900 |
| afrimmlu_lug | 0,218 | 0,25 | 500 |
| xcopa_swh | 0,504 | 0,50 | 500 |
| xstorycloze_swh | 0,563 | 0,50 | 1511 |
| sib200_swh | 0,799 | 0,14 | 204 |
| masakhanews_swh | 0,836 | 0,14 | 476 |
| afrixnli_swh | 0,418 | 0,33 | 600 |
| sib200_yor | 0,657 | 0,14 | 204 |
| masakhanews_yor | 0,917 | 0,20 | 411 |
| afrixnli_yor | 0,380 | 0,33 | 600 |
| sib200_lug | 0,662 | 0,14 | 204 |
| masakhanews_lug | 0,910 | 0,20 | 223 |
| afrixnli_lug | 0,417 | 0,33 | 600 |
| xnli_swh | 0,547 | 0,33 | 5010 |

No se proporcionan comparaciones numéricas frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 0,1 GB del repositorio; en FP32 (50,87 M de parámetros) rondarían los 0,2 GB, por lo que caben holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el autor no publica recomendaciones específicas.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4090 y similares, e incluso en CPU.
- Opciones de despliegue: la librería declarada es `pytorch`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos cuantizados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones ni se dispone en la información de modelos alternativos concretos de las mismas características (GPT de ~50 M parámetros multilingüe para sw, yo y lg entrenado en 1.000 M de tokens). Los modelos de referencia de lenguas africanas que suelen usarse en la evaluación (por ejemplo, los evaluados en AfriMMLU o Belebele) no aparecen listados en esta ficha, por lo que no se puede construir una tabla comparativa con datos verificados.

## Limitaciones y advertencias

- Escala reducida: 50,87 M de parámetros y 1.000 M de tokens; el propio autor advierte que la mayoría de las tareas de benchmarks quedan cerca del nivel del azar (por ejemplo, belebele_yor 0,226 frente a 0,25 de azar).
- Evaluación con una sola semilla: los resultados no incluyen intervalos de confianza ni repeticiones.
- Luganda con datos sesgados por fuente: la model card advierte que el test humano de luganda está dominado por unos pocos servidores de HPLT (bits por byte de 2,5527 en `HT_lug_H/hplt2` frente a 1,3800 en `HT_lug_H/fineweb2`), por lo que las métricas agregadas de luganda deben leerse por fuente.
- Riesgo de alucinación: elevado para un modelo de este tamaño; no se recomienda su uso generativo en producción sin supervisión.
- Cobertura lingüística restringida a sw, yo y lg; no hay datos sobre otras lenguas.
- Restricciones de licencia: licencia "other" y, según la model card, sujeta a los Gemma Terms of Use porque los traductores empleados derivan de Gemma. La revisión legal sobre la redistribución estaba pendiente y el repositorio se hizo público por instrucción del propietario; conviene validar los términos antes de cualquier uso comercial.
- Términos de las fuentes de datos: los términos de MADLAD-400 no estaban confirmados en el momento de la publicación.
- Sin información sobre longitud de contexto, por lo que no se pueden garantizar ventanas largas.
- Sin pesos cuantizados publicados ni integración documentada con servidores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sabiyarn/sabiyarn-abl-m5_s100mix
- Diseño del experimento (ruta citada en la model card, no verificada): `cpt_2026-11/translation_ablation/DESIGN.md`
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
