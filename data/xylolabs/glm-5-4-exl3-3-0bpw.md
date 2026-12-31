# Xylolabs/GLM-5.4-EXL3-3.0bpw

## Resumen

GLM-5.4-EXL3-3.0bpw es una cuantización de solo texto en formato EXL3 a 3,0 bits por peso (bpw) del modelo GLM-5.4-BF16 de Z.ai, publicada por Xylolabs. El modelo base es el primer modelo insignia de Z.ai construido sobre la arquitectura Loop Transformer, con 144.173.038.594 parámetros totales según los metadatos del Hub, y está orientado a generación de texto, razonamiento y tareas de programación agéntica.

La cuantización reduce el peso del modelo a 288,4 GB (frente a los cientos de gigabytes del BF16 original) con una divergencia KL frente a BF16 de 0,0327 en respuestas A y 0,0654 en WikiText-2, según las mediciones del autor en GPUs NVIDIA H200. Según la model card, esta divergencia es entre un 38 y un 59 % inferior a la de otro archivo público de 3,05 bpw (294,8 GB) en los cuatro textos de prueba.

Es relevante ahora porque permite ejecutar un modelo de la clase de 144 mil millones de parámetros en tres GPUs H200 (306 GB de memoria, 18 tokens por segundo) mediante ExLlamaV3 y TabbyAPI, con una API compatible con OpenAI. La model card advierte de que la versión liberada de ExLlamaV3 todavía no puede cargar GLM-5.4 y que es necesaria una rama específica del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Loop Transformer (arquitectura con bucles; el modelo base se describe como GLM de tipo MoE con etiqueta `looped-model`) |
| Parámetros totales | 144.173.038.594 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible como máximo oficial; el quickstart arranca TabbyAPI con `--max-seq-len 32768` y `--cache-size 32768` |
| Tipos de cuantización | EXL3 a 3,0 bpw (3 bits por peso); el repositorio incluye además variantes del autor a 2,25 bpw en EXL3 y cuantizaciones GGUF IQ2_S e IQ3_S del mismo modelo base |
| Idiomas soportados | inglés y chino (`en`, `zh`) |
| Licencia | `other`, con nombre de licencia `glm-5.4` (GLM-5.4 License, igual que el original) |
| Formato de pesos | safetensors en formato EXL3, para la librería `exllamav3` (no compatible con el ExLlamaV3 estándar) |

## Arquitectura y entrenamiento

El modelo base GLM-5.4 se presenta en su model card como el primer modelo insignia de Z.ai construido sobre la arquitectura Loop Transformer, con niveles de inteligencia comparables, según Z.ai, a modelos de 2 a 3 billones de parámetros. Los metadatos y etiquetas del repositorio lo clasifican como `glm_loop`, `moe` y `looped-model`, por lo que combina una estructura de mezcla de expertos con iteración en bucle sobre capas. No se ha publicado en la información disponible el número de parámetros activos, el número de expertos ni el detalle de los bucles.

La model card del modelo base menciona un informe técnico titulado "GLM-5: from Vibe Coding to Agentic Engineering" (arXiv:2602.15763) y un blog de Z.ai, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Sí se indica que GLM-5.4 marca el inicio de la "Generalized Coding", con el código como base para resolver un rango más amplio de tareas, y que soporta un modo de razonamiento configurable mediante `reasoning_effort` (valor `low` para respuestas de pensamiento más cortas). La cuantización EXL3 3.0bpw de Xylolabs reemplazó todos sus pesos el 26 de diciembre de 2026, con una reducción de KL de entre el 23 y el 51 % en respuestas, WikiText-2 y conjunto retenido.

## Capacidades

- Generación de texto conversacional y de razonamiento en inglés y chino.
- Modo de razonamiento con esfuerzo configurable (`reasoning_effort: low` para pensamiento más breve), según el quickstart de la model card.
- Orientación a programación y a "Generalized Coding" como fundamento de tareas más amplias, según la model card del modelo base.
- Servicio mediante API compatible con OpenAI en el puerto 5000 de TabbyAPI, con clave de API impresa al arrancar.
- Compatibilidad con agentes de programación: la model card incluye una instrucción para que un agente de código despliegue el modelo.
- Inferencia en ExLlamaV3 con caché de contexto configurable (32 768 tokens en el ejemplo de arranque).
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni razonamiento multi-paso con herramientas.

## Casos de uso

- Despliegue local de un modelo de gran escala en infraestructura propia: en tres H200 con 306 GB de memoria y ExLlamaV3 más TabbyAPI, con 18 tokens por segundo medidos por el autor; adecuado para equipos que necesitan un modelo de clase 144B sin depender de una API externa.
- Asistencia a la programación en entornos controlados: la orientación a "Generalized Coding" y el formato de pesos ExLlamaV3 permiten integrarlo como backend compatible con OpenAI en herramientas internas de desarrollo.
- Generación de texto y razonamiento bilingüe inglés-chino: los únicos idiomas declarados, útil para equipos con documentación o clientes en ambos idiomas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL y acuerdo top-1 frente a BF16, lo que permite decidir entre la variante de 288,4 GB y la de 212,7 GB (2,25 bpw) según el presupuesto de memoria.
- Investigación sobre arquitecturas con bucles (Loop Transformer): el modelo base está asociado a un informe técnico, y esta cuantización facilita experimentar con una versión reducida en memoria.
- Flujos con agentes de código: la model card proporciona un prompt para que un agente instale y arranque el modelo en TabbyAPI, útil para automatizar el aprovisionamiento de servidores de inferencia.
- Reducción del coste de inferencia en producción: la cuantización a 3,0 bpw reduce el tamaño frente al BF16 manteniendo, según el autor, un acuerdo top-1 del 95,6 % con el modelo original.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización (divergencia KL frente a BF16 y acuerdo top-1), medidas en GPUs NVIDIA H200. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantización | Tamaño | KL respuestas A | KL respuestas B | KL WikiText-2 | KL conjunto retenido | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs IQ3_S (GGUF) | 331,1 GB | 0,0298 | 0,0274 | 0,0575 | 0,0508 | 95,4 % |
| Xylolabs EXL3 3.0 bpw (este repo) | 288,4 GB | 0,0327 | 0,0313 | 0,0654 | 0,0560 | 95,6 % |
| Xylolabs IQ2_S (GGUF) | 232,9 GB | 0,1049 | 0,0893 | 0,2284 | 0,1398 | 91,8 % |
| Xylolabs EXL3 2.25 bpw | 212,7 GB | 0,0846 | 0,0666 | 0,1943 | 0,1295 | 92,5 % |

Rendimiento de inferencia declarado: 18 tokens por segundo en tres H200, con 306 GB de memoria ocupada. En el registro de cambios se indica que, en chat, la versión actual da 0,3209 frente a 0,3034 de la anterior, dentro del intervalo.

## Requisitos de hardware

- VRAM estimada: 306 GB en GPUs para el arranque documentado (pesos de 288,4 GB más caché de contexto de 32 768 tokens).
- Configuración de referencia: tres NVIDIA H200, con 18 tokens por segundo según el autor.
- No cabe en GPUs de consumo: el repositorio ocupa 288,5 GB y la model card solo documenta GPUs NVIDIA de centro de datos.
- Alternativa más ligera del mismo autor: EXL3 2.25 bpw con 212,7 GB, o GGUF IQ2_S con 232,9 GB e IQ3_S con 331,1 GB.
- Opciones de despliegue documentadas: ExLlamaV3 (rama `glm-5.4` de Xylolabs, commit 497da54f675b6aba4a3a30a0d455cef43dab3c9c) y TabbyAPI (commit e0a192d8), con API compatible con OpenAI en el puerto 5000.
- El modelo base GLM-5.4 cuenta con recetas para SGLang, vLLM, TokenSpeed y Transformers, pero esas rutas son para el modelo original, no para estos pesos EXL3.
- Requisitos de software del quickstart: git, Python 3.10 a 3.14 y GPUs NVIDIA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-EXL3-3.0bpw (este) | 144,17 B totales | 32 768 en el ejemplo de arranque | KL 0,0327 (respuestas A); top-1 95,6 % | glm-5.4 (`other`) | Hugging Face, 496 descargas, 1 like |
| GLM-5.4-EXL3-2.25bpw | mismo modelo base | no disponible | KL 0,0846; top-1 92,5 % | glm-5.4 (`other`) | Hugging Face, 212,7 GB |
| GLM-5.4-GGUF (IQ2_S e IQ3_S) | mismo modelo base | no disponible | KL 0,1049 (IQ2_S) y 0,0298 (IQ3_S) | glm-5.4 (`other`) | Hugging Face, 232,9 GB y 331,1 GB |
| Otro archivo público de 3,05 bpw | no disponible | no disponible | KL entre un 38 y un 59 % superior según el autor | no disponible | público, 294,8 GB |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- Solo texto: la model card lo describe explícitamente como pesos de solo texto.
- Solo inglés y chino: no se declaran otros idiomas.
- Compatibilidad restringida: la versión liberada de ExLlamaV3 no carga GLM-5.4; es obligatoria la rama `glm-5.4` del repositorio de Xylolabs.
- Requisito de hardware muy alto: 306 GB de memoria en GPUs y tres H200 para el rendimiento documentado.
- Licencia `other` con nombre `glm-5.4`: hay que revisar el archivo LICENSE y el NOTICE antes de cualquier uso comercial.
- Pesos reemplazados el 26 de diciembre de 2026: las descargas anteriores deben repetirse; la métrica de chat empeoró ligeramente (0,3209 frente a 0,3034), aunque dentro del intervalo declarado.
- Riesgo de alucinación: no se documenta ninguna evaluación de tareas ni de fiabilidad factual en la información disponible.
- Sesgos conocidos: no disponible.
- Los benchmarks publicados miden fidelidad de cuantización frente a BF16, no capacidad del modelo en tareas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-3.0bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Variante EXL3 2.25 bpw: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-2.25bpw
- Variante GGUF: https://huggingface.co/Xylolabs/GLM-5.4-GGUF
- Guía de despliegue: https://modelzoo.xylolabs.com/m/glm-5.4-exl3-3.0bpw/
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Rama de Xylolabs para GLM-5.4: https://github.com/XylolabsInc/exllamav3/tree/glm-5.4
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de GLM-5.4: https://z.ai/blog/glm-5.4
- Informe técnico (arXiv:2602.15763): https://arxiv.org/abs/2602.15763
- API de Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- SGLang (receta): https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- vLLM (recetas): https://recipes.vllm.ai/zai-org/GLM-5.4
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Transformers (documentación GLM loop): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
