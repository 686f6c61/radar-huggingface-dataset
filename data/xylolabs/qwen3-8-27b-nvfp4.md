# Xylolabs/Qwen3.8-27B-NVFP4

## Resumen

Xylolabs/Qwen3.8-27B-NVFP4 es una cuantizacion NVFP4 del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs el 7 de diciembre de 2026. Se trata de una version comprimida a 4 bits en formato NVFP4 (FP4 con escalas de bloque) generada mediante una tecnica propia de cuantizacion post-entrenamiento que combina Full-Hessian Block-OBS con GPTQ intra-bloque, integrada en el ecosistema ModelOpt de NVIDIA. El modelo base pertenece a la familia Qwen3.5 y es multimodal (image-text-to-text), con 27.781.427.952 parametros totales segun los pesos safetensors.

El problema que resuelve esta ficha es el habitual en despliegues de modelos grandes: reducir el coste de memoria y de computo sin degradar de forma apreciable la calidad. El autor reporta una reduccion del 72,71 % del error cuadratico medio (MSE) frente a la cuantizacion RTN (round-to-nearest) en 400 proyecciones lineales, y una divergencia KL de 0,0756 en W4A4 (pesos y activaciones a 4 bits) sobre tres textos de evaluacion, frente a 0,0818 de un rival del mismo tamano.

La relevancia actual radica en que el peso del repositorio es de 20,6 GB (20,59 GB en el fichero de pesos), lo que permite ejecutar un modelo de casi 28.000 millones de parametros en hardware con menos VRAM que la version BF16, manteniendo licencia Apache 2.0 y compatibilidad con transformers. No obstante, al ser una cuantizacion NVFP4, su explotacion real depende de runtimes y GPUs que soporten ese formato (arquitecturas Blackwell de NVIDIA y herramientas como TensorRT-LLM o ModelOpt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles de capas y atencion no disponibles |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, pesos y activaciones a 4 bits con escalas de bloque); etiquetado tambien como 8-bit en los tags del repositorio |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizados NVFP4); libreria transformers; tamano del repo 20,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer multimodal de la familia Qwen3.5 orientado a generacion de texto y a tareas image-text-to-text, segun los tags del repositorio. La model card de esta ficha no detalla el numero de capas, la dimension oculta, el mecanismo de atencion ni la composicion del dataset de entrenamiento del modelo original; esa informacion remite a la model card upstream de Qwen, que no se ha incluido en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion: se aplica Full-Hessian Block-OBS combinado con GPTQ intra-bloque sobre 400 proyecciones lineales, en formato NVFP4 gestionado por ModelOpt. El autor reporta una reduccion del 72,71 % del MSE frente a RTN y una KL media de 0,0756 en W4A4 sobre tres textos, comparada con 0,0818 de un rival del mismo tamano. Las metricas se miden contra la referencia BF16 en GPU completa, con un control de auto-KL de 0,000000. No se documentan en la informacion disponible procesos de RLHF, DPO ni detalles del corpus de preentrenamiento.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun el pipeline text-generation y el tag conversational.
- Procesamiento multimodal image-text-to-text heredado del modelo base Qwen3.8-27B.
- Razonamiento y respuesta a instrucciones, asumiendo las capacidades del modelo base (no verificadas de forma independiente en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Modo thinking, vision o audio: el pipeline image-text-to-text sugiere vision; el resto no disponible.
- Compatibilidad con endpoints (tag endpoints_compatible) y con transformers.

## Casos de uso

- Despliegue de un LLM de ~28.000 millones de parametros en GPUs con VRAM limitada: gracias a los 20,59 GB del fichero NVFP4, cabe en aceleradores de 24 GB o 32 GB donde la version BF16 no entraria, siempre que el runtime soporte NVFP4.
- Asistentes conversacionales multi-turno: el modelo conserva el comportamiento conversacional del base y puede integrarse en backends de chat; la longitud de contexto real debe validarse contra la model card de Qwen.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede usarse para extraer y resumir informacion de capturas, formularios o PDFs renderizados, combinando vision y generacion.
- Evaluacion comparativa de tecnicas de cuantizacion: util como referencia para investigadores que quieran reproducir las metricas KL y top-1 reportadas y compararlas con otros esquemas (RTN, GPTQ clasico, AWQ).
- Inferencia de bajo coste en produccion: al reducir el peso a 4 bits, disminuye el ancho de banda de memoria por token, lo que puede aumentar el throughput en GPUs Blackwell con soporte nativo de FP4.
- Prototipado rapido en transformers: al cargarse con la libreria transformers y un runtime que soporte Qwen3.8-27B, sirve para pruebas de concepto sin montar infraestructura BF16.
- Fine-tuning o destilacion sobre modelos cuantizados: no recomendado directamente sobre NVFP4; se usaria el modelo base y se recuantizaria despues.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, medidos contra la referencia BF16 en GPU completa:

| Metrica | Xylolabs NVFP4 |
|---|---|
| Tamano | 20,59 GB |
| WikiText-2 KL | 0,017965 |
| WikiText-2 top-1 | 94,30 % |
| Chat KL | 0,044054 |
| Chat top-1 | 93,02 % |
| Held-out KL | 0,029068 |
| Held-out top-1 | 93,94 % |
| Answer check | 7/7 |
| Reduccion de MSE vs RTN | 72,71 % |
| KL W4A4 (3 textos) | 0,0756 |
| KL W4A4 rival mismo tamano | 0,0818 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; solo se ofrecen metricas de divergencia respecto al modelo BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 20,6 GB solo para pesos; con overhead de activaciones y KV cache, se recomienda al menos 24 GB para contextos cortos y 32 GB o mas para contextos largos.
- GPU recomendadas: arquitecturas NVIDIA Blackwell (B200, RTX 50xx) con soporte nativo de FP4; GPUs con soporte de ModelOpt/TensorRT-LLM. En Ampere o Hopper el formato NVFP4 puede requerir conversion o no estar soportado de forma nativa.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) o RTX 5090 (32 GB) siempre que el runtime soporte NVFP4; en GPUs sin soporte FP4 habria que de-cuantizar o convertir.
- Opciones de despliegue: transformers (libreria declarada), TensorRT-LLM y ModelOpt (ecosistema del formato), y potencialmente vLLM si incorpora soporte NVFP4; llama.cpp y Ollama no soportan NVFP4 de forma estandar, por lo que no son opciones directas.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-NVFP4 | 27,78 mil millones | no disponible | NVFP4 (W4A4) | apache-2.0 | Hugging Face, transformers |
| Qwen/Qwen3.8-27B (base) | 27,78 mil millones | no disponible | BF16 | apache-2.0 (segun base) | Hugging Face |
| Rival W4A4 citado por el autor (sin identificar) | mismo tamano | no disponible | W4A4 | no disponible | no disponible |

La comparativa se limita a la referencia base y al rival anonimo mencionado en la model card; no se dispone de datos de terceros (por ejemplo, otras cuantizaciones del mismo modelo) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y limitaciones del Qwen3.8-27B original, que no se detallan en esta ficha.
- Riesgo de alucinacion: no cuantificado; las metricas KL y top-1 miden fidelidad respecto al BF16, no veracidad.
- La cuantizacion W4A4 introduce perdida de precision; aunque la KL reportada es baja, en tareas sensibles (matematicas, codigo) conviene validar contra el modelo BF16.
- Dependencia de hardware y runtime: NVFP4 requiere soporte especifico (Blackwell, TensorRT-LLM, ModelOpt); en GPUs antiguas el modelo puede no ser utilizable directamente.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue sin consultar la model card upstream.
- Longitud de contexto no disponible en esta ficha; debe consultarse en Qwen/Qwen3.8-27B.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; verificar los terminos del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- El tag "8-bit" en los metadatos del repositorio contradice la denominacion NVFP4 (4 bits); conviene verificar el formato real de los pesos antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4/blob/main/BENCHMARKS.md
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4/blob/main/LICENSE
