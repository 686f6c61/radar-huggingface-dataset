# Ygaraty/ygaraty-en-ptbr-60m

## Resumen

ygaraty-en-ptbr-60m es un modelo de traduccion automatica ingles a portugues de Brasil (en → pt-BR) de arquitectura transformer encoder-decoder, desarrollado por Ygaraty y entrenado desde cero con un motor nativo ROCm/HIP para GPU AMD, sin dependencias de PyTorch, JAX ni TensorFlow durante el entrenamiento. Cuenta con 60.456.960 parametros y una ventana de trabajo de hasta 128 tokens por segmento, y se distribuye en formato safetensors.

El modelo resuelve la traduccion neuronal de frases y parrafos cortos con un coste de entrenamiento muy bajo: 4 horas y 36 minutos en GPUs AMD Instinct MI325X/MI300X, con un gasto total declarado de 14,84 dolares (11,92 dolares equivalentes en MI300X). Su relevancia actual radica en que iguala o supera ligeramente a Argos Translate `en_pb` 1.9, de tamano similar, en chrF y chrF2++ sobre FLORES-200, y en que demuestra un flujo de entrenamiento completo fuera del ecosistema CUDA.

La ficha se apoya exclusivamente en los datos publicados en la model card y en los metadatos del Hub; los resultados de benchmarks son declarados por el autor y no estan verificados por un tercero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Pre-LN, 6 capas de encoder + 6 capas de decoder, d_model=512, d_ff=2048, 8 cabezas, FFN con ReLU, codificacion posicional sinusoidal, tok_emb y lm_head con pesos compartidos |
| Parametros totales | 60.456.960 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado con buckets de longitud 32 / 64 / 128; hasta 126 tokens fuente por segmento |
| Tipos de cuantizacion | No disponible (se distribuye en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (en) como origen y portugues de Brasil (pt-BR) como destino |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (241,84 MB en FP32); tokenizador SentencePiece Unigram (`spm32k.model`) |
| Vocabulario | 32.000 tokens (PAD=0, BOS=1, EOS=2, UNK=3) |
| Tamano del repositorio | 0,2 GB |
| Pipeline | translation |
| Motor de entrenamiento | Ygaraty nativo ROCm/HIP en BF16, con optimizador Muon hibrido en GPU + AdamW |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder clasico de tipo base, con 6 capas en el encoder y 6 en el decoder, dimension oculta de 512, capa feed-forward de 2048, 8 cabezas de atencion, activacion ReLU y codificacion posicional sinusoidal. Los pesos de la matriz de embeddings del tokenizador y de la cabeza de lenguaje estan compartidos. El tokenizador es SentencePiece Unigram con vocabulario de 32.000 piezas.

El entrenamiento se realizo desde cero en 64.000 pasos sobre 8.257.221 pares en → pt-BR de 13 fuentes abiertas, incluyendo Wikipedia, Wikinews y Wikivoyage en pt-BR mediante retro-traduccion, SciELO con licencia CC-BY, Wikimedia CX, Global Voices, WikiMatrix, datos conversacionales de Argos/CC0, DGT y Europarl. El conjunto se decontamino de forma exacta y con ventana de 13 palabras frente a FLORES-200 `dev` y `devtest`. La optimizacion empleo Muon hibrido en GPU con ortogonalizacion de Newton-Schulz quintica de 5 pasos en FP32 y momento de Nesterov para las matrices ocultas 2D, AdamW para embeddings y LayerNorms, programacion de learning rate coseno y SWA en linea. No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Traduccion de texto de ingles a portugues de Brasil, orientada a frases y parrafos cortos (hasta 126 tokens fuente por segmento).
- Decodificacion por busqueda de haz (beam search) con control de penalizacion de longitud (`beam_size=4`, `length_penalty` configurable, con 1.2 ajustado sobre el conjunto `dev` de FLORES).
- Inferencia en tres entornos: PyTorch sobre CPU, CUDA o Apple MPS; y un modo sin PyTorch basado unicamente en NumPy.
- Ejecucion reproducible en GPU AMD mediante ROCm/HIP durante el entrenamiento; la inferencia documentada cubre CPU, CUDA y MPS.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo think.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo procesa frases y parrafos cortos en ingles y devuelve texto en portugues de Brasil; es adecuado para localizar guias, articulos y fichas de producto siempre que se dividan en segmentos de hasta 126 tokens.
- Localizacion de interfaces y cadenas de aplicacion: con 60 millones de parametros y pesos FP32 de 241,84 MB, se puede ejecutar en el mismo servidor que los servicios de la aplicacion, traduciendo cadenas cortas con latencia baja.
- Traduccion de noticias y contenidos enciclopedicos: el dominio de entrenamiento incluye Wikipedia, Wikinews, Wikivoyage, Global Voices y Wikimedia CX, por lo que es especialmente afin a texto divulgativo y enciclopedico.
- Traduccion de articulos cientificos para investigadores: la inclusion de SciELO CC-BY y Europarl le permite manejar registros academicos e institucionales en ingles hacia portugues de Brasil.
- Traduccion de conversaciones de asistencia: el dataset incluye pares conversacionales de Argos/CC0; conviene preprocesar los signos de exclamacion (`!`) porque el tokenizador los mapea a UNK.
- Integracion en pipelines de procesamiento masivo sin GPU: la posibilidad de inferir solo con NumPy y safetensors permite traducir lotes de documentos en servidores sin dependencias de frameworks profundos.
- Evaluacion comparativa de investigacion: sirve como referencia reproducible de entrenamiento con Muon hibrido en ROCm frente a Argos Translate y OPUS-MT en FLORES-200.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre FLORES-200 `devtest` (`eng_Latn → por_Latn`, 1.012 frases), evaluados con sacrebleu 2.6.0, tokenizacion 13a, `beam_size=4` y `max_len=128`. Los valores no estan verificados por un tercero.

| Modelo | Parametros | BLEU-4 | chrF | chrF2++ | Notas |
|---|---:|---:|---:|---:|---|
| OPUS-MT `tc-big-en-pt` (`>>pob<<`) | ~234M | 48,72 | 70,46 | 68,78 | Referencia 4x mayor |
| ygaraty-en-ptbr-60m (`lp=1.2`) | 60,45M | 45,20 | 68,84 | 66,92 | `lp=1.2` ajustado solo sobre FLORES `dev` |
| Argos Translate `en_pb` 1.9 | ~60M | 45,22 | 68,71 | 66,81 | Mismo tamano Transformer-Base 6+6 |
| ygaraty-en-ptbr-60m (`lp=0.6`) | 60,45M | 45,02 | 68,74 | 66,81 | Penalizacion de longitud por defecto |

Segun la model card, el modelo supera a Argos Translate `en_pb` 1.9 en chrF (68,84 frente a 68,71) y chrF2++ (66,92 frente a 66,81), y queda practicamente igualado en BLEU-4 (45,20 frente a 45,22). Frente a OPUS-MT `tc-big-en-pt`, que tiene aproximadamente el cuadruple de parametros, mantiene una diferencia de 3,52 puntos de BLEU-4.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP32 de 241,84 MB, el modelo cabe holgadamente en memoria unificada de CPU; en GPU el consumo base de pesos es de aproximadamente 0,24 GB mas las activaciones, por lo que cualquier GPU con 2 GB o mas de VRAM es suficiente no documentado de forma oficial.
- GPU recomendadas: no se publican requisitos especificos; por tamano, cualquier GPU consumer moderna como RTX 3060, RTX 4060 o superiores es mas que suficiente. El entrenamiento se realizo en AMD Instinct MI325X/MI300X con ROCm/HIP.
- Cabe en GPU de consumo: si, por el reducido numero de parametros (60,45M).
- Opciones de despliegue: el autor proporciona scripts propios de inferencia en PyTorch (CPU, CUDA y Apple MPS) y un modo sin PyTorch basado en NumPy, safetensors y SentencePiece. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU-4 (FLORES en→pt) | chrF (FLORES en→pt) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| ygaraty-en-ptbr-60m | 60,45M | 128 tokens (126 fuente) | 45,20 | 68,84 | CC-BY-SA-4.0 | Hugging Face (Ygaraty/ygaraty-en-ptbr-60m) |
| Argos Translate `en_pb` 1.9 | ~60M | No disponible | 45,22 | 68,71 | No disponible en la informacion | Paquete Argos Translate |
| OPUS-MT `tc-big-en-pt` (`>>pob<<`) | ~234M | No disponible | 48,72 | 70,46 | No disponible en la informacion | Hugging Face (Helsinki-NLP) |

La comparativa se limita a los datos de la model card: ygaraty-en-ptbr-60m iguala en BLEU-4 a Argos Translate con el mismo orden de parametros y queda por debajo de OPUS-MT `tc-big-en-pt`, que es unas cuatro veces mayor.

## Limitaciones y advertencias

- Problema del tokenizador con el signo de exclamacion: `spm32k.model` se entreno con `character_coverage=0.9995` y sin `--byte_fallback=true`, por lo que `!` se mapea a UNK (`⁇`). En entradas conversacionales con `!` conviene sustituirlo por `.` antes de codificar o tratarlo en postprocesado hasta la version `v3.1` del tokenizador con byte-fallback.
- Longitud de secuencia: entrenado con buckets de 32, 64 y 128 y un maximo de 126 tokens fuente por segmento; los parrafos largos deben dividirse en frases antes de traducir.
- Riesgo de alucinacion y deriva de traduccion: como cualquier modelo NMT de 60 millones de parametros, puede omitir matices o introducir terminos incorrectos en dominios fuera de su conjunto de entrenamiento; no se documenta verificacion automatica de calidad.
- Sesgos: no se publica un analisis de sesgos; el dominio de entrenamiento esta sesgado hacia texto enciclopedico, cientifico y de noticias, con menor presencia de registro coloquial.
- Licencia: CC-BY-SA-4.0 exige atribucion y que las obras derivadas se compartan bajo la misma licencia, lo que condiciona el uso comercial y la distribucion de productos derivados.
- Resultados no verificados: las metricas de FLORES-200 son declaradas por el autor y no cuentan con verificacion independiente.
- Ausencia de soporte de cuantizacion y de despliegue estandar: no hay versiones GGUF, GPTQ ni integraciones documentadas con servidores de inferencia habituales.
- Modelo muy reciente: publicado en el Hub el 29 de diciembre de 2026, sin descargas ni likes registrados en el momento de consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ygaraty/ygaraty-en-ptbr-60m
- Repositorio del motor Ygaraty: https://github.com/ygaraty/ygaraty
- Dataset de evaluacion FLORES-200: https://huggingface.co/datasets/facebook/flores
- Referencia de evaluacion sacreBLEU (sacrebleu 2.6.0): no disponible como enlace en la informacion proporcionada
- Pagina de OPUS-MT `tc-big-en-pt` (Helsinki-NLP): no disponible como enlace en la informacion proporcionada
- Archivo de atribucion de datasets (`ATTRIBUTION.md`): disponible dentro del repositorio del modelo en Hugging Face
