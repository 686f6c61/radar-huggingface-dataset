# ngqtrung/M3OPD-Warmup-Teacher-ImageSTEM-9B

## Resumen

M3OPD-Warmup-Teacher-ImageSTEM-9B es un modelo multimodal de tipo image-text-to-text desarrollado por Nguyen Quang Trung (usuario ngqtrung) como parte del recetario de investigacion M3OPD-Reasoner, orientado al post-entrenamiento de razonamiento multimodal mediante destilacion on-policy con multiples profesores. Se trata de un "profesor de dominio" especializado en problemas STEM a partir de imagenes: parte del modelo base Qwen3.5-9B, recibe un calentamiento SFT sobre los datos de imagen-STEM de M3OPD-SFT-1.35M y despues se afina con GSPO sobre los prompts de imagen-STEM de M3OPD-RL-193K.

El modelo resuelve un problema concreto del pipeline de destilacion: generar trayectorias de razonamiento de alta calidad en el dominio visual-STEM que sirvan como senal para entrenar un modelo estudiante. No es un modelo final de proposito general, sino una pieza intermedia de una receta de investigacion reproducible, con pesos publicados en abierto bajo licencia Apache 2.0.

Con 9.409.813.744 parametros totales (arquitectura densa, sin mezcla de expertos) y herencia directa de la arquitectura, tokenizer, processor y plantilla de chat de Qwen3.5-9B, el modelo se ejecuta en los mismos entornos que el base (Transformers, vLLM, SGLang) y admite contextos de hasta 40.960 tokens segun la configuracion de servicio sugerida por el autor. Su relevancia actual radica en que documenta de forma abierta una variante concreta de la receta M3OPD (profesores con warm-up), permitiendo reproducir y comparar el efecto del calentamiento SFT frente a los profesores sin warm-up de la receta principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (herencia de Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (valor usado en el ejemplo de despliegue del autor) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B: un transformer denso de aproximadamente 9.400 millones de parametros con torre visual y proyeccion multimodal, plantilla de chat nativa con modo de razonamiento (thinking) habilitado. No se documentan en la informacion disponible detalles adicionales sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni configuracion del encoder de vision.

El entrenamiento sigue la receta M3OPD-Reasoner en su variante "warm-up": primero un ajuste supervisado (SFT) sobre los datos de imagen-STEM del dataset M3OPD-SFT-1.35M (1,35 millones de ejemplos en total, repartidos por dominios) y despues un refinamiento con GSPO (Group Sequence Policy Optimization, una variante de optimizacion por politica) sobre los prompts de imagen-STEM de M3OPD-RL-193K (193.000 prompts de RL, carpeta `image_stem`). La innovacion metodologica del trabajo es la destilacion on-policy con multiples profesores de dominio, donde este checkpoint actua como profesor especializado en STEM visual. El autor indica que la receta principal usa los profesores sin warm-up (serie M3OPD-Teacher-*-9B), por lo que este modelo es una comparativa controlada del efecto del calentamiento SFT.

## Capacidades

- Razonamiento multimodal sobre imagenes: resolucion de problemas STEM (matematicas, fisica, quimica, etc.) a partir de figuras, diagramas y enunciados visuales.
- Generacion de cadenas de razonamiento largas con modo thinking habilitado y formato de respuesta final delimitado (por ejemplo, `\boxed{}`).
- Generacion de texto conversacional multi-turno mediante la plantilla de chat de Qwen3.5.
- Destilacion on-policy: produccion de trayectorias de razonamiento de alta calidad para entrenar modelos estudiantes.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen3.5-9B (no cuantificadas en la informacion disponible).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo thinking permite cadenas de razonamiento extensas.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de datos de entrenamiento para STEM visual: el modelo produce soluciones razonadas paso a paso sobre problemas con imagen que pueden filtrarse y usarse como datos SFT para un estudiante mas pequeno, aprovechando su condicion de profesor de dominio.
- Destilacion on-policy: durante el entrenamiento del estudiante, este profesor evalua y genera trayectorias sobre los mismos prompts que ve el estudiante, lo que reduce la discrepancia de distribucion respecto a la destilacion offline.
- Reproduccion de investigacion: sirve para replicar el experimento de ablacion "con warm-up" frente a los profesores sin warm-up de la serie M3OPD-Teacher-*-9B y medir el impacto del SFT previo en el rendimiento final.
- Evaluacion comparativa de recetas de RL: al compartir base y datos con otros checkpoints de la coleccion M3OPD-Reasoner, permite aislar el efecto de GSPO frente a otras variantes de optimizacion.
- Asistente de resolucion de ejercicios STEM con imagen: desplegado con vLLM o SGLang, puede atender consultas de estudiantes que adjuntan fotografias de problemas, con contexto suficiente (40.960 tokens) para enunciados largos y conversaciones multi-turno.
- Prototipado de pipelines multimodales: al mantener la plantilla de chat y el processor de Qwen3.5-9B, se integra sin cambios en infraestructuras ya construidas para el modelo base, lo que acelera la experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18,8 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda al menos 24 GB para contextos cortos y 40-48 GB para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para despliegue comodo con contexto completo; RTX 4090 24 GB puede servir en BF16 con contextos moderados o mediante cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB con contextos limitados; en GPUs de 16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: Transformers, vLLM (`vllm serve ngqtrung/M3OPD-Warmup-Teacher-ImageSTEM-9B --max-model-len 40960`) y SGLang, segun indica la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M3OPD-Warmup-Teacher-ImageSTEM-9B | 9,41 B (denso) | 40.960 tokens (config. sugerida) | Profesor de dominio STEM visual con warm-up SFT + GSPO | Apache 2.0 | Hugging Face |
| M3OPD-Teacher-*-9B (receta principal) | ~9,4 B (denso) | no disponible | Profesor de dominio sin warm-up SFT | Apache 2.0 (heredada) | Coleccion M3OPD-Reasoner en Hugging Face |
| Qwen3.5-9B (modelo base) | ~9,4 B (denso) | no disponible en la informacion | Modelo multimodal generalista | Apache 2.0 | Hugging Face |

La comparacion relevante es interna a la coleccion M3OPD-Reasoner: este checkpoint se diferencia de los profesores sin warm-up unicamente por el paso SFT previo al GSPO, lo que lo convierte en la referencia para medir el efecto del calentamiento. Frente al Qwen3.5-9B base, la diferencia es el post-entrenamiento especializado en STEM visual.

## Limitaciones y advertencias

- Es un checkpoint de investigacion intermedio (profesor de destilacion), no un asistente pulido para produccion; el autor no lo presenta como modelo final.
- No se han publicado evaluaciones de benchmarks, sesgos ni tasas de alucinacion en la informacion disponible.
- Idiomas soportados no documentados: el comportamiento multilingue depende del modelo base y no esta verificado.
- Riesgo de alucinacion en razonamiento STEM: al ser un modelo generativo de cadenas de razonamiento, puede producir pasos plausibles pero incorrectos, especialmente en problemas con figuras ambiguas.
- La ventana de contexto de 40.960 tokens es la usada en el ejemplo de despliegue, no necesariamente el maximo arquitectonico del modelo base.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones y posibles limitaciones del Qwen3.5-9B; conviene revisar la licencia del base para usos concretos.
- El formato de respuesta esperado (linea de formato tras la pregunta, por ejemplo `\boxed{}`) debe respetarse para obtener resultados comparables a los del paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-Warmup-Teacher-ImageSTEM-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://arxiv.org/abs/2611.23034
- Pagina del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Coleccion M3OPD-Reasoner: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
