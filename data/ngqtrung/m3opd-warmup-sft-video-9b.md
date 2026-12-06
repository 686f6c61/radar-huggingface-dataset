# ngqtrung/M3OPD-Warmup-SFT-Video-9B

## Resumen

M3OPD-Warmup-SFT-Video-9B es un ajuste fino de Qwen3.5-9B desarrollado por Nguyen Quang Trung (usuario ngqtrung) como parte del recetario del paper M3OPD-Reasoner, una propuesta abierta de post-entrenamiento para razonamiento multimodal mediante destilacion on-policy con multiples profesores. Este checkpoint concreto no es el modelo final: se trata de un calentamiento supervisado (warm-up SFT) especifico del dominio de video, entrenado con ajuste fino de parametros completos sobre la carpeta `video` del dataset M3OPD-SFT-1.35M. Su funcion dentro de la receta es servir de punto de partida para un posterior GSPO que genera el profesor de calentamiento de ese dominio.

El modelo hereda la arquitectura, tokenizador, procesador y plantilla de chat de Qwen3.5-9B, con 9.409.813.744 parametros totales en formato safetensors y un repositorio de 18,8 GB. Es un modelo image-text-to-text orientado a razonamiento multimodal conversacional, con soporte de tool calling y modo de pensamiento. Su relevancia es metodologica: documenta un paso intermedio reproducible de una receta de destilacion on-policy, no un modelo de proposito general listo para produccion.

La licencia es Apache 2.0, la misma que el modelo base, y el checkpoint se publico el 25 de octubre de 2026 con una ultima actualizacion el 18 de noviembre de 2026. Con 75 descargas y ningun like, es un artefacto de investigacion de nicho, pensado para quien quiera reproducir o auditar el pipeline del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (heredada de Qwen3.5-9B, familia qwen3_5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 40960` |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo conserva integramente la arquitectura de Qwen3.5-9B: mismo transformer multimodal, mismo tokenizador, mismo procesador de vision y misma plantilla de chat. El entrenamiento consistio en un ajuste fino supervisado de parametros completos (full-parameter SFT) sobre los datos de video del dataset M3OPD-SFT-1.35M. Segun la model card, el run se entreno con dos trazas de Qwen3.8-Flash-Next por cada pregunta de video, mientras que el dataset publicado conserva solo la primera de ellas. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO en este checkpoint.

La innovacion tecnica del trabajo no reside en este checkpoint aislado sino en la receta completa: destilacion on-policy con multiples profesores (M3OPD) y optimizacion GSPO. Este modelo es el calentamiento del dominio de video; a partir de el, un GSPO produce el profesor de calentamiento de ese dominio (M3OPD-Warmup-Teacher-*-9B). La model card indica ademas que la receta principal del paper no emplea SFT, lo que convierte a este checkpoint en una variante comparada y no en la ruta principal. El entrenamiento y la evaluacion se hicieron con la plantilla nativa de Qwen3.5, pensamiento activado, sin system prompt y con una linea de formato de respuesta tras la pregunta (por ejemplo, la indicacion de colocar la respuesta final dentro de `\boxed{}`).

## Capacidades

- Generacion de texto y razonamiento multimodal sobre pares imagen-texto, con pipeline image-text-to-text.
- Razonamiento sobre video: el ajuste se realizo especificamente sobre datos de video del dataset M3OPD-SFT-1.35M.
- Modo de pensamiento (thinking) activado por defecto en el entrenamiento y la evaluacion, con etiquetas think en la plantilla de chat.
- Formato de respuesta estructurado con respuesta final dentro de `\boxed{}`, segun la convencion de entrenamiento.
- Conversacion multiturno mediante la plantilla de chat nativa de Qwen3.5.
- Soporte de tool calling y function calling heredado del modelo base (la model card no lo detalla de forma explicita para este checkpoint).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Despliegue compatible con Transformers, vLLM y SGLang, al compartir arquitectura y tokenizador con Qwen3.5-9B.

## Casos de uso

- Reproduccion de la receta M3OPD: usar este checkpoint como paso de calentamiento SFT del dominio de video antes de aplicar GSPO y generar el profesor de calentamiento, tal como describe el paper.
- Investigacion en destilacion on-policy: servir de linea base para comparar el efecto del calentamiento SFT frente a la receta principal sin SFT en tareas de razonamiento multimodal.
- Analisis de razonamiento sobre video: responder preguntas que requieren integracion de informacion temporal en clips, con salida final estructurada en `\boxed{}` para evaluacion automatica.
- Evaluacion de pipelines de post-entrenamiento: medir como un SFT de parametros completos sobre 1,35 M de muestras afecta a las capacidades del modelo base antes de la etapa de RL.
- Generacion de trazas de razonamiento como datos de entrenamiento: producir cadenas de pensamiento con formato controlado que alimenten etapas posteriores de destilacion o filtrado.
- Despliegue de referencia en vLLM o SGLang: levantar el modelo con `vllm serve ngqtrung/M3OPD-Warmup-SFT-Video-9B --max-model-len 40960` para validar la integracion con la plantilla de chat de Qwen3.5 en un entorno de investigacion.
- Auditoria de artefactos intermedios: inspeccionar que aprende y que degrada un checkpoint de calentamiento respecto al modelo base antes de comprometerse con la receta completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 19-20 GB solo para pesos, mas memoria para cache KV y procesador de vision; en la practica se recomienda 24 GB o mas para contexto corto.
- Con contexto de 40.960 tokens (el usado en el ejemplo de despliegue), la cache KV eleva considerablemente el consumo; se recomienda GPU de 40-80 GB para produccion con contexto largo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB. En consumer, una RTX 4090 de 24 GB puede alojar los pesos en BF16 pero con margen muy ajustado para contexto largo; cuantizaciones de 8 o 4 bits reducirian el requisito, aunque no hay versiones oficiales publicadas.
- Opciones de despliegue: Transformers, vLLM y SGLang, segun la model card. llama.cpp y Ollama no estan soportados de forma nativa al no publicarse GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| M3OPD-Warmup-SFT-Video-9B | 9,41 B | no disponible (ejemplo a 40.960) | Apache 2.0 | Hugging Face, 75 descargas | Checkpoint intermedio de investigacion |
| Qwen/Qwen3.5-9B | 9 B (aprox.) | no disponible | Apache 2.0 | Hugging Face | Modelo base; capacidades generales sin el ajuste de video |
| M3OPD-Warmup-Teacher-*-9B | 9 B (aprox.) | no disponible | no disponible | Coleccion M3OPD-Reasoner | Derivado de este checkpoint via GSPO; profesor de calentamiento del dominio de video |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de una receta de investigacion, no un modelo final; la model card indica que la receta principal del paper no usa SFT, por lo que este modelo representa una variante comparada.
- No se han publicado evaluaciones de benchmarks, por lo que se desconoce su rendimiento real frente al modelo base y frente a los demas checkpoints de la receta.
- Riesgo de alucinacion inherente a los modelos generativos multimodales; no hay evaluaciones de fidelidad publicadas para este checkpoint.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen3.5-9B, no detallados aqui.
- Idiomas soportados no especificados; no se garantiza un comportamiento multilingue homogeneo.
- El entrenamiento se realizo con un formato estricto (pensamiento activado, sin system prompt, respuesta final en `\boxed{}`); usarlo fuera de ese formato puede degradar la calidad de las respuestas.
- No hay cuantizaciones oficiales publicadas, lo que limita el despliegue en hardware de consumo.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-9B conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de usarlo en produccion.
- El dataset de entrenamiento se genero con trazas de Qwen3.8-Flash-Next, un modelo de terceros; las condiciones de uso de esas trazas no se detallan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-Warmup-SFT-Video-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://arxiv.org/abs/2611.23034
- Pagina del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Coleccion M3OPD-Reasoner: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
