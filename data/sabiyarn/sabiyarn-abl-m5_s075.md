# sabiyarn/sabiyarn-abl-m5_s075

## Resumen

`m5_s075` es un modelo de lenguaje de tipo GPT con 50.868.736 parametros, desarrollado por el usuario `sabiyarn` y publicado en Hugging Face. Forma parte de un experimento de ablation disenado para comparar de forma controlada el efecto de entrenar con texto humano frente a texto traducido por traductores propios en tres idiomas africanos: suajili (sw), yoruba (yo) y luganda (lg).

El modelo se entreno durante 1.000 millones de tokens (7.629 pasos de 131.072 tokens) con una arquitectura transformer decoder-only y un tokenizador BPE a nivel de byte de 24.576 piezas, entrenado sobre el texto humano de los tres idiomas. La composicion de la etapa 2 mezcla texto traducido y texto humano en proporciones distintas por idioma (por ejemplo, 120,2 millones de tokens traducidos frente a 40,1 millones humanos en luganda), lo que lo convierte en una pieza de investigacion sobre calidad de datos multilingues mas que en un modelo de proposito general.

Su relevancia es metodologica: publica bits por byte en conjuntos de test humano y traducido, ademas de resultados en benchmarks africanos como Belebele, AfriMMLU, SIB-200, MasakhaNEWS o AfriXNLI, con un unico seed. Con 50,9 millones de parametros, el autor advierte de que la mayoria de las tareas de razonamiento quedan cerca del nivel de azar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only) |
| Parametros totales | 50.868.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | suajili (sw), yoruba (yo), luganda (lg) |
| Licencia | other (sujeta a los Gemma Terms of Use por derivacion de los traductores; revision legal pendiente) |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un GPT de 50,87 millones de parametros entrenado en una sola pasada de 1.000 millones de tokens, repartidos en 7.629 pasos de 131.072 tokens por paso. El tokenizador es un BPE a nivel de byte de 24.576 piezas entrenado exclusivamente sobre el texto humano de los tres idiomas objetivo. El seed 0 se empleo para inicializacion, orden de los datos y evaluacion.

La etapa 2 combina texto humano y texto traducido generado por traductores propios afinados a partir de corpus en ingles (FineWeb, FineWeb-Edu, DCLM, C4, Wikipedia, Cosmopedia y colecciones de relatos). No se uso traduccion automatica de terceros ni texto escrito por LLM. La composicion por idioma en tokens es: suajili 64.448.819 traducidos y 21.527.173 humanos; yoruba 108.228.804 traducidos y 36.076.268 humanos; luganda 120.235.122 traducidos y 40.078.374 humanos. El texto humano proviene de FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400 y Wikipedia, y se descontamino frente a FLORES+, Belebele, SIB-200, AfriXNLI, MasakhaNEWS, AfriMMLU, XNLI, XCOPA y XStoryCloze. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en suajili, yoruba y luganda.
- Modelado de lenguaje y evaluacion de perplejidad o bits por byte sobre corpus en los tres idiomas.
- Clasificacion y tareas de comprension de lectura de eleccion multiple (Belebele, AfriMMLU, SIB-200, AfriXNLI, XNLI).
- Razonamiento basico de sentido comun (XCOPA, XStoryCloze) con rendimiento ligeramente por encima del azar en suajili.
- Clasificacion de noticias por tema (MasakhaNEWS) con precision notablemente superior al azar en los tres idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Capacidades multilingues limitadas a los tres idiomas de entrenamiento; no hay datos sobre transferencia a otros idiomas.

## Casos de uso

- Investigacion sobre calidad de datos multilingues: el modelo sirve como punto de comparacion controlado entre texto humano y traducido, permitiendo medir el impacto de la proporcion de datos traducidos en bits por byte y en benchmarks africanos.
- Evaluacion de traductores propios: al haberse entrenado con la salida de traductores afinados desde Gemma, permite analizar si el texto traducido mejora la modelizacion de idiomas de bajos recursos frente al texto humano disponible.
- Clasificacion de noticias en lenguas africanas: los resultados en MasakhaNEWS (0,868 en suajili, 0,927 en yoruba, 0,915 en luganda) lo hacen util como base para experimentos de etiquetado tematico en estos idiomas.
- Filtrado y puntuacion de corpus: el calculo de bits por byte por fuente (por ejemplo, HPLT frente a Wikipedia) permite usar el modelo como estimador de calidad para depurar datos de entrenamiento en sw, yo y lg.
- Reproduccion de experimentos de ablation: al fijar seed 0 y publicar la composicion exacta de tokens, sirve para replicar estudios sobre mezcla de datos en modelos pequenos.
- Linea base en desarrollo de modelos para lenguas africanas: con 50,9 millones de parametros y 0,1 GB de repositorio, es una referencia ligera para comparar arquitecturas o tokenizadores antes de escalar.
- Docencia y prototipado: su tamano permite entrenar y evaluar variantes en hardware modesto, por ejemplo para estudiar el efecto del tokenizador BPE de 24.576 piezas en idiomas morfologicamente ricos.

## Benchmarks y rendimiento

Bits por byte (menor es mejor):

| Conjunto | swh | yor | lug |
|---|---|---|---|
| Test humano reservado | 1,2049 | 1,3952 | 2,1815 |
| Dev humano reservado | 1,0943 | 1,3299 | 1,3854 |
| Test traducido reservado | 0,9819 | 0,7357 | 0,9790 |

Vistas adicionales de bits por byte:

| Vista | Bits por byte |
|---|---|
| FL_swh (FLORES+ dev+devtest) | 1,4156 |
| HT_swh_H/fineweb2 | 1,2057 |
| HT_swh_H/glotcc | 1,2044 |
| HT_swh_H/wikipedia | 1,1644 |
| FL_yor | 1,8944 |
| HT_yor_H/fineweb2 | 1,3563 |
| HT_yor_H/glotcc | 1,3261 |
| HT_yor_H/hplt2 | 1,4362 |
| HT_yor_H/madlad | 1,1894 |
| HT_yor_H/wikipedia | 1,5865 |
| FL_lug | 1,9528 |
| HT_lug_H/fineweb2 | 1,3512 |
| HT_lug_H/hplt2 | 2,4825 |
| HT_lug_H/madlad | 1,4233 |
| HT_lug_H/wikipedia | 1,3708 |

Precision en benchmarks (un solo seed; el autor advierte de que un modelo de este tamano se espera cerca del azar en la mayoria):

| Tarea | Precision | Azar | n |
|---|---|---|---|
| belebele_swh | 0,246 | 0,25 | 900 |
| afrimmlu_swh | 0,228 | 0,25 | 500 |
| belebele_yor | 0,233 | 0,25 | 900 |
| afrimmlu_yor | 0,250 | 0,25 | 500 |
| belebele_lug | 0,247 | 0,25 | 900 |
| afrimmlu_lug | 0,234 | 0,25 | 500 |
| xcopa_swh | 0,534 | 0,50 | 500 |
| xstorycloze_swh | 0,560 | 0,50 | 1511 |
| sib200_swh | 0,819 | 0,14 | 204 |
| masakhanews_swh | 0,868 | 0,14 | 476 |
| afrixnli_swh | 0,395 | 0,33 | 600 |
| sib200_yor | 0,647 | 0,14 | 204 |
| masakhanews_yor | 0,927 | 0,20 | 411 |
| afrixnli_yor | 0,383 | 0,33 | 600 |
| sib200_lug | 0,627 | 0,14 | 204 |
| masakhanews_lug | 0,915 | 0,20 | 223 |
| afrixnli_lug | 0,387 | 0,33 | 600 |
| xnli_swh | 0,520 | 0,33 | 5010 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 50,87 millones de parametros en fp32 el peso ronda los 200 MB, y en fp16 o bf16 unos 100 MB, a lo que hay que anadir la cache KV segun la longitud de contexto (no documentada).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente por el tamano del modelo; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: el repositorio usa la libreria `pytorch` y pesos `safetensors`; no hay confirmacion de conversiones a GGUF ni de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencias de la misma franja de tamano y de lenguas africanas podrian considerarse modelos de 50-100 millones de parametros entrenados en sw, yo y lg, pero no hay datos en esta ficha para establecer una comparacion con cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sabiyarn-abl-m5_s075 | 50,87 M | no disponible | other (Gemma Terms) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Capacidad muy limitada: con 50,9 millones de parametros los resultados en Belebele y AfriMMLU estan al nivel del azar (0,228-0,250 frente a 0,25), por lo que no es apto para tareas que requieran razonamiento complejo.
- Riesgo elevado de alucinacion y de generacion incoherente en usos conversacionales; el modelo esta pensado para evaluacion, no para produccion.
- Evaluaciones con un unico seed (seed 0), sin intervalos de confianza, lo que limita la solidez estadistica de las comparaciones.
- Sesgos derivados de los corpus de origen (FineWeb-2, HPLT 2.0, GlotCC, MADLAD-400, Wikipedia) y de los traductores afinados desde Gemma; no se documenta un analisis de sesgos.
- El conjunto de test humano de luganda esta dominado por unos pocos hosts de HPLT, segun el autor, por lo que sus bits por byte deben leerse por fuente (HT_lug_H/hplt2 = 2,4825 frente a HT_lug_H/fineweb2 = 1,3512).
- Restricciones de licencia: los traductores derivan de Gemma y el modelo se entreno con su salida, por lo que queda sujeto a los Gemma Terms of Use; la revision legal sobre redistribucion esta pendiente y el repositorio se hizo publico por instruccion del propietario.
- Los terminos de MADLAD-400 no estan confirmados segun la model card, lo que anade incertidumbre sobre el uso comercial.
- Cobertura linguistica restringida a sw, yo y lg; no hay datos sobre el comportamiento en otros idiomas ni sobre longitud de contexto maxima.
- No se documenta cuantizacion ni integracion con motores de inferencia habituales, lo que puede complicar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sabiyarn/sabiyarn-abl-m5_s075
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Documento de diseno del experimento citado en la model card: `cpt_2026-11/translation_ablation/DESIGN.md` (ruta interna, sin URL publica disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
