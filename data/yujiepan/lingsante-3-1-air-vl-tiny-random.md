# yujiepan/lingsante-3.1-air-vl-tiny-random

## Resumen

`yujiepan/lingsante-3.1-air-vl-tiny-random` es un checkpoint "tiny" (diminuto) generado de forma sintetica a partir de `inclusionAI/LingSante-3.1-air-VL`, un modelo multimodal de tipo imagen-texto-a-texto desarrollado por inclusionAI. No es un modelo entrenado para producir respuestas utiles: sus pesos son inicializaciones aleatorias que reproducen la topologia exacta del modelo fuente, con el objetivo declarado de servir para pruebas y depuracion de infraestructura de inferencia.

El interes practico del checkpoint esta en que conserva la arquitectura `bailing_moe_v3_vl` del original (hibrido de atencion KDA-MLA con mezcla de expertos y torre de vision) pero reduciendo drasticamente las dimensiones internas: 5,9 millones de parametros frente a los 124,85 mil millones del modelo fuente. Esto permite validar pipelines de servicio, procesadores multimodales y configuraciones de paralelismo tensor en hardware modesto antes de desplegar el modelo real.

El repositorio se publica bajo la libreria `sglang`, con pesos en `safetensors` (11,9 MB en un unico fichero) y codigo de procesador remoto. No dispone de licencia declarada, idiomas soportados ni resultados de evaluacion. Su fecha de creacion es el 9 de diciembre de 2026 y acumula cero descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe_v3_vl`: transformer hibrido MoE con atencion KDA-MLA y torre de vision |
| Parametros totales | 5.906.664 (5,9 M) |
| Parametros activos | no disponible (16 expertos enrutados, top-k 8) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--context-length 2048` |
| Tipos de cuantizacion | BF16 (checkpoint en BF16 con sesgos de router y parametros de decaimiento KDA en F32); no se documentan GGUF ni otras |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (`model.safetensors`, 11,9 MB) |
| Modelo base | `inclusionAI/LingSante-3.1-air-VL` |
| Capas del decoder / grupo KDA-MLA | 12 / 6 (dos ciclos) |
| Capas densas antes del MoE | 2 |
| Expertos enrutados / top-k | 16 / 8 |
| Ancho oculto / denso / experto | 8 / 128 / 128 |
| Cabezas de atencion / rango LoRA KV / rango LoRA Q | 8 / 512 / no disponible |
| Ancho de cabeza QK (nope+RoPE) / V | 128+64 / 128 |
| Vocabulario / embeddings atados | 157184 / False |
| Capa MTP | ausente en el checkpoint |
| Profundidad / ancho oculto de vision | 4 / 32 |
| Precision del checkpoint | BF16 con sesgos de router F32 y parametros de decaimiento KDA en F32 |

## Arquitectura y entrenamiento

El modelo reproduce la arquitectura del fuente: un transformer con mezcla de expertos (MoE) que combina atencion KDA-MLA (un esquema de atencion con proyecciones LoRA de bajo rango para claves y valores) con una torre de vision para entrada imagen-texto. La configuracion tiny mantiene 12 capas de decoder organizadas en dos ciclos de 6 capas por grupo KDA-MLA, 2 capas densas antes del bloque MoE, 16 expertos enrutados con top-k 8 y un vocabulario de 157.184 tokens sin embeddings atados. La torre de vision se reduce a 4 capas de profundidad y 32 de ancho oculto.

No hay entrenamiento real: los pesos son inicializaciones aleatorias, segun declara el autor. El checkpoint se genera con un script (` .meta/create_model.py`) y un log de estructura (` .meta/model.log`). No se documentan datos de entrenamiento, tokens procesados, RLHF, DPO ni ninguna innovacion de decodificacion. La unica innovacion tecnica reseñable es la fidelidad estructural: mantiene el mismo layout de paralelismo tensor (TP=4) que el modelo fuente BF16, sin los requisitos de anchura de bloque que impondria un checkpoint con tiles block-FP8.

## Capacidades

- Generacion de texto e imagen-texto-a-texto a nivel de arquitectura, pero sin capacidad funcional real por los pesos aleatorios.
- Soporte de entrada multimodal (imagen + texto) mediante el procesador remoto del modelo base.
- Compatibilidad con tool calling y function calling a nivel de interfaz OpenAI en SGLang, no verificada funcionalmente.
- Soporte de agentes y razonamiento multi-paso solo como topologia, no como comportamiento aprendido.
- Capacidades multilingues: no disponibles (vocabulario de 157.184 tokens heredado, sin datos de cobertura).
- Capacidad especial: ninguna verificada; el checkpoint declara ausencia de capa MTP.

## Casos de uso

- Pruebas de humo de infraestructura SGLang: validar que el servidor arranca con `--tp 4`, `--enable-multimodal` y `--trust-remote-code` antes de desplegar el modelo de 124,85 B, reduciendo el coste de iteracion a un fichero de 11,9 MB.
- Depuracion de procesadores multimodales: comprobar la ruta de imagen del procesador remoto (que requiere OpenCV) y el manejo de peticiones `image_url` en formato base64 sin cargar la torre de vision completa.
- Validacion de pipelines CI/CD: ejecutar tests de integracion de la API compatible con OpenAI (chat completions, mensajes multimodales) en entornos sin GPU de gran capacidad.
- Pruebas de configuracion de paralelismo tensor: verificar el reparto de capas KDA-MLA y expertos MoE con TP=4 y comparar el layout con el checkpoint fuente BF16.
- Desarrollo de clientes y SDK: disponer de un endpoint ligero para probar librerias cliente, manejo de errores y formatos de respuesta sin depender de un modelo real.
- Benchmarking de latencia de infraestructura: medir sobrecarga de red, serializacion y arranque del servidor con un checkpoint minimo, aislando el coste del modelo del coste del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del checkpoint (11,9 MB en BF16); el consumo dominara por el runtime de SGLang y el procesador multimodal, no por los pesos.
- GPU recomendadas: el ejemplo verificado usa TP=4; el modelo fuente se sirve con TP=4 en 4 GPU de clase 141 GB o TP=8 en 8 H100/H800 de 80 GB. Para el tiny, TP=4 es la configuracion documentada, aunque por tamano cabria en una sola GPU consumer.
- Cabe en GPU consumer: si, por tamano de pesos; no se documenta una configuracion TP=1 verificada.
- Opciones de despliegue: SGLang (`sglang serve`) es la unica via verificada; requiere `opencv-python-headless` y `--trust-remote-code`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `yujiepan/lingsante-3.1-air-vl-tiny-random` | 5,9 M | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint aleatorio para pruebas |
| `inclusionAI/LingSante-3.1-air-VL` | 124,85 B | no disponible | no disponible | Hugging Face | Modelo fuente real, BF16, 249,71 GB en 50 ficheros |
| Alternativas tiny de otros autores | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no genera respuestas coherentes ni utiles; no debe usarse en produccion ni en evaluaciones de calidad.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; hay que consultar la licencia del modelo base `inclusionAI/LingSante-3.1-air-VL`.
- Riesgo de alucinacion total: cualquier salida es ruido estadistico, no conocimiento.
- El procesador es codigo remoto y exige `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; conviene auditar antes de usarlo en entornos sensibles.
- Requiere OpenCV para la ruta de imagen; sin `opencv-python-headless` el pipeline multimodal falla.
- No hay datos de sesgos, cobertura idiomatica ni evaluaciones; cualquier afirmacion sobre comportamiento es especulativa.
- La configuracion de servicio documentada usa TP=4 y contexto 2048; no se garantiza funcionamiento con otros valores.
- El repositorio indica que fue generado por "GPT-6.1-Sol", un dato de procedencia que conviene tener en cuenta al evaluar su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/yujiepan/lingsante-3.1-air-vl-tiny-random
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Script de creacion: `.meta/create_model.py` (dentro del repositorio)
- Log de estructura: `.meta/model.log` (dentro del repositorio)
- Entorno: `.meta/env.json` (dentro del repositorio)
