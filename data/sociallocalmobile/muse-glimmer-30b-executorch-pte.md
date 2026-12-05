# SocialLocalMobile/Muse-Glimmer-30B-ExecuTorch-PTE

## Resumen

Muse Glimmer 30B es un modelo multimodal image-text-to-text desarrollado por meta-models, del que SocialLocalMobile publica checkpoints comunitarios optimizados para inferencia local. La relevancia de este repositorio concreto reside en que no contiene los pesos originales en formato estándar, sino exportaciones a ExecuTorch (formato PTE) pensadas para ejecutar el modelo en Apple silicon mediante el backend MLX/Metal y en GPUs NVIDIA con CUDA 13.2.

El modelo base tiene 30B parámetros y una longitud de contexto nativa de 131.072 tokens (128K). Las exportaciones emplean cuantización K-quant en dos perfiles: uno compacto de 17 GB (Q4_K_M) y otro de mayor calidad denominado Dynamic (Q4_K_XL). Además, el repositorio incorpora decodificación especulativa mediante borradores DFlash y DFlash2, que se empaquetan junto al modelo objetivo para acelerar la generación.

Este checkpoint es relevante para desarrolladores que necesitan desplegar un modelo de 30B multimodal en hardware de consumo o estaciones de trabajo sin depender de frameworks de serving tradicionales, ya que ExecuTorch permite un runtime ligero con caché KV gestionada fuera del grafo y contexto de sesión configurable en el arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal image-text-to-text; detalles no publicados) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K, limite nativo del checkpoint) |
| Tipos de cuantizacion | KQuant-17GB-Q4_K_M y KQuant-Dynamic-Q4_K_XL; borrador DFlash2 en Q4_K_M; activaciones FP16 (Metal) y BF16 (CUDA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch PTE; PTD externo para pesos CUDA (aoti_cuda_blob.ptd); pos_embed.bin para variantes con imagen |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse Glimmer 30B ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). La model card del repositorio se centra exclusivamente en el proceso de exportacion y despliegue, no en las caracteristicas del modelo original.

La innovacion tecnica destacable de estas exportaciones es el uso de ExecuTorch con caché KV fuera del grafo: el runtime de serving es el propietario de la caché, lo que permite elegir el contexto de sesion en el arranque mediante `--max-context` (servidor Python) o `--max_session_tokens` (worker nativo) sin reexportar el modelo. Las variantes con DFlash y DFlash2 incorporan pesos de un modelo borrador en el mismo fichero PTE para decodificacion especulativa. Las exportaciones CUDA se compilaron con codigo nativo SM80, PTX compute_80 y un limite de memoria compartida Triton de 101.376 bytes por bloque.

## Capacidades

- Generacion de texto y razonamiento en modo texto (variantes `text-solo`).
- Entrada de imagen en las variantes `text-image-dflash2-metal`, que aceptan PNG o JPEG como parte `image_url` inline en el endpoint OpenAI `/v1/chat/completions`.
- Tool calling: validado explicitamente en las exportaciones CUDA text-solo.
- Decodificacion especulativa con borradores DFlash y DFlash2 (variantes con sufijo `dflash` o `dflash2`).
- Contexto de sesion configurable hasta 131.072 tokens.
- Concurrencia: las exportaciones CUDA validaron ocho peticiones cortas concurrentes; la cache KV CUDA dispone de 24 slots.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local en Mac con Apple silicon: las variantes Metal permiten ejecutar un modelo de 30B cuantizado en Q4_K_M o Q4_K_XL mediante el backend MLX/Metal de ExecuTorch, con contexto ajustable en el arranque para adaptar el consumo de memoria al equipo.
- Servicio de inferencia en GPU A100: las exportaciones CUDA text-solo con BF16 y 24 slots de cache KV estan pensadas para servir peticiones concurrentes con contexto de hasta 131.072 tokens, adecuadas para atender multiples usuarios desde un unico nodo.
- Procesamiento de documentos largos: el contexto nativo de 128K permite analizar informes, expedientes o bases de codigo extensas en una sola sesion sin truncar el contenido.
- Analisis de imagenes con texto asociado: las variantes `text-image-dflash2-metal` aceptan imagenes inline junto al historial de conversacion, utiles para tareas de descripcion, extraccion de datos o preguntas sobre capturas y fotografias en entornos locales.
- Automatizacion con herramientas: el soporte validado de tool calling en las exportaciones CUDA permite integrar el modelo en flujos de agentes que invocan APIs externas o funciones del sistema.
- Aceleracion de la generacion en produccion: el uso de DFlash2 como borrador de decodificacion especulativa reduce la latencia por token en escenarios de respuesta interactiva, manteniendo el modelo objetivo en cuantizacion Q4.
- Despliegue reproducible y auditable: cada variante incluye un `provenance.json` con revisiones de origen, ajustes de exportacion, tamano exacto y checksum SHA-256, lo que facilita la verificacion de artefactos en pipelines de CI/CD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el perfil de cuantizacion objetivo se denomina 17G, pero la model card aclara que no equivale al tamano final del PTE ni a la memoria total en ejecucion. El repositorio completo ocupa 266,6 GB.
- Apple silicon: variantes Metal con backend MLX/Metal de ExecuTorch; el contexto de sesion se selecciona con `--max-context` o `--max_session_tokens` hasta 131.072 tokens, lo que permite ajustar el consumo de memoria.
- NVIDIA: exportaciones CUDA 13.2 validadas en una GPU de clase A100 de 80 GiB con codigo nativo SM80. La compatibilidad con RTX 5090 no esta verificada.
- GPU de consumo: no se confirma soporte en GPUs consumer; las pruebas CUDA se realizaron en A100.
- Despliegue: runtime propio `muse-glimmer serve`, con soporte de decodificacion especulativa (`--dflash`, `--dflash-n-draft`) y concurrencia configurable. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Latencia y throughput: no disponibles; los datos de timing por variante se remiten al `provenance.json` de cada exportacion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad del modelo base.
- Los idiomas soportados no estan especificados; no hay garantia de cobertura multilingue.
- Las exportaciones CUDA se validaron unicamente en una GPU de clase A100 de 80 GiB; el funcionamiento en otras GPUs, incluida RTX 5090, es desconocido.
- Las variantes CUDA DFlash2 se etiquetan como artefactos de desarrollo, no como listos para produccion.
- En las variantes con imagen, es necesario reenviar la imagen junto al historial de conversacion en cada peticion.
- El fichero PTE y su PTD o `pos_embed.bin` asociados deben mantenerse juntos; separarlos rompe la ejecucion.
- La etiqueta 128K describe el contexto nativo de la exportacion, no la longitud de los prompts de validacion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original antes de un uso comercial.
- El repositorio es grande (266,6 GB); descargar solo la variante necesaria mediante `--include` o rutas especificas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SocialLocalMobile/Muse-Glimmer-30B-ExecuTorch-PTE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- GGUFs originales: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
