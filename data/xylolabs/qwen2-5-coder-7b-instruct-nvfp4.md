# Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4

## Resumen

Qwen2.5-Coder-7B-Instruct-NVFP4 es una cuantizacion de precision NVFP4 (formato de 4 bits de NVIDIA) del modelo Qwen2.5-Coder-7B-Instruct de Alibaba Qwen, publicada por Xylolabs. El modelo original es un transformer decoder-only de 7.6 mil millones de parametros especializado en generacion de codigo, y esta version reduce el peso del repositorio a 5,85 GB mediante cuantizacion W4A16 con ModelOpt, manteniendo los embeddings, la cabeza de salida y las normalizaciones de capa en BF16 para preservar la precision.

La relevancia de esta ficha reside en el formato NVFP4: un esquema de cuantizacion de 4 bits pensado para aprovechar los aceleradores de NVIDIA (H100, H200, Blackwell) que incluyen soporte nativo para operandos FP4. Frente a otras cuantizaciones de 4 bits, NVFP4 usa escalas de bloque compartidas y escalas por tensor para reducir el error de cuantizacion, lo que permite servir un modelo de codigo de 7B con una huella de memoria muy inferior a la de BF16 (que rondaria los 15 GB) con una degradacion de calidad medida y acotada.

El modelo conserva la licencia Apache 2.0 del original y esta pensado para despliegues de inferencia en produccion donde el coste de VRAM y el throughput son criticos, especialmente en tareas de generacion y asistencia de codigo. La model card reporta metricas de fidelidad frente a BF16 (KL divergence y top-1 agreement) en WikiText-2, conversacion y texto reservado, lo que permite evaluar el coste real de la cuantizacion antes de adoptarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), cuantizado a NVFP4 |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B-Instruct soporta contexto largo, pero la model card de esta cuantizacion no lo especifica) |
| Tipos de cuantizacion | NVFP4 (W4A16) mediante ModelOpt; embeddings, lm_head y layer norms en BF16 |
| Idiomas soportados | No disponible (la model card no detalla el reparto linguistico de esta cuantizacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 5,851 GB) |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: aplica cuantizacion post-entrenamiento (PTQ) sobre Qwen2.5-Coder-7B-Instruct, revision `c03e6d358207e414f1eca0bb1891e29f1db0e242`. El esquema es W4A16_NVFP4 de ModelOpt: los pesos de las capas lineales se almacenan en FP4 con escalas de bloque y escalas por tensor, mientras que las activaciones se mantienen en precision superior (16 bits) durante la inferencia. Los `embed_tokens`, `lm_head` y las normalizaciones de capa se conservan en BF16, lo que evita degradar la representacion de tokens y la proyeccion final, puntos habitualmente sensibles en cuantizaciones agresivas.

El modelo base Qwen2.5-Coder-7B-Instruct es un transformer denso entrenado por Alibaba Qwen sobre un corpus masivo de codigo y texto, con ajuste por instrucciones y alineamiento conversacional. La model card de esta cuantizacion no aporta detalles adicionales sobre el dataset de entrenamiento del original ni sobre el proceso de PTQ (calibracion, numero de muestras, etc.), mas alla de indicar la herramienta (ModelOpt) y el tipo de esquema.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, heredada del modelo base Qwen2.5-Coder.
- Razonamiento sobre codigo: explicacion, refactorizacion, depuracion y generacion de tests.
- Generacion de texto general y respuesta conversacional multi-turno.
- Relleno de codigo (code completion) y continuacion de fragmentos incompletos.
- Comprension de instrucciones en lenguaje natural para tareas de programacion.
- Capacidades multilingues en lenguaje natural segun el modelo base (no detalladas en esta cuantizacion).
- No se documenta en esta model card soporte explicito de tool calling, function calling, vision, audio ni modo de razonamiento extendido; estas capacidades dependen del modelo base y deben verificarse contra su model card.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede autocompletar y generar funciones completas a partir de docstrings o comentarios, con una huella de VRAM reducida que permite desplegarlo en una sola GPU de gama alta o en un nodo compartido.
- Generacion de tests unitarios: dado un modulo existente, el modelo produce casos de prueba y fixtures; el formato NVFP4 reduce el coste de servir esta tarea repetitiva en pipelines de CI.
- Revision de codigo automatizada: analisis de diffs y sugerencias de mejora en pull requests, aprovechando el contexto conversacional del modelo instruct.
- Migracion de codigo entre lenguajes o frameworks: traduccion de fragmentos (por ejemplo, de Python a TypeScript o de una version de libreria a otra) con explicacion de los cambios.
- Documentacion tecnica: generacion de docstrings, READMEs y comentarios a partir del codigo fuente.
- Chatbot de soporte para desarrolladores: respuestas sobre APIs, mensajes de error y configuracion, con la ventaja de un modelo de 7B cuantizado que cabe en infraestructura modesta.
- Despliegue en entornos con VRAM limitada: al ocupar 5,85 GB en disco y requerir menos VRAM que la version BF16, permite servir el modelo en GPUs de 16 GB o superiores con margen para el contexto.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` (W4A16). No se aportan resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion.

| Metrica | Xylolabs NVFP4 | BF16 (referencia) |
|---|---|---|
| Tamano | 5,851 GB | No indicado |
| WikiText-2 KL | 0,012874 | 0 (referencia) |
| WikiText-2 top-1 | 94,41% | 100% (referencia) |
| Chat KL | 0,011796 | 0 (referencia) |
| Chat top-1 | 95,68% | 100% (referencia) |
| Held-out KL | 0,010772 | 0 (referencia) |
| Held-out top-1 | 95,14% | 100% (referencia) |
| Answer check | 27/33 | 29/33 |

La model card indica que no hay regresiones en la comprobacion de respuestas y que las dos diferencias restantes son empates cercanos. Los resultados completos y la metodologia estan en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB para los pesos en NVFP4; el total depende del contexto y del backend (KV cache en BF16 o FP16). Para contextos largos conviene reservar 10-16 GB.
- GPU recomendadas: NVIDIA H100, H200 y Blackwell (serie B200) por su soporte nativo de operandos FP4; en GPUs Ampere o Ada Lovelace el esquema puede requerir emulacion y perder la ventaja de rendimiento.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 5080/5090) siempre que el backend soporte NVFP4; en GPUs sin soporte nativo el rendimiento sera inferior al esperado.
- Opciones de despliegue: transformers (con soporte de ModelOpt/NVFP4), text-generation-inference (el repo incluye el tag `text-generation-inference`), y backends de NVIDIA que acepten NVFP4. No se garantiza compatibilidad con llama.cpp u Ollama, que trabajan con otros formatos (GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-Coder-7B-Instruct-NVFP4 | 7,6B | NVFP4 (W4A16) | No disponible | Apache 2.0 | Cuantizacion de 4 bits con metricas de fidelidad publicadas; requiere hardware NVIDIA compatible |
| Qwen2.5-Coder-7B-Instruct (BF16) | 7,6B | BF16 | Segun model card original | Apache 2.0 | Referencia de calidad; ocupa aproximadamente el doble de memoria |
| Otras cuantizaciones de 4 bits (GPTQ, AWQ, GGUF Q4) | 7,6B | 4 bits | Segun backend | Apache 2.0 | Mayor compatibilidad con hardware consumer y backends como llama.cpp; el error de cuantizacion depende del esquema |

## Limitaciones y advertencias

- La cuantizacion introduce un error medible: la comprobacion de respuestas baja de 29/33 a 27/33 frente a BF16, con dos empates cercanos. En tareas de codigo muy sensibles a la precision puede haber diferencias.
- NVFP4 requiere hardware NVIDIA con soporte nativo (H100, H200, Blackwell); en GPUs sin ese soporte el rendimiento puede degradarse o el modelo puede no cargar segun el backend.
- La model card no detalla el contexto maximo soportado en esta cuantizacion; conviene verificar la configuracion antes de usarla con ventanas largas.
- No se documentan idiomas soportados ni sesgos especificos de esta cuantizacion; los sesgos del modelo base siguen aplicables.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en APIs y librerias poco comunes; validar el codigo generado antes de llevarlo a produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio y la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de la herramienta de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
