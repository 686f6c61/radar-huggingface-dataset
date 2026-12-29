# rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated-flare-c16

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-flare-c16 es un artefacto de despliegue preempaquetado ("Flare core") del checkpoint abliterado DeepSeek-V4.1-Flash-1214, publicado por el usuario rumplestilzken en Hugging Face. No es un modelo entrenado desde cero ni una cuantizacion generica de pesos: es un núcleo preparado con la herramienta Flare sobre 4 aceleradores NVIDIA DGX Spark (GB10) en configuración de tensor parallel 4, con un contrato firmado que fija sus condiciones de ejecución.

El núcleo está limitado explícitamente a c=16, es decir, un máximo de 16 peticiones concurrentes (`max_active: 16`). La ventana de secuencia declarada en el contrato es de 1.048.576 tokens (1 M), con un tamaño de chunk de prefill de 8.192 tokens y 96 páginas de 128 tokens. El repositorio ocupa 518,4 GB y se distribuye como safetensors firmados con un descriptor central y ficheros por rango.

Su relevancia actual es acotada: se trata de una variante de publicación reciente (creada y actualizada el 29 de diciembre de 2026), sin descargas ni likes registrados, orientada a flujos de despliegue reproducibles y verificables con `sparkrun` sobre hardware GB10. Para quien no opere ese cluster, el artefacto no es directamente utilizable como modelo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (checkpoint base DeepSeek-V4.1-Flash-1214; el repositorio solo describe el artefacto de despliegue Flare) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1 M), segun el contrato firmado (`max_sequence_tokens`) |
| Tipos de cuantizacion | 8-bit (etiqueta del repositorio); el contrato no detalla el esquema de cuantizacion |
| Idiomas soportados | No disponible |
| Licencia | other (licencia personalizada; ver `LICENSE.model.md` y el enlace de licencia del checkpoint base) |
| Formato de pesos | safetensors (descriptor `model.safetensors` firmado + 49 ficheros de payload por rango; `weights/tp4/rank-{0..3}/layer-000..039.safetensors` y `misc.safetensors`) |

Datos adicionales del contrato firmado:

| Campo | Valor |
|---|---|
| `max_active` (concurrencia) | 16 |
| `max_sequence_tokens` | 1.048.576 |
| `prefill_chunk_size` | 8.192 |
| `pages` / `page_tokens` | 96 / 128 |
| Hardware | gb10 |
| Tensor parallel | 4 |
| Tamano del repositorio | 518,4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (tipo de transformer, uso de MoE, número de capas más allá de las 40 capas referenciadas en el layout de pesos por rango, ni datos de entrenamiento). El repositorio documenta exclusivamente la preparacion del núcleo Flare: un descriptor firmado (`model.safetensors`) que contiene identidad, contrato y lista de ficheros por rango, acompañado de pesos particionados en TP4, grafos y kernels de despliegue, estado inicial, shards de "engram" con pesos y escalas, clave pública de firma (`publisher.json`), procedencia (`sparkrun-artifact.json`) y manifiesto de hashes SHA-256 y tamanos (`sparkrun-manifest.json`).

La procedencia registrada indica que el checkpoint fuente es `rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated` en la revision `ef1fe2ca0f9934c1bb3518d932d01ea23c9255f0`, preparado el 28 de diciembre de 2026 con Flare (motor `80efef5bd25c67038b351a437c02d14e832abe97`, receta `c585da83fced836905e17142cd9b1be7979e2785`, receta `rumplestilzken--deepseek-v4.1-flash-1214-tp4-flare-c16.yaml` en `dgx_spark_recipes`). No se documentan datos de entrenamiento, proceso de RLHF/DPO ni innovaciones tecnicas del modelo base. El sufijo "abliterated" indica que el checkpoint fuente procede de un proceso de abliteracion, pero no se aportan detalles del procedimiento.

## Capacidades

- Generacion de texto en pipeline `text-generation`. El resto de capacidades especificas (razonamiento, codigo, matematicas, vision) no estan documentadas en la informacion disponible.
- Ventana de contexto de 1.048.576 tokens segun el contrato del artefacto.
- Ejecucion en modo servidor firmado con `sparkrun flare run <recipe> --cluster switch --source published` (o `--source auto`), con verificacion de firma y omision de la preparacion Ignition.
- Capacidad de servicio limitada a 16 peticiones concurrentes; una receta que exija mayor concurrencia (por ejemplo, una variante c=32) rechaza este núcleo mediante su control de capacidad.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues y modos especiales (thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue reproducible en cluster DGX Spark GB10: el artefacto permite levantar el checkpoint abliterado en 4 nodos con tensor parallel 4 sin repetir el proceso de preparacion, gracias al descriptor firmado y al manifiesto SHA-256. Es adecuado porque elimina variabilidad entre despliegues.
- Servicio de inferencia interactiva de baja concurrencia: con `max_active: 16`, el núcleo encaja en escenarios de hasta 16 peticiones simultaneas, como un asistente interno de equipo o un chatbot de uso moderado.
- Procesamiento de documentos extensos: la ventana declarada de 1 M tokens permite cargar contratos, informes o bases de codigo completas en una sola peticion. Conviene validar en produccion el coste de prefill con chunks de 8.192 tokens.
- Flujos de despliegue con integridad verificable: equipos que requieran autenticidad del artefacto pueden apoyarse en `publisher.json`, `sparkrun-artifact.json` y `sparkrun-manifest.json` para auditar identidad del núcleo, lista de ficheros por rango y licencia antes de servir el modelo.
- Evaluacion de variantes abliteradas: investigadores que estudien el efecto de la abliteracion sobre el comportamiento del checkpoint fuente pueden comparar resultados entre variantes de cuantizacion y concurrencia dentro del ecosistema Flare.
- Reproduccion de recetas de cluster: combinando el núcleo con la receta YAML referenciada (`rumplestilzken--deepseek-v4.1-flash-1214-tp4-flare-c16.yaml`), se puede reconstruir la configuracion TP4 con grafos, kernels y estado inicial precompilados.
- Benchmarking de capacidad y memoria en GB10: el contrato (96 paginas de 128 tokens, chunk de 8.192) sirve como base para medir latencia de prefill y throughput de decodificacion bajo concurrencia controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: 4x NVIDIA DGX Spark (GB10) en tensor parallel 4. El núcleo no esta preparado para otro numero de GPUs ni otro tipo de acelerador.
- VRAM estimada: no disponible. El recuento de parametros no esta verificado y el repositorio ocupa 518,4 GB en disco, repartidos entre 4 rangos; no se debe inferir la VRAM a partir de ese tamaño.
- GPU recomendadas: GB10 (DGX Spark) en grupos de 4. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabeza en GPU consumer: no disponible; el artefacto esta ligado a hardware GB10.
- Opciones de despliegue: `sparkrun flare run` con `--source published` o `--source auto`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La concurrencia maxima garantizada es de 16 peticiones activas y el chunk de prefill es de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Formato / despliegue |
|---|---|---|---|---|---|
| rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated-flare-c16 | No disponible | 1.048.576 tokens | other | 4x GB10 (TP4) | safetensors firmado + Flare |
| rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated | No disponible | No disponible | other | No disponible | Safetensors (checkpoint base, sin preparar) |
| Variante Flare c=32 del mismo checkpoint | No disponible | No disponible | other | GB10 (TP4, segun receta) | No publicada a la fecha de esta ficha |

La informacion disponible no incluye modelos comparables de terceros con datos verificables de parametros, contexto o rendimiento, por lo que la comparativa se limita al linaje del propio artefacto.

## Limitaciones y advertencias

- Concurrencia maxima de 16 peticiones activas; no puede atender cargas superiores y una receta con requisitos mayores rechazara el núcleo.
- Hardware fuertemente restringido: solo 4x GB10 con TP4. No hay evidencia de funcionamiento en otras GPUs ni en configuraciones de menos dispositivos.
- Licencia "other" personalizada: es necesario revisar `LICENSE.model.md` y el enlace de licencia del checkpoint base antes de cualquier uso comercial.
- El checkpoint base procede de un proceso de abliteracion: puede alterar la distribucion de respuestas del modelo original; no se documentan evaluaciones de seguridad ni de sesgos asociadas.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue ni calidad en castellano.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas en la informacion disponible.
- Repositorio recien publicado (0 descargas, 0 likes) y sin verificar el recuento de parametros; el sufijo `V4.1-Flash-1214` del nombre no debe tomarse como especificacion tecnica confirmada.
- El uso requiere el ecosistema `sparkrun` y la receta correspondiente; no se ofrece integracion con servidores de inferencia estandar.
- La almacenamiento en disco es de 518,4 GB, lo que exige espacio y ancho de banda considerables durante la descarga y verificacion de cada rango.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated-flare-c16
- Checkpoint base: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated
- Licencia del checkpoint base: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated/blob/ef1fe2ca0f9934c1bb3518d932d01ea23c9255f0/LICENSE
- Revision de procedencia del checkpoint base: `ef1fe2ca0f9934c1bb3518d932d01ea23c9255f0`
- Receta de despliegue: `rumplestilzken--deepseek-v4.1-flash-1214-tp4-flare-c16.yaml` (repositorio `dgx_spark_recipes`; no se proporciona URL en la informacion disponible)
