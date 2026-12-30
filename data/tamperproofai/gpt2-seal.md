# tamperproofai/gpt2-seal

## Resumen

gpt2-seal es un paquete cifrado del modelo base openai-community/gpt2 (124 millones de parametros, LM causal) distribuido en formato propietario `.seal` (SEALPKG1) por el proyecto tamperproofai. Su proposito no es mejorar las capacidades del GPT-2 original, sino ofrecer una capa de proteccion de pesos en reposo: el archivo `model.seal` (284,15 MiB) contiene los pesos cuantizados a 8 bits en forma cifrada, con verificacion de integridad fail-closed y un recibo firmado `X-Seal-Receipt` emitido en cada llamada de inferencia, sin requerir TEE de CPU o GPU.

El modelo se orienta a inferencia local con un servidor compatible de forma simultanea con las APIs de Ollama (`/api/*`) y de OpenAI (`/v1/*`, incluidos `/v1/chat/completions`, `/v1/completions`, `/v1/embeddings` y streaming SSE/NDJSON), lo que permite integrarlo como destino en Ollama, Open WebUI, AnythingLLM, LM Studio, Jan, Msty, llama-server, LocalAI y KoboldCpp, asi como en `mlx_lm.server` en Apple Silicon.

Su relevancia actual es de caracter practico: demuestra un patron de despliegue de pesos protegidos para modelos pequenos de 124M ejecutables en CPU o GPU de portatil, manteniendo la compatibilidad con el ecosistema de clientes OpenAI-compatibles. La calidad de generacion corresponde integramente al GPT-2 original, con una fidelidad declarada de coseno >= 0,999 frente al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (GPT-2, decoder-only), heredada de openai-community/gpt2 |
| Parametros totales | 124M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la del GPT-2 base no se explicita; habitualmente 1024 tokens) |
| Tipos de cuantizacion | Q8 (8 bits); el paquete se distribuye en formato propietario `.seal` |
| Idiomas soportados | No disponible (el modelo base es predominantemente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | Paquete cifrado SEALPKG1 (`model.seal`, 284,15 MiB; SHA-256 `5af80b42d6d54b14e1aed109ab54e243aac0c755e6db314927ba98139a1d3e13`); tokenizador externo de Hugging Face (`openai-community/gpt2`) |
| Libreria | mlx |
| Tamano del repositorio | 0,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de GPT-2 en su variante de 124M de parametros: un transformer causal decoder-only con embedding aprendido y tokens posicionales, entrenado originalmente por OpenAI sobre datos de la web. Este repositorio no publica un reentrenamiento propio: es una finetune/distribucion derivada del checkpoint de openai-community/gpt2, y la model card la enmarca como paquete cifrado del modelo base con cuantizacion a 8 bits y una desviacion declarada de coseno >= 0,999 respecto al original.

La innovacion tecnica del paquete no esta en el entrenamiento, sino en la capa de seguridad y distribucion: los pesos se almacenan como ciphertext en reposo (entropia aproximada de 8,00 bits por byte), el sistema aplica verificacion de integridad fail-closed al cargar y firma criptograficamente cada inferencia mediante el encabezado `X-Seal-Receipt`. La ejecucion se delega en el runtime `seal serve`, que habla las APIs de Ollama y OpenAI y admite `mlx_lm.server` en Apple Silicon; el tokenizador se obtiene por separado del repositorio `openai-community/gpt2`. No se documentan datos sobre procedimiento de entrenamiento, dataset, tokens consumidos, RLHF, DPO ni tecnicas de decodificacion especulativa mas alla de los pesos cuantizados del modelo base.

## Capacidades

- Generacion de texto autoregresiva a partir de prompts, con cuantizacion Q8.
- Servidor local compatible con endpoints OpenAI: `/v1/chat/completions`, `/v1/completions` y `/v1/embeddings`.
- Streaming de respuestas en SSE y NDJSON.
- Compatibilidad de API con Ollama (`/api/*`), lo que permite su consumo desde clientes de ese ecosistema.
- Cuantizacion Q8 con fidelidad declarada de coseno >= 0,999 respecto al modelo base.
- Verificacion de integridad fail-closed de los pesos y emision de recibo firmado (`X-Seal-Receipt`) por llamada.
- Ejecucion en Apple Silicon via MLX, en CPU y en CUDA, segun declara el autor.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo de razonamiento extendido, vision, audio ni multilingue especifico mas alla del comportamiento del GPT-2 base.

## Casos de uso

- Despliegue local en portatil con pesos protegidos: servir gpt2-seal mediante `seal serve --seal-file model.seal --port 11434` permite usar el modelo como backend de un cliente OpenAI-compatible en una maquina personal, manteniendo los pesos cifrados en disco.
- Prototipado de integraciones OpenAI-compatibles: el servidor expone `/v1/chat/completions`, `/v1/completions` y `/v1/embeddings`, de modo que se puede integrar un SDK de OpenAI habitual apuntando la base URL a `http://127.0.0.1:11434/v1` sin cambiar codigo de cliente.
- Entorno de pruebas para auditoria de distribucion de modelos: el recibo firmado `X-Seal-Receipt` por inferencia y la verificacion de integridad permiten construir registros de ejecucion verificables en flujos de prueba internos.
- Cadena de herramientas con Open WebUI o AnythingLLM: al apuntar `OLLAMA_HOST=http://127.0.0.1:11434` el modelo aparece como destino de chat en interfaces de uso general, adecuado para demostraciones de bajo coste por el tamano de 124M.
- Despliegue en Apple Silicon con MLX: `mlx_lm.server` como drop-in en el puerto 8080 permite ejecutar el modelo en Mac con aceleracion Metal, util en entornos de desarrollo donde no hay GPU NVIDIA.
- Generacion de embeddings y texto en lotes pequenos: el endpoint `/v1/embeddings` y la naturaleza ligera del modelo (124M en Q8) permiten tareas de vectorizacion o generacion de plantillas en entornos de recursos limitados.
- Evaluacion de arquitecturas de proteccion de artefactos en canalizaciones de modelos: sirve como caso de referencia para medir si la carga cifrada y la firma por peticion anaden latencia aceptable en un modelo pequeno antes de aplicar el mismo patron a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete cifrado ocupa 284,15 MiB; en Q8 los 124M de parametros ocupan aproximadamente 124 MB de pesos, mas overhead de runtime y buffer KV. El autor solo indica apto para CPU / Apple Silicon Metal / CUDA.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU CUDA y cualquier Apple Silicon son sobredimensionados; tambien es viable en CPU.
- GPU de consumo: cabe en GPU de portatil y en Apple Silicon con MLX; el autor no detalla modelos concretos.
- Opciones de despliegue: `seal serve` (APIs Ollama y OpenAI), `mlx_lm.server` en Apple Silicon (puerto 8080), clientes LM Studio, Jan, Msty, llama-server, LocalAI y KoboldCpp apuntando a `http://127.0.0.1:11434/v1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| gpt2-seal | 124M | No disponible | apache-2.0 | Hugging Face (tamperproofai/gpt2-seal), 0 descargas, 0 likes | SEALPKG1 cifrado, Q8 |
| openai-community/gpt2 | 124M | No disponible en la informacion | apache-2.0 | Hugging Face (modelo base de referencia) | safetensors/PyTorch |
| Modelos GPT-2 de terceros (distilgpt2 y similares) | no disponible | no disponible | no disponible | Hugging Face | no disponible |

La comparativa relevante es directa: gpt2-seal frente al checkpoint `openai-community/gpt2` del que deriva. La diferencia no esta en los parametros (124M en ambos) ni en la licencia (apache-2.0), sino en el formato de distribucion (paquete cifrado SEALPKG1 con verificacion y recibos, frente a pesos abiertos) y en el runtime (servidor propio compatible con Ollama y OpenAI, frente a la carga generica del checkpoint).

## Limitaciones y advertencias

- Es un redistribuidor cifrado de GPT-2: no incorpora mejoras de capacidad, razonamiento o conocimiento sobre el modelo base de 2019.
- Modelo de 124M de parametros: calidad de generacion y coherencia muy limitadas en comparacion con modelos actuales; riesgo alto de alucinacion y de texto incoherente en tareas complejas.
- Idiomas no declarados y conocimiento predominantemente en ingles por herencia del modelo base; no se garantiza un rendimiento util en castellano.
- La longitud de contexto operativa no se especifica en la informacion proporcionada; conviene verificarla en el runtime o en la documentacion del modelo base antes de disenar prompts largos.
- El formato `.seal` es propietario: requiere el runtime `seal serve` y un tokenizador obtenido aparte desde `openai-community/gpt2`; no se carga directamente con transformers, vLLM ni llama.cpp estandar.
- Las afirmaciones de seguridad (entropia ~8,00 b/B en reposo, integridad fail-closed, `X-Seal-Receipt` firmado, ausencia de TEE) son declaraciones del autor en la model card; no se acompanan de auditoria externa en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado el 2026-12-29: madurez, mantenimiento y soporte comunitario no verificables.
- Licencia apache-2.0: uso comercial permitido segun licencia, pero deben respetarse las condiciones de atribucion del modelo base openai-community/gpt2.
- No se documentan capacidades de tool calling, function calling ni agentes, por lo que no es adecuado para flujos autonomos multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/tamperproofai/gpt2-seal
- Modelo base: https://huggingface.co/openai-community/gpt2
- Documentacion: https://tamperproof.io/docs/
- SDK e integraciones del servidor local: https://tamperproof.io/docs/reference/sdk/
