# Waffuru/Qwen4-35B-A3B-AURA3-Mixed

## Resumen

Qwen4-35B-A3B-AURA3-Mixed es una cuantizacion de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Waffuru mediante su herramienta `butter`. El modelo base es un transformer MoE de 40 capas con 256 expertos enrutados (top-8 activos por token) y una arquitectura hibrida que combina Gated DeltaNet, atencion completa y una tabla PLE de n-gramas. La cuantizacion reduce los pesos originales de 113,65 GB a unos 22,43 GB en disco, con una precision efectiva de aproximadamente 2,72 bits por peso.

La relevancia de esta version radica en que permite ejecutar un modelo MoE de gran tamano en memoria unificada o VRAM de consumo (unos 21 GiB residentes), manteniendo los tensores criticos en precision completa: embeddings de tokens, LM head, normas, routers, hyper-connections, conv1d, indexer y la torre de vision. El pipeline declarado es image-text-to-text, por lo que conserva capacidad multimodal del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet + atencion completa + tabla PLE de n-gramas), 40 capas, 256 expertos enrutados, top-8 activos |
| Parametros totales | ~35B (modelo base); 6.965.976.723 parametros en los pesos publicados en el Hub |
| Parametros activos | ~3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AURA v3 Mixed (G6 a 2,25 bpw + G7 a 3,25 bpw), precision efectiva ~2,72 bits por peso; embeddings PLE comprimidos con aura3-g7 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 22.425.951.496 bytes), libreria `butter` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados, de los cuales se activan 8 por token. Combina capas de Gated DeltaNet (atencion lineal con estado recurrente) con capas de atencion softmax completa, e incorpora una tabla PLE (probabilistic lookup embeddings) de n-gramas. Esta mezcla busca reducir el coste de atencion en contextos largos sin renunciar a la capacidad de recuperacion de la atencion completa.

La version AURA3-Mixed no reentrena el modelo: es una cuantizacion post-entrenamiento. De los tensores del modelo, 471 estan cuantizados (72 en formato G6 y 399 en G7) y 995 se conservan en precision completa, incluyendo embeddings, LM head, normas, routers, hyper-connections, conv1d, indexer y la torre de vision. La reconstruccion presenta un SNR medio de 12,59 dB sobre los tensores cuantizados. No se dispone de datos sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento multimodal image-text-to-text, con torre de vision conservada en precision completa.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen4).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Razonamiento agente multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en los metadatos.
- Modo de razonamiento explicito (etiquetas think): no confirmado en la informacion disponible.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta imagenes y texto y cabe en unos 21 GiB de memoria, lo que permite desplegarlo en una estacion de trabajo con una GPU de 24 GB para prototipado de chatbots que describen capturas o documentos escaneados.
- Analisis de documentos con imagenes: al conservar la torre de vision en precision completa, puede extraer informacion de graficos, tablas e imagenes dentro de flujos de extraccion de datos estructurados.
- Generacion de codigo asistida en entornos con recursos limitados: la cuantizacion a ~2,72 bpw facilita ejecutar un MoE de 35B en hardware de consumo, util para autocompletado y revision de codigo en IDE locales.
- Investigacion sobre cuantizacion de MoE: el modelo sirve como caso de estudio para evaluar el impacto de la precision mixta G6/G7 en un MoE con 256 expertos y atencion hibrida, comparando el SNR de reconstruccion (12,59 dB) con la calidad downstream.
- Despliegue en entornos aislados o sin conexion: la licencia Apache 2.0 y el formato safetensors permiten integrar el modelo en infraestructura on-premise sin dependencias de APIs externas.
- Evaluacion de arquitecturas hibridas de atencion: util para experimentar con la combinacion de Gated DeltaNet y atencion completa en tareas de contexto largo, aunque la longitud de contexto soportada no esta documentada en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva proporcionada es el SNR medio de reconstruccion de 12,59 dB sobre los tensores cuantizados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21 GiB residentes en memoria unificada o GPU, segun indica la model card (22,43 GB en disco).
- GPU recomendadas: no especificadas por el autor; por tamano, encaja en GPUs de 24 GB (RTX 4090, RTX 3090) y en aceleradores de datacenter (A100 40/80 GB, H100) con margen amplio.
- GPU de consumo: si, cabe en RTX 4090 y RTX 3090 de 24 GB; en GPUs de 16 GB requeriria descarga parcial a RAM del sistema.
- Opciones de despliegue: el autor documenta ejecucion con `butter` (`wbutter generate`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AURA3-Mixed | ~35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors (butter) | Cuantizacion mixta ~2,72 bpw, 22,43 GB |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Pesos originales, 113,65 GB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a ~2,72 bits por peso introduce perdida de fidelidad (SNR medio de 12,59 dB); puede degradar tareas sensibles a precision como matematicas complejas o generacion de codigo largo.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no evaluado en esta version cuantizada; se espera igual o superior al del modelo base.
- Longitud de contexto e idiomas soportados no estan documentados en los metadatos de esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El ecosistema de ejecucion es limitado: solo se documenta `butter`; la ausencia de soporte conocido en vLLM, llama.cpp u Ollama complica la integracion en produccion.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin validacion comunitaria ni evaluaciones independientes publicadas.
- Los tensores preservados en precision completa (embeddings, LM head, routers, torre de vision) dominan parte del consumo de memoria; el ahorro respecto al base es de ~5x, no de un orden de magnitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Waffuru/Qwen4-35B-A3B-AURA3-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la herramienta butter: https://github.com/waffuruai/butter
