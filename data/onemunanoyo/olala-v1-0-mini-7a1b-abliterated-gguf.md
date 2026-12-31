# onemunanoyo/Olala-v1.0-mini-7A1B-Abliterated-GGUF

## Resumen

Olala-v1.0-mini-7A1B-Abliterated-GGUF es una coleccion de cuantizaciones GGUF de una version "abliterated" (con ciertas componentes de rechazo eliminadas mediante edicion de pesos) del modelo OVHaiLLM/Olala-v1.0-mini-7A1B, un modelo de razonamiento con arquitectura hibrida que combina capas Mamba y mezcla de expertos (MoE). Lo publica el usuario onemunanoyo en Hugging Face, con fecha de creacion en noviembre de 2026 y actualizacion en diciembre de 2026.

El modelo base esta etiquetado como MoE y orientado a razonamiento, con aproximadamente 6.775 millones de parametros de pesos completos segun los metadatos del Hub. La version abliterated modifica tensores de pesos concretos (sin fine-tuning ni merge documentado) para reducir los comportamientos de rechazo, manteniendo la licencia Apache-2.0. El repositorio ofrece cuatro variantes GGUF: BF16 (13,59 GB), Q8_0 (7,28 GB), Q6_K (6,31 GB) y Q4_K_M (5,69 GB).

Su relevancia practica reside en que requiere un fork especifico de llama.cpp mantenido por OVHai-LLM, ya que las implementaciones estandar (llama.cpp upstream, Ollama y LM Studio) todavia no soportan la arquitectura `olala`. Ademas, al tratarse de un modelo de razonamiento que genera cadenas de pensamiento internas antes de la respuesta, exige presupuestos de `max_tokens` elevados: con `max_tokens=3800` el autor reporta que 3 de 10 prompts agotan el limite dentro de bucles de razonamiento sin respuesta final, mejorando de 4/10 a 7/10 respecto a `max_tokens=2048`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba + mezcla de expertos (MoE), arquitectura `olala` |
| Parametros totales | 6.775.272.608 (aproximadamente 6,78 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como una arquitectura hibrida que integra Mamba y mezcla de expertos (MoE), con etiquetas de razonamiento y conversacional. Los metadatos del Hub indican un total de 6.775.272.608 parametros en pesos completos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion en el modelo base.

La version abliterated se obtiene mediante edicion directa de pesos (weight edit): la model card indica que las capas, tensores y pesos concretos editados no estan registrados en la model card fuente, y que no consta fine-tuning ni merge. No se aportan detalles adicionales sobre la innovacion tecnica de la arquitectura `olala` ni sobre mecanismos como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto de tipo conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento: el modelo escribe su cadena de pensamiento antes de la respuesta final; la model card menciona "etiquetas think" y expone un parametro `reasoning_effort` con valores `disabled`, `low`, `medium` (por defecto) y `high`.
- Modo de razonamiento configurable mediante `reasoning_effort`.
- Edicion de pesos orientada a reducir rechazos (abliteration), sin fine-tuning documentado.
- Sampling recomentado en la model card: `temperature=0.8`, `top_p=0.9`, `top_k=40`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo de razonamiento interno sugiere capacidad de pasos intermedios, pero no se documenta.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Despliegue local de un modelo de razonamiento en equipos con GPU de consumo: con las variantes Q4_K_M (5,69 GB) y Q6_K (6,31 GB) del repositorio, es viable ejecutar el modelo en tarjetas como RTX 4090 o RTX 4080 usando el fork de llama.cpp de OVHai-LLM, siempre que se acepte la dependencia no estandar del runtime.
- Generacion de respuestas conversacionales con razonamiento interno: la model card describe un modelo conversacional que escribe su pensamiento antes de responder, lo que lo hace adecuado para tareas donde se quiere trazabilidad del razonamiento (siempre que se configure `max_tokens` suficientemente alto para evitar bucles).
- Evaluacion academica de tecnicas de abliteration: el repositorio permite comparar variantes cuantizadas de un modelo con la componente de rechazo editada frente al modelo base OVHaiLLM/Olala-v1.0-mini-7A1B, usando los checksums SHA-256 y el manifiesto de artefactos incluidos.
- Pruebas de investigacion sobre modelos MoE hibridos Mamba: los pesos GGUF y el tag `hybrid`/`moe` permiten experimentar con arquitecturas que combinan state space models y mezcla de expertos, un area de investigacion activa en modelos de contexto largo.
- Integracion en pipelines de inferencia experimentales con llama.cpp modificado: para equipos que ya mantienen un fork propio de llama.cpp (como el de OVHai-LLM), esta cuantizacion ofrece pesos listos para usar en formatos BF16 hasta Q4_K_M, facilitando pruebas de rendimiento y calidad por cuantizacion.
- Ajuste de presupuestos de inferencia para modelos con cadena de pensamiento: el autor documenta la relacion entre `max_tokens` y la tasa de finalizacion (4/10 con 2048 frente a 7/10 con 3800), lo que sirve como caso practico de dimensionado de parametros de generacion en modelos de razonamiento.
- Experimentacion con niveles de esfuerzo de razonamiento: el parametro `reasoning_effort` permite comparar latencia y calidad entre `disabled`, `low`, `medium` y `high`, util para decidir configuraciones de produccion segun el presupuesto de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a una tabla de evaluacion externa (`EVALUATION.md`) que no forma parte de la informacion proporcionada. El unico dato cuantitativo de rendimiento disponible es el ya citado: sobre un conjunto medido de 10 prompts, 3 agotan el limite de `max_tokens=3800` dentro de bucles de razonamiento sin llegar a respuesta final, y ampliar `max_tokens` de 2048 a 3800 mejora la finalizacion de 4/10 a 7/10.

## Requisitos de hardware

- VRAM estimada para inferencia (no es lo mismo que el tamano del archivo; la model card advierte que los tamanos en GB no equivalen a requisitos de RAM o VRAM):
  - BF16: archivo de 13,59 GB; requiere aproximadamente 14-16 GB de VRAM o mas, segun overhead de contexto y runtime.
  - Q8_0: archivo de 7,28 GB; requiere aproximadamente 8-10 GB de VRAM.
  - Q6_K: archivo de 6,31 GB; requiere aproximadamente 7-9 GB de VRAM.
  - Q4_K_M: archivo de 5,69 GB; requiere aproximadamente 6-8 GB de VRAM.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion disponible. Por tamano de archivo, las variantes Q4_K_M y Q6_K encajan en GPU de consumo como RTX 4090 (24 GB) y RTX 4080; la BF16 encaja en A100 (40/80 GB) y H100 (80 GB).
- Cabe en GPU de consumo: si, con las cuantizaciones Q4_K_M, Q6_K y previsiblemente Q8_0 en tarjetas de 12 GB o mas.
- Opciones de despliegue: la model card indica que se requiere el fork de llama.cpp de OVHai-LLM; llama.cpp upstream, Ollama y LM Studio no pueden cargar todavia la arquitectura `olala`.
- Latencia y throughput: no disponible.
- Nota de configuracion: presupuesto de `max_tokens` alto (el autor uso 3800 en sus mediciones) y sampling `temperature=0.8`, `top_p=0.9`, `top_k=40`.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Olala-v1.0-mini-7A1B-Abliterated-GGUF (este) | 6.775 millones | GGUF (BF16, Q8_0, Q6_K, Q4_K_M) | Apache-2.0 | Fork llama.cpp de OVHai-LLM | Arquitectura hibrida Mamba + MoE, abliterated |
| OVHaiLLM/Olala-v1.0-mini-7A1B | no disponible | no disponible | no disponible (el derivado es Apache-2.0) | no disponible | Modelo base original, no abliterated |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se identifican en la informacion proporcionada modelos comparables de arquitectura Mamba + MoE con abliteration |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (MoE hibrido Mamba con abliteration y cuantizacion GGUF) para realizar una comparativa detallada. La unica comparacion directa posible es con el modelo base OVHaiLLM/Olala-v1.0-mini-7A1B, del que este repositorio es una cuantizacion abliterated.

## Limitaciones y advertencias

- Compatibilidad de runtime restrictiva: solo puede cargarse con el fork de llama.cpp de OVHai-LLM; llama.cpp upstream, Ollama y LM Studio no soportan la arquitectura `olala` a fecha de la model card.
- Bucles de razonamiento: 3 de cada 10 prompts medidos agotaron `max_tokens=3800` dentro de bucles de razonamiento sin respuesta final, lo que obliga a dimensionar `max_tokens` con holgura y monitorizar la finalizacion.
- La abliteration consiste en una edicion no documentada de tensores (capas, tensores y pesos editados no registrados); no hay fine-tuning ni merge que respalde el comportamiento resultante, por lo que la degradacion de capacidades tras la edicion es una incognita.
- No se dispone de datos de sesgos, idiomas soportados ni evaluaciones de robustez o alucinacion.
- La edicion de pesos para reducir rechazos puede incrementar el riesgo de generar contenido que el modelo base filtraria; quien la despliegue deberia aplicar sus propias salvaguardas y politicas de contenido.
- Licencia Apache-2.0: permite uso comercial, pero obliga a conservar el fichero `NOTICE` upstream al redistribuir el modelo o derivados.
- La model card advierte que los tamanos en GB son decimales y no representan requisitos de RAM o VRAM.
- No constan datos de contexto maximo, rendimiento ni calidad frente al modelo base, lo que limita la evaluacion antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Olala-v1.0-mini-7A1B-Abliterated-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Variante BF16: https://huggingface.co/onemunanoyo/Olala-v1.0-mini-7A1B-Abliterated-GGUF/blob/main/Olala-v1.0-mini-7A1B-Abliterated-bf16.gguf
- Variante Q8_0: https://huggingface.co/onemunanoyo/Olala-v1.0-mini-7A1B-Abliterated-GGUF/blob/main/Olala-v1.0-mini-7A1B-Abliterated-q8_0.gguf
- Variante Q6_K: https://huggingface.co/onemunanoyo/Olala-v1.0-mini-7A1B-Abliterated-GGUF/blob/main/Olala-v1.0-mini-7A1B-Abliterated-q6_k.gguf
- Variante Q4_K_M: https://huggingface.co/onemunanoyo/Olala-v1.0-mini-7A1B-Abliterated-GGUF/blob/main/Olala-v1.0-mini-7A1B-Abliterated-q4_k_m.gguf
- Checksums SHA-256: https://huggingface.co/onemunanoyo/Olala-v1.0-mini-7A1B-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto de artefactos: https://huggingface.co/onemunanoyo/Olala-v1.0-mini-7A1B-Abliterated-GGUF/blob/main/MANIFEST.json
- Ejemplos de uso (USAGE.md): https://huggingface.co/onemunanoyo/Olala-v1.0-mini-7A1B-Abliterated-GGUF/blob/main/USAGE.md
- Evaluacion (EVALUATION.md): https://huggingface.co/onemunanoyo/Olala-v1.0-mini-7A1B-Abliterated-GGUF/blob/main/EVALUATION.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor (Ko-fi): https://ko-fi.com/onemunanoyo
