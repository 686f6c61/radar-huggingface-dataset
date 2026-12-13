# SmartWhatt/thai-spatial-4b-rl-combined

## Resumen

Thai spatial 4B RL combined es un ajuste fino supervisado y reforzado del modelo multimodal Qwen3.5-4B, desarrollado por el usuario SmartWhatt para la competicion White Circle Halo. No es un modelo de proposito general: responde exclusivamente a preguntas en tailandes sobre la posicion, direccion, tamano, orden y relaciones de "entre" de objetos presentes en una unica imagen. Su publicacion tiene como objetivo permitir a los organizadores de la competicion volver a medir el resultado declarado por el equipo.

El modelo parte de los pesos BF16 de Qwen3.5-4B (4.659.865.088 parametros) y aplica un delta LoRA de rango 32 y alpha 64 sobre la torre de texto, fusionado una sola vez en los pesos base. La torre de vision y el proyector multimodal no se entrenaron. El entrenamiento emplea GRPO offline nativo sobre imagenes (Halo 1.3.1), con 2.000 prompts y 8 completaciones por prompt generadas por la politica base, de las que se retuvieron 1.228 grupos no saturados.

La relevancia del checkpoint es acotada pero medible: en el arnes emparejado de la competicion mejora la precision del modelo base de 0,44875 a 0,59625 (+0,1475), con 142 items discordantes a favor del checkpoint frente a 24 del base (McNemar chi-cuadrado 82,46, p aproximadamente 1,1e-19). Ademas eleva el cumplimiento de formato del 0,725 al 0,990 y el razonamiento en tailandes del 0,775 al 1,000. La licencia es Apache-2.0, pero el autor restringe explicitamente su uso como modelo general de razonamiento espacial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5): torre de vision + proyector + torre de texto; ajuste LoRA fusionado sobre la torre de texto |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa max_prompt_length de 8192 tokens y max_completion_length de 768) |
| Tipos de cuantizacion | no disponible (repo en BF16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) + delta LoRA en `adapter/`; tamano del repo 9,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B: una torre de vision con su proyector conectada a una torre de texto tipo transformer. El ajuste se aplica unicamente sobre la torre de texto mediante LoRA de rango 32, alpha 64 y dropout 0,0, con modulos objetivo en las proyecciones de atencion (q, k, v, o) y del MLP (gate, up, down) de todas las capas del language model. El delta se fusiona una vez en los pesos base BF16 (paso 1100 del entrenamiento), y la torre de vision y el proyector permanecen intactos.

El entrenamiento usa GRPO offline nativo con imagenes (Halo 1.3.1, `scripts/training/grpo/offline.py`). Se generaron 2.000 prompts (75 % imagenes renderizadas, 25 % imagenes reales) con 8 completaciones cada uno desde la politica base, semilla 42, temperatura 1,0, top-p 1,0 y maximo 768 tokens nuevos. Se descartaron 772 grupos con recompensa saturada y quedaron 1.228 grupos de entrenamiento. La recompensa es `R = correctness × (1 + 0,05·format + 0,05·Thai_reasoning + 0,05·Thai_final_answer)`, con acierto simbolico exacto y cero para respuestas incorrectas. La configuracion: batch por dispositivo 1, acumulacion de gradientes 8, una epoca, learning rate 1e-6, scheduler coseno, 60 pasos de warmup, BF16, gradient checkpointing, ventana de prompt de 8192 tokens y 768 de completacion, max_pixels 1.003.520, advantage por quantile_norm y formulacion de gradiente prob_weighted con logprobs troceados y min_log_prob -3,0. El run completo se ejecuto en una H100 (Modal) durante 1.166 pasos de optimizador, 67,5 minutos y un pico de 10.942 MiB. La semilla de entrenamiento no se registro, por lo que no se reclama un reentrenamiento bit a bit identico.

## Capacidades

- Respuesta a preguntas visuales en tailandes sobre una unica imagen: posicion, direccion, tamano, orden y relaciones de "entre" entre objetos.
- Razonamiento en tailandes dentro del bloque de pensamiento de Qwen3.5 (etiquetas think) seguido de exactamente un bloque `<answer>…</answer>` en tailandes.
- Cumplimiento estricto del contrato de salida: formato del 0,990 y razonamiento en tailandes del 1,000 en la evaluacion reportada.
- Procesamiento de imagenes renderizadas y de imagenes reales (mezcla 75/25 en entrenamiento y 400/400 en los conjuntos de validacion y test).
- No soporta tool calling, function calling, agentes multi-paso, audio ni otras capacidades generales: no se documentan en la informacion disponible.
- Capacidad multilingue limitada al tailandes; no se declaran otros idiomas.

## Casos de uso

- Evaluacion de competicion: reproducir la medicion del resultado declarado por el equipo en el arnes emparejado de White Circle Halo, con los mismos 800 items y decodificacion greedy, para verificar la mejora de +0,1475 sobre el base.
- Investigacion en RL multimodal: usar el checkpoint y el delta LoRA como referencia de un pipeline GRPO offline con imagenes, recompensa compuesta y filtrado de grupos saturados.
- Auditoria de formato y idioma: emplear el modelo para estudiar como un ajuste LoRA r32 sobre la torre de texto eleva el cumplimiento de formato del 0,725 al 0,990 sin tocar la torre de vision.
- Analisis de sesgo de recompensa: comparar las metricas estrictas y laxas (0,59625 frente a 0,6175) para estudiar cuanto del rendimiento depende de la coincidencia exacta con la respuesta simbolica.
- Prototipado de VQA espacial en tailandes: probar preguntas de posicion y orden sobre imagenes renderizadas en un entorno controlado, siempre con la advertencia de que no es un modelo de proposito general.
- Reproduccion de experimentos: reentrenar desde el base con la configuracion YAML publicada y comparar la distribucion de recompensas, asumiendo que la semilla de entrenamiento no esta registrada y no se garantiza identidad bit a bit.
- Docencia y divulgacion: ilustrar las diferencias entre arnes emparejado y evaluador nativo, y el efecto de la decodificacion greedy sobre la varianza de las metricas.

## Benchmarks y rendimiento

Resultados del bloque de competicion: mismo job de H200 HF Jobs (`6b1e701c83f78225c4a2675d`, 5.231 s, transformers 5.26.0), mismos 800 items, tres pasadas por lado con decodificacion greedy (identicas byte a byte, desviacion 0,0).

| Protocolo | Base | Este checkpoint | Delta | Discordantes (checkpoint / base) | McNemar chi-cuadrado, p |
|---|---:|---:|---:|---|---|
| Arnes emparejado combinado (resultado reportado) | 0,44875 | 0,59625 | +0,1475 | 142 / 24 | 82,46, aprox. 1,1e-19 |
| Evaluador nativo, mismas tres pasadas | 0,4675 | 0,615 | +0,1475 | 142 / 24 | 82,46 |
| Combinado, respuestas laxas | 0,5775 | 0,6175 | +0,0400 | no disponible | no disponible |
| Cumplimiento de formato / razonamiento en tailandes | 0,725 / 0,775 | 0,990 / 1,000 | no disponible | no disponible | no disponible |

Documentos fijos: `clean_combined_val` y `clean_combined_test`, 800 preguntas cada uno (400 reales + 400 renderizadas), reconstruidos de forma determinista desde el dataset fijado (`--per-source 400 --seed 42`; validacion con `selection_sha256 06037eabe5382c4062f20d9a99a540067a487ae7bdfa76689ff2f241834664aa`). Decodificacion greedy (`do_sample=False`, temperatura 0,0), maximo 1.024 tokens nuevos, prompt `combined_system_th/2`. La model card menciona ademas una medicion original con el stack vLLM de Modal (una pasada por lado) conservada solo por trazabilidad; sus cifras no se incluyen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos (4.659.865.088 parametros × 2 bytes), mas overhead de activaciones, cache KV y procesamiento de imagen; el repo ocupa 9,4 GB.
- Entrenamiento de referencia: una H100 en Modal con pico de 10.942 MiB, 1.166 pasos de optimizador y 67,5 minutos.
- Evaluacion de referencia: un job de H200 HF Jobs con 5.231 s para ambas partes, tres pasadas por lado y 800 items.
- GPU recomendadas: H100 o H200 para reproducir el entrenamiento y la evaluacion; A100 40/80 GB como alternativa holgada.
- GPU de consumo: no se documenta soporte en GPU consumer ni cuantizaciones (no hay GGUF publicados); en BF16 no cabe en GPUs de 8 GB y requiere al menos 12-16 GB en el mejor de los casos, dato no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada); el autor advierte que no debe servirse como modelo general de razonamiento espacial. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el arnes de la competicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thai spatial 4B RL combined (este) | 4.659.865.088 | no disponible (prompt de entrenamiento 8192) | 0,59625 (base: 0,44875) | Apache-2.0 | Hugging Face, 9 descargas |
| Qwen3.5-4B (base) | 4B (aproximado) | no disponible | 0,44875 | Apache-2.0 | Publico en Hugging Face |
| Otros modelos de la competicion Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros participantes ni de modelos comparables de VQA espacial en tailandes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo y el dataset son para la competicion White Circle Halo y no deben servirse como modelo general de razonamiento espacial.
- Dominio muy restringido: una unica imagen y preguntas en tailandes sobre posicion, direccion, tamano, orden y relaciones de "entre"; no cubre otras tareas visuales ni de texto.
- Solo idioma tailandes; no se declaran capacidades multilingues.
- La semilla de entrenamiento no se registro, por lo que no se garantiza un reentrenamiento bit a bit identico.
- La recompensa penaliza con cero cualquier respuesta incorrecta y suma solo un 5 % por formato y un 5 % por razonamiento en tailandes, lo que puede incentivar respuestas correctas con formato deficiente fuera del contrato evaluado.
- Las metricas estrictas y laxas difieren de forma notable (0,59625 frente a 0,6175), lo que indica sensibilidad a la coincidencia exacta con la respuesta simbolica.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un ajuste especifico de competicion, la generalizacion fuera de la distribucion de `thai-spatial-unified` v1.1.0 es incierta.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones de la competicion (Terms de White Circle) pueden imponer restricciones adicionales al artefacto y a los datos.
- El repositorio incluye pesos fusionados BF16 y el delta LoRA; no se publican cuantizaciones ni formatos alternativos para despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SmartWhatt/thai-spatial-4b-rl-combined
- Dataset de entrenamiento: https://huggingface.co/datasets/SmartWhatt/thai-spatial-unified
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Terminos de la competicion: https://whitecircle.com/halo/competition/terms.md
