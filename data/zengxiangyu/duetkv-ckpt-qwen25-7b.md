# ZengXiangyu/duetkv-ckpt-qwen25-7b

## Resumen

DuetKV (constructor para Qwen2.5-7B) es un modulo adaptador de 51,88 millones de parametros desarrollado por ZengXiangyu que implementa la parte de "constructor de trazas latentes" del metodo DuetKV, una tecnica de compresion de la cache KV orientada a inferencia en contexto largo. No es un modelo de lenguaje autonomo: se acopla al backbone Qwen/Qwen2.5-7B-Instruct-1M (cuyos pesos no se modifican ni se incluyen en el repositorio) y a la politica base de expulsion Fast KVzip.

El problema que aborda es el coste de memoria de la cache KV cuando el contexto crece hasta cientos de miles de tokens. DuetKV combina el KV exacto disperso que retiene Fast KVzip con M trazas latentes episodicas por segmento, sintetizadas por el constructor a partir de los estados ocultos completos previos a la expulsion. Las proyecciones K y V del backbone congelado mapean esas trazas a estados KV nativos, de modo que una consulta futura lee tanto el KV exacto retenido como las trazas en un unico softmax.

Su relevancia actual radica en que iguala practicamente el rendimiento de la cache completa (52,8 frente a 52,9 de media en 70 pares tarea-presupuesto) partiendo de una linea base que pierde 3,8 puntos (Fast KVzip, 49,1), y la ventaja crece a medida que el presupuesto de cache se reduce: +10,02 puntos de media con ratio 0,1. El checkpoint ocupa 0,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador constructor de trazas latentes sobre transformer Qwen2.5-7B-Instruct-1M (backbone congelado) |
| Parametros totales | 51,88 M (solo el constructor; el backbone no esta incluido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Depende del backbone Qwen2.5-7B-Instruct-1M (hasta 1M tokens); chunk de entrenamiento 16000 y ventana 4096 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card (heredados del backbone) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch `.pt` (solo pesos de inferencia, sin estado del optimizador) |

## Arquitectura y entrenamiento

El constructor es un modulo ligero que sintetiza M trazas latentes episodicas por segmento (configuracion por defecto: 4 slots con dimension de memoria d_mem = 128) a partir de los estados ocultos completos del segmento antes de la expulsion, sin condicionar en el resultado de retencion. Las trazas se proyectan mediante las proyecciones K y V nativas del backbone congelado y comparten un unico softmax y un unico presupuesto con el KV exacto que conserva la politica base Fast KVzip. El modo de presupuesto es `matched`: las entradas que ocupan las trazas se descuentan del presupuesto, de modo que la comparacion con la linea base se hace a igualdad de coste de cache.

El entrenamiento se realiza offline por autodestilacion desde un profesor de cache completa, con backbone y politica de expulsion congelados. Se ejecutaron 300 pasos con objetivo `obj=full`, `answer=rollout` y `obj_anchor=0.0`, ratio de entrenamiento 0,1, chunk de 16000 y ventana de 4096, sobre el corpus ZengXiangyu/duetkv-corpus-qwen25-7b (identificado por el manifest_sha256 ec026640ff0263c2125bdb075ccd291871797ea9b9c2415293465b355032aa5b). El checkpoint resultante solo contiene pesos de inferencia.

## Capacidades

- Compresion de cache KV en contexto largo: sintetiza trazas latentes episodicas que se leen junto al KV exacto retenido en un unico softmax.
- Compatibilidad exclusiva con el backbone Qwen2.5-7B-Instruct-1M y con la politica base Fast KVzip (scorer `fastkvzip`, estructura de presupuesto `pair`, layout `--duet_kv_layout evict`).
- Recuperacion de informacion en contexto largo: mejoras destacadas en paneles de recuperacion (Retr.KV, Code.RepoQA, Retr.PrefSuf, Retr.MultiHop).
- Razonamiento y matematicas: mejora en GSM8K (+3,00 de media) y en MRCR (+2,62).
- Capacidades heredadas del backbone: generacion de texto, codigo, matematicas, tool calling, agentes y multilingueismo, aunque la model card no las detalla de forma explicita.
- No soporta vision, audio ni modo thinking propio; no es un modelo autonomo.

## Casos de uso

- Atencion sobre repositorios de codigo extensos: el constructor mejora el panel Code.RepoQA en +6,07 puntos de media frente a Fast KVzip, lo que resulta adecuado para asistentes de codigo que deben consultar ficheros y dependencias dispersos en contextos de cientos de miles de tokens con presupuestos de cache reducidos.
- Recuperacion de claves y valores en documentos largos (Retr.KV): con ratio de cache 0,1 el score absoluto pasa de 32,6 a 77,2 (+44,6), lo que lo hace util para pipelines de QA sobre corpus con pasajes clave enterrados entre mucho ruido.
- Recuperacion multi-salto (Retr.MultiHop): mejora de +4,97 puntos de media, aplicable a sistemas de preguntas y respuestas que requieren encadenar evidencia de varios fragmentos del contexto.
- Razonamiento matematico con contexto largo (GSM8K): +3,00 puntos de media, util en entornos de resolucion de problemas que combinan enunciados extensos con calculo.
- Evaluacion de recuperacion bajo protocolo MRCR: +2,62 puntos de media, relevante para sistemas que deben localizar y comparar informacion en contextos muy largos.
- Despliegue de inferencia con memoria limitada: al igualar el rendimiento de cache completa (52,8 frente a 52,9) con presupuestos de cache reducidos, permite servir el backbone en GPUs con VRAM ajustada sin degradar la calidad de forma apreciable.

## Benchmarks y rendimiento

Resultados sobre Qwen2.5-7B-Instruct-1M, 12 paneles (nueve de SCBench, mas OpenAI MRCR con protocolo completo, SQuAD y GSM8K) y 6 ratios de presupuesto de cache, sobre los 70 pares tarea-presupuesto validos:

| Metrica | Full KV | Fast KVzip | Este modelo |
|---|---:|---:|---:|
| Score medio | 52,9 | 49,1 | 52,8 |
| Diferencia frente a Fast KVzip | | | +3,8 |

Diferencia media frente a Fast KVzip segun ratio de presupuesto de cache:

| Ratio de presupuesto | 0,75 | 0,5 | 0,4 | 0,3 | 0,2 | 0,1 |
|---|---:|---:|---:|---:|---:|---:|
| Este modelo | +1,73 | +2,35 | +2,71 | +2,57 | +4,36 | +10,02 |

Resultados por panel (media sobre los ratios; headroom = cache completa menos linea base a ratio 0,2):

| Panel | Headroom | Este modelo |
|---|---:|---:|
| Retr.KV | +23,0 | +20,67 |
| Code.RepoQA | +0,9 | +6,07 |
| Retr.PrefSuf | +10,8 | +5,27 |
| Retr.MultiHop | -5,0 | +4,97 |
| GSM8K | +7,0 | +3,00 |
| MRCR | +21,5 | +2,62 |
| SQuAD | +0,6 | +1,90 |
| En.MultiChoice | +6,9 | +1,87 |
| En.Summary | +0,3 | +1,20 |
| En.QA | -4,6 | -0,25 |
| Math.Find | +0,8 | -1,20 |
| ICL.ManyShot | +4,8 | -1,78 |

Ablaciones y controles (score medio sobre los mismos 70 pares):

| Configuracion | Score medio |
|---|---:|
| Full KV | 52,9 |
| Este modelo | 52,8 |
| Uncalib. (sin calibracion de logits) | 52,0 |
| Evicted (solo posiciones expulsadas) | 51,9 |
| M=2 | 51,8 |
| M=8 | 51,5 |
| Fast KVzip baseline | 49,1 |
| Trazas aleatorias con norma ajustada | 48,2 |

## Requisitos de hardware

- VRAM del constructor: el checkpoint ocupa 0,4 GB en disco; en memoria, 51,88 M de parametros en fp16 suponen aproximadamente 0,1 GB, mas los estados de activacion durante la inferencia.
- VRAM total: dominada por el backbone Qwen2.5-7B-Instruct-1M (unos 14-15 GB en bf16 para los pesos, mas la cache KV comprimida). No se han publicado mediciones concretas de VRAM total en la informacion disponible.
- GPU recomendadas: no disponible en la model card. Por tamano del backbone, encaja en A100, H100, L40S o RTX 4090 para inferencia en bf16; en GPUs de consumo con menos VRAM requeriria cuantizacion del backbone (no documentada para este adaptador).
- Opciones de despliegue: la carga se realiza con `duetkv.core.episodic_constructor.build_constructor_from_ckpt` y requiere los argumentos `-g fastkvzip --level pair --duet_kv_layout evict`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Score medio (70 pares) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| DuetKV constructor (este modelo) | 51,88 M (adaptador) | Depende de Qwen2.5-7B-Instruct-1M (hasta 1M) | 52,8 | Apache 2.0 | Hugging Face |
| Fast KVzip (politica base) | Politica de expulsion | Depende del backbone | 49,1 | No disponible | Repositorio GitHub |
| Cache completa (Full KV) | Backbone completo | Hasta 1M | 52,9 | No disponible | Referencia |
| DuetKV Uncalib. | 51,88 M | Depende del backbone | 52,0 | Apache 2.0 | Hugging Face |
| DuetKV M=2 | 51,88 M (configuracion M=2) | Depende del backbone | 51,8 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: solo funciona junto al backbone Qwen/Qwen2.5-7B-Instruct-1M y a la politica base Fast KVzip, cuyos pesos no se incluyen en el repositorio.
- La mejora es desigual: en En.QA (-0,25), Math.Find (-1,20) e ICL.ManyShot (-1,78) el rendimiento es ligeramente inferior al de Fast KVzip.
- La ganancia desaparece cuando un contexto corto coincide con un presupuesto ajustado: las trazas superarian el 40% del presupuesto retenido que tienen permitido y esos segmentos vuelven a la politica base.
- La cardinalidad de trazas no es monotonicamente beneficiosa: M=2 (51,8) y M=8 (51,5) rinden peor que la configuracion por defecto (52,8) porque las trazas adicionales desplazan estados KV exactos.
- Dependencia estricta del scorer `fastkvzip` y de la estructura de presupuesto `pair`: la linea base debe ser una ejecucion `--duet_off` del mismo scorer.
- Riesgo de alucinacion y sesgos: no documentados especificamente para el constructor; los hereda del backbone Qwen2.5-7B-Instruct-1M.
- Idiomas soportados: no disponibles en la model card; dependen del backbone.
- Uso comercial: permitido bajo Apache 2.0, sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZengXiangyu/duetkv-ckpt-qwen25-7b
- Backbone: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Corpus de entrenamiento: https://huggingface.co/datasets/ZengXiangyu/duetkv-corpus-qwen25-7b
- Fast KVzip (repositorio): https://github.com/Janghyun1230/FastKVzip
- Variante Uncalib.: https://huggingface.co/ZengXiangyu/duetkv-ckpt-qwen25-7b-uncalib
- Variante Evicted: https://huggingface.co/ZengXiangyu/duetkv-ckpt-qwen25-7b-evicted
- Variante M=2: https://huggingface.co/ZengXiangyu/duetkv-ckpt-qwen25-7b-m2
- Variante M=8: https://huggingface.co/ZengXiangyu/duetkv-ckpt-qwen25-7b-m8
- Paper de referencia citado en la model card: arXiv 2601.17668
