# SAPIO-MORPHEUS/SAPIO-GENESIS-HYB-2.9M

## Resumen

SAPIO-GENESIS-HYB-2.9M es un modelo de lenguaje base de 2.943.584 parametros entrenado desde cero por Filip Majchrzak (investigador independiente, Polonia), publicado bajo el identificador SAPIO-MORPHEUS en Hugging Face. Su interes no reside en el rendimiento, sino en la arquitectura: combina capas de recurrencia lineal compleja diagonal ("espectrales") con una unica capa de self-attention causal, todo dentro de una red de 240 unidades de ancho y cuatro capas en el orden Spectral-Spectral-Attention-Spectral.

El modelo fue entrenado integramente en CPU (16 horas de CPU en dos hilos de una maquina de cuatro nucleos) sobre 186.060.800 tokens de texto ingles de FineWeb-Edu, con ventanas de contexto de 256 tokens. Es software de investigacion: no esta ajustado por instrucciones, tiene un conocimiento factual minimo y sus salidas no son fiables para uso en produccion.

Su relevancia actual es metodologica: demuestra que es posible entrenar un modelo hibrido con recurrencia espectral y atencion en hardware muy modesto, y documenta el proceso de forma reproducible (checkpoint final exportado a safetensors sin modificaciones, articulo en Zenodo con DOI y codigo de modelo incluido en el repositorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 4 capas en orden Spectral-Spectral-Attention-Spectral, ancho 240 (`hyb:240:SSAS:128:704:704`) |
| Parametros totales | 2.943.584 (embeddings de entrada y salida atados y contados una vez) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 256 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor indica `dtype=torch.float32` en el ejemplo de uso) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (pesos, tokenizer y codigo); articulo y resultados en Zenodo bajo CC BY 4.0; datos de entrenamiento FineWeb-Edu bajo ODC-By 1.0 |
| Formato de pesos | safetensors (exportados sin modificacion desde el checkpoint del paso 45.425), con codigo de modelo propio (`configuration_genesis.py`, `modeling_genesis.py`) |

Detalles adicionales de la arquitectura declarados por el autor:

| Componente | Detalle |
|---|---|
| Capa espectral (S) | Pre-LayerNorm; recurrencia lineal compleja diagonal h_t = lambda * h_{t-1} + W x_t con 128 modos complejos, lambda = exp(-exp(nu) + i*theta) aprendido; calculada como convolucion FFT causal; seguida de MLP con activacion seno de 704 unidades y conexiones residuales |
| Capa de atencion (A) | Pre-LayerNorm, self-attention causal multi-cabeza (4 cabezas) + MLP GELU (704); sin codificacion posicional (el orden lo aportan las capas espectrales) |
| Salida | LayerNorm final y proyeccion con el embedding de entrada transpuesto (atado) |
| Tokenizer | BPE a nivel de byte, 4.096 tokens, entrenado por el autor sobre los primeros 200 MB del texto de entrenamiento |

## Arquitectura y entrenamiento

La red es un transformer hibrido con estado recurrente: tres de las cuatro capas sustituyen la self-attention por una recurrencia lineal compleja diagonal que se calcula en la practica como una convolucion FFT causal, con 128 modos complejos cuyos autovalores lambda se aprenden mediante parametrizacion exponencial. La unica capa de atencion causal (4 cabezas) carece de codificacion posicional porque la informacion de orden la aportan las capas espectrales. Cada capa espectral incluye un MLP de 704 unidades con activacion seno, mientras que la capa de atencion usa GELU.

El entrenamiento se realizo sobre FineWeb-Edu (`sample/10BT`, fichero `000_00000.parquet`), usando los primeros 1,2 * 10^9 bytes de texto ingles natural extraido, con ventanas muestreadas aleatoriamente con reemplazo: 186.060.800 tokens vistos en total, sin datos sinteticos ni datos de benchmarks. Optimizador AdamW (beta = 0,9 / 0,95, weight decay 0,01), learning rate pico 2 * 10^-3, 200 pasos de warm-up, decaimiento coseno hasta el 10 %, batch de 16 x 256 tokens, gradient clipping 1,0 y semilla 11. La ejecucion completo 45.425 pasos en un presupuesto de 57.600 segundos de CPU (16 horas de CPU) sobre dos hilos de una maquina de cuatro nucleos, con una reanudacion desde checkpoint propio que el autor describe como exacta bit a bit. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles, en modo base (sin ajuste por instrucciones).
- Razonamiento de sentido comun y respuesta a preguntas de opcion multiple en formato zero-shot, con rendimiento muy bajo (ver seccion de benchmarks).
- Modelado de secuencias cortas: la ventana de entrenamiento es de 256 tokens.
- Capacidad de continuacion de texto y puntuacion de secuencias causales (el autor recomienda padding a la derecha y advierte de que el modelo no acepta `attention_mask`).
- No dispone de soporte de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- No dispone de modo de pensamiento (etiquetas think), vision, audio ni otras modalidades.
- Multilingue: no; solo ingles.
- El autor indica explicitamente que en inferencia nada corre fuera de la red: no hay herramientas, recuperacion, controlador ni solucionador externo.

## Casos de uso

- Investigacion sobre arquitecturas hibridas de recurrencia y atencion: el modelo sirve como caso reproducible y de bajo coste para estudiar el comportamiento de capas de recurrencia lineal compleja diagonal combinadas con una unica capa de self-attention, con codigo de 77 lineas de PyTorch incluido en el repositorio.
- Reproduccion de experimentos de entrenamiento en CPU: gracias a que el checkpoint exportado es identico bit a bit al del entrenamiento y a que el articulo documenta hiperparametros, semilla y presupuesto de computo, es util para validar pipelines de entrenamiento de extremo a extremo en hardware sin GPU.
- Educacion y docencia en modelos de lenguaje: su tamano (2,9 M de parametros) y su codigo autocontenido permiten ejecutarlo, inspeccionar sus pesos y explicar mecanismos de atencion y recurrencia en un portatil sin GPU.
- Evaluacion de harnesses de benchmarking: se ha evaluado con `lm-eval==0.4.13` sobre HellaSwag, ARC-Easy, ARC-Challenge y PIQA, por lo que sirve como modelo de prueba para verificar la configuracion de evaluacion zero-shot en dichas tareas.
- Pruebas de integracion de `trust_remote_code` en transformers: el repositorio incluye su propia configuracion y codigo de modelo, lo que lo convierte en un caso de prueba para validar la carga de modelos con codigo personalizado y el uso de `use_cache=False`.
- Experimentos de tokenizacion: su tokenizer BPE a nivel de byte de 4.096 tokens, entrenado sobre 200 MB de texto, puede utilizarse para comparar estrategias de vocabulario reducido en modelos pequenos.

No es adecuado para atencion al cliente, generacion de codigo en produccion, analisis de documentos largos ni ninguna tarea que requiera fiabilidad factual.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (todos zero-shot y marcados como no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Text generation | HellaSwag (validacion, 10.042 items) | acc | 26,77 |
| Text generation | HellaSwag (validacion, 10.042 items) | acc_norm | 27,01 |
| Text generation | ARC-Easy (test, 2.376 items) | acc | 30,68 |
| Text generation | ARC-Easy (test, 2.376 items) | acc_norm | 31,99 |
| Text generation | ARC-Challenge (test, 1.172 items) | acc | 17,75 |
| Text generation | ARC-Challenge (test, 1.172 items) | acc_norm | 22,10 |
| Text generation | PIQA (validacion, 1.838 items) | acc | 54,73 |
| Text generation | PIQA (validacion, 1.838 items) | acc_norm | 53,43 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (2.943.584 parametros equivalen a unos 11,8 MB de pesos; el consumo dominante es el overhead de PyTorch y del runtime de transformers). No se han publicado mediciones de VRAM.
- GPU recomendadas: no disponible. El autor solo documenta ejecucion en CPU (Python 3.13, `torch==2.16.0` CPU, `transformers==5.15.1`, `tokenizers==0.22.2`, `safetensors==0.8.0`).
- Cabe en cualquier GPU de consumo y tambien en CPU; el entrenamiento completo se realizo en 16 horas de CPU sobre dos hilos.
- Opciones de despliegue: la arquitectura no forma parte de `transformers`, por lo que la carga requiere `trust_remote_code=True` y los ficheros `configuration_genesis.py` y `modeling_genesis.py` del repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el ejemplo oficial usa `AutoModelForCausalLM.from_pretrained` con `use_cache=False` (obligatorio).
- Latencia y throughput estimados: no disponible.
- Nota tecnica de ejecucion: las capas espectrales usan una convolucion FFT en complex64, por lo que los resultados numericos pueden variar ligeramente; el autor recomienda padding a la derecha para puntuar secuencias y advierte de no pasar `skip_special_tokens=True` al decodificar.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SAPIO-GENESIS-HYB-2.9M | 2,94 M | 256 | Apache 2.0 | Hugging Face, codigo incluido, requiere `trust_remote_code` | Hibrido recurrencia espectral + atencion, solo ingles, sin ajuste por instrucciones |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de modelos comparables |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni formatos de chat de forma fiable.
- Conocimiento factual minimo y salidas no fiables, segun advierte el propio autor ("research software").
- Ventana de contexto de 256 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles; no hay soporte multilingue.
- Sin `attention_mask`: es estrictamente causal y el padding debe hacerse a la derecha para no alterar posiciones anteriores.
- `use_cache=False` es obligatorio en `generate`, lo que penaliza la latencia en generaciones largas.
- La carga exige `trust_remote_code=True` y ejecutar codigo del repositorio; el autor recomienda revisar `configuration_genesis.py` y `modeling_genesis.py` antes de ejecutarlos.
- Riesgo de alucinacion alto por el tamano del modelo y la ausencia de datos factuales curados.
- Sesgos: no se han publicado analisis de sesgos; el entrenamiento usa unicamente texto ingles de FineWeb-Edu, por lo que hereda los sesgos de esa fuente.
- Los resultados de benchmarks estan declarados por el autor y no estan verificados (`verified: false`); las cifras son cercanas al azar en tareas de opcion multiple (por ejemplo, 17,75 de acc en ARC-Challenge).
- Licencia Apache 2.0 permisiva para uso comercial de pesos, tokenizer y codigo; el articulo y las tablas de Zenodo estan bajo CC BY 4.0 y los datos de entrenamiento bajo ODC-By 1.0, con obligaciones de atribucion propias.
- El repositorio ocupa 0,0 GB segun los metadatos del Hub y no registra descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SAPIO-MORPHEUS/SAPIO-GENESIS-HYB-2.9M
- Articulo (Zenodo): https://doi.org/10.5281/zenodo.25460717
- ORCID del autor: https://orcid.org/0009-0007-3475-8900
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Benchmark HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Benchmark ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Benchmark PIQA: https://huggingface.co/datasets/baber/piqa
