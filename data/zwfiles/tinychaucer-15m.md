# zwfiles/tinychaucer-15m

## Resumen

TinyChaucer-15M es un modelo de lenguaje de dominio muy concreto: inglés medio (Middle English, codigo `enm`), preentrenado desde cero por el autor zwfiles sobre textos de Project Gutenberg. Pese al nombre "15M" de la guia original, el checkpoint tiene 12.587.904 parametros. Su proposito es didactico: ilustra el ciclo completo de preentrenamiento (limpieza de corpus, tokenizador BPE propio, empaquetado de secuencias, arquitectura estilo Llama y schedule Warmup-Stable-Decay) a una escala reproducible en minutos en una unica GPU NVIDIA L4 de Google Colab (87 segundos de entrenamiento).

Arquitectonicamente es un transformer decoder-only de 6 capas, hidden size 384, contexto de 512 tokens, RoPE, RMSNorm, SwiGLU, atencion con query grouping (6 cabezas de query y 2 de key/value) y embeddings de entrada/salida compartidos. El vocabulario es un BPE byte-level de 8.192 tokens entrenado sobre el propio corpus, de modo que caracteres como `þ` y grafias como *knyght* o *thurgh* tienen tokens propios. Se entreno con 2,35M de tokens procedentes de 11 volumenes de Gutenberg (unos 7,9M de caracteres tras limpieza), alcanzando una perdida de validacion de 3,839 (perplejidad 46,5).

Es relevante ahora como material de ensenanza y como ejemplo minimo de pipeline de preentrenamiento reproducible, no como modelo de produccion: es un modelo base (no chat), sin capacidad de seguir instrucciones ni de retener hechos, y su unico idioma es el ingles medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RoPE, RMSNorm, SwiGLU, GQA 6Q/2KV, 6 capas, hidden size 384, embeddings atados) |
| Parametros totales | 12.587.904 (12,6M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF F16 y Q8_0 (distribuidos en el repo y en Ollama) |
| Idiomas soportados | Ingles medio (`enm`); mezcla residual de ingles moderno por las ediciones de Malory y las introducciones/glosas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama en miniatura: 6 capas transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU en la MLP, embeddings rotatorios (RoPE) para codificar posiciones y atencion agrupada con 6 cabezas de query y 2 de key/value. Los embeddings de entrada y salida estan atados, lo que reduce el recuento de parametros. El tokenizador es un BPE byte-level de 8.192 tokens entrenado sobre el propio corpus, lo que permite representar caracteres del ingles medio como `þ`; el caracter `ȝ`, mas raro, queda almacenado como sus dos bytes UTF-8.

El corpus consta de 11 volumenes de dominio publico de Project Gutenberg (Canterbury Tales, Morte Darthur 1 y 2, Sir Gawain, The Forme of Cury, Piers Plowman 1 y 2, tres volumenes de Chaucer y Confessio Amantis de Gower), con unos 7,9M de caracteres tras limpieza y 2,35M de tokens. La limpieza elimina cabeceras y licencias de Gutenberg, numeros de linea, marcas de nota al pie y notas de variantes textuales de las ediciones de Skeat y Macaulay; no se eliminan las introducciones ni glosas en ingles moderno, y Malory esta en grafia moderna, de ahi la mezcla de ingles medio y moderno en la salida. Los bloques de 512 tokens se barajaron y se dividieron 95/5 en entrenamiento y validacion (los bloques de validacion provienen de los mismos libros).

El entrenamiento se realizo en una NVIDIA L4 de Google Colab con autocast bf16, 1.360 pasos (5 epocas x 272 lotes de 16 x 512 tokens, unos 8k tokens por paso), optimizador AdamW con betas (0,9; 0,95), weight decay 0,1 y grad clip 1,0. El schedule de learning rate es Warmup-Stable-Decay: warmup lineal del 10% hasta 1e-3, fase estable del 75% y decaimiento final; solo la fase final de decaimiento (ultimo 15% de pasos) llevo la perdida de validacion de 4,04 a 3,84.

## Capacidades

- Generacion de texto en ingles medio: continuacion de lineas, discursos, pasajes narrativos y recetas a partir de un prefijo.
- Modelado de la forma de textos medievales concretos: prosa arturica, poesia de Chaucer y Gower, recetas de *The Forme of Cury*.
- Tokenizacion especifica de caracteres y grafias del ingles medio (`þ`, *knyght*, *thurgh*).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo de chat ni sigue instrucciones: es un modelo base.
- No dispone de modo de razonamiento (etiquetas think), vision, audio ni otras modalidades.
- Capacidad multilingue limitada al ingles medio, con contaminacion de ingles moderno.

## Casos de uso

- Ensenanza de preentrenamiento de LLM: el modelo y su tutorial permiten reproducir en minutos, en una L4 de Colab, todo el ciclo (limpieza de corpus, tokenizador BPE, empaquetado de secuencias, arquitectura Llama, schedule WSD) y estudiar el efecto del decaimiento de learning rate sobre la perdida de validacion.
- Generacion de texto de estilo medieval para prototipos creativos: dado un prefijo como "Whan that Aprille with his shoures soote", el modelo continua en ingles medio; util para demos, juegos o ficcion ambientada en la epoca.
- Estudio de tokenizacion de lenguas historicas: el BPE de 8.192 tokens entrenado sobre el corpus sirve para analizar como se segmentan grafias medievales y caracteres obsoletos frente a tokenizadores modernos.
- Experimentos academicos de scaling a escala minima: con 12,6M de parametros y 2,35M de tokens es un banco de pruebas barato para comparar schedules de LR, inicializacion o variantes de atencion.
- Generacion de recetas historicas sinteticas: el modelo ha aprendido la forma de *The Forme of Cury* y produce continuaciones con estructura de receta (ingredientes, instrucciones, titulos de seccion), util como ejemplo de modelado de dominio.
- Pruebas de despliegue en Ollama y llama.cpp: al publicarse en GGUF F16 (25 MB) y Q8_0 (14 MB), sirve para validar pipelines de inferencia local y cuantizacion con un modelo de huella minima.
- Demostracion de fine-tuning o evaluacion de perplejidad en corpus historicos: la perdida de validacion de 3,839 (perplejidad 46,5) sobre bloques del mismo corpus sirve como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion y su perplejidad sobre el conjunto de validacion interno:

| Metrica | Valor |
|---|---|
| Perdida de validacion (bloques 5% held-out del mismo corpus) | 3,839 |
| Perplejidad de validacion | 46,5 |
| Perdida antes del decaimiento final de LR | 4,04 |
| Tokens de entrenamiento | 2,35M |
| Pasos de entrenamiento | 1.360 (5 epocas) |
| Tiempo de entrenamiento | 87 segundos en 1 x NVIDIA L4 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F16 (pesos de unos 25 MB) y unos 14 MB en Q8_0; el modelo cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (por ejemplo RTX 3060 o superior) o incluso CPU es suficiente. El entrenamiento se realizo en una NVIDIA L4 de Google Colab.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: Ollama (`ollama run zwfiles/tinychaucer` o `ollama run hf.co/zwfiles/tinychaucer-15m:F16`), llama.cpp con los GGUF del repo, transformers (`AutoTokenizer` + `AutoModelForCausalLM`), text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (12,6M de parametros y contexto de 512 tokens) la inferencia es del orden de milisegundos por token en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia de categoria, los modelos de juguete preentrenados desde cero con fines didacticos (por ejemplo, los ejemplos tipo nanoGPT o GPT minimos de 10-20M de parametros) comparten escala y proposito, pero no se dispone de datos comparativos verificables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyChaucer-15M | 12,6M | 512 | Ingles medio | Apache 2.0 | Hugging Face, Ollama, GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no sigue instrucciones ni responde preguntas; solo continua texto.
- No retiene hechos: el corpus es de 2,35M de tokens de literatura medieval, por lo que no tiene conocimiento factual util.
- Mezcla de ingles medio y moderno: Malory esta en grafia moderna y no se eliminaron introducciones ni glosas en ingles moderno de las ediciones, de modo que la salida puede contaminarse con ingles moderno.
- Contexto muy corto (512 tokens), insuficiente para tareas que requieran documentos largos.
- Riesgo de alucinacion alto en el sentido de que genera texto plausible pero sin base factual; ademas, la validacion proviene de los mismos libros que el entrenamiento, por lo que la perplejidad reportada no mide generalizacion a textos nuevos.
- Sesgos: hereda los sesgos y el vocabulario de las ediciones de Gutenberg del siglo XIX y principios del XX, incluidas sus convenciones editoriales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para produccion por su escala, su dominio y su falta de instruccion.
- El nombre "15M" no coincide con el recuento real de parametros (12,6M); conviene usar la cifra real en documentacion tecnica.
- El tokenizador no representa `ȝ` como token unico (queda como dos bytes UTF-8), lo que puede degradar la generacion en textos que lo usen intensivamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zwfiles/tinychaucer-15m
- Tutorial para principiantes (incluido en el repo): https://huggingface.co/zwfiles/tinychaucer-15m/blob/main/tutorial/README.md
- Muestras de generacion (samples.json en el repo): https://huggingface.co/zwfiles/tinychaucer-15m/blob/main/samples.json
- Corpus de Project Gutenberg citado en la model card:
  - The Canterbury Tales: https://www.gutenberg.org/ebooks/22120
  - Morte Darthur 1: https://www.gutenberg.org/ebooks/1251
  - Morte Darthur 2: https://www.gutenberg.org/ebooks/1252
  - Sir Gawain: https://www.gutenberg.org/ebooks/14568
  - The Forme of Cury: https://www.gutenberg.org/ebooks/8102
  - Piers Plowman 1: https://www.gutenberg.org/ebooks/43660
  - Chaucer vol. 1 (Romaunt, Minor Poems): https://www.gutenberg.org/ebooks/43089
  - Chaucer vol. 2 (Boece, Troilus): https://www.gutenberg.org/ebooks/44833
  - Chaucer vol. 3 (Fame, Legend, Astrolabe): https://www.gutenberg.org/ebooks/45027
  - Gower, Confessio Amantis: https://www.gutenberg.org/ebooks/266
  - Piers Plowman 2: https://www.gutenberg.org/ebooks/43661
- Ollama: `ollama run zwfiles/tinychaucer` (F16, 25 MB) y `zwfiles/tinychaucer:q8_0` (14 MB); tambien `ollama run hf.co/zwfiles/tinychaucer-15m:F16`
