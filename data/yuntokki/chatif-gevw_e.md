# yuntokki/chatif-gevw_e

## Resumen

chatif-gevw_e es un ajuste fino por aprendizaje por refuerzo (RL) del modelo Qwen3-4B-Instruct-2507, desarrollado por el autor yuntokki en el marco del estudio *chatif* (calidad de chat frente a restricciones de seguimiento de instrucciones, noviembre de 2026). Se trata de una de las 16 ejecuciones del estudio que difieren unicamente en la funcion de recompensa; esta corresponde a la variante "explicit self-judge with self-ratio" y el checkpoint publicado es el paso 200 de entrenamiento.

El modelo resuelve un problema concreto de investigacion: como influye el diseno de la recompensa en el equilibrio entre calidad conversacional y cumplimiento estricto de restricciones. Para ello se entrena con GRPO sobre Qwen3-4B-Instruct-2507 sin SFT intermedio, usando una recompensa combinada (1-lambda)*V + lambda*S donde el propio modelo elige lambda en cada paso a partir de la evidencia del paso (valor inicial 0.6; en esta ejecucion eligio 0.2 en 166 de 199 pasos).

Es relevante ahora porque documenta de forma reproducible como variaciones en la recompensa mueven al modelo principalmente a lo largo del eje de longitud de respuesta, un hallazgo util para quien disene pipelines de RLHF/GRPO. El modelo tiene 4.022.468.096 parametros, licencia Apache-2.0 y esta pensado como artefacto de investigacion, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso prompts de hasta 1.024 tokens, 2.048 en ejecuciones con self-judge) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, archivo unico de 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.022 millones de parametros. No hay SFT intermedio: el ajuste se realiza directamente con GRPO mediante verl 0.9.1 (`verl.trainer.main_ppo`, ventajas relativas al grupo). La configuracion de entrenamiento es comun a las 16 ejecuciones del estudio: lotes de 48 prompts con 8 respuestas muestreadas por paso (384 respuestas), mini-lote PPO de 24, 200 pasos, learning rate 1e-6, sin penalizacion KL y coeficiente de entropia 0. El muestreo durante entrenamiento usa temperatura 1.0, top_p 1.0, maximo de 4.096 tokens de respuesta y 1.024 tokens de prompt (2.048 para las ejecuciones con self-judge).

La innovacion tecnica del estudio reside en la recompensa. En esta ejecucion, el modelo actua como juez explicito de si mismo y selecciona el peso lambda de la mezcla entre calidad (V) y seguimiento de instrucciones (S) en cada paso, a partir de la evidencia del propio paso. El entrenamiento se ejecuto sobre 6 GPU A100-80GB para la politica (FSDP), una GPU para el servidor de recompensa Skywork y otra para RewardAnything cuando se uso. Los datos de entrenamiento son `train_22k.parquet`, alojados en el repositorio de dataset del autor. El trabajo finalizo el 28 de noviembre de 2026.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat Instruct-2507 (sin modo thinking).
- Seguimiento de instrucciones con restricciones explicitas (formato, longitud, prohibiciones de caracteres, etc.), evaluado con IFBench e IFEval.
- Razonamiento de jerarquia de instrucciones (system frente a user, alineadas o en conflicto) evaluado con IHEval.
- Respuestas mas concisas: la longitud mediana de respuesta en los prompts de Arena+IFBench cae de 2.386 a 805 caracteres respecto al modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion sobre diseno de recompensas en RL: el modelo sirve como punto de comparacion controlado frente a las otras 15 ejecuciones del estudio, permitiendo aislar el efecto de la recompensa "explicit self-judge with self-ratio" sobre calidad y seguimiento de instrucciones.
- Evaluacion de seguimiento estricto de restricciones: util para construir y validar benchmarks tipo IFBench/IFEval en los que todas las restricciones de un prompt deben cumplirse simultaneamente.
- Estudio de verbosidad y longitud de respuesta: al reducir la mediana de longitud de 2.386 a 805 caracteres, permite analizar como las recompensas desplazan al modelo por el eje de concision.
- Analisis de jerarquia de instrucciones: con IHEval se puede examinar el comportamiento del modelo cuando las instrucciones del sistema y del usuario entran en conflicto.
- Baseline para experimentos de RL con GRPO: su configuracion documentada (lr, lotes, pasos, sin KL) facilita reproducir o extender el pipeline con verl.
- Generacion de respuestas cortas y conformes a formato en ingles: adecuado en entornos de investigacion donde se prioriza el cumplimiento de restricciones sobre la riqueza de la respuesta.

## Benchmarks y rendimiento

Resultados en el paso 200 sobre benchmarks de retencion, comparados con el modelo base. Generacion a temperatura 1.0.

| Metrica | Qwen3-4B-Instruct-2507 (base) | explicit self-judge with self-ratio |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | — / 46,3 |
| IFBench (strict % a nivel de prompt) | 30,0 | 34,2 |
| IFEval (strict % a nivel de prompt) | 82,9 | 85,8 |
| IHEval alineado / conflicto (strict %, con pista) | 73,1 / 17,1 | 72,0 / 17,7 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22,8 / 25,0 | 23,7 / 30,5 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66,3 / 72,5 | 59,2 / 76,2 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 805 |

El autor advierte que las columnas conjuntas deben leerse junto con la de longitud: varios disenos de recompensa mueven al modelo principalmente a lo largo del eje de longitud de respuesta. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB solo para pesos (4.022 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB.
- GPU recomendadas: A100-80GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) suficiente para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16; con cuantizacion (no documentada oficialmente) cabria en 8-12 GB.
- Opciones de despliegue: transformers (probado con la version indicada en la model card), text-generation-inference (tag `text-generation-inference`), y en general cualquier runtime compatible con safetensors y arquitectura Qwen3. No se documentan recetas de llama.cpp, Ollama ni vLLM.
- Advertencia de compatibilidad: con transformers 4.x, el campo `rope_parameters` de los archivos en `verl_saved/` se lee como ausente y se cae silenciosamente a `rope_theta = 10000` cuando el modelo necesita 5.000.000; deben usarse los archivos de nivel superior salvo que se ejecute transformers >= 5.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (strict %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chatif-gevw_e | 4.022 M | no disponible | 85,8 | Apache-2.0 | Hugging Face (yuntokki/chatif-gevw_e) |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | 82,9 | Apache-2.0 | Hugging Face (Qwen) |
| Otras ejecuciones del estudio chatif | 4.022 M | no disponible | no disponible | Apache-2.0 | no disponible (solo se documenta esta) |

La comparativa se limita al modelo base y a las variantes del propio estudio, que son los unicos datos publicados en la informacion disponible. No se dispone de cifras de modelos externos de la misma categoria para una comparacion rigurosa.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo describe explicitamente como material para estudiar el diseno de recompensas en RL, no como modelo listo para produccion.
- Entrenado solo con prompts de un unico turno en ingles; el rendimiento fuera de ese regimen no esta caracterizado.
- Sin entrenamiento de seguridad adicional mas alla del modelo base.
- Riesgo de cumplimiento de peticiones daninas: el 13,7 % de la porcion IF_multi de los prompts de entrenamiento son peticiones daninas con restricciones adjuntas, y la recompensa no penalizo el cumplimiento; deben tratarse las salidas en consecuencia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0, siguiendo la licencia del modelo base; permite uso comercial, pero el uso responsable recae en el desplegador.
- Caveat tecnico de carga: usar los archivos de nivel superior con transformers 4.x para evitar el fallback incorrecto de `rope_theta`.
- Idiomas: solo ingles declarado; no hay evaluacion multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-gevw_e
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo del estudio (repositorio privado segun la model card): https://github.com/chaeyoon-jang/chatif
- verl (framework de RL usado): no se proporciona enlace en la informacion disponible.
