# tamperproofai/Mellum2.1-12B-A2.5B-Instruct-seal

## Resumen

Mellum2.1-12B-A2.5B-Instruct-seal es una distribucion empaquetada y cifrada del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct, elaborada por Tamper Proof AI. No se trata de un modelo nuevo entrenado desde cero, sino de una compilacion del modelo base en un contenedor propietario denominado `SEALPKG1` (archivo `model.seal`) que permite ejecutar inferencia local sin pesos en texto plano ni en disco ni en memoria masiva, y sin requerir entornos de ejecucion confiables (TEE) en CPU o GPU.

El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con 12.000 millones de parametros totales y aproximadamente 2.500 millones activos por token, segun la nomenclatura del identificador (12B-A2.5B), y afinado para instrucciones. La propuesta de valor del paquete `seal` es de seguridad: protege la propiedad intelectual del modelo mediante cifrado AEAD ChaCha20-Poly1305 (RFC 8439), division modular de pesos 2-de-2, esqueleto GGUF cifrado, un mecanismo denominado ProbeGuard y rechazo fail-closed ante manipulacion de un solo bit.

Su relevancia actual radica en que ofrece una via de despliegue local verificable en macOS Apple Silicon y Linux x86_64 con un runtime abierto (`seal-runtime`), compatible con interfaces OpenAI, Ollama y MLX, lo que permite integrarlo en herramientas como Ollama, LM Studio, Jan, Open WebUI o AnythingLLM sin exponer los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura 12B-A2.5B del modelo base; detalles internos no disponibles |
| Parametros totales | 12 mil millones (12B) |
| Parametros activos | 2.500 millones (2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (`Q4_MOD16`, group_size=32), derivada de `MXFP4_MOE` del GGUF upstream |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (herencia del modelo base) |
| Formato de pesos | Paquete cifrado `SEALPKG1` (`model.seal`, 7,08 GiB), backend GGUF/ggml; requiere `seal-runtime` v0.1.0 para su carga |
| Modelo base | JetBrains/Mellum2.1-12B-A2.5B-Instruct |
| Pipeline | text-generation |
| Tamano del repositorio | 7,6 GB |
| SHA-256 del artefacto | `33ec61f8d7d9466d6a97cbdadaf9e8a85aaee3b9198b0fb975ab01abc0bc4c29` |
| Hardware soportado | macOS Apple Silicon (16+ GB RAM unificada) y Linux x86_64 (16+ GB RAM) |
| Protecciones criptograficas | ChaCha20-Poly1305 AEAD (RFC 8439), division modular 2-de-2, esqueleto GGUF cifrado, ProbeGuard, rechazo fail-closed ante manipulacion de 1 bit |
| Libreria | mlx (runtime `seal-runtime`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base JetBrains/Mellum2.1-12B-A2.5B-Instruct: un transformer de tipo Mixture of Experts con 12.000 millones de parametros totales y unos 2.500 millones activos por token. No se dispone de informacion sobre el numero de capas, dimensiones del modelo, numero de expertos, tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas del entrenamiento en la informacion disponible.

La innovacion especifica de esta distribucion es el pipeline de "sellado". El modelo base se compila desde el GGUF `JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF` (variante `MXFP4_MOE`) hacia una cuantizacion Q4 (`Q4_MOD16`, group_size=32) y se encierra en el contenedor `SEALPKG1` con backend `ggml`. Los pesos se dividen mediante un esquema modular 2-de-2 y se cifran con ChaCha20-Poly1305, junto con el esqueleto GGUF. En tiempos de ejecucion, `seal-runtime` verifica el SHA-256 del artefacto frente a `seal-manifest.json`, rechaza cualquier manipulacion de un solo bit y adjunta una cabecera firmada `X-Seal-Receipt` a cada respuesta de inferencia. El paquete no incluye claves privadas.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas no especificados (capacidades multilingues no disponibles).
- Afinado para instrucciones (Instruct), orientado a seguimiento de instrucciones conversacionales.
- Ejecucion local mediante API compatible con OpenAI (`/v1/completions`, `/v1/chat/completions`, `/v1/models`) y con la API de Ollama (`/api/generate`).
- Compatibilidad con interfaces de terceros: Ollama, Open WebUI, AnythingLLM, LM Studio, Jan, Msty, `mlx_lm.server`, `llama-server`, vLLM y SGLang como clientes del servidor `seal serve`.
- Modo de respuesta en streaming (SSE) en los endpoints compatibles con OpenAI.
- Verificacion de integridad fail-closed y sello de recepcion firmado por respuesta.
- Capacidades de tool calling, razonamiento paso a paso, codigo o matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local confidencial para propiedad intelectual: equipos que licencian o distribuyen pesos de un modelo afinado pueden hacerlo en formato cifrado sin exponer el GGUF en texto plano, gracias a `SEALPKG1`, la division 2-de-2 y el rechazo ante manipulacion.
- Puestos de trabajo de desarrollador en macOS: en Apple Silicon con 16+ GB de RAM unificada se puede servir el modelo con `seal serve` y conectarlo a LM Studio o Jan apuntando al endpoint OpenAI local, sin enviar datos a la nube.
- Servidor Linux x86_64 con Ollama o Open WebUI: unificar la inferencia en un endpoint compatible con Ollama (`OLLAMA_HOST=http://127.0.0.1:11434`) y tener trazabilidad de integridad mediante la cabecera `X-Seal-Receipt` en cada respuesta.
- Entornos regulados o air-gapped: la verificacion SHA-256 fail-closed al arrancar y la ausencia de claves privadas en el paquete facilitan la auditoria de cadena de custodia en despliegues sin acceso a internet una vez descargado el artefacto.
- Integracion via SDK OpenAI: clientes Python que usan el SDK oficial OpenAI pueden apuntar a `http://127.0.0.1:8000/v1` y consumir el modelo sin modificar su pila de aplicaciones.
- Automatizacion de pruebas de inferencia en CI: al ser un unico artefacto `model.seal` con hash fijado, se puede validar la integridad del modelo en pipelines internos antes de desplegarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del paquete `seal` ni los metadatos de Hugging Face incluyen cifras de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas para el modelo base o el paquete cifrado.

## Requisitos de hardware

- RAM: 16+ GB en macOS Apple Silicon (memoria unificada) o 16+ GB en Linux x86_64, segun los requisitos declarados por el autor.
- Tamano del artefacto: `model.seal` ocupa 7,08 GiB, por lo que el pico de memoria de inferencia se situa por encima de ese valor.
- GPUs concretas (A100, H100, RTX 4090, etc.): no disponibles en la informacion proporcionada.
- Cabeza en GPU de consumo: el autor declara soporte solo para Apple Silicon y Linux x86_64 con al menos 16 GB de memoria; no se especifica compatibilidad con GPUs dedicadas mediante CUDA.
- Opciones de despliegue: `seal serve` con puertos configurables para actuar como backend de Ollama/Open WebUI/AnythingLLM (11434), `mlx_lm.server` (8080), LM Studio/Jan/Msty (1234) o clientes OpenAI como llama.cpp, vLLM y SGLang (8000). No se distribuye un GGUF plano para uso directo con llama.cpp u Ollama sin el runtime de seal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tamperproofai/Mellum2.1-12B-A2.5B-Instruct-seal | 12B totales / 2,5B activos | no disponible | Apache 2.0 | `SEALPKG1` cifrado (backend GGUF, Q4_MOD16) | Empaquetado de seguridad con verificacion de integridad y sello por respuesta |
| JetBrains/Mellum2.1-12B-A2.5B-Instruct | 12B totales / 2,5B activos | no disponible | Apache 2.0 | Safetensors (segun repositorio upstream, no confirmado en la informacion disponible) | Modelo base sin cifrado |
| JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF | 12B totales / 2,5B activos | no disponible | Apache 2.0 | GGUF (`MXFP4_MOE`) | GGUF plano del que deriva el paquete `seal` |
| Otros MoE abiertos de tamano similar (p. ej., Mixtral 8x7B) | ~47B totales | 32.768 tokens | Apache 2.0 | Safetensors / GGUF | Datos de Mixtral no sufragados en la informacion disponible |

Los unicos datos verificables en esta busqueda son los relativos al repositorio de Tamper Proof AI y a las referencias al modelo base de JetBrains que aparecen en su model card. No se dispone de informacion adicional sobre modelos comparables.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion por parte de la comunidad.
- El uso del modelo requiere instalar el wheel `seal-runtime` v0.1.0 desde las releases de GitHub del autor; no se puede cargar directamente con `transformers`, `llama.cpp` ni `ollama` sin este runtime.
- La compilacion de nuevos paquetes `.seal` requiere una licencia comercial de Seal, aunque la ejecucion de paquetes ya sellados usa el runtime publico gratuito.
- No se especifican los idiomas soportados ni resultados de evaluacion de sesgos o alucinacion.
- La licencia del paquete es Apache 2.0, heredada del modelo base; el software propietario `seal-runtime` y las herramientas de compilacion tienen condiciones propias.
- El cifrado protege los pesos, pero no modifica el comportamiento del modelo base; sus riesgos de alucinacion y sesgo intrinsecos permanecen.
- La proteccion frente a manipulacion se declara fail-closed ante un solo bit, pero la cadena de seguridad depende de la confianza en el proveedor `tamperproof.io` y en el manifiesto `seal-manifest.json`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tamperproofai/Mellum2.1-12B-A2.5B-Instruct-seal
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Sitio del proveedor: https://tamperproof.io
- Documentacion de inicio rapido: https://tamperproof.io/docs/quickstart/
- Referencia del SDK: https://tamperproof.io/docs/reference/sdk/
- Contacto comercial para sellar modelos propios: https://tamperproof.io/contact/
- Releases del runtime (GitHub): https://github.com/tamperproofai/seal-runtime/releases
