# Sqersters/MinVoid-1.7

## Resumen

MinVoid-1.7 es un modelo de lenguaje causal de nivel de byte (byte-level) de tan solo 2,98 millones de parametros, entrenado desde cero por el autor independiente Sqersters. No emplea tokenizador: el texto de entrada se codifica directamente como bytes UTF-8, con un vocabulario de 258 simbolos (bytes 0-255 mas BOS y EOS). Se trata de un decoder-only transformer de 9 capas con 512 tokens de contexto, pensado como experimento de investigacion sobre modelos de lenguaje extremadamente pequenos.

El modelo incorpora dos innovaciones arquitectonicas: GLA (Grouped Latent Attention), que reduce el KV cache almacenando latentes, y XSA (Exclusive Self-Attention), que resta a la salida de atencion su proyeccion sobre el vector de valor propio. El entrenamiento cubre 2.000 millones de tokens con un optimizador hibrido FastNorMuon+AdamW y se realizo en una unica GPU de consumo AMD RX 7600 XT con ROCm.

Su relevancia es fundamentalmente academica y experimental: demuestra que es posible entrenar modelos byte-level desde cero en hardware asequible y sirve como banco de pruebas para tecnicas de atencion eficiente. No esta pensado para uso en produccion ni para tareas reales de generacion de texto de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con GLA (Grouped Latent Attention) y XSA (Exclusive Self-Attention) |
| Parametros totales | 2.984.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado principalmente con texto en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con codigo custom en `modeling_minvoid.py`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 9 capas con `d_model` de 128, 4 cabezas de consulta (`d_head` 32) y 2 cabezas latentes en GLA (`d_latent` 64), lo que reduce el KV cache a 128 valores por token y capa. Aplica RMSNorm sobre q y k antes de RoPE (theta 10000), usa FFN SwiGLU con hidden de 704 (5,5x `d_model`), normalizacion RMSNorm en bloque paralelo (una norma compartida alimenta atencion y FFN) e inicializacion estilo muP. Las embeddings de entrada y salida estan atadas.

El entrenamiento cubre 1.999.994.880 tokens con batch de 32 y secuencia de 512, en bf16 con schedule coseno. Emplea el optimizador hibrido FastNorMuon+AdamW: NorMuon (lr 0,02, momentum/beta2 0,95, weight decay 0,01) sobre los pesos 2D ocultos con Newton-Schulz por lotes agrupados por forma, y Adam (lr 6e-4) sobre la embedding atada y las ganancias de norma. El corpus mezcla texto en ingles: light novels, TinyStories, wikitext-103, wikipedia-markdown, OASST1, datos de instruccion alpaca/dolly, conversaciones cotidianas, problemas matematicos estilo GSM8K, MathInstruct, OpenMathReasoning-CoT, diccionarios, citas y datos de ciencia/QA (sciq, openbookqa, qasc, commonsense_qa, camel-ai, squad, boolq, trivia_qa, cosmopedia-100k). Los splits de evaluacion se excluyen y el corpus se escribe en fragmentos barajados de ~4 MB. Se entreno en una AMD RX 7600 XT con ROCm.

## Capacidades

- Generacion de texto causal a nivel de byte, sin tokenizador.
- Razonamiento basico y respuesta a preguntas de cultura general muy limitada por su tamano.
- Aritmetica simple y problemas matematicos de palabras (entrenado con GSM8K-style y MathInstruct).
- Datos de ciencia y QA de opcion multiple (sciq, openbookqa, qasc, commonsense_qa).
- Capacidad multilingue: no disponible; el corpus es predominantemente en ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.
- Generacion mediante `generate_bytes` con temperatura y top-k.

## Casos de uso

- Investigacion sobre modelos byte-level: sirve como referencia reproducible para estudiar como aprenden los modelos sin tokenizador y con vocabulario de 258 simbolos, partiendo de un entrenamiento documentado en hardware de consumo.
- Estudio de atencion eficiente: GLA y XSA son componentes poco comunes; el modelo permite medir su impacto en calidad y en tamano de KV cache frente a atencion estandar en un regimen de parametros muy bajo.
- Banco de pruebas de optimizadores: el hibrido FastNorMuon+AdamW se puede reproducir y comparar con AdamW puro en un entorno controlado y de bajo coste.
- Generacion de texto de relleno o sintetico para pruebas de pipelines: util para validar integraciones de `transformers` con `trust_remote_code` y pesos safetensors sin coste de inferencia significativo.
- Educacion y divulgacion: ejemplo didactico de entrenamiento end-to-end de un LM desde cero, con corpus, hiperparametros y evaluacion publicados.
- Experimentos de destilacion o inicializacion: su tamano minimo permite usarlo como punto de partida en estudios de scaling o como alumno en destilacion.
- Evaluacion de arneses: util para probar `lm-evaluation-harness` y protocolos como ArithMark-3 en modelos de muy bajo rendimiento.

## Benchmarks y rendimiento

Resultados 0-shot segun el protocolo de Open SLM Leaderboard, publicados por el autor:

| Benchmark | Puntuacion |
|---|---|
| HellaSwag (acc_norm) | 28,57 |
| ARC-Easy (acc_norm) | 28,91 |
| ARC-Challenge (acc_norm) | 20,99 |
| Combined ARC | 24,95 |
| PIQA (acc_norm) | 52,94 |
| ArithMark-3 (acc_norm) | 31,70 |
| Int Index | 4,49 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (2,98 M de parametros); cabe holgadamente en cualquier GPU moderna e incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte de `transformers`; el autor entreno en una AMD RX 7600 XT (8 GB) con ROCm, por lo que la inferencia es viable en ese mismo hardware.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (carga `modeling_minvoid.py`); el repositorio incluye `run.py` para ejecucion directa. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia de categoria, los modelos byte-level de muy bajo parametraje (por ejemplo variantes de TinyStories o modelos de menos de 10 M de parametros) son el grupo natural de comparacion, pero no se aportan cifras de parametros, contexto, rendimiento ni licencia de alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MinVoid-1.7 | 2,98 M | 512 | Apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en tareas estandar: PIQA 52,94 y HellaSwag 28,57 estan proximos al azar; no es apto para generacion de texto util en produccion.
- Riesgo elevado de alucinacion y de texto incoherente, especialmente fuera de los dominios del corpus (light novels, TinyStories, QA cientifico).
- Contexto muy limitado (512 tokens) y vocabulario de 258 simbolos, lo que implica secuencias largas en bytes y mayor coste relativo por token de texto.
- Idiomas: el corpus es predominantemente en ingles; el rendimiento en castellano no esta evaluado y probablemente sea muy deficiente.
- Sesgos conocidos: no documentados por el autor; al entrenarse con corpus mixtos de internet y light novels, puede reproducir sesgos de esas fuentes.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisar `modeling_minvoid.py` antes de usarlo en entornos sensibles.
- Licencia Apache-2.0 permite uso comercial, pero el rendimiento del modelo hace inviable su uso en produccion real.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de inferencia habituales (llama.cpp, vLLM), lo que limita su despliegue fuera de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/Sqersters/MinVoid-1.7
- Paper FastNorMuon: https://arxiv.org/abs/2510.05491
- Paper Grouped Latent Attention (GLA): https://arxiv.org/abs/2505.21487
- Paper Exclusive Self-Attention (XSA): https://arxiv.org/abs/2603.09078
- Open SLM Leaderboard: no disponible como enlace directo en la informacion proporcionada
