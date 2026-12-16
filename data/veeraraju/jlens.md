# Veeraraju/jlens

## Resumen

Veeraraju/jlens es un repositorio de artefactos de interpretabilidad mecánica: lentes jacobianas (J-Lens), lentes J++ y lentes R (R-Lens) ajustadas sobre modelos de lenguaje de terceros (Llama 3.1 8B Instruct, Llama 3.3 70B Instruct, Mistral Small 3.1 24B Instruct, Qwen2.5 72B Instruct, Gemma 3 27B, GLM-4.7 Flash, Qwen3.5 27B y el modelo de sandbagging "cedar"). No es un modelo generativo, sino un conjunto de matrices de proyección que permiten leer el estado residual de un transformer en el espacio de tokens del vocabulario, algo habitual en estudios de logit lens y análisis de representaciones internas.

El repositorio sigue una estructura de directorios `{slug}/{jlens|jpp|rlens}/Salesforce-wikitext/` y contiene ficheros `.pt` (PyTorch) ajustados con el corpus WikiText-103, con `max_seq_len=128` y distinto número de prompts según la lente (231 a 1000 para J-Lens, 64 para J++ y R-Lens). El tamaño del repositorio es de 138 GB, lo que refleja el coste de almacenar lentes de modelos de hasta 72B de parámetros.

Su relevancia radica en que ofrece lentes precalculadas para varios de los modelos abiertos más usados, evitando que cada investigador tenga que reajustarlas. La licencia es Apache 2.0 y los idiomas declarados se limitan al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de lentes de interpretabilidad; los modelos objetivo son transformers de terceros) |
| Parametros totales | No disponible (los ficheros son lentes, no pesos de modelo; el repo ocupa 138 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica al artefacto; el ajuste se realizó con `max_seq_len=128` |
| Tipos de cuantizacion | No disponible (ficheros `.pt` en precisión de entrenamiento) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Los artefactos son lentes ajustadas mediante protocolos estándar sobre el corpus WikiText-103 (ruta `Salesforce-wikitext`). Una J-Lens estima una transformación lineal (jacobiano) que proyecta activaciones intermedias al espacio de logits; J++ extiende el ajuste con 8 expertos y modos de propagación de relevancia (`lrp_mode=r+experts` o `lrp_mode=rlens`); R-Lens es una versión agrupada (pooled) del ajuste J++, o en el caso de Llama 3.3 70B un ajuste LRP de clúster único con jacobiano agrupado.

Los detalles de ajuste varían por entrada: `cedar` J-Lens con 231 prompts (convergencia antes de los 1000 solicitados), `dim_batch=8`; Llama 3.1 8B Instruct con 302 prompts y `dim_batch=32`; Mistral Small 3.1 24B con 1000 prompts y `dim_batch=4`; Qwen2.5 72B con 500 prompts (convergencia antes de 1000), banda de workspace 55–74 y `dim_batch=8`. Todas las lentes J++ y R-Lens usan 64 prompts y `max_seq_len=128`. El autor indica que el ajuste se hizo con código publicado y protocolos estándar.

## Capacidades

- Generación de texto: no aplica; el repositorio no contiene un modelo generativo.
- Interpretabilidad: permite inspeccionar representaciones internas de modelos Llama, Mistral, Qwen, Gemma y GLM mediante logit lens, J-Lens, J++ y R-Lens.
- Análisis de sandbagging: incluye lentes para `cedar`, un modelo Llama-3.3-70B entrenado para simular sandbagging.
- Soporte multi-modelo: lentes para modelos de 8B a 72B en una misma estructura de directorios.
- Tool calling, agentes, visión, audio: no disponibles; fuera del alcance del artefacto.
- Capacidades multilingües: limitadas al inglés en el ajuste (corpus WikiText-103 en inglés).

## Casos de uso

- Auditoría de representaciones internas: cargar una J-Lens de Llama 3.1 8B Instruct y proyectar activaciones de capas intermedias al vocabulario para identificar qué tokens "espera" el modelo en cada capa, útil en estudios de circuitos y mecanística.
- Detección de sandbagging: usar las lentes de `cedar` para comparar la trayectoria de logits internos entre el modelo base Llama 3.3 70B y su variante sandbagging, y localizar en qué capas diverge el comportamiento.
- Investigación de razonamiento multi-paso: la lente de Qwen2.5 72B con banda de workspace 55–74 permite analizar cómo evoluciona la representación interna en capas concretas durante tareas de razonamiento.
- Análisis de modelos MoE: las lentes J++ con 8 expertos y `lrp_mode=r+experts` sobre GLM-4.7 Flash permiten estudiar la contribución de expertos individuales a la predicción final.
- Reproducibilidad de experimentos: al estar las lentes precalculadas y publicadas con parámetros de ajuste documentados (n_prompts, dim_batch, max_seq_len), facilitan replicar estudios de logit lens sin reentrenar.
- Evaluación comparativa entre familias: disponer de lentes para Llama, Mistral, Qwen, Gemma y GLM en la misma estructura permite comparar dinámicas de representación entre arquitecturas bajo el mismo protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica directamente; el repositorio no ejecuta un modelo. Para usar una lente es necesario cargar el modelo objetivo (de 8B a 72B parámetros) más la lente correspondiente.
- GPU recomendadas: para modelos de 8B, una RTX 4090 (24 GB) es suficiente en fp16/bf16; para 24B–27B se recomienda A100 40GB o H100; para 70B–72B se requiere A100 80GB, H100 80GB o configuración multi-GPU.
- Consumer GPU: los modelos de 8B caben en RTX 4090, RTX 3090 o similares con 24 GB; los de 24B–27B caben en cuantización de 4–8 bits en GPUs de 24–48 GB; los de 70B no caben en consumer GPU sin cuantización agresiva o descarga a CPU.
- Opciones de despliegue: los ficheros son `.pt` de PyTorch y se cargan con la librería `jlens`; el modelo objetivo puede servirse con vLLM, TGI o llama.cpp, pero la extracción de activaciones intermedias requiere acceso al modelo en PyTorch/Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Modelos cubiertos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Veeraraju/jlens | Lentes J-Lens, J++ y R-Lens | Llama 3.1 8B, Llama 3.3 70B, Mistral Small 3.1 24B, Qwen2.5 72B, Gemma 3 27B, GLM-4.7 Flash, Qwen3.5 27B, cedar | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Lentes publicadas por los autores de logit lens / tuned lens | Lentes de interpretabilidad | Varía por publicación | Varía | Repositorios académicos y Hugging Face |
| Artefactos SAE (sparse autoencoders) de interpretabilidad | Diccionarios dispersos | Principalmente modelos pequeños y medianos | Varía | Hugging Face y Neuronpedia |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas.

## Limitaciones y advertencias

- No es un modelo: no debe esperarse generación de texto ni capacidades de razonamiento; es un conjunto de artefactos de interpretabilidad.
- Cobertura limitada: solo hay lentes para los modelos listados; no cubre otras arquitecturas ni versiones.
- Idioma: el ajuste se hizo sobre WikiText-103 en inglés, por lo que la fidelidad de las lentes en otros idiomas no está garantizada.
- Longitud de contexto del ajuste: `max_seq_len=128`, lo que puede limitar la validez de las lentes en secuencias mucho más largas.
- Número de prompts reducido en J++ y R-Lens (64), lo que puede afectar a la precisión de la estimación frente a ajustes con más datos.
- Repositorio de 138 GB: requiere espacio en disco considerable y descarga selectiva de ficheros.
- Popularidad nula en el momento de la consulta (0 descargas, 0 likes): no hay validación comunitaria publicada.
- Licencia Apache 2.0: permite uso comercial, pero la licencia de cada modelo objetivo (Llama, Mistral, Gemma, Qwen, GLM) debe verificarse por separado.
- Riesgo de alucinación: no aplica al artefacto, pero sí a las interpretaciones que se hagan de las proyecciones, que son aproximaciones lineales del comportamiento interno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Veeraraju/jlens
- Modelo `cedar` (sandbagging Llama-3.3-70B): https://huggingface.co/sandbagging-games/cedar
- Árbol de ficheros de `cedar`: https://huggingface.co/Veeraraju/jlens/tree/main/cedar
- Árbol de ficheros de `llama-3.1-8b-it`: https://huggingface.co/Veeraraju/jlens/tree/main/llama-3.1-8b-it
- Árbol de ficheros de `mistral-small-3.1-24b-it`: https://huggingface.co/Veeraraju/jlens/tree/main/mistral-small-3.1-24b-it
- Árbol de ficheros de `qwen2.5-72b-it`: https://huggingface.co/Veeraraju/jlens/tree/main/qwen2.5-72b-it
- Árbol de ficheros de `glm-4.7-flash`: https://huggingface.co/Veeraraju/jlens/tree/main/glm-4.7-flash
- Árbol de ficheros de `gemma-3-27b-it`: https://huggingface.co/Veeraraju/jlens/tree/main/gemma-3-27b-it
- Árbol de ficheros de `llama-3.3-70b-it`: https://huggingface.co/Veeraraju/jlens/tree/main/llama-3.3-70b-it
- Árbol de ficheros de `qwen3.5-27b`: https://huggingface.co/Veeraraju/jlens/tree/main/qwen3.5-27b
