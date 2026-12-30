# williamoverton/waltzer-v1.1-54M-base

## Resumen

Waltzer v1.1 54M base es un modelo de lenguaje causal en ingles de 53.744.638 parametros entrenado desde cero por el autor independiente williamoverton. Su rasgo diferencial es la arquitectura "looped": el modelo encadena 14 bloques, pero los bloques centrales (4 a 11) se ejecutan dos veces por cada token generado, de modo que 14 bloques realizan el trabajo efectivo de 22 pasos de computo sin duplicar pesos.

Resuelve el problema de construir un modelo de texto pequeno con ventana de contexto inusualmente larga para su tamano: acepta hasta 8.192 tokens con una anchura oculta de 512, atencion local y global combinadas, y una cabeza de copia (pointer) de 64 canales que permite reproducir literalmente tokens del prefijo en lugar de predecirlos desde el vocabulario.

Es relevante ahora porque demuestra hasta donde puede llegar el pretraining puro en la escala de 50 millones de parametros, con mezcla de datos abiertos (FineWeb, FineWeb-Edu, Common Pile, SwallowMath, problemas matematicos verificables) y licencia CC0-1.0, lo que elimina friccion legal para reutilizacion. La publicacion es reciente (30 de diciembre de 2026), tiene su propia infraestructura de inferencia en PyTorch, y no usa la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con bloques encadenados y nucleo reutilizado (looped); atencion local y global, convolucion causal depthwise con compuerta, SwiGLU y cabeza de copia |
| Parametros totales | 53.744.638 |
| Parametros activos | no disponible (no es un MoE; el recorrido repetido no cambia el numero de parametros) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32 (pesos originales); el playground del autor usa una copia int8; no se documentan otros formatos |
| Idiomas soportados | Ingles (en) |
| Licencia | cc0-1.0 |
| Formato de pesos | safetensors (model.safetensors), con config.json y tokenizer.json propios; requiere generate.py, no `transformers.pipeline` |

Dimensiones adicionales declaradas por el autor:

| Ajuste | Valor |
|---|---|
| Anchura oculta | 512 |
| Atencion | 8 cabezas de anchura 64, con compuertas por cabeza aprendidas por token |
| Convolucion | Depthwise causal con compuerta, anchura 7 |
| Feed-forward | SwiGLU, anchura intermedia 1.024; producto con compuerta limitado a +/-2.048 |
| Codificacion posicional | RMSNorm por cabeza en query y key, seguido de RoPE intercalado (base 10.000) |
| Tokenizador | BPE a nivel de byte, 32.768 IDs, 12 IDs reservados; espacios iniciales unidos a la palabra |
| Pesos de vocabulario | Compartidos con los embeddings de entrada, mas un sesgo por token |
| Cabeza de copia | Queries y keys de 64 canales, una compuerta por posicion, slot "no-copy" aprendido |

## Arquitectura y entrenamiento

La estructura son 14 bloques: los bloques 1 a 3 se ejecutan una sola vez y su salida se guarda como entrada inicial del nucleo; los bloques 4 a 11 se ejecutan dos veces y una compuerta aprendida decide, por token, la mezcla entre la entrada guardada y la salida de la primera pasada (0 conserva la entrada, 1 toma la salida de la primera pasada, 0.5 aplica pesos iguales), con LayerNorm preparando la mezcla para la segunda pasada; los bloques 12 a 14 se ejecutan una vez y, tras un LayerNorm final, la proyeccion de vocabulario puntua cada token contra su embedding de entrada y anade un sesgo aprendido. Ambas pasadas comparten los pesos de atencion, convolucion y feed-forward, pero tienen compuertas residuales separadas: una escala la actualizacion normalizada por RMS del mixer y otra la del feed-forward. Las dos pasadas siempre se ejecutan.

Tras los bloques 5, 7, 9 y 11, cada token puede releer la entrada de la pasada y las actualizaciones de los pares completados de bloques del nucleo; estas lecturas de profundidad comparten queries aprendidas entre pasadas, pero reinician el historial en cada pasada. La atencion local ve los ultimos 64 o 128 tokens (incluido el actual) y la global ve todo el prefijo dentro del contexto; en los bloques 7 y 11, la segunda pasada consulta dos historiales (prefijo completo de la primera pasada y los ultimos 128 tokens de la segunda) y cada cabeza aprende a mezclar ambas salidas. La cabeza de copia usa una compuerta por posicion y un slot "no-copy" para decidir cuanto probabilidad permanece en la proyeccion de vocabulario, permitiendo copiar nombres u otras cadenas del prefijo. Ninguna atencion puede ver tokens futuros.

El entrenamiento parte de cero sobre una mezcla de datasets publicos listados en la model card: HuggingFaceFW/fineweb, HuggingFaceFW/fineweb-edu, common-pile/arxiv_papers, common-pile/youtube, flax-sentence-embeddings/stackexchange_title_best_voted_answer_jsonl, tokyotech-llm/swallow-math y PrimeIntellect/verifiable-math-problems. No se declaran el numero total de tokens, el presupuesto de computo, ni el uso de RLHF, DPO o fine-tuning por instrucciones; esta es la version base, orientada a continuacion de texto.

## Capacidades

- Continuacion de texto autoregresiva en ingles, con contexto de hasta 8.192 tokens de prompt.
- Copia literal de tokens previos mediante la cabeza de copia de 64 canales con compuerta por posicion y slot "no-copy" (por ejemplo, recordar y reproducir un nombre mencionado antes).
- Atencion dual local/global: ventanas de 64 o 128 tokens junto con acceso al prefijo completo, y doble historial en los bloques 7 y 11.
- Razonamiento de profundidad reducida mediante el recorrido repetido de los bloques 4 a 11 y las lecturas de profundidad tras los bloques 5, 7, 9 y 11.
- Capacidad aritmetica y de resolucion matematica potenciada por la inclusion de SwallowMath y problemas matematicos verificables en el pretraining (no se publican evaluaciones que lo cuantifiquen).
- Generacion con muestreo configurable: temperatura 0.9, top-k 50 y top-p 0.95 por defecto, penalizacion de repeticion de 1,15 aplicada una vez por token distinto en los ultimos 128 tokens generados (excluye espacios y tokens de control), y semilla para reproducibilidad.
- Parada por token de fin de documento o al alcanzar 8.192 tokens incluyendo el prompt.
- No soporta tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito: es un modelo base.

## Casos de uso

- Autocompletado de texto en ingles con contexto largo: al aceptar 8.192 tokens de prompt, puede condicionar la continuacion a un documento completo; adecuado para experimentos de generacion asistida donde el contexto importa mas que la calidad final.
- Investigacion sobre arquitecturas con pesos compartidos entre pasadas: el diseno looped con compuertas residuales separadas permite medir el efecto de reutilizar bloques sin aumentar el numero de parametros, y el codigo de entrenamiento esta publicado.
- Replicacion de cadenas literales dentro del texto: la cabeza de copia esta pensada para tareas del estilo "recuerda un nombre" y reproduccion de entidades citadas antes, util en ejercicios de evaluacion de memoria en contexto.
- Banco de pruebas didactico de tokenizacion y entrenamiento desde cero: el repositorio incluye tokenizador BPE a nivel de byte de 32.768 IDs, configuracion y runner de PyTorch, lo que lo convierte en material de laboratorio para cursos o articulos sobre LLM pequenos.
- Generacion de datos sinteticos en ingles a escala reducida: con licencia CC0-1.0 y 54M de parametros, puede ejecutarse en una sola GPU para producir continuaciones de texto en pipelines internos sin coste de licencia.
- Demo interactiva en navegador: el autor ofrece un playground con una copia int8 que ejecuta localmente, util para prototipos rapidos de continuacion de texto antes de pasar a los pesos FP32.
- Base para fine-tuning experimental en tareas de dominio en ingles: los pesos base con contexto de 8.192 tokens permiten ajustar sobre corpus especializados pequenos en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los 53.744.638 parametros en FP32 ocupan aproximadamente 215 MB de pesos; con estado de KV cache para 8.192 tokens y 8 cabezas de 64 dimensiones sobre 14 bloques el consumo adicional es pequeno, pero no se publica una cifra oficial de pico de memoria.
- El autor indica que la copia int8 del playground se ejecuta localmente en el navegador, lo que implica que la version cuantizada cabe en entornos muy limitados.
- GPU recomendadas: el runner requiere Python 3.12 o superior, PyTorch CUDA 2.15 con Triton y safetensors; en GPUs Turing como la RTX 2080 es necesario instalar un fork fijado de FlashAttention (flash-attention-2080ti).
- Cabe en GPU de consumo: por tamano de pesos si; no se especifican requisitos minimos oficiales ni VRAM medida.
- Opciones de despliegue: el runner propio `generate.py` del repositorio (no `transformers.pipeline`); el playground web con la copia int8; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos safetensors propio no es compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Waltzer v1.1 54M base | 53.744.638 | 8.192 tokens | Transformer causal con nucleo de 8 bloques reutilizado dos veces, atencion local y global, cabeza de copia | CC0-1.0 | Hugging Face, runner PyTorch propio, playground int8 en navegador |
| GPT-2 small | 124M | 1.024 tokens | Transformer causal estandar | MIT (pesos), codigo adaptado | `transformers`, amplio ecosistema |
| Pythia 70M | 70M | 2.048 tokens | Transformer causal estandar (GPT-NeoX) | Apache 2.0 | `transformers`, vLLM, llama.cpp via conversion |
| TinyLlama / 1.1B class | ~1.100M | 2.048 tokens | Transformer causal con RoPE | Apache 2.0 | `transformers`, vLLM, GGUF |

La comparativa se limita a datos verificables de disponibilidad y tamano; no hay resultados de benchmarks del modelo evaluado para contrastar calidad. Frente a GPT-2 small y Pythia 70M, Waltzer ofrece contexto cuatro a ocho veces mayor con menos parametros que GPT-2 small, pero carece de integracion en ecosistemas estandar y de evaluaciones publicadas.

## Limitaciones y advertencias

- Modelo base: solo continua texto, no sigue instrucciones ni mantiene formato de chat; la model card aclara que Chat y Tools del playground usan un asistente experimental separado.
- Idioma unico: solo ingles; no hay cobertura multilingue declarada ni evaluada.
- Sin benchmarks publicados: no existe evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni tareas equivalentes, por lo que no debe compararse por rendimiento sin medirlo.
- Riesgo de alucinacion y de repeticion: al ser un LM causal de 54M entrenado sobre datos web (FineWeb), es esperable la generacion de contenido facturado incorrectamente y de bucles; la penalizacion de repeticion por defecto (1,15 en los ultimos 128 tokens) mitiga parcialmente este ultimo punto.
- Sesgos: los sesgos de FineWeb, FineWeb-Edu, Common Pile, StackExchange y YouTube no han sido auditados en la informacion disponible.
- Infraestructura no estandar: requiere `generate.py` del repositorio en lugar de `transformers.pipeline`, Python 3.12+, PyTorch CUDA 2.15 con Triton y, en Turing, un fork de FlashAttention; esto complica el despliegue en produccion y la portabilidad.
- Ambiguedad de los metadatos de licencia: la model card declara cc0-1.0, pero los datasets de origen (FineWeb, FineWeb-Edu, Common Pile, SwallowMath y otros) tienen sus propias condiciones; conviene revisar su compatibilidad antes de un uso comercial.
- Contexto efectivo: aunque la ventana declarada es de 8.192 tokens, no hay evaluaciones publicadas de recuperacion en contexto largo que confirmen el rendimiento real a esa longitud.
- Cuantizacion limitada: solo se menciona una copia int8 para el playground y FP32 para el runner; no hay GGUF ni otras variantes documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/williamoverton/waltzer-v1.1-54M-base
- Repositorio de pesos y codigo: https://huggingface.co/williamoverton/waltzer-v1.1-54M-base/tree/main
- Playground del proyecto: https://overton.engineering/projects/waltzer-v1.1#playground
- Copia int8 usada en el playground: https://overton.engineering/projects/waltzer-v1.1/base-1215000-int8.waltzer
- Codigo de entrenamiento (models-from-scratch, directorio waltzer): https://github.com/williamoverton/models-from-scratch/tree/main/src/waltzer
- Fork de FlashAttention para RTX 2080 Ti: https://github.com/williamoverton/flash-attention-2080ti/tree/3b3e89957f702999a8d1759c36be9136066c1d59
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
