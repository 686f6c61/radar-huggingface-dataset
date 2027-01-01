# oreriano/qwen3.5-9b-agent-rsi-round3

## Resumen

Qwen3.5-9B Agent RSI Round 3 (Model C) es un checkpoint experimental de 9.409.813.744 parámetros publicado por el usuario oreriano, derivado de Qwen3.5-9B y obtenido mediante ajuste fino supervisado con LoRA sobre el modelo B de la ronda anterior. Forma parte de un ciclo de "recursive self-improvement" orientado a tareas de resolución automática de incidencias en repositorios (SWE-bench Verified), donde el modelo se empareja con un harness de agente denominado Pi Harness H3, distribuido en un repositorio separado.

El checkpoint es un merge en BF16 del adaptador LoRA entrenado en la ronda 3, con 760 tensores repartidos en seis shards (18,82 GB). El pipeline declarado en el Hub es image-text-to-text y la arquitectura base es Qwen3.5, con una ventana de contexto operativa de hasta 131.072 tokens según la documentación de servicio incluida. Su relevancia radica en que documenta de forma trazable (checksums, manifiestos, procedencia) un proceso iterativo de adaptación sobre SWE-bench Verified, con separación explícita entre las 400 tareas de evolución y las 100 tareas reservadas.

Se distribuye bajo licencia Apache 2.0, con el harness Pi bajo licencia MIT. El modelo está marcado como experimental-checkpoint y el propio autor declara que no emite ninguna afirmación sobre el rendimiento en el conjunto held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (familia qwen3_5, pipeline image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens (requiere memoria de GPU sustancial) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (checkpoint publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (harness Pi: MIT) |
| Formato de pesos | safetensors (6 shards, 18,82 GB, 760 tensores) |

## Arquitectura y entrenamiento

El modelo es un checkpoint fusionado en BF16 derivado del modelo B de la ronda 2 (oreriano/qwen3.5-9b-agent-rsi-round2). La ronda 3 utilizó 500 ejemplos de entrenamiento de "final-assistant" extraídos de 238 tareas del split de evolución de SWE-bench Verified (400 tareas), compuestos por 485 ejemplos de estudiante y 15 ejemplos de profesor. La pérdida se promedió sobre los tokens supervisados por ejemplo y después se balanceó entre fuentes dentro de cada tarea y entre tareas dentro de cada actualización.

El ajuste consistió en dos épocas de SFT con LoRA (120 pasos, rango 4, alpha 8, tasa de aprendizaje 0,0001), cuyo adaptador final se fusionó en el checkpoint C. Se hereda de rondas anteriores la omisión de 15 tensores auxiliares de multi-token prediction. Las 100 tareas held-out quedaron excluidas de las actualizaciones. El modelo se empareja con el harness Pi H3, con checksums y versiones documentados en el fichero agent.json del repositorio.

## Capacidades

- Generación de texto conversacional en el pipeline image-text-to-text declarado.
- Resolución de tareas de ingeniería de software sobre repositorios, orientada específicamente a SWE-bench Verified mediante el harness Pi H3.
- Razonamiento multi-paso dentro de un bucle de agente (el modelo se ejecuta bajo un harness que orquesta iteraciones).
- Capacidad multimodal de entrada texto-imagen según la etiqueta del pipeline (image-text-to-text); no se detallan más prestaciones de visión en la información disponible.
- Ajuste específico para el rol de "final-assistant" en trayectorias de agente.
- No se documenta en la información proporcionada soporte explícito de tool calling, function calling ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Resolución automática de incidencias en repositorios: el modelo, junto con el harness Pi H3, recibe una descripción de bug y un repositorio y produce un parche candidato; está específicamente entrenado sobre trayectorias de SWE-bench Verified.
- Integración en pipelines de evaluación de agentes: sirve como checkpoint de referencia para reproducir la ronda 3 del ciclo RSI, con checksums verificables mediante files.sha256.
- Investigación sobre ajuste fino iterativo: permite estudiar cómo evoluciona el rendimiento entre rondas (M0, A, B, C) manteniendo el mismo harness y conjunto de tareas.
- Servicio local de generación de texto en GPU: el repositorio incluye serve_model.sh con un stack de referencia SGLang 0.5.9, PyTorch 2.9.1 y CUDA 12.8.
- Pruebas de contexto largo: con ventana de hasta 131.072 tokens, es adecuado para experimentos que requieran arrastrar grandes cantidades de código o documentación en el prompt.
- Reproducción histórica: la release combinada original sigue disponible para reproducir resultados anteriores con pesos y tokenizador idénticos.
- Experimentación con modelos multimodales de entrada texto-imagen: el pipeline declarado permite probar tareas de descripción o razonamiento sobre imágenes, aunque no hay evaluación publicada al respecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la evaluación sobre las 400 tareas de evolución seguía en curso en el momento de preparar la release y que no se emite ninguna afirmación sobre el rendimiento en las 100 tareas held-out.

## Requisitos de hardware

- VRAM estimada: el checkpoint en BF16 ocupa 18,82 GB, por lo que la inferencia en precisión completa requiere al menos ~20 GB de VRAM más overhead de activaciones y KV-cache.
- Contexto de 131.072 tokens: la documentación advierte de que exige "memoria de GPU sustancial"; el coste de KV-cache crece linealmente con la longitud.
- GPU recomendadas: no se especifican modelos concretos; el stack de referencia (SGLang 0.5.9, CUDA 12.8) apunta a GPUs de数据中心 con al menos 24-40 GB, como A100 40 GB, A100 80 GB, H100 o L40S.
- Consumer GPU: no cabe en GPUs de 16 GB en BF16; cabría en RTX 4090 (24 GB) en BF16 con contexto corto, o en GPUs menores si se cuantiza, aunque no se publican cuantizaciones.
- Opciones de despliegue: SGLang (stack de referencia), Transformers con Accelerate (modo CPU offline probado con PyTorch 2.8.0, Transformers 5.9.0 y Accelerate 1.13.0), y el script run_model.py incluido en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oreriano/qwen3.5-9b-agent-rsi-round3 (Model C) | 9.409.813.744 | 131.072 | SFT LoRA sobre SWE-bench Verified, round 3 | Apache 2.0 | Hugging Face |
| oreriano/qwen3.5-9b-agent-rsi-round2 (Model B) | No disponible | Segun base Qwen3.5-9B | Round 2, base del ajuste de C | Apache 2.0 | Hugging Face |
| oreriano/qwen3.5-9b-agent-rsi-round1 (Model A) | No disponible | Segun base Qwen3.5-9B | Round 1 | Apache 2.0 | Hugging Face |
| oreriano/qwen3.5-9b-agent-rsi-round0 (M0) | No disponible | Segun base Qwen3.5-9B | Round 0, checkpoint inicial | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada. Como referencia de la familia, el modelo base es Qwen3.5-9B, pero no se han proporcionado sus especificaciones detalladas.

## Limitaciones y advertencias

- Checkpoint experimental: la etiqueta experimental-checkpoint indica que no es un modelo de producción estable.
- Rendimiento no verificado: no hay resultados publicados sobre las 100 tareas held-out; el autor declara explícitamente no emitir afirmaciones al respecto.
- Sesgos conocidos: no disponibles; al estar ajustado sobre SWE-bench Verified, el comportamiento puede sesgarse hacia el formato y dominio de esa tarea.
- Riesgo de alucinación: presente como en cualquier modelo de 9B; el ajuste sobre QA de código no elimina la generación de parches plausibles pero incorrectos.
- Limitación de idioma: no se especifican idiomas soportados; el entrenamiento se realizó sobre tareas de SWE-bench en inglés.
- Restricción de licencia: Apache 2.0 permite uso comercial; el harness Pi es MIT y las dependencias mantienen sus licencias respectivas, que deben revisarse.
- Dependencia del harness: el rendimiento efectivo depende de la versión exacta de Pi H3 (revisión 31ff986e...) y de su fichero agent.json; usar el modelo sin el harness no reproduce los resultados.
- Tensores omitidos: faltan 15 tensores auxiliares de multi-token prediction, lo que puede afectar a funcionalidades específicas de decodificación especulativa si se intentan activar.
- Contexto largo: 131.072 tokens requiere memoria de GPU elevada; no se documentan cuantizaciones para paliar el coste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round3
- Release combinada original (histórica): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round3/tree/c6098843ed6449a2a063d4226454c0a749ace5fd
- Modelo base (round 2, Model B): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round2
- Modelo round 1 (Model A): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round1/tree/model-round1
- Modelo round 0 (M0): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round0/tree/model-round0
- Harness Pi H3 (guía): https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/swe-bench-verified/round-3/README.md
- Harness Pi H3 (ficheros): https://huggingface.co/oreriano/agent-rsi-harnesses/tree/main/swe-bench-verified/round-3
- Manifiesto del harness: https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/swe-bench-verified/round-3/harness/harness_manifest.json
- Extensión Pi H3.mjs: https://huggingface.co/oreriano/agent-rsi-harnesses/resolve/main/swe-bench-verified/round-3/harness/H3.mjs
