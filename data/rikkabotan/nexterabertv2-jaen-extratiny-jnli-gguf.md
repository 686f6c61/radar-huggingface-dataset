# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-jnli-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias `RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli`, desarrollado por el investigador independiente japones RikkaBotan. Se trata de un encoder de arquitectura NexteraBERTv2 afinado para la tarea JNLI (Japanese Natural Language Inference), orientado a clasificacion de texto bilingue japones-ingles.

El modelo resuelve el problema de inferencia de relaciones textuales (entailment, contradiction, neutral) en pares de frases, con un enfoque en eficiencia: la variante "extratiny" esta pensada para ejecutarse en entornos con recursos muy limitados. Los archivos GGUF son autocontenidos (pesos, hiperparametros, tokenizer y cabeza de clasificacion) y emplean los formatos de cuantizacion de ggml, aunque requieren un runtime especifico (`NexteraBERTv2.cpp`) porque llama.cpp no reconoce esta arquitectura.

Su relevancia actual radica en que ofrece una via de despliegue ultraligera (desde 24,4 MiB en Q4_K_M) para clasificacion NLI japones-ingles con degradacion de precision muy contenida frente al modelo en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder tipo BERT, sequence classification) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml; requiere runtime NexteraBERTv2.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de la familia NexteraBERTv2, configurado para clasificacion de secuencias (sequence classification) con una cabeza de clasificacion incluida en cada archivo GGUF. El modelo base `RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli` fue afinado para la tarea JNLI, un benchmark de inferencia de lenguaje natural en japones.

En la cuantizacion solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y demas tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas de un multiplo de 256 pesos, aplicandose la regla de llama.cpp para el resto de filas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Clasificacion de texto (text-classification) orientada a inferencia de lenguaje natural (NLI) sobre pares de frases.
- Soporte bilingue japones-ingles en la entrada.
- Inferencia en modo encoder (posiciones enmascaradas), no generativa.
- Ejecucion mediante de-cuantizacion a PyTorch con el script `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp.
- No soporta tool calling, agentes, generacion de texto, vision ni audio (es un encoder de clasificacion).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de pares de frases japones-ingles en pipelines de evaluacion NLI: el modelo recibe dos frases y devuelve logits de relacion (entailment/contradiction/neutral), util para validar sistemas de QA o resumen.
- Deteccion de contradicciones en bases de conocimiento: se comparan afirmaciones extraidas de documentos para marcar inconsistencias antes de indexarlas.
- Filtrado de datos de entrenamiento: clasificar pares de ejemplos para eliminar pares contradictorios o redundantes en corpus bilingues.
- Verificacion de respuestas en sistemas de retrieval: dado un pasaje recuperado y una respuesta candidata, comprobar si la respuesta se sigue del pasaje.
- Despliegue en entornos edge o sin GPU: con Q4_K_M (24,4 MiB) puede ejecutarse en CPU y memoria muy reducida para clasificacion en linea de bajo volumen.
- Moderacion o triaje de contenido textual en japones e ingles: clasificacion rapida de pares de textos para priorizar revisiones humanas.
- Investigacion en eficiencia de cuantizacion: comparar la fidelidad de distintos tipos GGUF (F32 a Q4_K_M) frente al modelo fp32 en tareas NLI.

## Benchmarks y rendimiento

Se presentan las metricas de fidelidad frente al modelo fp32 (500 ejemplos de validacion; la columna de acuerdo se multiplica por 100 y la de coseno es directa):

| Tipo de archivo | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100.00 | 1.0000 |
| F16 | 100.00 | 1.0000 |
| Q8_0 | 100.00 | 1.0000 |
| Q6_K | 99.80 | 0.9997 |
| Q5_K_M | 99.60 | 0.9995 |
| Q4_K_M | 98.80 | 0.9962 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los archivos oscilan entre 24,4 MiB (Q4_K_M) y 126,0 MiB (F32), por lo que cabe en memoria RAM/VRAM de cualquier equipo.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en consumer GPU: si, en todas, y tambien en CPU y dispositivos embebidos.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI (llama.cpp no reconoce la arquitectura). El despliegue se realiza mediante el script `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que de-cuantiza los pesos a un modelo PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jnli-gguf | no disponible | no disponible | NLI (ja/en) | cc-by-sa-4.0 | GGUF via NexteraBERTv2.cpp |
| RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli (base fp32) | no disponible | no disponible | NLI (ja/en) | cc-by-sa-4.0 | PyTorch / HF |
| Otros encoders NLI ja/en | no disponible | no disponible | NLI | variable | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria; los unicos modelos comparables identificados son el propio modelo base en fp32 y variantes de la misma familia NexteraBERTv2.

## Limitaciones y advertencias

- Modelo de clasificacion (encoder), no generativo: no sirve para generacion de texto, codigo ni razonamiento abierto.
- Los archivos GGUF no cargan en llama.cpp (`llama-server`, `llama-embedding`); es imprescindible usar el runtime NexteraBERTv2.cpp.
- La cuantizacion Q4_K_M reduce el acuerdo con fp32 al 98,80% y el coseno a 0,9962; para tareas sensibles a la precision conviene Q8_0 o superior.
- Licencia cc-by-sa-4.0: obliga a compartir bajo la misma licencia las obras derivadas y exige atribucion; revisar implicaciones para uso comercial.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica como tal (no genera texto), pero la clasificacion puede ser erronea en dominios fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: solo japones e ingles; longitud de contexto no disponible.
- Caveats de produccion: el runtime de carga es un proyecto independiente (NexteraBERTv2.cpp); conviene validar estabilidad y mantenimiento antes de integrarlo en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jnli
- Runtime NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Twitter del autor: https://twitter.com/peony__snow
