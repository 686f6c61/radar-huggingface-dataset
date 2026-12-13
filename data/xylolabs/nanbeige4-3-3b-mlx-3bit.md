# Xylolabs/Nanbeige4.3-3B-MLX-3bit

## Resumen

Nanbeige4.3-3B-MLX-3bit es una compilacion cuantizada a 3 bits del modelo Nanbeige/Nanbeige4.3-3B, publicada por Xylolabs para su uso con la libreria MLX (Apple Silicon y backend CUDA de MLX). No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint original de Nanbeige a formato MLX con cuantizacion mixta 3-bit/4-bit, orientada a reducir el peso en disco y en memoria a unos 2,36 GB manteniendo una fidelidad razonable respecto al modelo en BF16.

El modelo base Nanbeige4.3-3B es un transformer de aproximadamente 3.000 millones de parametros con una innovacion estructural: 22 capas fisicas que se ejecutan en 2 loops (num_loops=2), de modo que el numero de parametros totales del checkpoint asciende a 4.169.800.704. La model card del autor de la cuantizacion no detalla la composicion del dataset de entrenamiento ni el contexto maximo del modelo base; esos datos deben consultarse en la model card upstream.

La relevancia de esta ficha es practica: es una de las pocas builds MLX de 3 bits con una evaluacion de degradacion publicada (KL respecto a BF16, acuerdo top-1 y una prueba de respuestas greedy de 40 items), lo que permite decidir con datos si la perdida de calidad es aceptable para despliegue en equipos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 22 capas fisicas ejecutadas en 2 loops (num_loops=2), pesos en formato MLX |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Mixta: 3-bit group-64 y 4-bit group-64 en proyecciones del decoder; embed_tokens 4-bit group-128; lm_head 8-bit group-128 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), un unico model.safetensors de 2.355.158.232 bytes |
| Tamano del repo | 2,4 GB |
| Revision upstream | 2840e39d4ab7 (Nanbeige/Nanbeige4.3-3B) |
| Libreria | mlx / mlx-lm |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea un transformer de 22 capas fisicas con un esquema de 2 loops: las capas se reutilizan dos veces, lo que explica que un modelo nominal de 3B presente 4,17 mil millones de parametros en el checkpoint. La cuantizacion de Xylolabs cubre las 154 proyecciones del decoder con calibracion de 2 loops con acumulacion Full-Hessian conjunta (H = X_0^T X_0 + X_1^T X_1), usando 128 x 1024 tokens de calibracion limpios y 262.144 impactos por capa. Sobre esa base se aplica Full-Hessian Block-OBS, GPTQ intra-bloque y reajuste de escalas y sesgos.

El reparto de bits es sensible a la sensibilidad de cada proyeccion: las 89 proyecciones mas sensibles se mantienen en 4-bit group-64, las 65 restantes bajan a 3-bit group-64, embed_tokens queda en 4-bit group-128 y lm_head en 8-bit group-128. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; esos datos no aparecen en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y la model card incluye una plantilla de chat (apply_chat_template) con roles user y assistant.
- Razonamiento y respuesta a preguntas: la evaluacion de 40 items (33 mas 7) mide respuestas greedy correctas, lo que indica capacidad de resolver preguntas factuales simples.
- Conversacion multi-turno: soportada a traves de la plantilla de chat del tokenizer.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados en la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Ejecucion en MLX: compatible con mlx-lm, incluyendo el backend CUDA de MLX segun la metodologia de evaluacion del autor.

## Casos de uso

- Prototipado local en Apple Silicon: cargar el modelo con mlx_lm.load y ejecutar generacion en un Mac con memoria unificada, ya que los 2,36 GB de pesos permiten mantener el modelo residente junto con el resto del sistema.
- Asistente conversacional ligero en el dispositivo: usar la plantilla de chat para conversaciones multi-turno de dominio acotado donde la latencia y el consumo de memoria importan mas que la precision absoluta.
- Clasificacion y etiquetado de texto a pequena escala: aprovechar la generacion condicionada por prompt para tareas de extraccion o categorizacion en lotes, con la ventaja de que el modelo cabe en un unico fichero de 2,4 GB.
- Generacion de texto en entornos con GPU de consumo: la build esta pensada para MLX, por lo que encaja en flujos de trabajo con memoria limitada; conviene validar la calidad con la tabla de KL antes de usarla en produccion.
- Pruebas A/B de cuantizacion: comparar esta build de 3 bits con las de 4, 6 y 8 bits del mismo autor (mismas familias de ficheros) para elegir el punto de equilibrio tamano/calidad en un pipeline concreto.
- Educacion e investigacion: estudiar el efecto de la cuantizacion mixta 3-bit/4-bit con calibracion Full-Hessian sobre un modelo con reutilizacion de capas (num_loops=2), usando los CSV y graficas de precision publicados.
- Despliegue embebido o edge: el tamano de 2,36 GB y el formato safetensors unico facilitan el empaquetado en imagenes de contenedor o distribuciones de aplicaciones de escritorio.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la build de 3 bits con las de 4, 6 y 8 bits del mismo modelo, medidas en una NVIDIA H200 con el backend CUDA de MLX (mlx 0.32.5, mlx-lm 0.32.3.dev8) frente a la referencia MLX BF16. La tabla recoge KL y acuerdo top-1 sobre tres textos (WikiText-2, Chat, Held-out) en posiciones 256..510, y respuestas greedy correctas sobre 40 items (33+7).

| Build | Tamano | KL WikiText-2 | top-1 | KL Chat | top-1 | KL Held-out | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07% | 0,002017 | 97,74% | 0,006929 | 97,12% | 0,005864 | 25/33 + 6/7 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32% | 0,012319 | 96,18% | 0,030699 | 93,68% | 0,023394 | 24/33 + 5/7 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17% | 0,106447 | 87,32% | 0,204412 | 82,04% | 0,162959 | 26/33 + 6/7 |
| MLX 3-bit | 2,36 GB | 0,299767 | 78,58% | 0,166858 | 83,90% | 0,289334 | 78,40% | 0,251986 | 24/33 + 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones del autor son relativas al propio modelo en BF16, no comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 2,36 GB; con overhead de activaciones y cache KV conviene reservar entre 3 y 4 GB de memoria unificada o VRAM.
- GPU recomendadas: la build esta pensada para MLX, por lo que el objetivo principal son chips Apple (M1/M2/M3/M4 con memoria unificada). El autor midio en una NVIDIA H200 (141 GB) usando el backend CUDA de MLX, pero no es el escenario tipico.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada; en GPU NVIDIA de consumo solo a traves del backend CUDA de MLX, con soporte menos maduro que en Apple Silicon.
- Opciones de despliegue: mlx-lm (libreria declarada). No se han publicado builds para vLLM, llama.cpp, Ollama ni TGI de esta cuantizacion concreta; el autor ofrece una build GGUF separada para otros runners.
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-3bit (esta ficha) | 4,17 B (checkpoint) | no disponible | 3-bit/4-bit mixta MLX | apache-2.0 | Hugging Face, MLX |
| Nanbeige4.3-3B-MLX-4bit (mismo autor) | 4,17 B | no disponible | 4-bit MLX | apache-2.0 | Hugging Face, MLX |
| Nanbeige4.3-3B-MLX-8bit (mismo autor) | 4,17 B | no disponible | 8-bit MLX | apache-2.0 | Hugging Face, MLX |
| Nanbeige/Nanbeige4.3-3B (upstream) | 4,17 B | no disponible | BF16 | apache-2.0 | Hugging Face |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada. Frente a las builds del mismo autor, la de 3 bits ocupa un 5% menos que la de 4 bits (2,36 frente a 2,49 GB) a costa de un KL medio 1,5 veces mayor (0,252 frente a 0,163) y un top-1 medio claramente inferior (alrededor del 80% frente al 84,5%). La de 8 bits, con 4,40 GB, mantiene un KL medio de 0,0059.

## Limitaciones y advertencias

- Degradacion medible: el KL medio de 0,252 y el acuerdo top-1 de en torno al 78-84% implican una divergencia apreciable respecto al modelo en BF16; no es adecuada para tareas que exijan alta fidelidad.
- La prueba de respuestas greedy (24/33 + 6/7) es un conjunto muy pequeno (40 items) y no permite extrapolar a rendimiento general.
- Las metricas se midieron en una H200 con backend CUDA de MLX, no en Apple Silicon; el comportamiento en Mac puede diferir.
- Idiomas no declarados: no hay garantia de calidad fuera del idioma o idiomas con los que se entreno el modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; la cuantizacion agresiva puede amplificarlo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del autor; el modelo base conserva su propia licencia upstream.
- Requiere trust_remote_code=True al cargar, lo que implica ejecutar codigo del repositorio; conviene revisar los ficheros antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validacion externa de la build.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-3bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Build GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Build NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Build MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Detalles de benchmarks: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-3bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-3bit/blob/main/accuracy-by-size.csv
- Manifiesto de checksums: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-3bit/blob/main/MANIFEST
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
