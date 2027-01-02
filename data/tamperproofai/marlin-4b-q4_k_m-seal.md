# tamperproofai/Marlin-4B-Q4_K_M-seal

## Resumen

Marlin-4B-Q4_K_M-seal es un paquete de modelo de lenguaje local de 4.205.751.296 parametros (4B) publicado por Tamper Proof AI, derivado del checkpoint base SimeronAI/Marlin-4B y cuantizado en formato Q4_K_M. Su particularidad no es la arquitectura del modelo en si, sino el contenedor de proteccion `SEALPKG1` (version 0.4.0): los pesos permanecen cifrados en disco, en RAM del host y en VRAM de la GPU, y se reconstruyen de forma transitoria dentro de los registros de la GPU durante la inferencia. El objetivo es impedir la extraccion y copia de pesos en despliegues locales.

El bundle ocupa 2,6 GB, requiere un minimo de 8 GB de RAM y contiene 201 tensores protegidos repartidos entre `model.seal.gguf` y `model.sealpkg`. Se distribuye junto con un runtime propietario `seal` (rueda Python para macOS Apple Silicon y CLI independiente sin Python) que expone un servidor compatible con la API de OpenAI y una interfaz web de chat en `http://127.0.0.1:8080`.

Es relevante ahora porque propone un enfoque de proteccion de modelos de codigo abierto basado en criptografia de caja blanca (comparticiones ChaCha8 de mas de 7,99 bits por byte y aleatorizacion de base ortogonal SD-WHT), con verificacion de integridad AEAD y SHA-256 en modo fail-closed y recibos HMAC-SHA256 por respuesta HTTP. La licencia es `tamperproof-public-demo`, de tipo "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SimeronAI/Marlin-4B; contenedor GGUF Q4_K_M con envoltorio SEALPKG1) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica distribucion publicada) |
| Idiomas soportados | no disponible |
| Licencia | tamperproof-public-demo (licencia "other") |
| Formato de pesos | SEALPKG1 (`model.seal.gguf` + `model.sealpkg`), 201 tensores protegidos; base GGUF Q4_K_M |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo base SimeronAI/Marlin-4B (tipo de transformer, atencion, composicion del dataset, numero de tokens de entrenamiento ni fases de RLHF o DPO) en la informacion disponible. Lo unico documentado es que el checkpoint se distribuye cuantizado en Q4_K_M y empaquetado en el contenedor `SEALPKG1` version 0.4.0.

La innovacion tecnica documentada reside en la capa de proteccion: los pesos se almacenan cifrados con compartes divididas ChaCha8 a razon de >= 7,99 bits por byte y se aleatorizan mediante una base ortogonal SD-WHT; la reconstruccion ocurre de forma transitoria en los registros de la GPU durante la inferencia. El paquete incluye verificacion AEAD y SHA-256 en modo fail-closed (el codigo de salida 3 indica rechazo ante manipulacion, con rechazo de 1 bit, `SEAL-E203`), y cada respuesta HTTP incorpora un recibo HMAC-SHA256 (`X-Seal-Receipt`) que vincula el SHA-256 del sello, el hash de la peticion y el hash de la respuesta. El artefacto tiene SHA-256 `216b7df4fb82e0b7b821f7891e1818220aa1adad6e0d37d5105882f854b97516`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Servidor local compatible con la API de OpenAI (`/v1`), con clave de API `local`.
- Interfaz web de chat integrada en `http://127.0.0.1:8080`.
- Modo de razonamiento visible con opcion de ocultarlo (`--hide-thinking`); la model card menciona etiquetas think.
- Compatibilidad con clientes OpenAI: Open WebUI, LM Studio, Jan, Msty y Cursor.
- Integracion con OpenCode mediante proveedor `@ai-sdk/openai-compatible`.
- Cliente Python via `openai` o `seal.Client`.
- Verificacion criptografica de integridad del paquete (`seal verify`, AEAD + SHA-256, fail-closed).
- Recibos de ejecucion firmados (HMAC-SHA256) por respuesta HTTP.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local de un asistente de codigo en estaciones de trabajo Apple Silicon: el runtime `seal` arranca un servidor OpenAI-compatible en el puerto 8080 y se conecta a Cursor u OpenCode para autocompletado y generacion de funciones Python, con los pesos cifrados en disco y en VRAM durante toda la sesion.
- Distribucion de modelos a terceros bajo control de copia: un proveedor entrega el bundle `SEALPKG1` a un cliente que lo ejecuta localmente; la verificacion fail-closed (`SEAL-E203`, salida 3 ante un bit alterado) permite detectar manipulacion del paquete antes de servir inferencias.
- Auditoria de integridad en pipelines regulados: cada respuesta HTTP lleva un recibo HMAC-SHA256 con el hash de la peticion, el de la respuesta y el SHA-256 del sello, lo que permite registrar trazabilidad criptografica de las inferencias producidas.
- Chat interno autoalojado sin dependencia de la nube: la interfaz web integrada en `127.0.0.1:8080` y el requisito minimo de 8 GB de RAM permiten montar un asistente conversacional en un equipo de sobremesa con GPU de consumo.
- Evaluacion de tecnicas de proteccion de modelos: investigadores pueden comparar el comportamiento del mismo checkpoint base (SimeronAI/Marlin-4B) en formato Q4_K_M abierto frente al contenedor cifrado, midiendo el sobrecoste de la reconstruccion en registros de GPU.
- Integracion en aplicaciones cliente mediante SDK: usando `seal.Client` o el cliente `openai` apuntando a `http://127.0.0.1:8080/v1` con clave `local`, una aplicacion de escritorio puede ofrecer generacion de texto sin exponer los pesos en claro al usuario final.
- Prototipado de flujos conversacionales con razonamiento oculto: la bandera `--hide-thinking` permite servir respuestas limpias al usuario mientras el modelo genera su traza de razonamiento internamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el bundle ocupa 2,6 GB en disco y la model card indica un minimo de 8 GB de RAM. Con cuantizacion Q4_K_M de un modelo de 4B, el peso de los tensores ronda los 2,5-3 GB, pero no se documenta el consumo de VRAM del runtime `seal`.
- GPU recomendadas: no disponible. El runtime publico distribuido es una rueda Python para macOS Apple Silicon (Python 3.10+, `macosx_15_0_arm64`) y un CLI `aarch64-apple-darwin`; no se mencionan builds para CUDA ni otras plataformas.
- Cabe en GPU de consumo: no confirmado; el unico soporte documentado es Apple Silicon (memoria unificada), con 8 GB+ de RAM como minimo.
- Opciones de despliegue: runtime propietario `seal` 0.4.0 (`seal verify`, `seal serve --port 8080 --hide-thinking`), servidor OpenAI-compatible y UI web integrada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Proteccion de pesos | Disponibilidad |
|---|---|---|---|---|---|---|
| Marlin-4B-Q4_K_M-seal | 4.205.751.296 | no disponible | Q4_K_M | tamperproof-public-demo | Si (SEALPKG1, cifrado en disco/RAM/VRAM, recibos HMAC) | Hugging Face + runtime `seal` para macOS arm64 |
| SimeronAI/Marlin-4B (checkpoint base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras alternativas de 4B en Q4_K_M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al checkpoint base declarado y a la capa de proteccion diferencial.

## Limitaciones y advertencias

- La licencia `tamperproof-public-demo` es de tipo "other"; no se detallan los terminos de uso comercial en la informacion disponible. La compilacion de modelos propios con el Publisher SDK exige una licencia comercial aparte.
- El runtime `seal` es propietario y solo se distribuye para macOS Apple Silicon (rueda `cp310-abi3-macosx_15_0_arm64` y CLI `aarch64-apple-darwin`); no hay builds documentados para Linux, Windows ni CUDA.
- Las etiquetas del Hub indican la libreria `mlx`, coherente con el soporte exclusivo para Apple Silicon, y el formato de pesos no es un GGUF estandar consumible por llama.cpp.
- No se documentan idiomas soportados, longitud de contexto ni arquitectura interna del modelo base, lo que impide evaluar su idoneidad para tareas de contexto largo o multilingues.
- No hay benchmarks publicados; no es posible estimar calidad de generacion, codigo o matematicas frente a otros modelos de 4B.
- Al ser un envio con 0 descargas y 1 like en el momento de la consulta, no existe validacion comunitaria del bundle ni del runtime.
- El modelo tiene un modo de razonamiento con etiquetas think; sin `--hide-thinking` esas trazas pueden filtrarse en las respuestas.
- No se documentan sesgos, tasa de alucinacion ni comportamiento en produccion; deben evaluarse empiricamente antes de un despliegue real.
- La verificacion fail-closed rechaza la ejecucion ante cualquier alteracion del paquete (salida 3, `SEAL-E203`), lo que puede provocar fallos de arranque si el artefacto se corrompe durante la transferencia; conviene validar el SHA-256 `216b7df4fb82e0b7b821f7891e1818220aa1adad6e0d37d5105882f854b97516`.

## Enlaces

- Hugging Face: https://huggingface.co/tamperproofai/Marlin-4B-Q4_K_M-seal
- Checkpoint base: https://huggingface.co/SimeronAI/Marlin-4B
- Sitio del proveedor: https://tamperproof.io
- Contacto para licencia del Publisher SDK: https://tamperproof.io/contact
- Descarga del runtime (macOS arm64, rueda Python): https://tamperproof.io/downloads/tamperproof-0.4.0-cp310-abi3-macosx_15_0_arm64.whl
- Descarga del CLI independiente: https://tamperproof.io/downloads/seal-0.4.0-aarch64-apple-darwin.tar.gz
