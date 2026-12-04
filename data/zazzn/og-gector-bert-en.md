# zazzn/og-gector-bert-en

## Resumen

og-gector-bert-en es un modelo de corrección gramatical (GEC, *grammatical error correction*) en inglés desarrollado por el usuario zazzn como componente del proyecto OGrammar, una extensión de navegador y aplicación de escritorio que corrige texto sin enviar datos a servidores externos. Se trata de un *sequence tagger* de la familia GECToR construido sobre un codificador BERT-base-cased con 990 etiquetas de edición, afinado a partir de proofbird/gector-bert-en v1.2.2. La versión publicada (v1.0.0, etiquetada internamente como E4) sustituye únicamente los pesos del modelo base, manteniendo idéntico el grafo ONNX, el tokenizador, el vocabulario y todos los ficheros del *bundle*.

El modelo resuelve el problema de la corrección gramatical local y de baja latencia: procesa una frase en aproximadamente 4-5 ms por frase en CPU con cuantización int8 y cuatro hilos, lo que lo hace viable en navegador mediante onnxruntime-web/wasm o en aplicaciones de escritorio mediante el *crate* Rust `ort`. No requiere GPU ni conexión de red en tiempo de inferencia.

Su relevancia actual radica en la mejora medible frente a su predecesor: sobre 245 casos retenidos (*pool2*) eleva los aciertos exactos de 213 a 236 y los errores corregidos de 68 a 91, reduciendo simultáneamente los cambios incorrectos en texto limpio de 18 a 8 sobre 2.000 frases de Leipzig. El modelo es específico para inglés y su licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base-cased con cabeza de etiquetado GECToR (990 etiquetas de edición + cabeza de detección de error de 2 clases) |
| Parametros totales | no disponible (el fichero fp32 ONNX ocupa 434.210.042 bytes; el int8, 109.339.023 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo opera por frases; el pipeline divide el texto en frases y palabras) |
| Tipos de cuantizacion | fp32 (`model.onnx`) y QInt8 dinámica (`model.int8.onnx`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, atención SDPA); también ficheros auxiliares JSON y vocabulario WordPiece |
| Tamano del repo | 0,5 GB |
| Modelo base | proofbird/gector-bert-en v1.2.2 |
| Pipeline | token-classification |
| Latencia (CPU, int8, 4 hilos) | 4,84 ms de media por frase |

## Arquitectura y entrenamiento

La arquitectura es un *sequence tagger* GECToR: un codificador BERT-base-cased que, para cada palabra (evaluando solo el primer *word-piece* de cada una), produce una distribución sobre 990 etiquetas de edición que codifican transformaciones léxicas y gramaticales, junto con una cabeza binaria de detección de error (`logits_d`). El pipeline aplica hasta 5 pasadas de etiquetado, acepta una edición solo si su probabilidad es al menos 0,7, y posteriormente aplica *guards* que protegen fragmentos como URLs, código, identificadores y nombres, además de reglas específicas en `gector-guards.json`, reensamblando el texto con el espaciado original. Las entradas son `input_ids` y `attention_mask` (int64, `[batch, seq]`); las salidas son `logits_labels` `[batch, seq, 990]` y `logits_d` `[batch, seq, 2]`.

El entrenamiento parte de los pesos de v1.2.2 recuperados desde el ONNX publicado a PyTorch (201 tensores, con logits fp32 coincidentes hasta ~1e-5) y aplica un *fine-tuning* continuado de 1 época con lr 1e-5 (5% warmup, decaimiento lineal), AdamW con weight decay 0.01, batch 64, semilla 1234 y autocast bf16. Se usaron 382.128 registros en 5.971 pasos, todos en inglés y validados pasando cada registro por el propio código de edición de la aplicación. Los datos combinan errores plantados por reglas en frases limpias de Leipzig, Tatoeba y fuentes wiki/web (concordancia, artículos, mayúsculas, palabras duplicadas, formas verbales, confundibles, número nominal), 14.451 positivos dirigidos a las construcciones nuevas, 4.007 negativos de contraste (frases correctas que comparten cada disparador) y 1.043 frases más 361 segmentos de negativos difíciles seleccionados con un juez `deepseek-flash`. Los registros de palabra duplicada se usaron a mitad de peso y no se incluyeron registros de palabra omitida. La exportación se hizo a ONNX opset 17 con atención SDPA y cuantización dinámica QInt8 mediante `onnxruntime.quantization.quantize_dynamic`. El entrenamiento se ejecutó en una NVIDIA RTX 3080 con un pico de 4,2 GB y duró 431 segundos. La comprobación de contaminación reportó 0.

## Capacidades

- Corrección gramatical en inglés: concordancia sujeto-verbo, artículos, mayúsculas, palabras duplicadas, formas verbales, confundibles y número nominal.
- Detección de error por palabra mediante cabeza binaria, con umbral configurable (`min_error_prob` por defecto 0.7).
- Etiquetado de ediciones léxicas: 990 etiquetas que incluyen sustituciones, inserciones y transformaciones de forma verbal.
- Ejecución local en CPU sin envío de texto a servidores, apta para navegador (onnxruntime-web/wasm) y escritorio (Rust `ort`).
- Protección de fragmentos sensibles mediante *guards*: URLs, código, identificadores y nombres no se modifican.
- Capacidades nuevas respecto a v1.2.2: corrige construcciones como "Did you finished", "could of", "He is engineer", "a MBA", "is a one of", "enjoys to swim", "look forward to hear" y "Release 3.2 have".
- No modifica frases correctas con apariencia similar: "insisted that he leave", "is Professor of Law", "a NATO summit", "it cost".
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades de agente, visión, audio ni modo de pensamiento. Es exclusivamente un corrector gramatical.

## Casos de uso

- Corrección en tiempo real en el navegador: la extensión OGrammar descarga `model.int8.onnx` (109 MB) y `verb-form-vocab.txt` una sola vez, verifica el sha256 y ejecuta la inferencia localmente en unos 4-5 ms por frase, sin que el texto salga del equipo.
- Revisión de correos y documentación en aplicaciones de escritorio: el modelo se integra mediante el *crate* Rust `ort` y corrige párrafos por frases, aplicando las reglas de protección para no alterar URLs ni bloques de código.
- Preprocesado de corpus para entrenamiento: limpieza de texto web (por ejemplo C4) antes de usarlo en pipelines de datos; sobre 30.000 frases de C4 el modelo modifica 577, frente a 829 de v1.2.2, lo que reduce el ruido introducido.
- Herramienta de escritura asistida en editores: dado su bajo coste por frase, puede ejecutarse tras cada pausa de tecleo o al guardar el documento, señalando errores de concordancia y artículos sin bloquear la interfaz.
- Filtrado de calidad en plataformas de contenido generado por usuarios: detección y corrección automática de errores gramaticales en comentarios o publicaciones antes de su publicación, con umbral de confianza ajustable para evitar cambios agresivos.
- Evaluación y anotación lingüística: uso como corrector de referencia en estudios de GEC, con la posibilidad de inspeccionar las etiquetas de edición y las probabilidades por palabra para analizar los tipos de error.
- Integración en pipelines de CI de documentación: corrección de ficheros Markdown o textos de interfaz en inglés como paso previo a la publicación, ejecutándose en CPU en el propio *runner* sin dependencias de GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el pipeline de referencia de la aplicación (guards activos, int8, 4 hilos), comparando v1.0.0 con la base v1.2.2:

| Conjunto | v1.2.2 | v1.0.0 (E4) |
|---|---|---|
| 49 casos de producto: exactos / ponderados / fallos duros | 45 / 120 / 0 | 46 / 122 / 0 |
| pool2 (245 casos retenidos): exactos / ponderados | 213 / 388 | 236 / 411 |
| pool2: errores corregidos (correcciones erróneas); frases correctas modificadas | 68 (5); 0 | 91 (0); 0 |
| Leipzig limpio 2.000: modificadas (erróneas) | 18 (14) | 8 (3) |
| Simple Wikipedia + OASST limpio 2.000: modificadas (erróneas) | 17 (9) | 9 (0) |
| Prosa de documentos nuevos 235: modificadas | 10 | 3 |
| 1.499 errores plantados: corregidos (erróneos) | 1.362 (42) | 1.415 (23) |
| planted2: corregidos (erróneos) | 1.139 (62) | 1.321 (19) |
| heldout 1.000: errores corregidos /500; texto limpio modificado /500 | 315; 9 | 426; 5 |
| probe3 (escrito tras el entrenamiento): errores corregidos /239; correctas modificadas /358 | 74; 0 | 224; 0 |
| C4 web nuevo, 30.000 frases: frases modificadas | 829 | 577 |
| Latencia CPU, media ms por frase (int8, 4 hilos) | 4,93 | 4,84 |

En un juicio ciego por pares sobre 80 frases aleatorias de C4 en las que ambos modelos discrepan, v1.2.2 realizó 14 correcciones reales y 24 cambios erróneos, mientras que v1.0.0 realizó 13 correcciones reales y 4 cambios erróneos. Todos los cambios erróneos que v1.0.0 comete en los conjuntos limpios también los comete v1.2.2. El autor advierte que el ruido de semilla mueve los cambios erróneos en texto limpio entre 3 y 5 y el recall en torno a ±8, por lo que diferencias menores no deben considerarse resultados.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; la inferencia está diseñada para CPU. El fichero int8 ocupa 109 MB y el fp32 434 MB, por lo que la memoria de trabajo es del orden de cientos de MB.
- GPU recomendadas: no aplica para inferencia. El entrenamiento se realizó en una NVIDIA RTX 3080 con un pico de 4,2 GB.
- Cabe en cualquier GPU de consumo, pero no es su objetivo; también funciona en CPU de portátil y en navegador.
- Opciones de despliegue: onnxruntime (Python), onnxruntime-web/wasm (navegador), *crate* Rust `ort` (escritorio). El runner de referencia es `quickstart.py`, que usa `model.onnx` fp32 y requiere `onnxruntime`, `tokenizers`, `huggingface_hub` y `numpy`.
- Latencia y throughput: 4,84 ms de media por frase en CPU con int8 y 4 hilos; el coste escala con el número de frases, ya que el pipeline procesa frase a frase con hasta 5 pasadas de etiquetado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zazzn/og-gector-bert-en | no disponible (BERT-base) | por frase | GECToR sobre BERT-base-cased, 990 etiquetas | Apache 2.0 | ONNX en Hugging Face |
| proofbird/gector-bert-en v1.2.2 | no disponible (BERT-base) | por frase | GECToR sobre BERT-base-cased | no disponible en la información proporcionada | Hugging Face |
| Correctores generativos basados en LLM (por ejemplo, variantes de la familia Llama o Qwen ajustadas para GEC) | miles de millones | miles de tokens | generación seq2seq | variable según modelo | requieren GPU o cuantización agresiva |

La comparación con correctores generativos no puede cuantificarse con los datos disponibles: la model card solo ofrece métricas frente a v1.2.2. La ventaja diferencial de este modelo es el coste de inferencia (milisegundos en CPU) y la ausencia de envío de datos, frente al mayor coste y latencia de un LLM generativo.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, incluido el castellano.
- Modelo especializado en corrección gramatical: no genera texto libre, no razona, no usa herramientas y no procesa imágenes ni audio.
- Riesgo de cambios incorrectos: aunque reducidos, persisten (8 frases modificadas erróneamente sobre 2.000 de Leipzig limpio y 3 de ellas incorrectas). El umbral `min_error_prob` de 0.7 es el principal mecanismo de control.
- Sensibilidad a la semilla: el autor indica que reentrenar con otras semillas mueve los cambios erróneos entre 3 y 5 y el recall en torno a ±8, por lo que las diferencias pequeñas entre versiones no son concluyentes.
- El pipeline aplica *guards* y reglas externas (`gector-guards.json`, `language-rules.json`); el runner `quickstart.py` no incluye los guards de la aplicación, por lo que los resultados pueden diferir de los reportados.
- No se incluyeron registros de palabra omitida en el entrenamiento, lo que limita la corrección de ese tipo de error.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar el aviso de licencia y el fichero de cambios; conviene revisar las condiciones del modelo base proofbird/gector-bert-en, cuya licencia no se detalla en la información proporcionada.
- El repositorio tiene 34 descargas y 0 *likes*, lo que indica poca validación comunitaria independiente más allá de la re-ejecución citada por el autor.
- Los datos de rendimiento provienen del propio autor; no se han publicado resultados en benchmarks estándar de GEC como BEA-2019 o CoNLL-2014.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zazzn/og-gector-bert-en
- Modelo base: https://huggingface.co/proofbird/gector-bert-en
- Proyecto OGrammar: https://github.com/zazzn/ogrammar
