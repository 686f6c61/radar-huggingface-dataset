# tamperproofai/all-MiniLM-L6-v2-seal

## Resumen

all-MiniLM-L6-v2-seal es un paquete cifrado en formato `.seal` (contenedor `SEALPKG1`) del modelo de extraccion de embeddings de frases `sentence-transformers/all-MiniLM-L6-v2`, publicado por el proyecto tamperproofai. El modelo subyacente, desarrollado originalmente por Sentence Transformers, produce embeddings de frases de 384 dimensiones y fue entrenado sobre pares de frases para tareas de similitud semantica y recuperacion; el paquete aporta una capa de proteccion criptografica de los pesos en reposo y verificacion de integridad de tipo fail-closed.

La propuesta diferencial no es arquitectonica sino de seguridad: los pesos viajan cifrados en un fichero `model.seal` de 57,09 MiB con entropia aproximada de 8,00 b/B, se protegen mediante verificacion de integridad que bloquea la ejecucion ante manipulacion y emiten un recibo firmado `X-Seal-Receipt` en cada llamada de inferencia, sin requerir enclaves TEE de CPU o GPU. El paquete se sirve con una herramienta `seal serve` compatible con las rutas `/api/*` de Ollama y `/v1/*` de OpenAI (incluida `/v1/embeddings`), lo que permite sustituir un servidor local existente sin cambiar el cliente.

Es relevante ahora porque combina un modelo pequeno y probado (22M de parametros, adecuado para CPU, Apple Silicon Metal y CUDA) con un mecanismo de proteccion de artefactos en inferencia local, un escenario habitual en despliegues de embeddings en portatiles y entornos de empresa donde los pesos no deben quedar expuestos en claro. El modelo se publica con licencia Apache 2.0, que hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MiniLM (destilado), encoder para generacion de embeddings; detalles internos no disponibles en la model card |
| Parametros totales | 22M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (indicado en la model card para el paquete `.seal`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Paquete cifrado `SEALPKG1` (`model.seal`, 57,09 MiB, SHA-256 `eae4741390446144803c4489c843cbb983821b2dc13b7c03adc628dbc1887b9a`); libreria de carga: MLX |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer del tipo MiniLM, derivado y afinado desde `sentence-transformers/all-MiniLM-L6-v2`, con 22M de parametros y una salida de embeddings de 384 dimensiones. El paquete distribuido se carga con la libreria MLX y almacena los pesos cifrados en un contenedor propietario `SEALPKG1`, con cuantizacion Q8 y una degradacion declarada de similitud coseno no inferior a 0,999 respecto al modelo original. El packaging anade verificacion de integridad fail-closed y un recibo firmado por inferencia; la ejecucion del servidor requiere pasar el tokenizador de Hugging Face del modelo base mediante el parametro `--hf-tokenizer`.

No se dispone de informacion detallada en la model card sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni sobre si se aplico RLHF, DPO u otra etapa de alineamiento; tampoco se documentan innovaciones tecnicas del modelo original mas alla de las propias de MiniLM y del empaquetado cifrado del runtime.

## Capacidades

- Extraccion de embeddings de frases con salida de 384 dimensiones (pipeline `feature-extraction`).
- Soporte de similitud semantica y recuperacion de informacion mediante representaciones vectoriales.
- Servidor local compatible con la API de Ollama (`/api/*`) y con la API de OpenAI (`/v1/embeddings`, `/v1/completions`, `/v1/chat/completions`, streaming SSE y NDJSON).
- Integracion con herramientas cliente de Ollama, Open WebUI, AnythingLLM, LM Studio, Jan, Msty, llama-server, LocalAI y KoboldCpp apuntando a la URL base local.
- Ejecucion en CPU de portatil, Apple Silicon (Metal) y CUDA.
- Proteccion de artefactos: pesos cifrados en reposo, verificacion de integridad fail-closed y recibo firmado `X-Seal-Receipt` por llamada.
- Capacidad de generacion de texto: no disponible; el modelo es un encoder de embeddings, no un generador.

## Casos de uso

- Busqueda semantica local en portatil: indexar documentos con embeddings de 384 dimensiones generados por el servidor `seal serve` y recuperar fragmentos por similitud coseno con latencia baja en CPU o Apple Silicon.
- Sustitucion de un endpoint de embeddings existente: el servidor expone `/v1/embeddings` compatible con OpenAI, de modo que una aplicacion que ya consuma esa ruta puede apuntar a `http://127.0.0.1:11434/v1` sin modificaciones de codigo.
- Pipeline de RAG en entorno de empresa: usar el paquete cifrado para que los pesos y el modelo no circulen en claro entre equipos, manteniendo verificacion de integridad fail-closed ante manipulacion del fichero.
- Integracion con Open WebUI o AnythingLLM: configurar `OLLAMA_HOST` hacia el servidor local para dotar a estas interfaces de capacidades de embeddings sin dependencias de servicios externos.
- Clasificacion y agrupacion de tickets o comentarios: calcular embeddings por lotes y aplicar clustering o comparacion contra prototipos para enrutar soporte o detectar duplicados.
- Deduplicacion y deteccion de parafrasis: comparar embeddings de pares de frases con umbral de similitud coseno para detectar contenido repetido en corpus internos.
- Procesado en cliente con requisitos de auditoria: el recibo firmado `X-Seal-Receipt` permite registrar que llamada se ejecuto con un artefacto verificado, util en flujos con trazabilidad exigida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada por el autor es la similitud coseno media del paquete Q8 respecto al modelo base, con valor no inferior a 0,999.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 57,09 MiB en disco con cuantizacion Q8; el modelo base tiene 22M de parametros, por lo que la inferencia cabe holgadamente en memoria de CPU y en cualquier GPU con espacio libre de unos cientos de MiB.
- GPU recomendadas: no se especifican modelos concretos; el autor indica compatibilidad con CPU de portatil, Apple Silicon Metal y CUDA.
- Cabe en GPU de consumo: si, dado el tamano del modelo; no se detalla una lista de tarjetas verificadas.
- Opciones de despliegue: servidor local `seal serve --seal-file model.seal --port 11434 --hf-tokenizer sentence-transformers/all-MiniLM-L6-v2`, con MLX en Apple Silicon (opcion de puerto 8080 estilo `mlx_lm.server`); interoperabilidad documentada con Ollama, Open WebUI, AnythingLLM, LM Studio, Jan, Msty, llama-server, LocalAI y KoboldCpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del embedding | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| all-MiniLM-L6-v2-seal (este) | 22M | 384 | no disponible | Apache 2.0 | `.seal` cifrado (Q8) | Empaquetado cifrado con verificacion de integridad y recibo firmado; servidor compatible Ollama/OpenAI |
| sentence-transformers/all-MiniLM-L6-v2 | 22M | 384 | no disponible | Apache 2.0 | safetensors / PyTorch | Modelo base; sin capa de cifrado ni recibo de integridad |
| Otras variantes MiniLM del catalogo de Sentence Transformers | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada para comparar cifras |

No se han aportado datos de rendimiento comparados para otros modelos; la comparativa se limita a las caracteristicas documentadas del modelo base y del paquete.

## Limitaciones y advertencias

- El modelo produce embeddings, no texto generado: las rutas de chat y completions del servidor no deben interpretarse como capacidades generativas de este modelo.
- Sesgos conocidos: no disponible. Al heredar los pesos de `sentence-transformers/all-MiniLM-L6-v2`, los sesgos del modelo base se trasladan al paquete; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no aplica de forma directa en un encoder, pero la similitud semantica puede devolver vecinos espurios si el corpus de indexado no esta bien normalizado.
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada; no asumir cobertura multilingue sin verificar con el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las condiciones habituales de atribucion y aviso; el uso del paquete cifrado y del SDK depende de las condiciones de tamperproof.io, no detalladas en la informacion disponible.
- La verificacion de integridad es fail-closed: cualquier diferencia de SHA-256 o corrupcion del fichero impedira la carga, lo que exige planificar la distribucion y el respaldo del artefacto en despliegues.
- El contenedor `SEALPKG1` y la herramienta `seal serve` son propietarios; la portabilidad a otros runtimes como vLLM, llama.cpp o TGI no esta documentada.
- La licencia y compatibilidad de terceros que consuman el recibo firmado no se especifican en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/tamperproofai/all-MiniLM-L6-v2-seal
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Documentacion: https://tamperproof.io/docs/
- SDK e integraciones de servidor local: https://tamperproof.io/docs/reference/sdk/
