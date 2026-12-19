# SutanshuRaj/Fulki-1.2B-8K

## Resumen

Fulki-1.2B-8K es un checkpoint base de 1.185.355.136 parametros desarrollado por SutanshuRaj (Sutanshu Saksena Raj) dentro de un estudio sobre hibridos de atencion con capas globales libres de posicion (NoPE). Se trata de un modelo decoder-only de 24 capas y anchura 2.048 con atencion de consulta agrupada (16 cabezas de consulta, 4 grupos de clave-valor), disenado como referencia RMSNorm del estudio de normalizacion y como base de 8K del diseno 3:1-NoPE descrito en el preprint en preparacion.

El modelo se entrena desde cero sobre FineWeb-Edu (24B tokens a contexto de 8K, 45.777 pasos de 524.288 tokens, learning rate pico de 1e-3) con tokenizador GPT-2 (vocabulario 50.304). Su relevancia es metodologica: sirve como linea base reproducible para evaluar afirmaciones sobre contexto largo en arquitecturas hibridas de cache KV, y no como modelo de proposito general.

Es un checkpoint de investigacion, no afinado para chat ni instrucciones, con licencia Apache 2.0 en pesos y codigo. No es un modelo de `transformers`: requiere cargar el codigo propio del repositorio junto con `torch` y `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con atencion hibrida 3:1 y capas globales NoPE; RMSNorm; convolucion causal de 4 taps sobre queries, keys y values en capas 0-7 |
| Parametros totales | 1.185.355.136 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (entrenado solo a 8K; existe un checkpoint de 32K separado) |
| Tipos de cuantizacion | No disponible (el repositorio solo distribuye pesos en safetensors; no se documentan recetas de cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (pesos y codigo); los datos de entrenamiento conservan sus propios terminos (FineWeb-Edu) |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json`, codigo del modelo y `load.py`; tamano del repo 4,7 GB |

## Arquitectura y entrenamiento

El modelo es un decoder-only de 24 capas con anchura 2.048 y atencion de consulta agrupada (16 cabezas de consulta frente a 4 grupos de clave-valor, ratio 4:1). La innovacion principal es el esquema hibrido 3:1-NoPE: combina capas de atencion local con capas globales sin codificacion posicional, lo que reduce el coste de cache KV y evita la degradacion asociada a la extrapolacion posicional en contextos largos. Ademas, las capas 0-7 aplican una convolucion causal de 4 taps sobre queries, keys y values, y el entrenamiento usa enmascaramiento por documento: la atencion no cruza el token de fin de texto (50256), que debe preceder a cada documento.

El preentrenamiento se realizo sobre FineWeb-Edu con 24B tokens a contexto de 8K, learning rate pico de 1e-3 y 45.777 pasos de 524.288 tokens, con semilla 4 que solo varia la inicializacion (el orden de los datos es fijo). No se documenta RLHF, DPO ni ninguna fase de ajuste por preferencias. Los resultados reportados son: perdida de validacion final de 2,3895 en FineWeb-Edu a 8K, perdida de 2,4707 en texto nuevo deduplicado y una precision agregada de 45,84 en una evaluacion de cinco tareas.

## Capacidades

- Generacion de texto autoregresiva en ingles, en modo base (continuacion de documento), no instruccional.
- Modelado de contexto de hasta 8.192 tokens con atencion que respeta fronteras de documento mediante el token 50256.
- Capas globales sin codificacion posicional (NoPE) pensadas para estudiar el comportamiento en contextos largos.
- Evaluacion de recuperacion en contexto largo mediante ranking (los benchmarks generativos de contexto largo quedan por debajo del suelo a este tamano).
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso entrenado.
- No dispone de modo de pensamiento, vision, audio ni capacidades multimodales.
- Multilingue: no; solo ingles.

## Casos de uso

- Linea base de investigacion en contexto largo: usar el checkpoint como referencia RMSNorm y como base 8K del diseno 3:1-NoPE para comparar perdida de validacion (2,3895) y precision de cinco tareas (45,84) frente a variantes con normalizacion o codificacion posicional distintas.
- Estudio de hibridos de cache KV: medir el ahorro de memoria y el impacto en perplejidad de sustituir capas de atencion completa por capas globales NoPE en una proporcion 3:1, con un modelo de 1,2B que cabe en una unica GPU.
- Reproduccion de experimentos de semilla e inicializacion: el autor documenta que la semilla solo afecta a la inicializacion y que el orden de datos es fijo, lo que permite reproducir exactamente el entrenamiento de 45.777 pasos.
- Evaluacion de recuperacion por ranking en ventanas de 8K: puntuar candidatos de texto recuperado mediante log-probabilidad bajo el modelo, ya que los benchmarks generativos de contexto largo no son fiables a esta escala.
- Analisis de enmascaramiento por documento: validar el efecto del token 50256 como frontera de atencion en pipelines de preentrenamiento con documentos concatenados.
- Prototipado de modelos de lenguaje pequenos en ingles: servir como punto de partida para experimentos academicos de preentrenamiento a escala de 24B tokens antes de escalar a modelos mayores.
- Docencia y formacion: ejemplo completo y autocontenido (codigo propio, `load.py`, tokenizador GPT-2 con tiktoken) para ensenar el ciclo de carga e inferencia de un transformer desde cero sin depender de `transformers`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion final (FineWeb-Edu, 8K) | 2,3895 |
| Perdida en texto nuevo deduplicado | 2,4707 |
| Precision agregada en cinco tareas | 45,84 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que los benchmarks generativos de contexto largo quedan por debajo del suelo a este tamano, por lo que la recuperacion se evalua mediante ranking.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 4,7 GB solo para pesos (1,185.355.136 parametros x 4 bytes), mas cache KV y activaciones; el repo ocupa 4,7 GB en disco.
- En float16/bfloat16: alrededor de 2,4 GB de pesos, aunque el autor carga por defecto en float32 sobre CPU.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para float32 (RTX 3070/4060 Ti, RTX 4090, A100, H100); en float16 cabe en GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores en float32, y en GPUs de 6-8 GB en precision reducida.
- Opciones de despliegue: no es un modelo de `transformers`, por lo que vLLM, TGI y Ollama no lo soportan de forma nativa; el despliegue documentado es mediante `snapshot_download` de `huggingface_hub`, `load.py` del propio repositorio, `torch` y `safetensors`, con `tiktoken` para el tokenizador GPT-2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Fulki-1.2B-8K | 1,19B | 8K | Apache 2.0 | Hugging Face, codigo propio | Checkpoint de investigacion, base, solo ingles, sin `transformers` |
| Fulki-1.2B-32K (checkpoint hermano) | 1,19B | 32K | Apache 2.0 (segun el autor) | Hugging Face | Extension a 32K del mismo diseno |
| GPT-2 (124M-1,5B) | 124M-1,5B | 1.024 | MIT | Hugging Face, `transformers` | Referencia historica; contexto mucho menor y tokenizador compartido |
| Modelos base de 1-2B tipo Pythia/Olmo | 1B-2B | 2K-4K | Apache 2.0 / MIT | Hugging Face, `transformers` | Base comparables en escala, pero sin atencion hibrida NoPE |

No se dispone de datos de benchmarks comparativos publicados para Fulki-1.2B-8K frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion y un modelo base: no esta afinado para chat ni instrucciones, por lo que no debe usarse como asistente sin ajuste posterior.
- Entrenado exclusivamente a 8K de contexto: no se debe esperar uso de contexto mas alla de 8K; para ello existe el checkpoint de 32K.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion y de continuaciones incoherentes propio de un modelo base de 1,2B entrenado con 24B tokens.
- El autor advierte de que parte del texto de evaluacion y de relleno aparece en el flujo de entrenamiento; las pruebas de copia repetidas sobre relleno limpio no cambiaron ninguna lectura registrada a 350M.
- La semilla solo varia la inicializacion; el orden de datos es fijo, lo que limita la variabilidad entre ejecuciones.
- Los benchmarks generativos de contexto largo estan por debajo del suelo a este tamano; la recuperacion debe medirse por ranking.
- Licencia Apache 2.0 para pesos y codigo, pero los datos de entrenamiento (FineWeb-Edu) conservan sus propios terminos, que deben respetarse en uso comercial.
- No es compatible con `transformers`, vLLM, TGI ni Ollama; requiere el codigo del repositorio y `torch` + `safetensors`.
- Requiere anteponer el token 50256 al inicio de cada documento; sin el, la atencion puede cruzar fronteras de documento.

## Enlaces

- Hugging Face: https://huggingface.co/SutanshuRaj/Fulki-1.2B-8K
- Preprint citado (en preparacion): "What Fair Baselines Do to Long-Context Claims: Position-Free Global Layers in KV-Cache Hybrids", Sutanshu Saksena Raj, 2026
- Repositorio de datos: FineWeb-Edu (terminos propios)
