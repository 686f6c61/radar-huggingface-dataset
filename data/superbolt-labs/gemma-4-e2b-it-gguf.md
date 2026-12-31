# superbolt-labs/gemma-4-E2B-it-GGUF

## Resumen

SuperBolt Dynamic GGUF es una cuantización de `google/gemma-4-E2B-it`, un transformer multimodal de borde ("edge") con Per-Layer Embeddings y 35 capas, publicada por superbolt-labs. El paquete no distribuye pesos en bruto, sino ficheros GGUF listos para llama.cpp acompañados de un proyector multimodal (`mmproj`) en BF16, una matriz de importancia y recibos de verificación.

El elemento diferencial frente a una cuantización genérica es el método: una matriz de importancia calibrada sobre cinco dominios disjuntos y una verificación de divergencia KL en FP64 contra la referencia BF16, con un umbral de calidad declarado de 0,20 nats. Eso permite publicar, junto a cada nivel, su KLD medio y su tasa de coincidencia Top-1%, de modo que el desarrollador puede elegir el punto de la escalera de cuantización con datos medidos en lugar de estimaciones.

Es relevante ahora porque el modelo base apunta a despliegue en borde y multimodalidad, y esta variante ofrece cinco niveles entre 3,60 y 4,97 GiB con contexto nativo de 128K, además de capacidades de atención híbrida (7 capas de atención global y 28 capas con ventana deslizante de 512) que reducen el coste de caché KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Per-Layer Embeddings; 7 capas de atencion global y 28 capas con sliding-window de ventana 512 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K nativo por peticion; capacidad de KV agregada de 152K a 1,33M tokens segun GPU y cuantizacion (hasta 1,23M en 24G con Q8_0) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal en GGUF BF16; matriz de importancia en GGUF |

## Arquitectura y entrenamiento

La model card describe el modelo base como un transformer multimodal de borde con Per-Layer Embeddings y 35 capas; no se detallan datos de entrenamiento (tokens, composición del corpus, RLHF/DPO) ni innovaciones adicionales del preentrenamiento. Para el ajuste de instrucciones solo se indica el sufijo IT del identificador del modelo base.

En el plano de la cuantización, las piezas documentadas son una matriz de importancia calibrada con un conjunto de cinco dominios disjunto del de evaluación, la selección de niveles guiada por sensibilidad y la verificación de la divergencia KL en FP64 frente a la referencia BF16. La caché KV se calcula a partir de la estructura híbrida de atención: 7 capas de atención global completa y 28 capas con ventana deslizante limitada a 512 tokens, lo que resulta en 14,88 KiB por token en Q8_0, 28,00 KiB/token en BF16 y 7,88 KiB/token en Q4_0.

## Capacidades

- Generación de texto e instrucciones en el modelo base (pipeline `text-generation`).
- Capacidad multimodal declarada mediante etiqueta `multimodal` y por la inclusión del proyector `mmproj` en BF16.
- Perfil de calidad medido por dominio: los recibos incluyen KLD específicos de matemáticas, código y uso de herramientas, lo que indica evaluación comparativa en esas áreas.
- Uso en llama.cpp con `llama-server`, que a su vez habilita plantillas Jinja (`--jinja`) y, por tanto, el manejo de prompts con roles y bloque de herramientas de chat.
- Atención con ventana deslizante en 28 de las 35 capas, que limita el coste de memoria por token en secuencias largas.
- Multi-copia concurrente con KV agregada: la card distingue contexto por petición (128K) de la capacidad total agregada entre peticiones simultáneas.

## Casos de uso

- Asistente local en borde: con pesos de 3,60 a 4,97 GiB cabe en una GPU de consumo, por lo que puede desplegarse como servidor `llama-server` en un único equipo y atender conversación con hasta 128K tokens por petición.
- Aplicaciones con entrada de imagen: el paquete incluye el proyector multimodal `gemma-4-E2B-it-mmproj-BF16.gguf` y la etiqueta `multimodal`, lo que permite servir modelos vision-lenguaje sin descargar otra variante.
- Pipelines con muchas peticiones concurrentes: la gestión de KV en Q8_0/Q4_0 y la capacidad agregada de 1,23M a 1,33M tokens en 24 Go permiten mantener varias sesiones simultáneas con una sola GPU.
- Selección de nivel por presupuesto: el desarrollador puede elegir entre Q8_0 (KLD 0,0076) e IQ4_XS (KLD 0,1004) en función de la memoria disponible, usando las cifras medidas por la propia card en lugar de estimaciones.
- Integración en clientes con API compatible OpenAI: `llama-server --jinja` expone un endpoint HTTP con plantilla de chat, útil para prototipado y sustitución de un proveedor en la nube en un entorno local.
- Evaluación reproducible de cuantizaciones: los recibos `gguf_5domain_kld.json` y `SHA256SUMS.txt` permiten auditar la fidelidad de la cuantización antes de desplegarla, y sirven como referencia para comparar cuantizaciones de otros repositorios.
- Ejecución en CPU o en cuantización mixta en portátiles: el formato GGUF con llama.cpp permite descargar capas a la CPU (`-ngl`) sin recompilar pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de cuantización en cinco dominios (KLD medio, coincidencia Top-1% y KLD específico de matemáticas, código y uso de herramientas) para cada nivel:

| GGUF | Tamano | KLD medio | Top-1% | KLD matematicas | KLD codigo | KLD tool-use | KV agregada 8G / 24G (Q8_0) |
|---|---:|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 4,97 GiB | 0,0076 | 97,83% | 0,0037 | 0,0073 | 0,0050 | 152K / 1,23M |
| SB-Q6_K_XL | 4,12 GiB | 0,0127 | 97,15% | 0,0068 | 0,0098 | 0,0130 | 211K / 1,29M |
| SB-Q5_K_XL | 3,87 GiB | 0,0332 | 95,03% | 0,0149 | 0,0299 | 0,0429 | 228K / 1,31M |
| SB-Q4_K_XL | 3,70 GiB | 0,0772 | 92,38% | 0,0374 | 0,0679 | 0,1006 | 240K / 1,32M |
| SB-IQ4_XS | 3,60 GiB | 0,1004 | 91,10% | 0,0591 | 0,1021 | 0,1113 | 247K / 1,33M |

Niveles descartados por superar el umbral de calidad de 0,20 nats KLD: SB-Q3_K_XL (0,3371), SB-IQ3_XXS (0,4390), SB-Q2_K_XL (0,6839), SB-IQ2_XXS (1,6228) y SB-IQ1_M (2,1815).

## Requisitos de hardware

- Tamaño en disco de los pesos: entre 3,60 GiB (IQ4_XS) y 4,97 GiB (Q8_0), con un repositorio de 1,0 GB declarado en los metadatos de Hugging Face (dato inconsistente con la suma de ficheros de la card).
- VRAM en 8 GB: KV agregada de 152K tokens con Q8_0 (Q8_0 de pesos) hasta 247K tokens con IQ4_XS, calculada con KV en Q8_0. Añadir el proyector multimodal y el overhead de la librería reduce lo efectivamente utilizable.
- VRAM en 24 GB: KV agregada de 1,23M tokens (Q8_0) hasta 1,33M (IQ4_XS), lo que habilita muchas secuencias concurrentes.
- GPUs de consumo: destinado a borde; con 4-5 GiB de pesos y 14,88 KiB/token de KV en Q8_0 es viable en GPUs de gama alta con 8-16 GB. La card no nombra modelos concretos (no hay referencias a RTX, A100 ni H100) y no se deben inferir.
- Despliegue: llama.cpp (`llama-server` pasa como ejemplo: `-ngl 99 -fa 1 -c 131072 -ctk q8_0 -ctv q8_0 --jinja`). No se documentan recetas para vLLM, TGI ni Ollama en esta ficha.
- Latencia y throughput: no disponibles. La card no publica tokens por segundo.

## Comparativa con modelos similares

No se dispone en la información proporcionada de especificaciones de modelos comparables de la misma categoría. La única comparación documentada es interna al repositorio, entre los cinco niveles de cuantización (véanse las tablas de especificaciones y de benchmarks) y con los cinco niveles descartados por incumplir el umbral de KLD. Para los datos del modelo original sin cuantizar hay que acudir a `google/gemma-4-E2B-it`.

## Limitaciones y advertencias

- Sesgos: la model card no documenta sesgos ni evaluación de daños del modelo base.
- Alucinación: no se han publicado evaluaciones de fiabilidad factual; los niveles de cuantización más bajos (Q4_K_XL, IQ4_XS) aumentan la divergencia respecto al BF16 (KLD 0,0772 y 0,1004 frente a 0,0076 en Q8_0), lo que puede degradar la consistencia de la salida.
- Idiomas: no disponibles; el repositorio no declara lista de idiomas soportados.
- Licencia Apache 2.0: favorable para uso comercial, pero es la del repositorio de cuantización; conviene verificar la licencia del modelo base `google/gemma-4-E2B-it` antes de un despliegue en producción.
- Recuento de parámetros no verificado: el aviso de Hugging Face indica que no se infiera el tamaño ni el VRAM a partir de los parámetros mostrados.
- Contradicción entre el tamaño del repositorio (1,0 GB) y los ficheros descritos (3,60-4,97 GiB por GGUF, más el proyector e imatrix); hay que verificar el contenido real al descargar.
- El repositorio aparece con 0 descargas y 0 likes, por lo que no hay evidencia externa de validación en producción.
- La cache KV agregada publicada depende de la configuración indicada (KV en Q8_0); en BF16 el coste por token casi se duplica (28,00 KiB/token).
- El límite nativo de contexto por petición es 128K: las cifras de 1,23M-1,33M corresponden a capacidad agregada entre peticiones concurrentes, no a un contexto único.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Colección SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/gemma-4-e2b-it-6b3587717678261a3dde73cd
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Imágenes del repositorio: https://huggingface.co/superbolt-labs/gemma-4-E2B-it-GGUF/resolve/main/assets/overview_dark.png, https://huggingface.co/superbolt-labs/gemma-4-E2B-it-GGUF/resolve/main/assets/quality_frontier_dark.png, https://huggingface.co/superbolt-labs/gemma-4-E2B-it-GGUF/resolve/main/assets/domain_kld_profile_dark.png
- Ficheros auxiliares: `gemma-4-E2B-it-mmproj-BF16.gguf`, `model.imatrix.gguf`, `gguf_5domain_kld.json`, `SHA256SUMS.txt` (en el mismo repositorio)
