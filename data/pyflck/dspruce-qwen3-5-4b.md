# pyflck/DSpruce-Qwen3.5-4B

## Resumen

DSpruce-Qwen3.5-4B es un modelo borrador (draft model) para decodificacion especulativa sobre Qwen/Qwen3.5-4B, desarrollado por el usuario pyflck. No es un modelo generativo autonomo: se usa junto al modelo objetivo y al codigo de DSpruce para acelerar la inferencia sin alterar la distribucion de salida. Su interes radica en que combina un backbone DFlash de 6 capas (heredado de z-lab/Qwen3.5-4B-DFlash) con una cabeza recurrente con compuerta que corrige los logits de un shortlist de los top-M tokens de cada posicion, manteniendo la distribucion exacta sobre el vocabulario completo (248K tokens) a coste O(Mr) por paso serial.

El checkpoint publica 634.425.856 parametros en el backbone (bf16), mas una cabeza DSpruce de 65,1M en fp32 almacenada en subcarpeta. La verificacion es sin perdida: a temperatura 0 la salida coincide token a token con la decodificacion greedy del modelo objetivo. El horizonte de borrador es K = 31 (bloque de 32) y el modelo esta entrenado solo para texto en ingles.

Es relevante ahora porque los modelos hibridos con capas Gated DeltaNet y modo thinking, como Qwen3.5-4B, tienen cuellos de botella de decodificacion autoregresiva que la especulacion con arboles puede mitigar de forma sustancial: el autor reporta hasta 11,24x de aceleracion sobre decodificacion autoregresiva en Transformers con presupuesto de arbol de 256 nodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model sobre backbone DFlash de 6 capas (paralelo) con cabeza recurrente con compuerta DSpruce (r = 256) |
| Parametros totales | 634.425.856 (backbone, bf16) + 65,1M (cabeza, fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo Qwen3.5-4B; entrenado con secuencias de hasta 3072 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y fp32) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, config.json; dspruce/dspruce_head.safetensors, dspruce/dspruce_config.json) |

Datos adicionales: tamano del repo 1,5 GB; pipeline text-generation; modelo base z-lab/Qwen3.5-4B-DFlash; horizonte de borrador K = 31 (bloque de 32); shortlist M = 128; features del objetivo tomadas de las capas 1, 5, 9, 13, 17, 21, 25 y 29; LM head compartida con el modelo objetivo.

## Arquitectura y entrenamiento

El modelo es un borrador especulativo de dos componentes. El backbone es un DFlash de 6 capas entrenado en paralelo que predice un bloque de 32 tokens (K = 31 de horizonte) condicionado a los hidden states de las capas 1, 5, 9, 13, 17, 21, 25 y 29 del objetivo Qwen3.5-4B. Sobre el se anade una cabeza recurrente con compuerta de estado r = 256 que corrige los logits unicamente del shortlist top-M (M = 128) de cada posicion borradorada, dejando el resto sin cambios. El maximo fuera del shortlist y el log-sum-exp se calculan una sola vez en paralelo, de modo que cada paso serial cuesta O(Mr) independientemente del tamano del vocabulario (248K para Qwen3.5), mientras la distribucion del borrador sigue siendo exacta sobre todo el vocabulario. Una sola pasada del backbone se comparte entre todas las ramas del arbol de borrador y solo ramifica el estado de la cabeza, por lo que el mismo checkpoint sirve tanto para cadenas (DSpruce chain) como para arboles (DSpruce).

El entrenamiento fue conjunto (backbone inicializado desde z-lab/Qwen3.5-4B-DFlash y cabeza DSpruce desde cero) sobre 1,42M de dialogos generados con Qwen3.5-4B en modo thinking (vLLM, temperatura 0,7, top-p 0,8, top-k 20, maximo 3072 tokens nuevos) a partir del primer turno de usuario de Open-PerfectBlend. La perdida es la KL con decaimiento por posicion de DFlash (gamma = 14) sobre los top-512 tokens del objetivo mas un bin de cola. Se entrenaron 2 epocas (109.692 pasos) con AdamW, LR 1e-4 para el backbone y 6e-4 para la cabeza, warm-up del 4 %, clipping 1.0 y semilla 0.

## Capacidades

- Borrador especulativo para decodificacion de Qwen3.5-4B en modo thinking y sin thinking, con verificacion sin perdida: la salida sigue exactamente la distribucion del objetivo y a T = 0 coincide token a token con su salida greedy.
- Soporte de dos modos de borrador con el mismo checkpoint: cadenas (DSpruce chain) y arboles (DSpruce), compartiendo una unica pasada de backbone entre ramas.
- Compatible con Transformers (batch 1, decodificador residente en GPU con kernels de arbol de MFD para las capas Gated DeltaNet) y con SGLang mediante la integracion DForkTree.
- No genera texto por si mismo: requiere el modelo objetivo y el codigo DSpruce.
- Solo texto: no se evaluaron entradas de imagen ni video de Qwen3.5-4B.
- Capacidades multilingues: solo ingles en el entrenamiento.

## Casos de uso

- Aceleracion de inferencia interactiva con Qwen3.5-4B: en despliegues de batch 1 con un solo usuario (chat, asistentes de codigo, generacion de documentos), el modelo permite hasta 11,24x de speedup en Transformers con presupuesto de arbol de 256 nodos a T = 0, reduciendo la latencia percibida sin cambiar la calidad de la respuesta.
- Servicio de razonamiento en modo thinking: con el protocolo de decodificacion de SGLang y hasta 4096 tokens nuevos, DSpruce (presupuesto 63) alcanza 4,58x de speedup con longitud media de aceptacion 10,73 en el conjunto de 8 benchmarks, adecuado para tareas de matematicas y codigo donde el modelo objetivo emite cadenas de razonamiento largas.
- Evaluacion offline de benchmarks: los scripts eval_hf.sh y eval_sglang.sh del repositorio reproducen el benchmark del paper (GSM8K, MATH-500, AIME25, HumanEval, MBPP, LiveCodeBench, MT-Bench y Alpaca) y sirven para validar despliegues antes de produccion.
- Generacion de codigo asistida en IDE o CLI: al mantener la distribucion exacta del objetivo, es seguro integrarlo en pipelines donde la correccion del codigo generado es critica y la latencia de cada token importa.
- Prototipado de tecnicas de especulacion con arboles: el codigo DSpruce y la integracion sglang_dforktree permiten experimentar con presupuestos de arbol (31, 63, 256 nodos) y comparar cadenas frente a arboles sobre el mismo checkpoint.
- Investigacion sobre cabezas recurrentes con compuerta para correccion de logits: la cabeza DSpruce (r = 256, M = 128) es un componente reutilizable para estudiar correcciones de bajo rango sobre distribuciones de vocabulario grande.

## Benchmarks y rendimiento

Resultados de speedup sobre decodificacion autoregresiva (AR), con la longitud media de aceptacion tau entre parentesis. Configuracion: batch size 1, una NVIDIA H100, prefill excluido, checkpoint y codigo de cada baseline ejecutados en el mismo hardware.

Hugging Face Transformers (benchmark oficial de MFD, modo thinking, maximo 4096 tokens nuevos, media de 8 benchmarks: GSM8K, MATH-500, AIME25, HumanEval, MBPP, LiveCodeBench, MT-Bench y Alpaca):

| Metodo | Presupuesto | T = 0 | T = 1 |
|---|---|---|---|
| DFlash | cadena | 4,91x (6,17) | 3,23x (4,04) |
| DDTree | 256 | 6,50x (8,53) | 4,70x (6,25) |
| MFD | 256 | 7,65x (10,32) | 5,07x (6,93) |
| DSpruce (cadena) | cadena | 7,25x (7,62) | 4,24x (4,44) |
| DSpruce | 256 | 11,24x (12,26) | 7,08x (7,70) |

SGLang (motor de DForkTree, protocolo de decodificacion de MFD, prefill excluido, T = 0; entre parentesis la longitud de bloque para cadenas o el presupuesto para arboles):

| Metodo | Thinking | Ajuste DForkTree |
|---|---|---|
| DFlash (16) | 3,36x (6,32) | 2,98x (5,63) |
| DFlash (24) | 3,34x (6,64) | 2,93x (5,86) |
| DForkTree (31) | 3,50x (8,65) | 3,14x (7,85) |
| DSpruce (cadena) (16) | 3,63x (6,94) | 3,04x (5,84) |
| DSpruce (cadena) (32) | 3,49x (7,56) | 2,90x (6,30) |
| DSpruce (31) | 4,53x (9,60) | 3,88x (8,36) |
| DSpruce (63) | 4,58x (10,73) | 3,93x (9,25) |

Las tablas por benchmark individual estan en el paper del autor.

## Requisitos de hardware

- El modelo no es autonomo: requiere cargar Qwen3.5-4B como objetivo, por lo que la VRAM es la suma del objetivo y del borrador.
- Peso del borrador: 634M parametros en bf16 (aproximadamente 1,3 GB) mas la cabeza de 65,1M en fp32 (aproximadamente 260 MB); el repo completo ocupa 1,5 GB.
- Los resultados publicados se obtuvieron con una unica NVIDIA H100 en batch 1; no hay datos publicados para otras GPU.
- La ejecucion en Transformers con capas Gated DeltaNet usa los kernels de arbol de MFD y requiere DISABLE_MMA_V3=1 en H100.
- No se han publicado estimaciones de VRAM total, latencia absoluta ni throughput para GPU de consumo (RTX 4090 y similares); no disponible.
- Opciones de despliegue documentadas: Hugging Face Transformers (scripts/eval_hf.sh q35) y SGLang con la integracion integrations/sglang_dforktree (scripts/eval_sglang.sh qwen35). vLLM y SGLang cargan solo el backbone si se apunta al directorio del borrador, ya que la cabeza esta en subcarpeta.
- Con muchas peticiones concurrentes, un arbol grande consume mas computo del objetivo del que ahorra; los speedups son de batch 1.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento (T = 0, Transformers) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DSpruce-Qwen3.5-4B | Borrador especulativo (arbol y cadena) | 634M backbone + 65,1M cabeza | no disponible | 11,24x (presupuesto 256) | apache-2.0 | Hugging Face (pyflck/DSpruce-Qwen3.5-4B) |
| z-lab/Qwen3.5-4B-DFlash | Borrador especulativo (cadena) | no disponible | no disponible | 4,91x (cadena) | no disponible | Hugging Face |
| DDTree | Borrador especulativo (arbol) | no disponible | no disponible | 6,50x (presupuesto 256) | no disponible | no disponible en la informacion |
| MFD | Borrador especulativo (arbol) | no disponible | no disponible | 7,65x (presupuesto 256) | no disponible | no disponible en la informacion |

Los tres baselines se ejecutaron con sus checkpoints y codigo publicados por los autores en el mismo hardware que DSpruce; DSpruce supera a todos ellos en Transformers y en SGLang con el mismo presupuesto de arbol.

## Limitaciones y advertencias

- El borrador solo cambia la velocidad: la salida es la del modelo objetivo, con su misma calidad y sus mismos sesgos.
- Solo texto: el borrador se entreno con dialogos de texto; no se evaluaron entradas de imagen ni video de Qwen3.5-4B.
- Los speedups son para batch 1; con muchas peticiones concurrentes un arbol grande cuesta mas computo del objetivo del que ahorra.
- Los arboles requieren un motor que verifique arboles (la integracion SGLang/DForkTree); la informacion disponible se corta en este punto.
- Requiere el modelo objetivo Qwen3.5-4B y el codigo DSpruce; no genera texto de forma autonoma.
- Entrenado solo en ingles; no hay datos de rendimiento en otros idiomas.
- Licencia apache-2.0, permisiva para uso comercial, pero el modelo base z-lab/Qwen3.5-4B-DFlash tiene licencia no disponible en la informacion, por lo que conviene revisar sus terminos antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el ecosistema de integracion (scripts y kernels) es reciente y poco contrastado fuera del paper del autor.

## Enlaces

- Hugging Face: https://huggingface.co/pyflck/DSpruce-Qwen3.5-4B
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.5-4B
- Borrador base: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Codigo: https://github.com/Piyo-fluck/DSpruce
- Dataset: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Paper: enlace arXiv no disponible en la informacion proporcionada
