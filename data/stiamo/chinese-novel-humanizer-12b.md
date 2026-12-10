# STIAMO/Chinese-Novel-Humanizer-12B

## Resumen

Chinese-Novel-Humanizer-12B es un modelo de pesos abiertos especializado en la humanizacion de ficcion china de formato largo y en la restauracion del ritmo literario. Lo desarrolla STIAMO, en colaboracion con AIM Lab (HNFNU), y parte del modelo base jialinyyzz/humanizer, que a su vez se apoya en Gemma 4 de 12B. Su proposito es corregir un fallo concreto de los humanizadores genericos: al aplicarlos sobre capitulos de novela china de entre 2.000 y 6.000 caracteres, la prosa se fragmenta en frases telegraficas (longitud media de 11,3 a 15,1 caracteres por frase y hasta un 16,3 por ciento de fragmentos de menos de 6 caracteres, 2,4 veces la tasa de la prosa humana natural).

El modelo se entrena sobre novelas chinas humanas anteriores a 2022, sin contaminacion de IA, mediante un esquema de emparejamiento inverso heterogeneo, una primera fase de SFT/FTPO y una fase final de RL con frontera de Pareto (denominada S6). Con 11.959.730.176 parametros, se distribuye en BF16 safetensors (23,95 GB) y en una cuantizacion GGUF Q5_K_M de 7,96 GiB.

Es relevante ahora porque aborda una tarea de nicho con metricas muy concretas de evasion de detectores y fidelidad de anclajes argumentales, y porque ofrece una variante cuantizada que cabe en GPU de consumo. Su licencia es Gemma, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, tag gemma4_unified) |
| Parametros totales | 11.959.730.176 (aproximadamente 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos completos); GGUF Q5_K_M en repositorio separado |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors (BF16); GGUF (Q5_K_M) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 4, con 12B parametros en precision completa. El release se obtiene mediante una fusion en dos etapas sin perdida a partir de jialinyyzz/humanizer. El entrenamiento combina tres componentes: un emparejamiento inverso heterogeneo para construir pares de borradores de IA y referencias humanas, una fase 1 de SFT y FTPO, y una fase 3 de RL con frontera de Pareto (S6). En la fase de RL se emplean variantes de optimizacion como GSPO, DR-GRPO, DAPO y KL-Cov, segun las etiquetas del autor.

El dataset de referencia se compone de novelas chinas humanas anteriores a 2022, seleccionadas para evitar contaminacion por texto generado con IA. La evaluacion se realiza sobre 549 borradores de IA y 549 textos humanos emparejados, distribuidos en cuatro particiones estratificadas, con calibracion exacta de AUROC y TPR a 1 por ciento de FPR. Entre los detectores usados figuran AnxForever/chinese-ai-detector-bert (no visto durante el RL), yuchuantian/AIGC_detector_zhv3, Fast-DetectGPT, Binoculars con Qwen2.5-1.5B, BGE-M3 para similitud semantica y Qwen2.5-7B para perplejidad externa.

## Capacidades

- Humanizacion de ficcion china de formato largo: reescribe capitulos de 2.000 a 6.000 caracteres preservando el contenido argumental.
- Restauracion del ritmo literario: recupera longitudes de frase cercanas a la prosa humana (35,4 caracteres por frase frente a 35,8 de referencia) y reduce fragmentos telegraficos al 7,6 por ciento.
- Evasion de detectores de texto generado por IA: alcanza un 83,7 por ciento de tasa de aprobacion humana en el detector zhv3.
- Fidelidad de anclajes: mantiene el 100 por ciento de retencion de hechos y entidades del borrador original.
- Generacion de texto en chino e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Edicion de novelas web chinas: el modelo reescribe capitulos completos de 2.000 a 6.000 caracteres para eliminar el estilo telegrafico tipico de los borradores generados por IA, manteniendo la trama intacta gracias a la retencion del 100 por ciento de anclajes.
- Publicacion en plataformas con deteccion de IA: al elevar la tasa de aprobacion en el detector zhv3 al 83,7 por ciento, permite preparar textos que superan filtros automatizados de contenido generado.
- Reescritura de dialogos y narracion: la recuperacion de longitudes de frase cercanas a la humana (35,4 frente a 35,8 caracteres) mejora la legibilidad de parrafos con exceso de frases cortas.
- Localizacion editorial de ficcion china al ingles: el soporte bilingue permite adaptar pasajes manteniendo el ritmo literario en ambos idiomas.
- Preprocesado en pipelines de creacion asistida: integrable como etapa de postprocesado sobre la salida de un modelo generador de borradores, con despliegue en vLLM o llama.cpp.
- Investigacion sobre deteccion de IA: sirve como referencia para estudiar la robustez de detectores como AnxBERT, Binoculars o Fast-DetectGPT frente a reescrituras controladas.

## Benchmarks y rendimiento

Evaluacion sobre el dominio objetivo novel_longform_zh (n=49, sin solapamiento de identificadores ni de 12-gramas con el entrenamiento), muestreo T=1.0:

| Metrica | Borrador IA crudo | Upstream 12B (T=1.0) | Ours S6 (T=1.0) | Referencia humana pre-2022 |
|---|---:|---:|---:|---:|
| Longitud media de frase (caracteres/frase) | 26,2 | 15,1 | 35,4 | 35,8 |
| Fragmentos telegraficos (ratio menor de 6 caracteres) | 7,1% | 16,3% | 7,6% | 6,9% |
| Detector zhv3 ASR (aprobacion humana) | 8,2% | 77,6% | 83,7% | No disponible |
| AnxBERT AUROC / TPR@1%FPR | 0,964 / 69,4% | 0,463 / 2,0% | 0,569 / 8,2% | 0,500 / 1,0% |
| Retencion de anclajes factuales y de entidades | 100,0% | 100,0% | 100,0% | 100,0% |
| Similitud semantica BGE-M3 | 1,000 | 0,975 | 0,950 | No disponible |

En la tabla detallada del autor, con T=0.85 el upstream obtiene un 15,4 por ciento de deteccion en AnxBERT (ASR 91,8 por ciento, AUROC 0,581, TPR@1% 8,2 por ciento), un 40,8 por ciento en zhv3 (ASR 53,1 por ciento), Fast-DetectGPT +0,63, Binoculars 0,997, BGE-M3 0,978, PPL externa 19,6, longitud de frase 16,6 y fragmentos del 14,9 por ciento. El resto de filas de la tabla original queda truncado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: 32 a 40 GB para pesos completos (23,95 GB) mas margen de activaciones y cache KV.
- VRAM estimada en GGUF Q5_K_M: 12 a 16 GB.
- GPU recomendadas para BF16: A100, L40S o H100.
- GPU de consumo para la variante GGUF: RTX 5060 Ti, RTX 4080 de 16 GB u equivalentes.
- Backends de despliegue: vLLM con language_model_only=True para BF16; Ollama o llama.cpp con -ngl 99 para GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chinese-Novel-Humanizer-12B (este) | 12B | No disponible | Humanizacion de ficcion china con RL | Gemma | BF16 y GGUF |
| jialinyyzz/humanizer (upstream) | 12B | No disponible | Humanizacion generica | No disponible | BF16 |
| Modelos humanizadores genericos de proposito general | No disponible | No disponible | Humanizacion de texto corto no ficcional | No disponible | No disponible |

La comparativa directa con alternativas de la misma categoria no esta documentada en la informacion disponible mas alla del modelo upstream, que sirve como referencia de partida y sobre el que este release mejora en ritmo (35,4 frente a 15,1 caracteres por frase) y evasion de detectores (83,7 frente a 77,6 por ciento en zhv3).

## Limitaciones y advertencias

- El modelo esta especializado en ficcion china de formato largo; su rendimiento fuera de ese dominio (texto tecnico, no ficcional o de otros idiomas) no esta documentado.
- La similitud semantica BGE-M3 baja a 0,950 frente al 0,975 del upstream, lo que indica una reescritura mas agresiva y un mayor riesgo de deriva semantica en pasajes largos.
- La licencia Gemma impone restricciones de uso comercial; es necesario revisar los terminos de la licencia Gemma antes de cualquier despliegue en produccion.
- El modelo esta disenado explicitamente para evadir detectores de texto generado por IA; su uso puede entrar en conflicto con politicas de plataformas editoriales o academicas.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto en la informacion disponible.
- El numero de descargas (81) y de likes (0) es bajo, por lo que la validacion comunitaria es limitada.
- La longitud de contexto no esta especificada, lo que impide garantizar el procesamiento de capitulos completos en una sola pasada sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/STIAMO/Chinese-Novel-Humanizer-12B
- Variante GGUF: https://huggingface.co/STIAMO/Chinese-Novel-Humanizer-12B-GGUF
- Modelo base: https://huggingface.co/jialinyyzz/humanizer
- Model card en chino: https://huggingface.co/STIAMO/Chinese-Novel-Humanizer-12B/blob/main/README_ZH.md
- Licencia: https://huggingface.co/STIAMO/Chinese-Novel-Humanizer-12B/blob/main/LICENSE
- AIM Lab: https://aim-lab.cn/cn/
- Detector AnxBERT: https://huggingface.co/AnxForever/chinese-ai-detector-bert
- Detector zhv3: https://huggingface.co/yuchuantian/AIGC_detector_zhv3
- Modelo de similitud BGE-M3: https://huggingface.co/BAAI/bge-m3
