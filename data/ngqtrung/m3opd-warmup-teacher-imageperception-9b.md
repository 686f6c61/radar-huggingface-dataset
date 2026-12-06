# ngqtrung/M3OPD-Warmup-Teacher-ImagePerception-9B

## Resumen

M3OPD-Warmup-Teacher-ImagePerception-9B es un modelo multimodal de tipo image-text-to-text desarrollado por Nguyen Quang Trung (usuario ngqtrung) como parte del recetario M3OPD-Reasoner, una propuesta abierta de post-entrenamiento para razonamiento multimodal basada en destilacion on-policy con multiples profesores. Se construye sobre Qwen3.5-9B (9.409.813.744 parametros) y actua como "profesor de dominio" especializado en percepcion de imagenes, uno de los componentes del pipeline descrito en el paper arXiv:2611.23034.

El modelo no es un asistente generalista listo para produccion, sino una pieza intermedia de un proceso de destilacion: recibe un calentamiento SFT sobre los datos de percepcion visual de M3OPD-SFT-1.35M y despues un entrenamiento con GSPO (variante de optimizacion por politica de grupo) sobre los prompts de percepcion de imagenes de M3OPD-RL-193K. Su relevancia actual reside en que documenta de forma reproducible una receta completa de post-entrenamiento multimodal, con datos, checkpoints y codigo publicos.

Conserva la arquitectura, el tokenizador, el procesador y la plantilla de chat de Qwen3.5-9B, por lo que se ejecuta en los mismos stacks (Transformers, vLLM, SGLang). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-9B); no se detalla en la model card |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 40960` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, incluyendo su torre de vision, tokenizador, procesador y plantilla de chat nativa. El entrenamiento sigue la receta M3OPD-Reasoner en dos fases: primero un calentamiento SFT sobre el subconjunto de percepcion de imagenes del dataset M3OPD-SFT-1.35M (1,35 millones de ejemplos), y despues un ajuste con GSPO sobre los prompts de la carpeta `image_perception` del dataset M3OPD-RL-193K (193.000 ejemplos). El objetivo es producir un profesor de dominio que genere razonamientos de alta calidad sobre percepcion visual, que luego se destilan en el modelo estudiante mediante destilacion on-policy con multiples profesores.

La innovacion principal del trabajo no esta en este checkpoint concreto, sino en la receta global: combinar varios profesores de dominio (percepcion de imagenes, y presumiblemente otros dominios) con destilacion on-policy, y comparar la variante con calentamiento SFT frente a la variante sin calentamiento (M3OPD-Teacher-*-9B). El modelo se entrena y evalua con la plantilla de chat nativa de Qwen3.5, con el modo de razonamiento activado (etiquetas think), sin system prompt y con una linea de formato de respuesta tras la pregunta, por ejemplo `Put your final answer within \boxed{}.`

## Capacidades

- Generacion de texto y razonamiento multimodal sobre pares imagen-texto.
- Percepcion de imagenes: descripcion, interpretacion y extraccion de informacion visual.
- Razonamiento multi-paso con modo de pensamiento activado (etiquetas think).
- Respuesta con formato controlado mediante instrucciones de formato (por ejemplo, respuesta final en `\boxed{}`).
- Conversacion multi-turno mediante la plantilla de chat de Qwen3.5.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio o vision adicional: no disponible.

## Casos de uso

- Generacion de datos sinteticos de razonamiento visual: el modelo puede producir cadenas de razonamiento de alta calidad sobre imagenes que despues se usan para entrenar o destilar modelos mas pequenos, que es precisamente su funcion en la receta M3OPD.
- Anotacion asistida de datasets de percepcion: dado un par imagen-pregunta, genera una respuesta razonada con formato controlado, util para preetiquetar corpus de VQA antes de revision humana.
- Investigacion en destilacion on-policy: sirve como profesor de referencia reproducible para experimentos que comparen destilacion con y sin calentamiento SFT.
- Evaluacion de recetas de RL multimodal: al estar entrenado con GSPO sobre un subconjunto acotado de prompts, permite aislar el efecto del RL en percepcion visual frente al modelo base Qwen3.5-9B.
- Reproduccion de experimentos academicos: con datos, codigo y checkpoints publicos, un equipo puede replicar el pipeline completo y medir la contribucion de cada fase.
- Prototipado de asistentes visuales con requisitos de formato estricto: la instruccion de respuesta final en `\boxed{}` facilita el parseo automatico en pipelines de evaluacion o de extraccion de respuestas.
- Despliegue en infraestructura existente de Qwen3.5: al compartir arquitectura y procesador, se puede servir con vLLM o SGLang sin adaptaciones especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parametros, en FP16 se requieren aproximadamente 19 GB solo para pesos, mas memoria para el cache KV y el procesamiento de imagenes; en cuantizacion de 8 bits, unos 10 GB; en 4 bits, unos 6 GB. No se han publicado mediciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 con contexto limitado, y en GPUs de 16 GB o menos si se cuantiza, siempre que exista soporte de cuantizacion para la arquitectura (no confirmado en la informacion disponible).
- Opciones de despliegue: vLLM (`vllm serve ngqtrung/M3OPD-Warmup-Teacher-ImagePerception-9B --max-model-len 40960`), SGLang y Transformers, segun la model card. Soporte de llama.cpp u Ollama: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| M3OPD-Warmup-Teacher-ImagePerception-9B | 9,41 B | no disponible (ejemplo con 40.960) | imagen-texto | Apache 2.0 | Profesor de dominio con SFT + GSPO |
| Qwen/Qwen3.5-9B (modelo base) | 9 B (aprox.) | no disponible | imagen-texto | Apache 2.0 | Punto de partida sin post-entrenamiento especifico |
| M3OPD-Teacher-*-9B (variante sin calentamiento) | 9 B (aprox.) | no disponible | imagen-texto | Apache 2.0 | Misma receta sin la fase SFT de calentamiento |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de una receta de investigacion, no un asistente pulido para usuario final; su comportamiento esta optimizado para generar razonamientos de percepcion visual, no para conversacion general.
- No se han publicado evaluaciones de sesgo, toxicidad o robustez para este checkpoint.
- Riesgo de alucinacion inherente a los modelos generativos multimodales; no hay datos especificos de tasa de error en la informacion disponible.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingue homogeneo.
- El formato de respuesta esperado (linea de instruccion de formato y respuesta en `\boxed{}`) forma parte del regimen de entrenamiento; usarlo con otras convenciones puede degradar la calidad de salida.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B y de los datasets empleados.
- El numero de descargas (71) y de likes (0) es muy bajo, lo que sugiere escasa validacion externa hasta la fecha.
- La fecha de creacion (noviembre de 2026) y la referencia al paper arXiv:2611.23034 deben verificarse antes de citarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-Warmup-Teacher-ImagePerception-9B
- Paper: https://arxiv.org/abs/2611.23034
- Pagina del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Coleccion de checkpoints: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
