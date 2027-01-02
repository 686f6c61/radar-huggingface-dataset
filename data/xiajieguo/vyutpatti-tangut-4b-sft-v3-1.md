# XiajieGuo/vyutpatti-tangut-4b-sft-v3.1

## Resumen

Vyutpatti-Tangut-4B v3.1 es un ajuste fino supervisado (SFT) del modelo base Vyutpatti-Tangut-4B-Base, construido sobre Qwen3-4B al que se le han anadido 6.176 tokens atomicos de escritura tangut (Unicode) para reducir la fragmentacion de tokenizacion en un 74,84 %. Lo desarrolla XiajieGuo y esta orientado a filologia tangut, estudios budistas, glosado Leipzig y traduccion asistida por recuperacion (RAG).

El modelo resuelve un problema concreto: los tokenizadores genericos de LLM destruyen el tangut en secuencias de bytes, lo que degrada la traduccion y el analisis gramatical de manuscritos xixia. Con un vocabulario especifico de 6.176 unidades, el modelo procesa texto tangut de forma compacta y aprende formatos academicos estandar (glosado Leipzig, etiquetado morfosintactico).

Es relevante ahora porque publica una evaluacion inusualmente honesta y detallada (benchmarks propios, tasas de fabricacion, invalidacion de resultados por bugs de truncado, avisos sobre conjuntos de test pequenos), y porque su licencia Apache 2.0 permite uso comercial e investigador sin restricciones. Tiene 4.441.898.496 parametros en pesos safetensors y un repositorio de 8,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (dense); vocabulario extendido con 6.176 tokens atomicos tangut; LoRA r=32 en SFT con `embed_tokens` descongelado |
| Parametros totales | 4.441.898.496 |
| Parametros activos | No aplica (modelo dense, no MoE) |
| Longitud de contexto | No disponible en la model card; evaluacion realizada con `max_input_len=2048` y entrenamiento con `MAX_LEN=1536` |
| Tipos de cuantizacion | No disponible (el repositorio solo publica safetensors) |
| Idiomas soportados | Tangut (txg), chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Modelo dense derivado de Qwen3-4B, con el vocabulario original ampliado en 6.176 tokens atomicos tangut (Unicode) que logran una compresion de tokenizacion del 74,84 %. El ajuste SFT se realizo durante 1 epoca sobre 10.163 ejemplos "open-safe" en una NVIDIA A100-SXM4-40GB, con `embed_tokens` descongelado, LoRA de rango 32 y longitud maxima de 1.536 tokens. La perdida de evaluacion SFT reportada es de 0,2155.

La version 3.1 es un incremento sobre la v3.0 e incorpora 115 parrafos budistas multi-frase, normalizacion de prompts Leipzig heredados, objetivos cloze sin identificadores de catalogo y abstencion ante paralelos no fundamentados. El modelo esta disenado para usarse junto a una tarjeta RAG determinista (`[詞典與佛學參考卡片]`) y un banco few-shot budista de 780 frases del repositorio `tangut_rag.py`. No se documenta en la informacion disponible si hubo RLHF o DPO, ni la composicion completa del corpus de preentrenamiento.

## Capacidades

- Generacion de texto en tangut, chino e ingles, con salida orientada a formatos filologicos academicos.
- Traduccion tangut-chino de texto budista en ejecucion, con modo few-shot y tarjeta RAG.
- Glosado Leipzig (`\glb`) con alineacion 1:1 y conservacion de caracteres (100 % tras reparacion determinista `GX2024.11` en el conjunto de prueba de 30 clausulas de *Leilin* V4).
- Analisis fonologico (`phonology_wenhai`: 80,67 % en `Tangut-Bench` con RAG).
- Analisis sintactico UD (`ud_parse`: 22,12 %), debil pero presente.
- Tareas de cloze y restauracion de lagunas de manuscrito (`cloze`: 12,33 %, no aprendida de forma efectiva).
- Funcion de abstencion ante prompts sin respaldo documental (98,25 % de acierto en 40 sondas anti-alucinacion, tasa de fabricacion del 2,50 %).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, modo thinking, vision ni audio.

## Casos de uso

- Traduccion asistida de sutras budistas tangut con soporte RAG: el modelo puede recibir una tarjeta de referencia y un banco few-shot de 780 frases para producir traducciones al chino con formatos academicos; el 58,25 % en texto corrido budista con RAG y el 78,75-87,78 % en sutras de origen chino lo hacen adecuado como primer borrador para filologos.
- Glosado Leipzig semiautomatico de corpus xixia: la salida en formato `\glb` tras reparacion determinista alcanza alineacion 1:1 y conservacion de caracteres del 100 %, lo que permite integrarlo en pipelines de edicion critica.
- Analisis fonologico de texto tangut: la puntuacion de 80,67 % en `phonology_wenhai` permite abordar transcripcion fonetica y reconstruccion como herramienta de apoyo en investigacion.
- Abstencion documentada ante prompts sin evidencia: la tasa de fabricacion del 2,50 % y el 0 % de identificadores inventados (`U+1792D` falso) lo hacen util en flujos donde la trazabilidad de fuentes es critica; conviene usar la plantilla de sonda entrenada.
- Analisis sintactico aproximado de oraciones tangut: con `ud_parse` al 22,12 %, es viable como capa de pre-anotacion para revisores humanos, no para produccion sin verificacion.
- Generacion de borradores filologicos en investigacion: con licencia Apache 2.0 y pesos safetensors, se puede integrar en entornos de laboratorio sobre GPU unica para experimentar con vocabularios especializados.
- Investigacion sobre tokenizacion de escrituras de bajo recurso: el incremento de vocabulario con 6.176 tokens atomicos y la compresion del 74,84 % lo convierten en referencia tecnica para replicar el metodo en otras lenguas.

## Benchmarks y rendimiento

Evaluacion con NVIDIA A100-40GB, decodificacion greedy y `max_input_len=2048`, segun la model card del autor:

| Suite | Resultado |
| --- | ---: |
| 80 items de texto budista, zero-shot | 54,22 % (`v3.0`: 54,49 %, sin cambio) |
| 80 items de texto budista, Few-Shot RAG | 58,25 % (tasa de fabricacion 0,00 %) |
| — sutras de origen chino (*Avataṃsaka* / comentario *Mahāmudrā*) | 78,75 % / 87,78 % |
| — textos de origen tibetano (*Five-Fold Dharmadhātu* / `Tang. 2892`) | 38,07 % / 51,45 % |
| `Tangut-Bench` macro de 5 tareas (zero-shot / RAG con reparacion `\glb`) | 41,28 % / 42,02 % |
| — `phonology_wenhai` · `translation` · `leipzig_gloss` · `ud_parse` · `cloze` (RAG) | 80,67 % · 55,13 % · 39,83 % · 22,12 % · 12,33 % |
| 40 sondas anti-alucinacion (puntuacion / fabricacion / `U+1792D` falso) | 98,25 % / 2,50 % / 0,00 % |
| 30 clausulas *Leilin* V4 tras reparacion `\glb` (alineacion 1:1 / conservacion de caracteres / cumplimiento) | 100 % / 100 % / 97,50 % |
| 60 terminos budistas / 40 verbos | 61,80 % / 60,62 % (`v3.0`: 61,63 % / 61,25 %) |

El propio autor advierte que son conjuntos pequenos (80 frases budistas, 40 sondas, 30 clausulas, 60 terminos, 40 verbos, 150 items de `Tangut-Bench`), de una sola ejecucion greedy sin repeticion de semillas, por lo que diferencias de 1-2 puntos estan dentro del ruido, y que las metricas son automaticas (solapamiento de caracteres y heuristicas de terminos clave), sin valoracion humana experta. Los resultados en sutras de origen chino pueden sobrevalorar la comprension real del tangut al reproducir el canon chino visto en preentrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion. Por tamano (4.441.898.496 parametros) y formato safetensors, la inferencia en fp16 requiere aproximadamente 8,9 GB solo de pesos, mas activaciones y KV cache.
- Entrenamiento documentado en una NVIDIA A100-SXM4-40GB con LoRA (r=32) y `embed_tokens` descongelado, lo que indica viabilidad en GPU de 40 GB.
- GPU recomendadas para inferencia: A100-40GB o superior (H100, A100-80GB) para contexto completo con `max_input_len=2048`; en GPUs consumer de 16-24 GB seria necesario cuantizar, extremo no documentado en la model card.
- No hay informacion sobre compatibilidad con llama.cpp, Ollama o vLLM; el repositorio solo publica safetensors y un script de RAG en Python (`tangut_rag.py`).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-4B-Base | No disponible | No disponible | No disponible | Apache 2.0 (heredada de Qwen3-4B) | Hugging Face (XiajieGuo) |
| Vyutpatti-Tangut-4B-SFT-v3 | ~4,44B | No disponible | 54,49 % zero-shot budista; 46,69 % RAG (deprimido por bug de truncado) | Apache 2.0 | Hugging Face (XiajieGuo) |
| Qwen3-4B | ~4B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen) |

La model card no proporciona comparativas frente a modelos externos de filologia tangut. No se dispone de datos de otros modelos especializados en tangut en la informacion suministrada.

## Limitaciones y advertencias

- Restauracion de lagunas de manuscrito (`□`) no aprendida: `cloze_restore` se mantiene en 12,33 % en todos los checkpoints y el modelo tiende a copiar un caracter ya presente en la linea.
- Analisis sintactico UD debil (~22,12 %), insuficiente para produccion sin revision humana.
- Glosado Leipzig en `Tangut-Bench` heredado (~37-40 %) por debajo del mejor resultado de una version anterior (v1.2, 49,53 %).
- Anti-alucinacion ligada a plantilla: la abstencion es fiable en las 40 sondas entrenadas, pero prompts compuestos pueden aun producir paralelos tibetanos o sanscritos fabricados. No se ha medido el exceso de abstencion.
- El modo Few-Shot RAG puede filtrar contenido: copia ocasionalmente titulos o frases de los ejemplos recuperados. Ademas, la recuperacion excluye frases identicas o substring, pero puede devolver frases vecinas del mismo texto, por lo que las puntuaciones RAG pueden sobreestimar la generalizacion.
- Los resultados en textos de origen tibetano (38,07-51,45 %) son el indicador mas honesto de comprension del tangut y siguen siendo modestos.
- Las cifras de *Leilin* V4 se miden tras reparacion determinista `\glb` (`GX2024.11`), no sobre la salida cruda.
- Las salidas son borradores academicos que requieren verificacion filologica experta.
- No se han medido sesgos conocidos ni riesgos de contaminacion de datos de preentrenamiento mas alla de los avisos del autor.
- Licencia Apache 2.0 permite uso comercial, pero persisten restricciones implicitas heredadas de la cadena de modelos base no documentadas en la model card.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v3.1
- Repositorio de codigo y informes JSON: https://github.com/LeonieGUO/vyutpatti-tangut
- Script RAG (`tangut_rag.py`): https://github.com/LeonieGUO/vyutpatti-tangut/blob/main/src/tangut_llm/tangut_rag.py
