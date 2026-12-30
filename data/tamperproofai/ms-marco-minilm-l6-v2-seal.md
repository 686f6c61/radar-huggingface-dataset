# tamperproofai/ms-marco-MiniLM-L6-v2-seal

## Resumen

`ms-marco-MiniLM-L6-v2-seal` es un paquete cifrado (formato `SEALPKG1`, archivo `model.seal` de 57,26 MiB) del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`, un modelo de reranking para recuperacion de informacion con 22 millones de parametros. Lo publica el usuario `tamperproofai` bajo licencia Apache 2.0 y se distribuye en un repositorio de 0,1 GB con libreria `mlx`.

El valor diferencial no esta en el modelo base, sino en el envoltorio: pesos cifrados en reposo (entropia aproximada de 8,00 bits por byte), verificacion de integridad con comportamiento fail-closed y un recibo firmado `X-Seal-Receipt` por cada llamada de inferencia, sin necesidad de TEE en CPU o GPU. El paquete habla tanto la API de Ollama (`/api/*`) como la de OpenAI (`/v1/*`, incluyendo `/v1/chat/completions`, `/v1/completions` y `/v1/embeddings`, con streaming SSE y NDJSON), de modo que puede conectarse como sustituto directo en Open WebUI, LM Studio, Jan, Msty, AnythingLLM, LocalAI o `llama-server`.

Es relevante para equipos que quieren ejecutar un reranker de forma local y auditable sin exponer los pesos en claro en disco, y que necesitan trazar cada inferencia con un recibo firmado. La cuantizacion declarada es Q8 con similitud coseno >= 0,999 respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (base: `cross-encoder/ms-marco-MiniLM-L6-v2`), empaquetado cifrado `SEALPKG1` |
| Parametros totales | 22M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (similitud coseno >= 0,999 frente al modelo base) |
| Idiomas soportados | no disponible (el modelo base es principalmente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.seal` (contenedor cifrado `SEALPKG1`, 57,26 MiB); SHA-256 del artefacto: `13c3c5a256815b76878a18b9a3abaf07d1e74e39195c590399ef5d5fc3308eca` |

## Arquitectura y entrenamiento

El componente neuronal es un cross-encoder MiniLM-L6 de 22 millones de parametros, afinado sobre el dataset MS MARCO para puntuar pares consulta-documento y producir una puntuacion de relevancia. La capa de empaquetado es propia de `tamperproofai`: el archivo `model.seal` contiene los pesos en forma cifrada en reposo, con verificacion de integridad fail-closed (si la comprobacion falla, la carga se aborta) y emision de un recibo firmado `X-Seal-Receipt` por llamada. No se requiere TEE de CPU ni de GPU para operar el paquete.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo etapas de RLHF o DPO en el afinado del modelo base. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. La unica innovacion tecnica descrita es el propio contenedor cifrado y su integracion como servidor local compatible con Ollama y OpenAI.

## Capacidades

- Clasificacion de texto y reranking de pares consulta-documento (pipeline declarado: `text-classification`).
- Puntuacion de relevancia para resultados de busqueda en pipelines RAG.
- Servidor local compatible con Ollama (`/api/*`) y con la API de OpenAI (`/v1/*`).
- Endpoints expuestos: `/v1/chat/completions`, `/v1/completions` y `/v1/embeddings`, con streaming SSE y NDJSON.
- Verificacion de integridad fail-closed en la carga del paquete cifrado.
- Recibo firmado `X-Seal-Receipt` por llamada de inferencia, util para auditoria.
- Ejecucion en CPU de portatil, Metal de Apple Silicon y CUDA.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponibles (el modelo base es un cross-encoder de reranking, no un modelo generativo).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Reranking en pipelines RAG: el cross-encoder puntua los candidatos devueltos por el recuperador vectorial y reordena los documentos antes de pasarlos al modelo generador, reduciendo contexto irrelevante gracias a una puntuacion de relevancia especifica por par consulta-documento.
- Busqueda empresarial sobre corpus internos: se despliega como servicio local compatible con Ollama y lo consumen aplicaciones de busqueda que ya hablan el protocolo `/api/*`, sin modificar el cliente.
- Proteccion de propiedad intelectual del modelo: equipos que distribuyen un reranker a terceros pueden enviar el archivo `model.seal` cifrado en lugar de pesos en claro, con verificacion de integridad que falla cerrada ante manipulacion.
- Auditoria de inferencias reguladas: el recibo firmado `X-Seal-Receipt` por llamada permite demostrar que la peticion se ejecuto contra un paquete integro, algo util en entornos con requisitos de trazabilidad.
- Sustitucion directa en Open WebUI, AnythingLLM, LM Studio, Jan o Msty: basta apuntar el cliente a `http://127.0.0.1:11434` o a la URL personalizada `/v1` para integrar el reranker sin desarrollo adicional.
- Despliegue en portatiles y equipos sin GPU dedicada: con 22 millones de parametros en Q8 el modelo corre en CPU o en Metal de Apple Silicon, lo que permite integrar reranking fuera de infraestructura de servidor.
- Experimentacion academica reproducible: el SHA-256 publico del artefacto y la similitud coseno >= 0,999 declarada permiten comparar resultados frente al modelo base en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de calidad declarada es una similitud coseno >= 0,999 entre el paquete cifrado Q8 y el modelo base `cross-encoder/ms-marco-MiniLM-L6-v2`, sin metricas de NDCG, MRR ni latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en detalle. El tamaño del artefacto es de 57,26 MiB en Q8, por lo que el contenedor cabe en el presupuesto de memoria de practicamente cualquier GPU; no se indica la VRAM pico de ejecucion.
- GPU recomendadas: no especificadas. La model card menciona soporte de CUDA y de Metal de Apple Silicon, ademas de CPU de portatil.
- Cabe en tarjetas consumer: si, por el tamaño del modelo (22M de parametros, Q8, 57,26 MiB); no se listan modelos concretos recomendados.
- Opciones de despliegue: `seal serve --seal-file model.seal --port 11434 --hf-tokenizer cross-encoder/ms-marco-MiniLM-L6-v2`; integracion como drop-in de `mlx_lm.server` en Apple Silicon con `--port 8080`; clientes compatibles Ollama, Open WebUI, AnythingLLM, LM Studio, Jan, Msty, llama-server, LocalAI y KoboldCpp; endpoint OpenAI personalizado en `http://127.0.0.1:11434/v1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tamperproofai/ms-marco-MiniLM-L6-v2-seal` | 22M | no disponible | similitud coseno >= 0,999 frente al base; sin benchmarks | Apache 2.0 | Hugging Face, paquete `.seal` cifrado |
| `cross-encoder/ms-marco-MiniLM-L6-v2` | 22M | no disponible | referencia del afinado sobre MS MARCO; sin cifras en la informacion disponible | Apache 2.0 | Hugging Face, pesos safetensors |
| `BAAI/bge-reranker-base` | no disponible | no disponible | no disponible | MIT (segun su ficha publica, no verificada aqui) | Hugging Face |
| `cross-encoder/ms-marco-MiniLM-L-12-v2` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos presentes en la informacion proporcionada; no hay cifras de benchmarks que permitan ordenar estos modelos por calidad.

## Limitaciones y advertencias

- El modelo es un cross-encoder de reranking, no un generador de texto: no debe usarse como modelo de chat pese a exponer `/v1/chat/completions` por compatibilidad de protocolo.
- Idiomas soportados no declarados; el modelo base de MS MARCO esta orientado a ingles, por lo que el rendimiento en castellano no esta garantizado.
- Longitud de contexto no disponible: los documentos largos pueden truncarse sin advertencia.
- Riesgo de alucinacion: no aplica en sentido generativo, pero una puntuacion de relevancia incorrecta puede degradar la calidad del pipeline RAG que lo consume.
- Al ser un afinado sobre MS MARCO, es probable que herede sesgos de dominio web y de distribucion de consultas de ese dataset; no hay evaluacion de sesgos publicada.
- La licencia Apache 2.0 permite uso comercial, pero la informacion disponible no detalla condiciones adicionales del runtime `seal` ni de la SDK; conviene revisar la documentacion del proveedor antes de desplegar en produccion.
- La confianza en la integridad depende del cliente `seal` y del recibo firmado; si un tercero consume el endpoint via OpenAI sin comprobar `X-Seal-Receipt`, se pierde la garantia de auditoria.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio se creo y actualizo el mismo dia: no hay evidencia publica de uso en produccion ni de mantenimiento continuado.
- La cifra de similitud coseno >= 0,999 la declara el autor y no se acompana de una metodologia verificable en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/tamperproofai/ms-marco-MiniLM-L6-v2-seal
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Documentacion: https://tamperproof.io/docs/
- SDK e integraciones de servidor local: https://tamperproof.io/docs/reference/sdk/
