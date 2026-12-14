# WUrbane/twohop-520m

## Resumen

TwoHop 520m es una colección de modelos de lenguaje de tipo causal (CausalLM) de aproximadamente 520 millones de parámetros, publicada por el usuario WUrbane en Hugging Face. La colección agrupa cuatro variantes de ajuste fino (fine-tuning) obtenidas a partir de dos modelos base preentrenados distintos: uno entrenado con el optimizador AdamW y otro con Muon (`OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*`). El propósito declarado de la publicación es estudiar el efecto de combinar distintos optimizadores de preentrenamiento (AdamW frente a Muon) con distintos optimizadores de ajuste fino (AdamW frente a Muon) y tasas de aprendizaje específicas.

Cada subcarpeta del repositorio constituye un directorio de modelo completo, con su propia model card y un fichero `EXPORT.json` que documenta hiperparámetros, hashes y el modelo base utilizado. Las cuatro variantes comparten el mismo número de pasos de ajuste (682), la misma rotación y semilla (`k1 / 20261022`), precisión de matmul `tf32` y clase de host `a100`, lo que permite una comparación controlada entre configuraciones de optimizador.

El modelo es relevante en el contexto de la investigación sobre optimizadores para entrenamiento de LLMs, un área activa donde Muon se ha propuesto como alternativa a AdamW. Al publicar las cuatro combinaciones con metadatos reproducibles, el repositorio sirve como material de estudio experimental más que como modelo listo para producción. No se dispone de información sobre licencia, idiomas soportados ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (CausalLM), detalles internos no disponibles |
| Parametros totales | ~520 millones (según el nombre del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 12,8 GB |
| Variantes incluidas | 4 subcarpetas (combinaciones AdamW/Muon en preentrenamiento y ajuste fino) |
| Pasos de ajuste fino | 682 en todas las variantes |
| Precision de matmul | tf32 |
| Clase de host de entrenamiento | a100 |

## Arquitectura y entrenamiento

La información disponible indica que se trata de modelos de lenguaje causales (`AutoModelForCausalLM`) de unos 520 millones de parámetros, ajustados finamente a partir de dos bases preentrenadas: una entrenada con AdamW y otra con Muon. No se detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención, tokenizador) ni el volumen o composición de los datos de preentrenamiento y ajuste fino.

El diseño experimental es el aspecto más destacable: las cuatro variantes cruzan el optimizador de preentrenamiento (AdamW o Muon) con el optimizador de ajuste fino (AdamW o Muon), usando tasas de aprendizaje de 1e-4 y 1e-3 para las variantes AdamW y de 3e-5 y 3e-4 para las variantes Muon. Todas comparten 682 pasos, rotación `k1`, semilla `20261022`, precisión `tf32` y entrenamiento sobre GPU A100. Cada subcarpeta incluye un `EXPORT.json` con hiperparámetros, hashes y modelo base, lo que facilita la reproducibilidad. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva mediante `AutoModelForCausalLM` y `AutoTokenizer` de la librería transformers.
- Ajuste fino supervisado sobre modelos base preentrenados (el propósito principal documentado).
- Capacidad de razonamiento, código, matemáticas o visión: no documentada en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Estudio comparativo de optimizadores: el repositorio permite evaluar empíricamente cómo afecta la elección de AdamW o Muon en preentrenamiento y ajuste fino al rendimiento final de un modelo de 520M, cargando cada variante con `subfolder` y comparando métricas bajo condiciones idénticas (682 pasos, misma semilla y rotación).
- Reproducción de experimentos de investigación: los ficheros `EXPORT.json` de cada subcarpeta contienen hiperparámetros, hashes y modelo base, lo que permite replicar el ajuste fino en un entorno con GPU A100 y precisión tf32.
- Punto de partida para ajuste fino adicional: al ser modelos CausalLM estándar de transformers, pueden recargarse y ajustarse con nuevos datos o tareas específicas usando el pipeline habitual de la librería.
- Experimentos de destilación o investigación de escalado: un modelo de 520M con cuatro variantes controladas es adecuado como sujeto de pruebas para estudiar técnicas de destilación, pruning o cuantización comparando el efecto sobre cada variante.
- Evaluación de técnicas de cuantización: los pesos en safetensors pueden convertirse a GGUF u otros formatos para medir la degradación de cada variante bajo cuantización, aunque el repositorio no documenta cuantizaciones oficiales.
- Docencia y formación en entrenamiento de LLMs: el cruce factorial de optimizadores con metadatos completos sirve como ejemplo práctico de diseño experimental reproducible en el entrenamiento de modelos de lenguaje.
- Integración en pipelines de transformers: al ser compatible con `AutoModelForCausalLM.from_pretrained(repo, subfolder=sub)`, puede cargarse en scripts de evaluación o generación existentes sin cambios de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,1-1,3 GB para los pesos de un modelo de 520M (2 bytes por parámetro), más memoria para activaciones y caché KV según la longitud de contexto (no documentada).
- VRAM estimada en cuantización de 8 bits: aproximadamente 550-650 MB de pesos; en 4 bits, aproximadamente 300-400 MB de pesos.
- GPU recomendadas: el entrenamiento se realizó en A100 con precisión tf32; para inferencia, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente en fp16, aunque no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, dado el tamaño de 520M, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados, aunque al ser un CausalLM estándar en safetensors podría convertirse a GGUF para llama.cpp.
- Latencia y throughput estimados: no disponibles.
- Nota sobre el repositorio: el tamaño total de 12,8 GB corresponde a las cuatro variantes completas más sus ficheros asociados, no a un único modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TwoHop 520m (este) | ~520M | No disponible | No disponible | Hugging Face (WUrbane/twohop-520m) | 4 variantes de ajuste fino con AdamW/Muon; enfoque experimental |
| Qwen2.5-0.5B | ~500M | 32K (según versión) | Apache 2.0 (versión base) | Hugging Face | Modelo instructivo ampliamente documentado |
| SmolLM2-360M | ~360M | 8K | Apache 2.0 | Hugging Face | Modelo pequeño con benchmarks publicados |
| Pythia-410M | ~410M | 2K | Apache 2.0 | Hugging Face | Modelo de investigación con checkpoints intermedios |

La comparación con alternativas de tamaño similar es aproximada: TwoHop 520m no publica contexto, licencia ni benchmarks, por lo que la comparación de rendimiento no es posible. Su rasgo diferencial es el diseño experimental con optimizadores Muon y AdamW, no sus capacidades de producción.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue en producción.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe ni calidad en castellano.
- Longitud de contexto no documentada: limita el diseño de aplicaciones que dependan de ventanas largas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas de razonamiento, código o matemáticas.
- Repositorio de investigación: el propósito declarado es el estudio de optimizadores; no es un modelo instructivo ni alineado para uso conversacional.
- Riesgo de alucinación: al no haber datos de alineación (RLHF/DPO) documentados, el riesgo de generación de contenido incorrecto es alto en uso directo.
- Sin cuantizaciones oficiales: cualquier conversión a GGUF o cuantización debe validarse por el usuario.
- Tamaño del repositorio (12,8 GB) y estructura en subcarpetas: requiere cargar explícitamente el parámetro `subfolder` para seleccionar la variante; un uso incorrecto puede descargar o cargar la variante equivocada.
- Metadatos incompletos en Hugging Face: pipeline no disponible, 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WUrbane/twohop-520m
- Modelos base referenciados en la model card (no verificados en la búsqueda): `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*` en Hugging Face
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
