# Nydeyas/Qwen3.8-27B-TM-Gemma4-Glimmer-v3-Q4_K_M-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF Q4_K_M del modelo YFC-112358/Qwen3.8-27B-TM-Gemma4-Glimmer-v3, un merge cross-architecture de 27.320.697.856 parametros (unos 27,3 mil millones) que combina componentes de la familia Qwen y de Gemma 4 Glimmer mediante tecnicas de optimal transport (transport-and-merge). Lo publica el usuario Nydeyas, que no es el autor del modelo original: se limita a convertir los pesos a formato GGUF con el espacio GGUF-my-repo de ggml.ai, pensado para ejecucion con llama.cpp.

El interes practico esta en que reduce un modelo de 27B a un unico archivo GGUF Q4_K_M de aproximadamente 16,8 GB, lo que lo hace desplegable en hardware de consumo de gama alta (una RTX 4090 de 24 GB, por ejemplo) sin necesidad de infraestructura de datacenter. Al tratarse de un merge experimental con muy pocas descargas y sin model card propia mas alla de las instrucciones de conversion, debe considerarse un artefacto de investigacion mas que un modelo listo para produccion.

La licencia declarada es Apache 2.0, lo que permite uso comercial, pero conviene verificar la procedencia de los modelos base del merge, ya que la model card original no se incluye en este repositorio y los terminos de Qwen y Gemma pueden imponer restricciones adicionales segun la jurisdiccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (merge cross-architecture de base Qwen + Gemma 4 Glimmer; no se detalla la composicion exacta) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | no disponible (la model card de ejemplo usa `-c 2048` en llama-server, pero no es un limite oficial) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `qwen3.8-27b-tm-gemma4-glimmer-v3-q4_k_m.gguf`) |
| Tamano del repositorio | 16,8 GB |
| Libreria declarada | transformers (etiqueta), aunque el uso real es llama.cpp |
| Fecha de publicacion | 2026-12-11 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo original. Las etiquetas indican que se trata de un merge cross-architecture realizado con tecnicas de optimal transport bajo el paradigma "transport-and-merge", presentado como alternativa a mergekit. Esto sugiere que los pesos de dos o mas modelos de familias distintas (aparentemente Qwen y Gemma 4 Glimmer, segun el nombre) se han alineado y fusionado mediante un problema de transporte optimo en lugar de interpolacion lineal de tensores. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

Tampoco hay datos sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, modos de razonamiento). La unica transformacion documentada es la cuantizacion a Q4_K_M mediante llama.cpp, un esquema de cuantizacion por bloques con escala de 4 bits y mezcla de tipos que preserva mejor la calidad que Q4_0 en modelos de este tamano. El repo no incluye los pesos en safetensors, solo el GGUF.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y el pipeline de ejemplo (`llama-cli -p "The meaning to life and the universe is"`) indican uso como modelo de chat.
- Razonamiento y generacion de codigo: no confirmado por la informacion disponible; al derivar de Qwen y Gemma es plausible, pero no hay model card que lo documente.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (la model card no lista idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Inferencia local via llama.cpp: confirmada, con CLI y servidor HTTP (`llama-server`).

## Casos de uso

- Prototipado local de asistentes conversacionales: el archivo GGUF de 16,8 GB se carga en una GPU de 24 GB o en una configuracion con RAM suficiente, permitiendo iterar sobre prompts sin coste de API. Adecuado por su tamano manejable y su formato unico.
- Evaluacion de tecnicas de merge cross-architecture: investigadores que quieran comparar el comportamiento de un merge por optimal transport frente a merges lineales pueden usar este checkpoint como referencia practica.
- Experimentos de cuantizacion: sirve para medir la degradacion de calidad de Q4_K_M frente a los pesos originales en safetensors del modelo base, util para estudiar el impacto de la cuantizacion en modelos de 27B.
- Despliegue en estaciones de trabajo sin cluster: con llama-server se puede exponer una API compatible con OpenAI en una maquina con una sola GPU, para pruebas internas de producto.
- Generacion de texto offline y privacidad: al ejecutarse localmente, encaja en escenarios donde los datos no pueden salir de la organizacion (borradores, resumenes internos), siempre que se valide la calidad del merge.
- Docencia y formacion: permite demostrar en un aula el flujo completo de descarga, cuantizacion y servicio de un modelo de 27B con llama.cpp sin infraestructura especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repo solo contiene instrucciones de uso con llama.cpp y no incluye MMLU, HumanEval, GSM8K ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 16-17 GB solo para pesos; con cache KV para contexto de 2K-4K conviene reservar 18-20 GB en total.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para carga completa en GPU; A100 40 GB y H100 80 GB para contextos largos o mayor throughput.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas (4090, 3090). En GPUs de 16 GB o menos requeriria offload parcial a RAM y perdida notable de velocidad.
- Opciones de despliegue: llama.cpp (CLI y `llama-server`), Ollama (importando el GGUF), y cualquier frontend compatible con llama.cpp. No se garantiza compatibilidad con vLLM o TGI para este checkpoint.
- Latencia y throughput: no disponibles; no se han publicado mediciones. A modo orientativo, un 27B en Q4_K_M en una 4090 suele moverse en decenas de tokens por segundo, pero no hay dato verificado para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nydeyas/Qwen3.8-27B-TM-Gemma4-Glimmer-v3-Q4_K_M-GGUF | 27,3B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face, 0 descargas |
| YFC-112358/Qwen3.8-27B-TM-Gemma4-Glimmer-v3 (original) | 27,3B | no disponible | safetensors | Apache 2.0 (segun etiqueta) | Hugging Face |
| Qwen2.5-32B-Instruct (referencia de la familia) | 32B | 128K (segun su model card) | safetensors, GGUF | Apache 2.0 | Amplia |
| Gemma 2 27B (referencia de la familia) | 27B | 8K (segun su model card) | safetensors, GGUF | Gemma Terms | Amplia |

La comparativa con Qwen2.5-32B y Gemma 2 27B es orientativa por familia y tamano; no hay datos de rendimiento de este merge que permitan una comparacion cuantitativa justa.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de comunidad que lo haya validado; la calidad del merge es incierta.
- La model card no documenta sesgos, idiomas, contexto ni capacidades; cualquier uso en produccion exige evaluacion propia.
- Riesgo de alucinacion y de comportamiento incoherente: los merges cross-architecture pueden producir degradaciones sutiles no visibles en pruebas superficiales.
- La licencia Apache 2.0 se declara en este repo, pero los modelos base (Qwen y Gemma) pueden tener terminos adicionales; verificar antes de uso comercial.
- Solo se publica Q4_K_M; no hay variantes Q5, Q8 ni los pesos originales en este repositorio, lo que limita la experimentacion con otras precisiones.
- El ejemplo de la model card usa `-c 2048`, lo que no debe interpretarse como el contexto maximo del modelo.
- Fecha de creacion en 2026 y autor sin historial verificable: tratar como artefacto de investigacion, no como dependencia estable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nydeyas/Qwen3.8-27B-TM-Gemma4-Glimmer-v3-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/YFC-112358/Qwen3.8-27B-TM-Gemma4-Glimmer-v3
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Instrucciones de uso de llama.cpp: https://github.com/ggerganov/llama.cpp?tab=readme-ov-file#usage
