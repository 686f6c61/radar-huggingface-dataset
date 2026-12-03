# sidicksino/sino-edge-models

## Resumen

SINO Edge models es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario sidicksino, pensado para alimentar la aplicacion de escritorio SINO Edge, un proyecto academico de preguntas y respuestas sobre PDF en modo offline. No se trata de un modelo entrenado desde cero, sino de una redistribucion de dos modelos existentes convertidos y cuantizados con llama.cpp: Qwen2.5-1.5B-Instruct (generacion de texto) y all-MiniLM-L6-v2 (generacion de embeddings para busqueda semantica).

El interes practico del repositorio es que empaqueta en un unico lugar los tres artefactos necesarios para montar un pipeline RAG completamente local: un LLM de 1.500 millones de parametros en dos niveles de cuantizacion (Q4_K_M y Q8_0) y un modelo de embeddings en F32 con paridad verificada respecto al original en PyTorch. El autor reporta verificacion sha256 por archivo y mediciones de velocidad en CPU (MacBook Pro M1 Pro, 8 hilos), lo que lo hace util como referencia reproducible para despliegues de borde.

La relevancia es acotada: es un artefacto de proyecto de curso, con 476 descargas y 1 like, sin model card extendida, sin idiomas declarados y sin benchmarks propios mas alla de una prueba interna de 10 preguntas. Debe tratarse como un contenedor de pesos derivado, no como un modelo con identidad propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) para generacion; transformer encoder (MiniLM) para embeddings |
| Parametros totales | 22.565.376 (dato safetensors del repo; corresponde al modelo de embeddings MiniLM, no al LLM) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (4 bits), Q8_0 (8 bits) para el LLM; F32 para el modelo de embeddings |
| Idiomas soportados | no disponibles (heredados de los modelos base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. El LLM es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros desarrollado por el equipo Qwen de Alibaba Cloud, convertido a F16 GGUF y posteriormente cuantizado a Q4_K_M y Q8_0 mediante `llama-quantize`. El modelo de embeddings es all-MiniLM-L6-v2 de sentence-transformers, convertido a F32 GGUF con `convert_hf_to_gguf.py`. El autor declara explicitamente que los pesos no se modifican mas alla de la conversion y la cuantizacion.

No se aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF/DPO/SFT) de los modelos base. La unica innovacion tecnica documentada es de empaquetado: verificacion de integridad por sha256 tras la descarga y comprobacion de paridad de embeddings entre el GGUF F32 de MiniLM y el modelo original en PyTorch (coseno 1.0000 sobre 99 pasajes de prueba).

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas sobre documentos, heredada de Qwen2.5-1.5B-Instruct.
- Generacion de embeddings de frases para busqueda semantica mediante all-MiniLM-L6-v2.
- Pipeline RAG hibrido: el autor reporta combinacion de busqueda MiniLM con BM25.
- Ejecucion completamente offline en CPU, sin dependencia de APIs externas.
- Inferencia via llama.cpp con soporte de cuantizacion en 4 y 8 bits.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada para este empaquetado.

## Casos de uso

- Preguntas y respuestas sobre PDF en local: el empaquetado incluye el LLM y el modelo de embeddings necesarios para indexar y consultar documentos sin conexion, que es exactamente el escenario para el que fue creado (aplicacion SINO Edge).
- Despliegue en portatiles sin GPU: con Q4_K_M en 986 MB y un consumo de memoria medido de 1350 MB, cabe en equipos de gama media y permite asistentes documentales en campo o en entornos sin red.
- Prototipado rapido de pipelines RAG: los tres archivos cubren retrieval (MiniLM F32) y generacion (Qwen Q4_K_M/Q8_0), lo que reduce la friccion de montar una demo funcional con llama.cpp.
- Verificacion de integridad en distribucion de modelos: los sha256 publicados por archivo sirven como referencia para validar descargas en pipelines de CI o en instaladores de escritorio.
- Evaluacion comparativa de cuantizaciones: disponer de Q4_K_M y Q8_0 del mismo modelo permite medir el compromiso entre calidad y velocidad (69,6 frente a 55,9 tokens/s en el hardware del autor) antes de fijar una configuracion de produccion.
- Busqueda semantica ligera en aplicaciones de escritorio: MiniLM en F32 GGUF (91 MB) con paridad verificada respecto a PyTorch permite sustituir la dependencia de sentence-transformers por llama.cpp en entornos donde no se quiere arrastrar el stack de Python.
- Base para experimentos academicos reproducibles: al documentarse los comandos exactos de conversion y cuantizacion, sirve como plantilla para replicar el proceso con otros modelos.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones del autor en un MacBook Pro M1 Pro, solo CPU, 8 hilos, sobre 10 preguntas de prueba internas.

| Modelo | Memoria | Velocidad de escritura | Precision (10 preguntas) |
|---|---|---|---|
| Qwen2.5-1.5B-Instruct Q4_K_M | 1350 MB | 69,6 tokens/s | 100% (busqueda hibrida MiniLM + BM25) |
| Qwen2.5-1.5B-Instruct Q8_0 | 2041 MB | 55,9 tokens/s | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La muestra de 10 preguntas es demasiado pequena para extraer conclusiones de calidad; el dato util es el de memoria y throughput.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 1350 MB con Q4_K_M y 2041 MB con Q8_0, segun las mediciones del autor en CPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor solo documenta ejecucion en CPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM para Q4_K_M, aunque no hay mediciones publicadas en GPU.
- Opciones de despliegue: llama.cpp (herramienta usada para la conversion y cuantizacion); otros runners compatibles con GGUF no estan documentados en el repositorio.
- Latencia y throughput: 69,6 tokens/s (Q4_K_M) y 55,9 tokens/s (Q8_0) en M1 Pro con 8 hilos en CPU; sin datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SINO Edge models (este repo) | 1,5B (LLM) + MiniLM | no disponible | Q4_K_M, Q8_0, F32 | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct (original) | 1,5B | no disponible en esta ficha | safetensors, FP16/BF16 | Apache 2.0 | Hugging Face |
| all-MiniLM-L6-v2 (original) | 22,6M | no disponible en esta ficha | PyTorch (safetensors/bin) | Apache 2.0 | Hugging Face, sentence-transformers |

La comparativa relevante es contra los modelos base: este repositorio no aporta capacidades nuevas, solo formato GGUF, cuantizaciones concretas y verificacion de integridad. Frente a los originales, la ventaja es el despliegue en llama.cpp sin stack de PyTorch; la desventaja es la ausencia de documentacion sobre contexto, idiomas y evaluacion estandar.

## Limitaciones y advertencias

- Es un artefacto derivado, no un modelo propio: cualquier limitacion de Qwen2.5-1.5B-Instruct o de all-MiniLM-L6-v2 se hereda sin cambios.
- El campo de parametros totales del repo (22.565.376) corresponde al modelo de embeddings, no al LLM; no debe interpretarse como tamano del generador.
- La evaluacion de calidad se limita a 10 preguntas internas con busqueda hibrida; no es evidencia suficiente para uso en produccion.
- No se declaran idiomas soportados; el rendimiento multilingue real depende de los modelos base y no esta verificado aqui.
- No se documenta la longitud de contexto efectiva del GGUF ni posibles recortes por la conversion.
- Riesgo de alucinacion inherente a un modelo de 1,5B en tareas de QA documental; el autor mitiga con retrieval hibrido, pero no hay analisis de errores.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero al redistribuir conviene mantener la atribucion a Qwen (Alibaba Cloud) y a sentence-transformers, y verificar los terminos de los modelos base.
- Proyecto academico con mantenimiento incierto (1 like, 476 descargas, creado y actualizado el mismo dia); no hay garantia de soporte ni de actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sidicksino/sino-edge-models
- Modelo base LLM: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base de embeddings: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- llama.cpp (conversion y cuantizacion): https://github.com/ggerganov/llama.cpp
