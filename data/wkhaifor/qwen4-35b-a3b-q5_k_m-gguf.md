# wkhaifor/Qwen4-35B-A3B-Q5_K_M-GGUF

## Resumen

Qwen4-35B-A3B-Q5_K_M-GGUF es una cuantización comunitaria, publicada por el usuario wkhaifor, del modelo Qwen/Qwen4-35B-A3B. Se distribuye en formato GGUF para su uso con llama.cpp y separa la carga en dos ficheros: el backbone de mezcla de expertos en Q5_K_M (25,03 GB) y una tabla de embeddings n-grama externa (PLE) en Q8_0 (21,76 GB, aproximadamente 20.000 millones de parámetros adicionales). El conjunto ocupa 46,79 GB, un 57,88% menos que los 111,09 GB del equivalente en BF16 GGUF.

La arquitectura combina un backbone MoE con una peculiaridad relevante: la segunda capa incorpora embeddings de bigramas y trigramas (PLE), que la release trata como tabla externa. Según los metadatos del Hub, el repositorio declara 20.480.458.752 parámetros en pesos, cifra que corresponde al backbone de 35B nominales y no a la suma del backbone más la tabla PLE.

Su interés radica en que permite ejecutar localmente la parte de texto de Qwen4-35B-A3B con una degradación de precisión controlada mediante matriz de importancia, y expone el resultado por API compatible con OpenAI vía `llama-server`. No incluye el proyector de visión ni el módulo de predicción de múltiples tokens (MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone) con capa de embeddings n-grama de bigramas y trigramas externa (PLE) |
| Parametros totales | 20.480.458.752 declarados en los metadatos del Hub (backbone); la tabla PLE añade aproximadamente 20.000 millones adicionales |
| Parametros activos | 3B nominales según la nomenclatura A3B del modelo base; dato no disponible en metadatos del repo |
| Longitud de contexto | 16.384 tokens en la configuración de evaluación; no se documenta el máximo del modelo base |
| Tipos de cuantizacion | Q5_K_M (backbone y mayoría de tensores), Q8_0 (tabla PLE), Q6_K (81 tensores), BF16 (21 tensores), F32 (324 tensores) |
| Idiomas soportados | no disponible en la ficha, aunque la calibración incluye chino (29,90%), inglés general (14,98%) y código (19,98%) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: `Qwen4-35B-A3B-Q5_K_M.gguf` y `Qwen4-35B-A3B-PLE-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El backbone sigue un esquema de mezcla de expertos con unos 35.000 millones de parámetros totales y 3.000 millones activos por token, según la denominación `-35B-A3B` del modelo base. La particularidad de Qwen4-35B-A3B es la capa `blk.1` de embedding n-grama (PLE), que concatena bigramas y trigramas a la entrada. En esta cuantización esa tabla se ha aislado en un GGUF propio (`--ple`) para reducir la huella del fichero principal y mantener una precisión superior (Q8_0) en un componente que no tolera bien la cuantización con pérdida.

El proceso de cuantización se calibró con `llama-imatrix` sobre 524.288 tokens (256 bloques de 2.048 tokens completos) del conjunto `eaddario/imatrix-calibration`. La composición del corpus preparado fue: chino 29,90%, peticiones de herramienta 25,03%, código 19,98%, inglés general 14,98% y matemáticas 10,10%. El backbone se cuantizó de BF16 a Q5_K_M directamente con `llama-quantize` y la matriz de importancia; la tabla PLE se convirtió por separado a Q8_0. Existe una sobreespecificación específica para `blk.1.ple_conv1d.weight` (forma `4 x 8192`) que debe mantenerse en BF16 porque la matriz de importancia contenía 32.768 estadísticas frente a las 4 por fila esperadas por el cuantizador. Los ficheros de configuración y la huella de calibración están en `recipe.json`.

La evaluación referida en la model card (19 de diciembre de 2026, EvalScope 1.16.0, 552 preguntas por variante) compara el modelo BF16 de referencia (R) con dos variantes cuantizadas (A y B), pero los resultados obtenidos no se transcriben en la información disponible.

## Capacidades

- Generación de texto con razonamiento configurable mediante ajustes del chat template (`enable_thinking` y `reasoning_effort`).
- Modo de razonamiento activable y desactivable por petición, con la etiqueta think gestionada en la plantilla de chat.
- Soporte de tool calling y function calling a través del chat template Jinja (`--jinja`).
- Capacidad de flujos de varios pasos y agentes gracias a la ventana de 16.384 tokens y al formato de chat compatible con OpenAI.
- Multilingüismo con especial cobertura de chino e inglés, reflejado también en el corpus de calibración.
- Ejecución local en llama.cpp y exposición como servidor compatible con la API de OpenAI (`/v1/chat/completions`).
- Esta cuantización excluye visión y el módulo MTP; el modelo base sí dispone de proyector visual, pero no está incluido.

## Casos de uso

- Asistente local para desarrolladores: ejecutar Qwen4 a través de `llama-server` en una workstation con GPU de 96 GB y consumir el endpoint desde plugins tipo Continue o clientes OpenAI-compatibles para autocompletado de código, con plantilla de chat y modo de razonamiento desactivable para reducir latencia.
- Generación y revisión de código en pipelines de CI: el corpus de calibración incluye un 19,98% de código y el modelo soporta tool calling, lo que permite integrarlo como paso de revisión de pull requests o generación de parches mediante llamadas a herramientas externas.
- Automatización de tareas de agentes con llamada a herramientas: los ajustes `--jinja` y `enable_thinking` permiten construir flujos multi-paso con el servidor OpenAI-compatible sin depender de servicios en la nube.
- Procesamiento de conversaciones multilingües: la mezcla de entrenamiento con un 29,90% de chino y un 14,98% de inglés general facilita atención automatizada en esos idiomas con hasta 16.384 tokens de contexto.
- Gestión de peticiones con herramientas y estructura JSON: el 25,03% de peticiones de herramienta en la calibración sugiere un rendimiento razonable en escenarios de function calling, integrable en backends de agentes y en herramientas de orquestación con el protocolo de OpenAI.
- Pilotos de inferencia local con requisitos de soberanía de datos: al usar licencia Apache 2.0 y formato GGUF, se puede desplegar en servidores propios sin tráfico a terceros y con verificación de integridad mediante `SHA256SUMS`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que la evaluación se ejecutó el 19 de diciembre de 2026 con EvalScope 1.16.0 sobre 552 preguntas por variante, comparando BF16 como referencia con dos variantes cuantizadas, pero los valores concretos no aparecen en la información suministrada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 43,58 GiB en disco (46,79 GB decimales) y en carga requiere aproximadamente esa cantidad más la caché KV. No se ha medido el mínimo de VRAM; el autor ha probado con una NVIDIA RTX PRO 6000 Blackwell de 96 GB.
- GPU recomendadas: para cargar los dos ficheros completos en memoria se necesita una tarjeta de gama profesional con al menos 48-80 GB de VRAM (RTX PRO 6000, A100 80 GB, H100, H20). En consumer GPU no caben ambos ficheros completos; con 24 GB (RTX 4090, RTX 3090) solo sería posible offload parcial a CPU y con una degradación notable de velocidad.
- Opciones de despliegue: `llama-server` de llama.cpp (probado con el build b13435) con las banderas `-m`, `--ple`, `-ngl 99`, `-np 1`, `-c 16384`, `--jinja`, `--fit off` y `--cache-ram 0`. vLLM, TGI, Ollama y otros servidores no se documentan para esta release.
- Latencia y throughput estimados: no disponible; la configuración de evaluación limita a una petición simultánea (`-np 1`) y 16.384 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Formato y cuantización | Tamaño de pesos | Licencia | Notas |
|---|---|---|---|---|
| wkhaifor/Qwen4-35B-A3B-Q5_K_M-GGUF (este) | GGUF Q5_K_M + PLE Q8_0 | 46,79 GB (dos ficheros) | Apache 2.0 | Cuantización comunitaria del modelo base, calibrada con 524.288 tokens |
| Qwen/Qwen4-35B-A3B (original) | Safetensors BF16 | 111,09 GB en BF16 GGUF equivalente | Apache 2.0 | Repositorio oficial del modelo base, incluye visión y MTP |
| Otras cuantizaciones GGUF del mismo modelo | no disponible | no disponible | según autor | No se listan alternativas en la información proporcionada |

## Limitaciones y advertencias

- Esta release solo contiene la parte de texto; el proyector de visión y el módulo MTP (predicción de múltiples tokens) no están incluidos.
- Requiere un build de llama.cpp con soporte de tabla PLE externa (`--ple`); versiones antiguas no reconocen la bandera y fallarán al cargar.
- Los dos GGUF deben cargarse en el mismo comando con las banderas `-m` y `--ple`; no se deben concatenar ni usar por separado.
- La sobreespecificación `blk.1.ple_conv1d.weight` en BF16 es obligatoria para preservar la fidelidad de la cuantización; omitirla degrada la capa de convolución n-grama.
- Al ser una cuantización comunitaria con 567 descargas y 0 likes, no cuenta con validación oficial de Qwen; conviene verificar `SHA256SUMS`.
- Riesgo de alucinación inherente a los modelos de 3B parámetros activos: aunque la ventana es de 16.384 tokens en la configuración probada, el razonamiento profundo y las tareas matemáticas (10,10% del corpus de calibración) pueden ser menos fiables que en modelos densos de mayor tamaño.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base debe revisarse por si su ficha oficial añade términos adicionales (no disponibles en esta información).
- Las métricas de calidad de esta cuantización concreta no están publicadas en la ficha, por lo que no se puede cuantificar la pérdida respecto al BF16.
- La latencia por petición en configuraciones de una sola conexión (`-np 1`) no está medida; en entornos con VRAM inferior al tamaño total habrá una penalización severa por offload a CPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wkhaifor/Qwen4-35B-A3B-Q5_K_M-GGUF
- Modelo base (ModelScope): https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B
- README en chino: https://huggingface.co/wkhaifor/Qwen4-35B-A3B-Q5_K_M-GGUF/blob/main/README_zh.md
- Fichero de configuración y huella de calibración: https://huggingface.co/wkhaifor/Qwen4-35B-A3B-Q5_K_M-GGUF/blob/main/recipe.json
- Checksums SHA256: https://huggingface.co/wkhaifor/Qwen4-35B-A3B-Q5_K_M-GGUF/blob/main/SHA256SUMS
- Dataset de calibración: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Build de llama.cpp probado (b13435): https://github.com/ggml-org/llama.cpp/tree/0c93da0d76cbbb62489684e048407cfeff73bd31
