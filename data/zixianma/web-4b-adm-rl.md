# zixianma/Web-4B-ADM-RL

## Resumen

Web-4B-ADM-RL es un modelo de decisión de acciones (action decision model, ADM) especializado en agentes web y computer use, desarrollado por Zixian Ma y colaboradores en el marco del trabajo *Action Decision Models for Computer Use*. Se obtiene aplicando 90 iteraciones de aprendizaje por refuerzo online (GRPO) sobre el modelo SFT OpenWebRL-4B-SFT, con una recompensa compuesta por el resultado de la tarea más un bonus otorgado por un ADM auxiliar. El resultado es un reemplazo directo del modelo SFT: misma arquitectura, mismo tokenizer y mismo formato de acciones.

El modelo parte de una arquitectura Qwen3-VL (identificador `qwen3_vl` en Transformers) con 4.826.771.968 parámetros totales, lo que lo sitúa en la franja de 4-5 mil millones de parámetros y lo hace viable en GPU de consumo con cuantización adecuada. Su pipeline declarado es `reinforcement-learning` y su modalidad principal es image-text-to-text, es decir, procesa capturas de pantalla e instrucciones en lenguaje natural para emitir acciones sobre interfaces web.

Es relevante ahora porque aborda uno de los cuellos de botella prácticos de los agentes de computer use: la selección fiable de la siguiente acción entre múltiples candidatos plausibles. El uso de un ADM como juez durante el RL introduce una señal de recompensa densa que complementa la señal binaria de éxito o fracaso de la tarea, un enfoque poco habitual en modelos de este tamaño y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (`qwen3_vl`); vision-lenguaje para image-text-to-text |
| Parametros totales | 4.826.771.968 |
| Parametros activos | no disponible (no es un modelo MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors (formato original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenWebRL-4B-SFT, basada en Qwen3-VL, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje para procesar pares imagen-texto. La entrada típica es una captura de pantalla junto con la instrucción de la tarea y el historial de acciones; la salida es una acción en el formato definido por el modelo base (clic, escritura, navegación, etc.). Al mantener arquitectura, tokenizer y formato de acciones idénticos al SFT, el modelo puede sustituirlo sin cambios en el pipeline de inferencia.

El entrenamiento consiste en 90 iteraciones de RL online con GRPO partiendo del checkpoint SFT. La recompensa es A′ = A + 0,5 · (1[a = â] − 1/5), donde A es el resultado de la tarea y â es la acción elegida por un ADM entre 5 candidatos; el término de bonus recompensa que la acción del actor coincida con la del juez. Cada iteración usa 48 grupos de resultados mixtos más hasta 8 grupos de fallo total, con batch global de 256 y learning rate de 1e-6, ejecutado en 8 GPU H200. Los pesos finales se convierten desde el checkpoint de Megatron en la iteración 90. La innovación destacable es precisamente el uso del ADM como fuente de recompensa densa dentro del bucle de RL.

## Capacidades

- Decisión de acciones sobre interfaces web a partir de capturas de pantalla e instrucciones en lenguaje natural (computer use).
- Procesamiento multimodal image-text-to-text heredado de Qwen3-VL.
- Selección de la siguiente acción entre candidatos, con el formato de acciones del modelo base OpenWebRL-4B-SFT.
- Navegación web multi-paso como agente (el entrenamiento con GRPO sobre grupos de trayectorias implica optimización de secuencias de acciones).
- Reemplazo directo del modelo SFT en pipelines existentes, sin cambios de tokenizer ni de formato.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión más allá de capturas de pantalla, audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no se declaran en la model card).

## Casos de uso

- Automatización de tareas web repetitivas: el modelo recibe una captura del navegador y una instrucción (por ejemplo, rellenar un formulario) y emite la siguiente acción; su entrenamiento con recompensa de resultado lo hace adecuado para flujos donde el éxito se puede verificar automáticamente.
- Agentes de navegación multi-paso: al haberse optimizado con GRPO sobre trayectorias completas, puede encadenar acciones de clic, scroll y escritura para completar tareas de varios pasos en sitios web.
- Sustitución directa en pipelines existentes de OpenWebRL-4B-SFT: al compartir arquitectura, tokenizer y formato de acciones, se puede desplegar como drop-in replacement para mejorar la tasa de éxito sin reescribir el entorno de ejecución.
- Evaluación y anotación de trayectorias de agentes: puede usarse como actor de referencia para generar trayectorias candidatas que luego se comparan con las de un ADM juez, replicando el esquema de recompensa usado en su entrenamiento.
- Pruebas de regresión de agentes web en CI: integrado en un entorno simulado de navegador, permite comprobar de forma automatizada si los cambios en una web o en el prompt degradan la selección de acciones.
- Investigación en RL para agentes: sirve como punto de partida reproducible (licencia Apache 2.0) para experimentar con variantes de recompensa, ya que el código y el paper están publicados.
- Asistencia a usuarios en tareas de oficina guiadas por pantalla: con la captura como entrada, puede proponer la siguiente acción al usuario en herramientas internas, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,83 mil millones de parámetros, en fp16 se requieren aproximadamente 9,7 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 5 GB; en 4 bits, alrededor de 3 GB (estimaciones a partir del recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizó en 8 GPU H200; para inferencia, una A100 o H100 ofrece margen amplio, y una RTX 4090 (24 GB) es suficiente en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16 y en tarjetas de 8 GB con cuantización de 8 o 4 bits, siempre que el runtime soporte el modelo Qwen3-VL.
- Opciones de despliegue: Transformers (librería declarada) y endpoints compatibles según las etiquetas del repo; vLLM, llama.cpp, Ollama o TGI no se confirman en la información disponible, por lo que su compatibilidad debe verificarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-4B-ADM-RL | 4,83 B | no disponible | Agente web con RL y recompensa ADM | Apache 2.0 | Hugging Face |
| OpenWebRL-4B-SFT (modelo base) | ~4 B (no confirmado) | no disponible | Agente web por SFT | no disponible | Hugging Face |
| Modelos generales de computer use de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base SFT, del que este modelo es un refinamiento por RL.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre datos web, es esperable que herede sesgos de las interfaces y contenidos usados en el SFT y en el RL, pero no hay análisis publicado en la información disponible.
- Riesgo de alucinación: como modelo de decisión de acciones, puede emitir acciones no válidas o clics sobre elementos inexistentes; el bonus del ADM reduce pero no elimina este riesgo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se declaran; no debe asumirse cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos y del modelo base OpenWebRL-4B-SFT, cuya licencia no se especifica en la información disponible.
- Caveat para producción: el modelo está entrenado para el formato de acciones de OpenWebRL; usarlo con otro formato o con otro tokenizer invalida el supuesto de reemplazo directo.
- El entrenamiento se realizó con una recompensa dependiente de un ADM juez; el comportamiento en entornos fuera de la distribución de ese juez puede degradarse.
- No hay resultados de benchmarks publicados, por lo que la mejora frente al SFT no puede verificarse de forma independiente con los datos disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zixianma/Web-4B-ADM-RL
- Modelo base SFT: https://huggingface.co/OpenWebRL/OpenWebRL-4B-SFT
- Paper: https://arxiv.org/abs/2612.11711
- Código: https://github.com/RAIVNLab/action-decision-models
- Colección de modelos ADM: https://huggingface.co/collections/zixianma/action-decision-models-6b131876ae64dcd96c2f4982
