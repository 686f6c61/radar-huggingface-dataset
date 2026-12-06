# ngqtrung/M3OPD-Teacher-ImageSTEM-9B

## Resumen

M3OPD-Teacher-ImageSTEM-9B es un ajuste fino del modelo multimodal Qwen3.5-9B desarrollado por Nguyen Quang Trung (junto con Hoang Phan, Shuo Sun, Longyin Zhang y AiTi Aw) como parte de la receta M3OPD-Reasoner, un procedimiento abierto de post-entrenamiento para razonamiento multimodal. Este checkpoint concreto actua como "profesor de dominio" especializado en problemas STEM a partir de imagenes (la carpeta `image_stem` del dataset M3OPD-RL-193K), y su proposito principal es servir de fuente para la destilacion on-policy multi-profesor hacia el modelo estudiante M3OPD-MOPD-9B.

El modelo parte directamente de Qwen3.5-9B sin fase previa de SFT (supervised fine-tuning) y aplica GSPO (Group Sequence Policy Optimization), una variante de optimizacion por politica, sobre prompts de razonamiento STEM con imagen. Conserva la arquitectura, tokenizer, processor y plantilla de chat del modelo base, por lo que es desplegable en los mismos entornos (Transformers, vLLM, SGLang). Cuenta con 9.409.813.744 parametros y una licencia Apache 2.0.

Su relevancia radica en que documenta y publica los artefactos intermedios de una receta de destilacion multi-profesor, algo poco habitual en la literatura abierta, y en que demuestra que es posible obtener un profesor de dominio competitivo mediante RL directo sin calentamiento supervisado. El paper asociado es arXiv:2611.23034.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-9B); tipo exacto no disponible |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en el ejemplo de despliegue con vLLM (`--max-model-len 40960`); contexto nativo del base no confirmado |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 18,8 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B: un transformer multimodal con capacidad de entrada imagen-texto, processor y plantilla de chat nativa de Qwen3.5. No se especifica en la informacion disponible si emplea attention lineal, decodificacion especulativa u otras innovaciones del base; lo unico confirmado es que reutiliza integramente la pila del modelo original, incluido el modo thinking de la plantilla de chat.

El entrenamiento sigue la receta M3OPD-Reasoner: se aplica GSPO (Group Sequence Policy Optimization) directamente sobre Qwen3.5-9B, sin fase de SFT de calentamiento, usando exclusivamente los prompts de la carpeta `image_stem` del dataset M3OPD-RL-193K. El objetivo es producir un profesor de dominio para STEM con imagenes que luego se destila, mediante MOPD (Multi-teacher On-Policy Distillation), en el estudiante M3OPD-MOPD-9B. El dataset complementario M3OPD-SFT-1.35M (1,35 millones de ejemplos) forma parte de la receta global, aunque este checkpoint concreto no lo usa en su fase de RL. La evaluacion se realiza con la plantilla nativa de Qwen3.5, thinking activado, sin system prompt y con una linea de formato de respuesta tipo "Put your final answer within \boxed{}.".

## Capacidades

- Razonamiento multimodal sobre imagenes: resolucion de problemas STEM (matematicas, ciencia, ingenieria) a partir de figuras, diagramas y capturas.
- Generacion de texto y razonamiento paso a paso con modo thinking activado por defecto en la plantilla de chat.
- Respuesta con formato estructurado mediante cajas LaTeX (`\boxed{}`), adecuada para evaluacion automatica.
- Soporte de conversaciones multi-turno a traves de la plantilla de chat de Qwen3.5.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente; el modo thinking sugiere cadenas de razonamiento largas, pero no se confirma soporte de agentes.
- Capacidad especial: actua como profesor de dominio para destilacion, no como modelo de proposito general optimizado para despliegue en produccion.

## Casos de uso

- Destilacion on-policy multi-profesor: generar trayectorias de alta calidad sobre prompts STEM con imagen para entrenar al estudiante M3OPD-MOPD-9B, que es el uso principal declarado por el autor.
- Generacion de datos sinteticos de razonamiento STEM: producir pares pregunta-respuesta con cadenas de razonamiento y respuesta final en `\boxed{}` para ampliar datasets de entrenamiento de otros modelos.
- Evaluacion de pipelines de razonamiento multimodal: servir como referencia (teacher) contra la que medir el rendimiento del estudiante en tareas de STEM con imagen.
- Investigacion en RL para modelos multimodales: al partir de GSPO sin SFT, es un punto de comparacion util para estudiar el efecto del calentamiento supervisado en el ajuste por politica.
- Reproduccion de la receta M3OPD-Reasoner: el checkpoint permite replicar el pipeline completo con los datasets M3OPD-SFT-1.35M y M3OPD-RL-193K publicados.
- Prototipado de asistentes educativos STEM: con 9B parametros y contexto de hasta 40.960 tokens, puede procesar enunciados con varias figuras y explicaciones largas en un solo prompt.
- Analisis de diagramas tecnicos en entornos de investigacion: al estar entrenado sobre la carpeta `image_stem`, es adecuado para figuras cientificas, graficos y esquemas de ingenieria, aunque no se documentan metricas especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 19 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda al menos 24 GB para contexto corto y 40-48 GB para contexto largo.
- VRAM en cuantizacion de 8 bits: alrededor de 10-11 GB de pesos; en 4 bits, alrededor de 5-6 GB, aunque no se publican variantes GGUF oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para contexto completo de 40.960 tokens; RTX 4090 (24 GB) puede servir en BF16 con contexto moderado o en cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion o contexto reducido; en GPUs de 16 GB solo con cuantizacion agresiva.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve ngqtrung/M3OPD-Teacher-ImageSTEM-9B --max-model-len 40960`), SGLang y Transformers. No se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M3OPD-Teacher-ImageSTEM-9B | 9,41 B | 40.960 (config. de despliegue) | Profesor de dominio STEM multimodal via GSPO | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | ~9 B | no disponible en la informacion | Modelo base multimodal de proposito general | Apache 2.0 (segun el autor) | Hugging Face |
| M3OPD-MOPD-9B | ~9 B (no confirmado) | no disponible | Estudiante destilado multi-profesor | no disponible | Hugging Face (coleccion M3OPD-Reasoner) |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estos modelos.

## Limitaciones y advertencias

- Es un checkpoint intermedio de una receta de destilacion: su proposito es actuar como profesor, no como asistente de produccion; su comportamiento fuera del dominio STEM con imagen no esta caracterizado.
- No se documentan evaluaciones de sesgo, toxicidad o robustez; se heredan los sesgos del modelo base Qwen3.5-9B.
- Riesgo de alucinacion en razonamiento multimodal: no hay datos publicados sobre tasas de error ni calibracion.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- El contexto de 40.960 tokens aparece solo como configuracion de despliegue en vLLM; no se confirma que sea la longitud nativa del modelo.
- Requiere seguir el formato de la plantilla nativa de Qwen3.5 (thinking activado, sin system prompt, linea de formato de respuesta) para reproducir el comportamiento esperado; desviarse puede degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor la vincula a la del modelo base; conviene verificar los terminos de Qwen3.5-9B antes de un despliegue comercial.
- No hay variantes cuantizadas oficiales ni resultados de benchmarks, lo que dificulta la planificacion de capacidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-Teacher-ImageSTEM-9B
- Paper: https://arxiv.org/abs/2611.23034
- Pagina del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset M3OPD-SFT-1.35M: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset M3OPD-RL-193K: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Modelo estudiante M3OPD-MOPD-9B: https://huggingface.co/ngqtrung/M3OPD-MOPD-9B
- Coleccion M3OPD-Reasoner: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
