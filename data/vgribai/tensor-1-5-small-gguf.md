# VGribAI/Tensor-1.5-small-gguf

## Resumen

Tensor 1.5 es un modelo de lenguaje conversacional de 50,26 millones de parametros desarrollado desde cero por VGribAI. Se trata del primer modelo de la linea Tensor cuyo nombre no incluye el tamano de parametros: la version identifica el modelo, no el conteo. Esta entrenado exclusivamente en ingles, tanto el tokenizador como el preentrenamiento y el ajuste supervisado, y se distribuye como un asistente completo (no un checkpoint base) que respeta el formato de chat y detiene la generacion al final de su turno.

Arquitectura de tipo decoder al estilo Qwen2 con 12 capas, dimension oculta de 640, atencion GQA con 8 cabezas de consulta y 2 de clave/valor, y activacion SwiGLU. Emplea embeddings atados y un vocabulario propio de 4000 tokens BPE a nivel de byte. La ventana de contexto es de 512 tokens y la longitud de respuesta por defecto de 64 tokens.

Su relevancia actual es la de un modelo pensado para hardware muy limitado: CPUs, portatiles antiguos, placas de un solo board y telefonos. No compite en conocimiento factual ni en razonamiento, sino en fluidez de fraseo y en coste de despliegue practicamente nulo (repo de 0,2 GB en fp32, con build GGUF en f16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo Qwen2 (12 capas, hidden 640, GQA 8 query / 2 KV heads, SwiGLU) |
| Parametros totales | 50.264.960 (embeddings atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32 safetensors (original) y f16 GGUF; el repo no documenta otras cuantizaciones |
| Idiomas soportados | Ingles exclusivamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) y GGUF (f16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 12 capas con dimension oculta 640, atencion con query grouping (8 cabezas de consulta y 2 de clave/valor) y SwiGLU en las capas feed-forward. Usa embeddings atados entre entrada y salida, lo que reduce el recuento de parametros. El tokenizador es un BPE a nivel de byte de 4000 tokens entrenado especificamente para este modelo, un vocabulario muy reducido que limita el coste de la capa de embeddings pero tambien la cobertura linguistica.

El entrenamiento se realizo desde cero (tag `from-scratch`) y en dos fases: preentrenamiento en ingles y ajuste supervisado (SFT) posterior, lo que lo convierte en un asistente conversacional y no en un checkpoint base de continuacion de texto. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco documenta innovaciones como decodificacion especulativa o atencion lineal. El formato de chat sigue el esquema de etiquetas im_start/im_end con tokens de parada en los ids 0 y 2.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat multi-turno.
- Respuestas cortas y resumenes breves.
- Reescrituras simples de texto.
- Chit-chat ligero y conversacion de proposito general.
- Detencion autonoma del turno del asistente mediante tokens de parada.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Sin soporte multilingue: el modelo no esta pensado para seguir otros idiomas.
- Sin vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en dispositivos embebidos: el modelo cabe en placas de un solo board y telefonos, y su contexto de 512 tokens es suficiente para dialogos cortos de tipo FAQ o comandos.
- Resumenes breves en local: para condensar parrafos cortos en un portatil antiguo sin GPU, aprovechando el build GGUF en f16 y la baja huella de memoria.
- Reescribura de frases en herramientas de edicion: integrado en un editor de texto para reformular oraciones en ingles con latencia muy baja en CPU.
- Prototipado de pipelines de chat: sirve como modelo de sustitucion barato para validar plantillas de prompt, formatos de chat y logica de parada antes de pasar a modelos mayores.
- Filtrado o clasificacion ligera por generacion: generar respuestas cortas etiquetadas en flujos de procesamiento por lotes donde el coste por inferencia es critico.
- Educacion y demostraciones: util para ensenar el funcionamiento de un transformer decoder completo y del formato de chat sin necesidad de infraestructura GPU.
- Pruebas de regresion en CI: al ser un modelo diminuto y de licencia Apache 2.0, se puede incluir en tests automatizados de integracion de pipelines de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye referencias a imagenes de benchmarks (`bench.jpg`, `c+.jpg`) pero no se proporcionan los valores numericos en el texto.

## Requisitos de hardware

- VRAM estimada: inferior a 0,3 GB en fp32 (50,26 M de parametros x 4 bytes ≈ 0,2 GB) y aproximadamente 0,1 GB en f16 GGUF, mas la memoria del runtime y del contexto.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer moderna (RTX 3060 o superior) lo ejecuta con margen amplio, pero no es necesario.
- Cabe en cualquier GPU consumer, incluida la gama integrada, y en CPUs sin aceleracion.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama mediante el build GGUF; vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, la generacion en CPU de 64 tokens deberia ser del orden de decimas de segundo a pocos segundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tensor 1.5 small | 50,26 M | 512 | Ingles | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494 M | 32.768 | Multiidioma | Apache 2.0 | safetensors, GGUF |
| SmolLM2-135M | 135 M | 8.192 | Ingles (principal) | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B | 1,1 B | 2.048 | Ingles | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a tamano, contexto y licencia: no hay datos de benchmarks publicados para Tensor 1.5 que permitan contrastar rendimiento con estas alternativas.

## Limitaciones y advertencias

- Modelo muy pequeno: fluidez de fraseo aceptable, pero sin conocimiento factual fiable, aritmetica ni razonamiento largo. Las respuestas deben tratarse como texto, no como hechos.
- Solo ingles: el tokenizador, el preentrenamiento y el ajuste estan en ingles; no se espera que siga otros idiomas.
- Contexto de 512 tokens y respuestas de 64 tokens por defecto, insuficiente para documentos largos o conversaciones extensas.
- Sin memoria mas alla de la ventana de contexto actual.
- Riesgo elevado de alucinacion en preguntas factuales por la ausencia de conocimiento enciclopedico.
- Sesgos no documentados en la model card; al entrenarse solo en ingles, puede reflejar sesgos culturales del corpus angloparlante.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El repositorio tiene muy poca traccion (122 descargas, 1 like) y no hay documentacion sobre el dataset de entrenamiento ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/VGribAI/Tensor-1.5-small-gguf
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
