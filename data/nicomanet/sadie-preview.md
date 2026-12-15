# nicomanet/sadie-preview

## Resumen

Sadie Preview (v0.1 Research Preview) es un ajuste fino de `google/gemma-4-e4b-it` (revision `4ecc2ba6`) mantenido por NicomaNet Technologies, entrenado para convertir informes largos de supervision publica, politicas y documentacion tecnica en resumenes ejecutivos breves en lenguaje llano, tipicamente de 350 a 500 palabras. El checkpoint se identifica como `sadie-brief-e4b-20261128-e2` y se distribuye como vista previa de investigacion publica, no apta para confianza factual sin supervision.

El modelo parte de la arquitectura Gemma 4 en su variante E4B instruct (multimodal imagen-texto, con capas de vision y audio en el modelo base) y aplica un ajuste QLoRA sobre las capas de atencion y MLP de lenguaje, dejando intactas las capas de vision y audio. El entrenamiento se realizo con 908 briefs de lenguaje llano generados con Kimi K3.1 Pro, con una longitud maxima de secuencia de 109.090 tokens y una mediana de 10.774, lo que justifica el soporte de contexto largo de hasta 131.072 tokens durante el entrenamiento.

Su relevancia actual radica en el nicho concreto que cubre: la generacion de briefs ejecutivos deterministas y verificables a partir de documentos extensos, con artefactos listos para produccion (safetensors en bfloat16, adaptador LoRA original, GGUF F16 y Q4_K_M, prompt de sistema v7 y manifiesto con checksums SHA-256). No obstante, la propia evaluacion del autor advierte de que, aunque las invenciones puras son raras (1 de 20 briefs), los cambios factuales son frecuentes (18 de 20 briefs), por lo que el modelo debe usarse siempre junto al documento fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B, base `google/gemma-4-e4b-it`), ajuste LoRA sobre capas de atencion y MLP de lenguaje |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el adaptador LoRA entrena 34.881.536 parametros, un 0,58 % del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens en entrenamiento; evaluado con `max_model_len=40960` en vLLM 0.30.0 |
| Tipos de cuantizacion | bfloat16 (checkpoint fusionado), F16 GGUF, Q4_K_M GGUF (~5,3 GB), NF4 double quant durante el entrenamiento QLoRA |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16 fusionado), adaptador LoRA (`adapter_epoch2/`), GGUF (F16 y Q4_K_M) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-e4b-it` (revision `4ecc2ba6`), un transformer multimodal de la familia Gemma 4 en variante E4B instruct. El ajuste se realizo con Unsloth QLoRA en precision NF4 con cuantizacion doble y computo en bfloat16, con rango `r=16`, `alpha=32`, `dropout=0`, aplicado exclusivamente a 258 modulos de atencion y MLP de lenguaje. Las capas de vision y audio del modelo base no se modificaron.

El corpus de entrenamiento consta de 908 briefs de lenguaje llano con control de estilo generados con Kimi K3.1 Pro (863 de entrenamiento y 45 de validacion, semilla de particion `20261128`), sin recorte ni descarte de ejemplos; la secuencia mas larga alcanza 109.090 tokens y la mediana 10.774. Se uso perdida solo sobre turnos del asistente, `max_seq_length=131072`, tamano de batch efectivo de 8 (`micro=1`, `grad_accum=8`), 2 epocas (216 pasos de optimizador), tasa de aprendizaje `1e-4` con decaimiento lineal a cero, 11 pasos de calentamiento, AdamW de 8 bits y `weight_decay=0.001`. La plantilla de chat es `gemma-4` con `enable_thinking=False`. La perdida de validacion descendio de forma monotona desde 2,0263 antes del entrenamiento hasta 0,9196 en el paso 216.

## Capacidades

- Generacion de resumenes ejecutivos en lenguaje llano de 350 a 500 palabras a partir de informes largos de supervision publica, politicas y documentacion tecnica.
- Procesamiento de contexto muy largo: entrenado hasta 131.072 tokens, lo que permite ingerir informes completos sin truncar.
- Generacion de texto conversacional con plantilla de chat `gemma-4` y modo de razonamiento desactivado (`enable_thinking=False`).
- Capacidad multimodal heredada del modelo base (pipeline `image-text-to-text`), aunque el ajuste solo afecta a capas de lenguaje.
- Decodificacion determinista con `temperature=0.0` como linea base de evaluacion, con `max_tokens=2048`.
- Soporte de despliegue en vLLM, transformers, llama.cpp y Ollama mediante los artefactos GGUF incluidos.
- No se documenta soporte explicito de tool calling, function calling ni comportamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Revision de informes de supervision publica (GAO, CRS): el modelo convierte un informe completo de decenas de miles de tokens en un brief de 350 a 500 palabras que senala que es lo principal, que significan los hechos en conjunto y que queda sin resolver, gracias a su contexto de 131.072 tokens.
- Preparacion de briefs para direccion: lectura de primera pasada de politicas o documentacion tecnica extensa para altos cargos, siempre acompanada del documento fuente para verificar cifras y conclusiones legales.
- Triaje documental en flujos de cumplimiento: generacion de resumenes estandarizados con el prompt de sistema v7 y decodificacion determinista (`temperature=0.0`) para obtener salidas reproducibles en auditorias.
- Despliegue local en estaciones de trabajo sin GPU dedicada: la exportacion Q4_K_M (~5,3 GB) permite ejecutar el modelo con llama.cpp u Ollama en CPU para pruebas y prototipos.
- Evaluacion comparativa de tecnicas de ajuste: el repositorio incluye el adaptador LoRA original y el checkpoint fusionado, lo que facilita reproducir el entrenamiento o comparar el efecto del ajuste frente al modelo base.
- Generacion de borradores en pipelines de documentacion tecnica: a partir de especificaciones extensas, producir resumenes de una pagina para revisores no tecnicos, con la advertencia de revisar entidades y cifras.
- Servicio de inferencia con vLLM: despliegue en `bfloat16` con `max_model_len=40960` y `enforce_eager=True` para servir briefs en lote sobre informes de hasta 40.000 tokens.

## Benchmarks y rendimiento

Revision factual ciega sobre 20 informes retenidos de GAO/CRS (9 de diciembre de 2026), con 743 frases auditadas en 40 briefs emparejados, `temperature=0.0`, `enable_thinking=False` y prompt v7:

| Metrica (20 pares de informes) | `sadie-preview` (Run 1) | `gemma-4-e4b-it` sin ajustar |
|---|---:|---:|
| Briefs con >= 1 hecho cambiado | 18 / 20 | 16 / 20 |
| Briefs con >= 1 hecho inventado | 1 / 20 | 0 / 20 |
| Frases marcadas como cambiadas | 53 | 37 |
| Frases marcadas como inventadas | 1 | 0 |

Benchmarks automaticos provisionales anteriores:

| Benchmark | Resultado | Referencia |
|---|---|---|
| GovReport 20-report point sheet v1 (juez Opus 5.5, 60 briefs) | 43,17 % de media | 39,61 % del base sin ajustar (+3,56 puntos; por debajo del umbral automatizado original de 49,61 %) |
| Executive brief 3-way benchmark (1 de diciembre de 2026, GGUF F16) | 78,00 | 67,83 stock E2B; 67,67 tuned E2B |

Longitud media de los briefs en GovReport: 395,6 palabras (mediana 408).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El checkpoint fusionado en bfloat16 ocupa parte de un repositorio de 36,3 GB (que incluye adaptador, GGUF F16 y GGUF Q4_K_M); la exportacion Q4_K_M ocupa ~5,3 GB.
- GPU recomendadas: no disponible. El autor evaluo con vLLM 0.30.0 en `bfloat16` con `max_model_len=40960` y `enforce_eager=True`, sin especificar modelo de GPU.
- Cabe en GPU de consumo: la variante Q4_K_M (~5,3 GB) esta pensada para pruebas locales y en CPU segun la model card; no se detallan GPUs concretas compatibles.
- Opciones de despliegue: vLLM (ejemplo con `LLM(model="nicomanet/sadie-preview", dtype="bfloat16", max_model_len=40960, enforce_eager=True)`), transformers, llama.cpp (`llama-cli` con `--jinja`, plantilla `chat_template.jinja`, `-c 40960`, `--temp 0`, `-n 2048` y `-sysf` con el prompt v7) y Ollama con el GGUF Q4_K_M.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nicomanet/sadie-preview` | No disponible (adaptador de 34,9 M entrenables, 0,58 % del modelo) | 131.072 en entrenamiento; 40.960 en evaluacion | GovReport 43,17 %; revision ciega: 18/20 briefs con hechos cambiados, 1/20 con inventados | Apache 2.0 | Hugging Face, GGUF, Ollama |
| `google/gemma-4-e4b-it` (base) | No disponible | No disponible | GovReport 39,61 %; revision ciega: 16/20 con hechos cambiados, 0/20 inventados | Apache 2.0 | Hugging Face |
| Gemma 4 E2B (stock y tuned) | No disponible | No disponible | Executive brief 3-way: 67,83 (stock) y 67,67 (tuned) frente a 78,00 de `sadie-preview` | No disponible | No disponible |

## Limitaciones y advertencias

- Vista previa de investigacion publica: el autor indica explicitamente que no debe usarse para confianza factual sin supervision.
- Riesgo alto de cambios factuales: en la revision ciega, 18 de 20 briefs contenian al menos un hecho cambiado (53 frases), tipicamente asignando una cifra, recorte presupuestario, agencia o conclusion legal real del informe a la entidad o alcance equivocados.
- Riesgo de invencion: 1 de 20 briefs contenia al menos un hecho inventado. Reabrir siempre el documento fuente antes de reenviar una cifra, citar una conclusion legal o actuar sobre una recomendacion.
- El rendimiento en GovReport (43,17 %) queda por debajo del umbral automatizado original de lanzamiento (49,61 %).
- Solo soporta ingles (`en`); no se documentan capacidades multilingues.
- El ajuste solo modifica capas de lenguaje: las capacidades de vision y audio son las del modelo base y no fueron entrenadas ni evaluadas en este ajuste.
- Licencia Apache 2.0 en los pesos base y en los pesos ajustados; los ejemplos de entrenamiento se generaron con Kimi K3.1 Pro mediante DigitalOcean Serverless Inference, con derechos de uso verificados por NicomaNet Technologies antes de la subida.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- No se documenta soporte de tool calling ni de razonamiento multi-paso; el modo de razonamiento se desactiva en la configuracion recomendada.

## Enlaces

- Hugging Face: https://huggingface.co/nicomanet/sadie-preview
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Repositorio de artefactos: `adapter_epoch2/`, `gguf/sadie-run1-f16.gguf`, `gguf/sadie-run1-q4_k_m.gguf`, `prompts/plain_language_brief_prompt_v7.txt`, `MANIFEST.json` (dentro del repositorio de Hugging Face)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
