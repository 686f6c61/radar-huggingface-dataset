# ngqtrung/M3OPD-MixSFT-9B

## Resumen

M3OPD-MixSFT-9B es un ajuste fino de Qwen3.5-9B desarrollado por Nguyen Quang Trung (y colaboradores de Hoang Phan, Shuo Sun, Longyin Zhang y AiTi Aw) como parte del trabajo de investigacion M3OPD-Reasoner, publicado en arXiv:2611.23034. Se trata de una linea base de SFT de parametros completos sobre datos mixtos de tres dominios: STEM sobre imagen, percepcion visual y preguntas de video. No es el modelo principal de la receta, sino el punto de partida del baseline MixRL (M3OPD-MixRL-Baseline-9B).

El modelo hereda la arquitectura, tokenizer, processor y plantilla de chat de Qwen3.5-9B, por lo que es compatible con Transformers, vLLM y SGLang sin modificaciones. Su pipeline es image-text-to-text, lo que lo situa en la categoria de modelos multimodales con capacidad de razonamiento explicito (thinking habilitado por defecto en la evaluacion del autor).

Con 9.409.813.744 parametros y licencia Apache 2.0, es relevante como referencia reproducible para investigacion en post-entrenamiento multimodal y destilacion on-policy multi-profesor. Su bajo numero de descargas (120) y likes (1) indica que es un artefacto de investigacion mas que un modelo orientado a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (segun el ejemplo de `--max-model-len` de la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y conserva su arquitectura, tokenizer, processor y plantilla de chat. El entrenamiento consiste en un SFT de parametros completos sobre una mezcla de datos de tres dominios: las trazas de auto-razonamiento de STEM sobre imagen y de percepcion visual del dataset M3OPD-SFT-1.35M, mas 311.396 trazas generadas por el propio Qwen3.5-9B sobre preguntas de video que no forman parte de M3OPD-SFT-1.35M. El total de datos SFT combinados no se explicita en la informacion disponible.

La innovacion metodologica del trabajo marco es la destilacion on-policy multi-profesor (M3OPD), aunque este checkpoint concreto es la linea base MixSFT previa a la fase de RL. La evaluacion se realiza con la plantilla nativa de Qwen3.5, thinking habilitado, sin system prompt y con una linea de formato de respuesta que instruye a colocar la respuesta final dentro de `\boxed{}`. No se detalla en la informacion proporcionada si hubo RLHF o DPO en esta etapa.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen y video) con modo thinking.
- Razonamiento STEM sobre imagenes (matematicas, ciencia, ingenieria).
- Percepcion visual y respuesta a preguntas sobre imagenes.
- Razonamiento sobre preguntas de video (entrenado con trazas de video).
- Formato de respuesta controlado mediante instruccion de respuesta final en `\boxed{}`.
- Compatibilidad con tool calling y function calling: no confirmada en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: thinking habilitado, pero sin confirmacion de soporte agentico.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en post-entrenamiento multimodal: sirve como linea base reproducible para comparar contra M3OPD-MixRL-Baseline-9B y el modelo principal de la receta, aislando el efecto del SFT mixto.
- Evaluacion de razonamiento STEM visual: permite medir la capacidad de resolver problemas de matematicas y ciencia a partir de imagenes con trazas de razonamiento explicitas.
- Analisis de video con razonamiento: al haber sido entrenado con 311.396 trazas de preguntas de video, es adecuado para prototipos de comprension y QA sobre video.
- Reproduccion de experimentos academicos: el checkpoint, los datasets (M3OPD-SFT-1.35M y M3OPD-RL-193K) y el codigo estan publicados, lo que facilita replicar la receta.
- Despliegue en infraestructura estandar: al ser compatible con vLLM y SGLang con la misma configuracion que Qwen3.5-9B, se puede servir en pipelines existentes sin adaptaciones.
- Generacion de datos sinteticos de razonamiento: sus trazas de auto-razonamiento pueden usarse como material de destilacion o aumento de datos en otros experimentos.
- Prototipado de asistentes visuales con formato de respuesta controlado: la instruccion de respuesta en `\boxed{}` facilita el parseo automatico de resultados en entornos de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.400 millones de parametros, en FP16 el peso ronda los 18,8 GB (tamano del repo), por lo que se necesita al menos una GPU de 24 GB para FP16 sin margen para KV cache.
- GPU recomendadas: A100 (40/80 GB) o H100 para contexto completo de 40.960 tokens; RTX 4090 (24 GB) para FP16 con contexto reducido o cuantizacion.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 con contexto limitado; en GPUs de 16 GB requeriria cuantizacion (no se confirman formatos GGUF en la informacion disponible).
- Opciones de despliegue: Transformers, vLLM (`vllm serve ngqtrung/M3OPD-MixSFT-9B --max-model-len 40960`) y SGLang, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| M3OPD-MixSFT-9B | 9,4 B | 40.960 | Apache 2.0 | Linea base SFT multimodal del trabajo M3OPD |
| Qwen3.5-9B (base) | ~9 B | no disponible | Apache 2.0 | Modelo base sin ajuste de razonamiento multimodal |
| M3OPD-MixRL-Baseline-9B | ~9 B | no disponible | Apache 2.0 | Continuacion del baseline tras RL; mismo autor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una linea base de investigacion, no el modelo principal de la receta; el autor lo indica explicitamente.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.
- Idiomas soportados no declarados; el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de razonamiento generativo, sin mitigaciones documentadas.
- Sesgos conocidos: no documentados en la informacion disponible.
- El rendimiento depende de usar la plantilla de chat nativa de Qwen3.5 con thinking habilitado y sin system prompt; desviarse de esa configuracion puede degradar los resultados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones de Qwen3.5-9B; conviene revisar la licencia del modelo base.
- El contexto de 40.960 tokens aparece solo como ejemplo de despliegue; no se confirma como limite maximo oficial.
- Numero de descargas y likes muy bajo: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ngqtrung/M3OPD-MixSFT-9B
- Paper: https://arxiv.org/abs/2611.23034
- Project page: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Baseline MixRL: https://huggingface.co/ngqtrung/M3OPD-MixRL-Baseline-9B
- Coleccion M3OPD-Reasoner: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
