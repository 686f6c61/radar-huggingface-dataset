# qwen-ysbia/qwen3.5-4b-coder-gguf

## Resumen

qwen3.5-4b-coder-gguf es un ajuste fino (LoRA) del modelo base Qwen/Qwen3.5-4B, especializado en generacion y asistencia de codigo, publicado por el usuario qwen-ysbia en formato GGUF cuantizado (Q4_K_M, 2,622 GB). El modelo resuelve el problema de disponer de un asistente de codigo ligero, ejecutable en local con Ollama o LM Studio sobre hardware de consumo, sin necesidad de GPU dedicada de gama alta.

El ajuste se realizo con Unsloth mediante LoRA de 16 bits (r=16), entrenado sobre 3.096 muestras derivadas de ise-uiuc/Magicoder-OSS-Instruct-75K (3.000 muestras aleatorias) mas 12 semillas propias de preguntas y respuestas sobre codigo en chino repetidas 8 veces. El resultado es un modelo conversacional de 4.000 millones de parametros (tamano derivado del nombre y del modelo base, no verificado en el repositorio) con licencia Apache 2.0.

Su relevancia actual es practica: se trata de un experimento de ajuste ligero (1 epoca, 387 pasos, 80 minutos en una Tesla T4 gratuita de Colab, con pico de 11,03 GB de VRAM) que demuestra la viabilidad de adaptar un modelo Qwen3.5 de 4B a tareas de codigo con recursos minimos. No es un modelo de produccion, sino una referencia reproducible para quienes quieran replicar el flujo Unsloth + GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, modelo base Qwen/Qwen3.5-4B (detalles internos de la arquitectura no disponibles) |
| Parametros totales | No verificado (el nombre indica 4B; el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible explicitamente; el entrenamiento uso seq 2048 |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada, 2,622 GB); no se ofrecen otros formatos |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3.5-4B.Q4_K_M.gguf); solo texto, proyeccion multimodal no incluida |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (Apache 2.0) y aplica un ajuste fino supervisado mediante LoRA de 16 bits con Unsloth, configuracion r=16, longitud de secuencia 2048, batch 2 con acumulacion de gradientes 4 y tasa de aprendizaje 2e-4 con decaimiento coseno durante 1 epoca (387 pasos). El autor indica explicitamente que Unsloth no recomienda QLoRA de 4 bits para Qwen3.5, de ahi el uso de 16 bits. El entrenamiento se ejecuto en una Tesla T4 gratuita de Google Colab y duro 80,0 minutos con un pico de VRAM de 11,03 GB.

Los datos de entrenamiento combinan 3.000 muestras aleatorias del conjunto ise-uiuc/Magicoder-OSS-Instruct-75K (licencia MIT) con 12 semillas originales de preguntas y respuestas sobre code review en chino, repetidas 8 veces, sumando 3.096 muestras en formato ChatML. La perdida se calculo unicamente sobre las respuestas. La curva de perdida paso de 0,454703 en el paso 10 a 0,267270 en el paso 380 (ultimo registro). Segun el autor, las respuestas a 4 preguntas de code review en chino fueron correctas. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La exportacion a GGUF Q4_K_M se realizo correctamente, pero la exportacion del proyecto multimodal (mmproj) fallo, por lo que solo se publica la parte de texto.

## Capacidades

- Generacion de texto y asistencia de codigo conversacional en chino e ingles.
- Generacion de codigo con ejemplos completos y ejecutables, segun el prompt de sistema recomendado por el autor.
- Revision de codigo (code review) en chino, validada por el autor en 4 casos de prueba.
- Conversacion multi-turno (pipeline text-generation, modelo conversacional con formato ChatML).
- Compatibilidad con endpoints compatibles (tag endpoints_compatible) y ejecucion local en Ollama y LM Studio.
- Capacidad multimodal: no disponible en el artefacto publicado; el autor indica que la capa de vision no se ajusto y que la exportacion mmproj fallo.
- Tool calling, function calling y agentes multi-paso: no documentados en la informacion disponible.

## Casos de uso

- Asistencia de programacion local sin conexion: el modelo se ejecuta sobre un portatil con Ollama o LM Studio usando el GGUF Q4_K_M de 2,6 GB, lo que permite generar codigo y responder preguntas en entornos sin acceso a API externa.
- Revision de codigo en chino: el autor valido que las respuestas a 4 preguntas de code review son correctas; se puede usar con el prompt de sistema en chino para solicitar comentarios sobre fragmentos de codigo.
- Educacion y aprendizaje de programacion: al generar ejemplos completos y ejecutables, resulta util para explicar conceptos y producir snippets didacticos en ingles o chino.
- Prototipado rapido de scripts en Python u otros lenguajes OSS: el ajuste con Magicoder-OSS-Instruct orienta al modelo hacia soluciones a partir de descripciones en lenguaje natural.
- Reproduccion de experimentos de fine-tuning: el repositorio de GitHub incluye un cuaderno de Colab, por lo que sirve como plantilla para quemas de Unsloth LoRA de 16 bits sobre Qwen3.5-4B con un presupuesto de ~80 minutos de T4.
- Integracion en pipelines de desarrollo con LM Studio u Ollama: el formato GGUF Q4_K_M reducido permite incorporar el modelo como asistente de autocompletado o explicacion de codigo en flujos de CI internos, siempre que no se requiera calidad de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico indicador de calidad reportado es que 4 preguntas de code review en chino obtuvieron respuestas correctas, sin cifras comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2,8 GB y el archivo Q4_K_M mide 2,622 GB; con la sobrecarga de contexto (hasta 2048 tokens en entrenamiento) la inferencia requiere aproximadamente entre 3 y 4 GB de memoria.
- GPU recomendadas: una GPU de consumo con 6-8 GB de VRAM es suficiente; el entrenamiento se realizo con una Tesla T4 (11,03 GB de pico), por lo que cualquier A100, H100, RTX 4090 o similar ejecutara inferencia con holgura.
- Cabe en GPU de consumo: si, incluidas tarjetas con 6-8 GB (GTX 1660 Ti, RTX 3060, RTX 4060 y superiores); tambien puede ejecutarse en CPU con llama.cpp u Ollama.
- Opciones de despliegue: Ollama (ollama run hf.co/qwen-ysbia/qwen3.5-4b-coder-gguf, con descarga directa desde Hugging Face), LM Studio (busqueda del modelo o carga del GGUF local), llama.cpp y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI al publicarse solo en GGUF.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-coder-gguf | 4B (no verificado) | no disponible (seq 2048 en entrenamiento) | Sin benchmarks publicados; 4/4 en code review chino | Apache 2.0 | GGUF en Hugging Face; Ollama y LM Studio |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen 3.8-Max | No disponible | No disponible | No disponible (anunciado como referente en coding) | No disponible | Blog de Qwen |
| Otros modelos de codigo GGUF de ~4B (por ejemplo, variantes de Qwen-Coder en GGUF) | ~4B | No disponible | No disponible | Segun variante | Hugging Face |

El modelo no dispone de datos publicados que permitan una comparativa cuantitativa frente a alternativas; la comparacion se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- Ajuste ligero (1 epoca, ~3.000 muestras) declarado por el autor como experimento de aprendizaje, no apto para produccion.
- Dominio del ingles en los datos; el chino depende del prompt de sistema y de 12 semillas, por lo que el autor recomienda indicar explicitamente "responde en chino".
- Riesgo de alucinacion propio de un modelo de 4B con ajuste limitado: puede inventar APIs o fragmentos de codigo incorrectos.
- Contexto efectivo reducido: el entrenamiento uso secuencias de 2048 tokens y no se documenta una ventana mayor.
- Solo texto: la capa de vision no se ajusto y el mmproj fallo en la exportacion, por lo que no hay capacidades multimodales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no esta afiliado ni avalado por Alibaba Cloud / Qwen Team, segun el propio autor.
- El tamano de parametros (4B) procede del nombre y del modelo base, no de un recuento verificado; no hay datos de benchmarks que respalden afirmaciones de rendimiento.
- El modelo es un ajuste comunitario de terceros: la calidad del GGUF Q4_K_M y la reproducibilidad dependen del repositorio de GitHub del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwen-ysbia/qwen3.5-4b-coder-gguf
- Repositorio de codigo y Colab: https://github.com/19911372331/-qwen3.5-4b-coder
- Modelo base (referencia): Qwen/Qwen3.5-4B en Hugging Face
- Conjunto de datos: ise-uiuc/Magicoder-OSS-Instruct-75K en Hugging Face
- Blog de Qwen sobre Qwen 3.8-Max: https://qwen.ai/blog?id=qwen3.8
