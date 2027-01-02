# tamperproofai/SmolLM2-135M-seal

## Resumen

SmolLM2-135M-seal es un paquete de inferencia local cifrado (`SEALPKG1`, version 0.4.0) publicado por Tamper Proof AI sobre el checkpoint base SmolLM2-135M-Instruct de Hugging Face. El modelo subyacente es un transformer decoder-only de 134.515.008 parametros, orientado a generacion de texto conversacional, que se distribuye empaquetado en un contenedor propietario con 45 tensores protegidos (`model.seal.gguf` + `model.sealpkg`) de 105 MB.

La propuesta no es mejorar el modelo, sino proteger los pesos: estos permanecen cifrados en disco, en RAM del host y en VRAM (>= 7,99 bits por byte con esquemas de reparto ChaCha8 y ofuscacion ortogonal SD-WHT) y solo se reconstruyen de forma transitoria en registros de GPU durante la inferencia. El paquete incluye verificacion criptografica fallida cerrada (AEAD + SHA-256), un runtime `seal` con servidor compatible con la API de OpenAI y un chat web integrado en `127.0.0.1:8080`.

Su relevancia es demostrativa: sirve como ejemplo funcional de proteccion de modelos en escenarios de despliegue local y como base de pruebas para evaluar el SDK comercial de publicacion que ofrece el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (empaquetado en contenedor `SEALPKG1`; no se ofrecen otras variantes) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | `other` / `tamperproof-public-demo` |
| Formato de pesos | `SEALPKG1` (`model.seal.gguf` + `model.sealpkg`), con pesos cifrados en disco y en memoria; base en GGUF |

Datos adicionales del paquete: tamano del bundle 105 MB, RAM minima recomendada 4 GB o mas, SHA-256 del artefacto `9b0a64520305fa82efae474bfba4526fa23ff5bbad80f4a9a581eb0d2d5a2da4`, tamano del repositorio en el Hub 0,4 GB, alias corto `smollm2` (`hf://tamperproofai/SmolLM2-135M-seal`) y 45 tensores protegidos.

## Arquitectura y entrenamiento

La arquitectura corresponde a la del checkpoint base SmolLM2-135M-Instruct: un transformer decoder-only de 135 millones de parametros (~134,5 M en los metadatos del Hub) destinado a instrucciones y conversacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO en el autor de este paquete; esos detalles pertenecen a la model card del modelo base y no aparecen en la informacion proporcionada.

La peculiaridad tecnica de este repositorio no esta en el entrenamiento, sino en el contenedor `SEALPKG1`: los pesos se almacenan cifrados en disco y permanecen protegidos en RAM y VRAM mediante reparto ChaCha8 con >= 7,99 bits por byte y transformadas ortogonales SD-WHT, reconstruyendose solo de forma efimera dentro de los registros de la GPU durante el calculo. El paquete incorpora verificacion AEAD y SHA-256 en modo fallido cerrado: alterar un solo bit de `model.sealpkg` provoca que `seal verify` y `seal serve` rechacen la ejecucion con codigo de salida 3 (`SEAL-E203`). Cada respuesta HTTP incluye una cabecera `X-Seal-Receipt` con un HMAC-SHA256 que enlaza el SHA-256 del paquete, el hash de la peticion y el hash de la respuesta. El bundle se compila con el SDK comercial Tamper Proof Publisher, cuyo acceso requiere licencia.

## Capacidades

- Generacion de texto conversacional en formato instrucciones, heredada de SmolLM2-135M-Instruct.
- Generacion de codigo sencillo (el ejemplo de la model card pide una funcion de busqueda binaria en Python).
- Razonamiento basico y tareas de comprension de lenguaje a escala reducida (135 M de parametros).
- Servido mediante API compatible con OpenAI (`/v1`), lo que habilita su uso desde clientes como Open WebUI, LM Studio, Jan, Msty, Cursor, OpenCode o la libreria `openai` de Python.
- Chat web integrado en el runtime `seal` (puerto 8080 por defecto).
- Verificacion de integridad criptografica del artefacto (`seal verify`) y recibos firmados por respuesta (`X-Seal-Receipt`).
- Ejecucion local sin Python en macOS arm64 mediante CLI standalone.
- No se documentan capacidades de vision, audio, tool calling, function calling, uso de agentes ni modo de razonamiento extendido; tampoco se detallan idiomas soportados.

## Casos de uso

- **Demostracion de proteccion de pesos en local:** usar `seal verify` y `seal serve` para mostrar a un equipo de seguridad como un modelo puede permanecer cifrado en disco, RAM y VRAM y aun asi servirse por API en local. Es el proposito explicito del paquete.
- **Pruebas de manipulacion de artefactos:** modificar deliberadamente un bit de `model.sealpkg` para comprobar en un pipeline de pruebas que la verificacion falla cerrada con codigo 3 (`SEAL-E203`) y que no se sirve ninguna peticion.
- **Evaluacion de integridad de respuestas en auditoria:** consumir la cabecera `X-Seal-Receipt` para verificar con HMAC-SHA256 que la respuesta corresponde a la peticion y al paquete cargado, encajandolo en un sistema de registro o compliance.
- **Chat de asistencia tecnica ligero en entornos sin GPU dedicada:** levantar `seal serve smollm2 --port 8080` y conectarlo a Open WebUI o Jan para un asistente conversacional interno de baja carga, con 4 GB de RAM minima y un bundle de 105 MB.
- **Integracion con herramientas de desarrollo:** configurar OpenCode o Cursor contra `http://127.0.0.1:8080/v1` (API key `local`, modelo `SmolLM2-135M-seal`) para autocompletado y generacion de funciones pequenas mientras se valida el flujo de un runtime compatible con OpenAI.
- **Base de pruebas para el SDK de publicacion:** usar este paquete como referencia de formato `SEALPKG1` (45 tensores protegidos, cabecera, AEAD, recibos) antes de licenciar el SDK commercial Tamper Proof Publisher para sellar modelos propios.
- **Validacion de cadenas de despliegue**: comprobar que un contenedor, servicio o script de arranque invoca correctamente `seal verify` antes de `seal serve`, como prueba de integracion de un control de seguridad en produccion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta MMLU, HumanEval, GSM8K ni ninguna otra medicion del modelo base o del paquete sellado.

## Requisitos de hardware

- Bundle de 105 MB; RAM minima indicada por el autor: 4 GB o mas.
- VRAM estimada para inferencia: no disponible de forma explicita. Para el tamaño de un modelo de 135 M en Q4_K_M el requisito de memoria de pesos es de orden de cientos de megabytes; el consumo adicional del runtime (y la reconstruccion transitoria de pesos en registros de GPU) no se cuantifica en la documentacion.
- GPU recomendadas: no disponibles. El runtime publico documentado se distribuye para macOS Apple Silicon (Python 3.10+ con wheel `cp310-abi3-macosx_15_0_arm64`, o CLI `seal-0.4.0-aarch64-apple-darwin`).
- Cabida en GPU de consumo: probable por el tamano del modelo (135 M), pero no confirmada por el autor; la unica plataforma oficialmente soportada documentada es macOS arm64.
- Opciones de despliegue: servidor `seal` en `http://127.0.0.1:8080` compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otras integraciones sobre el contenedor cifrado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / proteccion | Licencia | Notas |
|---|---|---|---|---|---|
| SmolLM2-135M-seal (tamperproofai) | 134.515.008 | No disponible | `SEALPKG1` con pesos cifrados (ChaCha8 + SD-WHT) | `tamperproof-public-demo` | Paquete demostrativo de Tamper Proof AI; runtime `seal` en macOS arm64 |
| SmolLM2-135M-Instruct (HuggingFaceTB) | 135 M | No disponible en la informacion proporcionada | Safetensors / GGUF (sin cifrado) | Licencia del modelo base (consultar su model card) | Checkpoint original sobre el que se construye este paquete |
| Otros modelos de ~135 M | No disponible | No disponible | No disponible | No disponible | No se proporciona informacion que permita una comparativa cuantitativa |

El unico comparable documentado directamente es el propio checkpoint base SmolLM2-135M-Instruct; la diferencia relevante es el contenedor cifrado y las garantias de integridad, no el rendimiento del modelo.

## Limitaciones y advertencias

- El modelo base tiene solo 135 M de parametros: su capacidad de razonamiento, calidad de codigo y gestion de conversaciones complejas es inferior a la de modelos de mayor tamaño.
- No se documentan context window, idiomas soportados ni sesgos del modelo base en la informacion disponible; hay riesgo de alucinacion inherente a modelos pequenos.
- Licencia `other` con nombre `tamperproof-public-demo`: parece limitada a demostracion publica; no hay texto de licencia en la informacion proporcionada para confirmar derechos de uso comercial.
- El uso de `SEALPKG1` obliga a un runtime propietario (`seal` 0.4.0); no se documenta compatibilidad con vLLM, llama.cpp, Ollama u otros motores por fuera de este runtime.
- La build publica documentada se distribuye solo para macOS (Apple Silicon, Python 3.10+ o CLI arm64); Linux, Windows y CUDA no aparecen soportados en la informacion proporcionada.
- Para sellar modelos propios se exige licencia commercial del Tamper Proof Publisher SDK, solicitada bajo peticion.
- Con 0 descargas y 1 like en el momento de la ficha, el paquete tiene poca evidencia publica de uso en produccion.
- Cualquier cambio en `model.sealpkg` provoca el rechazo de la ejecucion (codigo 3); los procesos de copia, CDN o antivirus que modifiquen el artefacto romperan el despliegue.
- No se proporcionan datos de latencia, throughput ni de calidad de las respuestas generadas; no debe asumirse un rendimiento concreto.

## Enlaces

- Hugging Face: https://huggingface.co/tamperproofai/SmolLM2-135M-seal
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Web del autor: https://tamperproof.io
- Contacto para el SDK de publicacion: https://tamperproof.io/contact
- Runtime macOS Python 3.10+: https://tamperproof.io/downloads/tamperproof-0.4.0-cp310-abi3-macosx_15_0_arm64.whl
- CLI standalone macOS arm64: https://tamperproof.io/downloads/seal-0.4.0-aarch64-apple-darwin.tar.gz
