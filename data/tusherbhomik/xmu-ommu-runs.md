# tusherbhomik/xmu-ommu-runs

## Resumen

`tusherbhomik/xmu-ommu-runs` es una coleccion de checkpoints de experimentos de *machine unlearning* sobre el modelo vision-lenguaje LLaVA-1.5-7B, publicada por el usuario tusherbhomik. No se trata de un modelo entrenado para uso general, sino de artefactos de investigacion que recogen los resultados de aplicar tecnicas de desaprendizaje (gradient ascent, gradient difference, KL y NPO) sobre el benchmark multimodal MLLMU-Bench. El objetivo del estudio es evaluar hasta que punto un VLM puede "olvidar" identidades sinteticas memorizadas durante el preentrenamiento y el ajuste fino.

El modelo subyacente es LLaVA-1.5-7B (`llava-hf/llava-1.5-7b-hf`), que combina un modelo de lenguaje Vicuna-1.5 derivado de Llama-2-7B con un codificador visual CLIP ViT-L/14 de OpenAI. La arquitectura es la clasica de LLaVA: proyeccion lineal de los embeddings visuales al espacio del LLM y generacion condicionada por imagen y texto.

Su relevancia es puramente investigadora: proporciona puntos de control reproducibles para estudiar el olvido selectivo en modelos multimodales, un area emergente por sus implicaciones en privacidad, cumplimiento normativo y eliminacion de datos sensibles. El autor advierte explicitamente de que no es un lanzamiento pulido ni apto para produccion. El repositorio ocupa 32,3 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (Vicuna-1.5 / Llama-2-7B + CLIP ViT-L/14), `LlavaForConditionalGeneration` |
| Parametros totales | 7B (modelo de lenguaje; el codificador visual CLIP suma aproximadamente 0,3B adicionales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base LLaVA-1.5-7B emplea 4096 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (los pesos publicados son safetensors en precision completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base; no se declaran en la model card) |
| Licencia | llama2 (Llama 2 Community License Agreement), con componentes CLIP y Apache-2.0 para el codigo LLaVA |
| Formato de pesos | safetensors (`model-*.safetensors`), con `config.json` y ficheros de processor/tokenizer; incluye artefactos LoRA en algunas ejecuciones |

## Arquitectura y entrenamiento

La arquitectura es la de LLaVA-1.5-7B: un transformer decoder (Vicuna-1.5, basado en Llama-2-7B) acoplado a un vision transformer CLIP ViT-L/14 mediante una proyeccion lineal que mapea los tokens visuales al espacio de embeddings del LLM. El modelo procesa imagen y texto de forma conjunta y genera respuestas autoregresivas.

Sobre esta base, el repositorio contiene checkpoints resultantes de aplicar cuatro familias de algoritmos de unlearning: gradient ascent (GA), gradient difference (GD), KL y NPO (Negative Preference Optimization). Se organizan en rutas del tipo `train/<metodo>_<split>_.../model/model-*.safetensors`, con configuraciones y datos por ejecucion, y en algunos casos adaptadores LoRA. Los datos empleados son MLLMU-Bench, un benchmark de identidades sinteticas ficticias disenado para medir memorizacion y olvido en VLMs. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF o DPO, ya que el proceso es de desaprendizaje supervisado sobre el modelo ya ajustado.

## Capacidades

- Generacion de texto condicionada por imagen (image captioning, VQA, descripcion de escenas).
- Razonamiento multimodal basico heredado de LLaVA-1.5-7B.
- Conversacion multi-turno con contexto visual.
- Capacidad de *olvido selectivo* (objeto del estudio): los checkpoints post-unlearning deberian reducir la reproduccion de identidades sinteticas de MLLMU-Bench.
- Los checkpoints pre-unlearning reproducen deliberadamente el contenido sintetico memorizado, lo que constituye el fenomeno estudiado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues: no documentadas.
- Modo thinking, vision adicional, audio: no disponible (solo vision de entrada via CLIP).

## Casos de uso

- Investigacion en machine unlearning multimodal: usar los checkpoints como linea base reproducible para comparar metodos GA, GD, KL y NPO sobre el mismo benchmark y splits.
- Evaluacion de privacidad y cumplimiento: medir la eficacia del olvido de identidades sinteticas como proxy de la eliminacion de datos personales en VLMs desplegados.
- Reproducibilidad de experimentos: los checkpoints completos y las configuraciones por ejecucion permiten repetir los resultados del estudio sin reentrenar.
- Estudio de degradacion de capacidades: analizar como el unlearning afecta a tareas generales de VQA y captioning comparando checkpoints pre y post.
- Desarrollo de metodologias de auditoria: emplear los splits de forget/retain para construir pruebas de fuga de informacion en modelos vision-lenguaje.
- Analisis de adaptadores LoRA en unlearning: los artefactos LoRA incluidos permiten estudiar si el olvido se puede aislar en adaptadores de bajo rango sin tocar los pesos base.
- Docencia e investigacion academica: material de referencia para cursos o trabajos sobre alineamiento y eliminacion de conocimiento en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (MMLU, VQA, MLLMU-Bench scores, etc.) ni comparaciones numericas entre metodos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 14-16 GB para los pesos del LLM de 7B, mas el codificador CLIP y los estados de activacion; en la practica se recomienda 24 GB o mas para margen.
- La cuantizacion a 8 bits reduce el uso a unos 8-9 GB; a 4 bits, a unos 5-6 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: A100 40GB/80GB o H100 para evaluacion a gran escala de multiples checkpoints; RTX 4090 (24 GB) suficiente para inferencia fp16 de un checkpoint individual.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en fp16, o en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servir LLaVA; llama.cpp/Ollama requeririan conversion a GGUF no incluida en el repositorio.
- Latencia y throughput: no disponibles. El repositorio de 32,3 GB incluye multiples checkpoints, por lo que la carga de cada uno debe gestionarse por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xmu-ommu-runs (este) | 7B + CLIP ViT-L/14 | no disponible | Checkpoints de unlearning multimodal | llama2 | Hugging Face, 0 descargas |
| llava-hf/llava-1.5-7b-hf | 7B + CLIP ViT-L/14 | 4096 (modelo base) | VLM generalista | llama2 | Hugging Face, ampliamente usado |
| LLaVA-1.5-13B | 13B + CLIP ViT-L/14 | 4096 (modelo base) | VLM generalista de mayor tamano | llama2 | Hugging Face |
| Modelos de unlearning unimodal (p. ej. variantes sobre Llama-2) | 7B | variable | Unlearning solo texto | llama2 | Repositorios de investigacion |

La comparativa directa con alternativas de unlearning multimodal es limitada porque el ecosistema de benchmarks (MLLMU-Bench) es reciente y los checkpoints publicados de otros grupos no estan estandarizados. El modelo base LLaVA-1.5-7B es el referente inmediato y el punto de partida de todos los checkpoints aqui incluidos.

## Limitaciones y advertencias

- No es un modelo para produccion: el autor lo declara explicitamente como artefacto de investigacion.
- Los checkpoints pre-unlearning reproducen contenido de identidades sinteticas memorizadas; su uso fuera de investigacion es inapropiado.
- Riesgo de alucinacion heredado de LLaVA-1.5-7B y de Vicuna/Llama-2, sin mitigaciones adicionales documentadas.
- Sesgos conocidos del modelo base (Vicuna-1.5 y CLIP) no evaluados ni corregidos en este repositorio.
- Licencia Llama 2 Community License: restricciones para uso comercial, incluido el umbral de 700 millones de usuarios mensuales y las clausulas de uso aceptable.
- El codificador CLIP ViT-L/14 tiene su propia licencia de OpenAI; los datos de MLLMU-Bench se rigen por sus propios terminos.
- No se documentan idiomas soportados ni evaluaciones multilingues.
- Multiples checkpoints en un unico repositorio de 32,3 GB: requiere seleccionar y descargar ejecuciones concretas, no el repositorio completo, para un uso eficiente.
- Sin descargas ni validacion comunitaria: no hay evidencia externa de reproducibilidad mas alla de la publicada por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tusherbhomik/xmu-ommu-runs
- Modelo base LLaVA-1.5-7B: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Benchmark MLLMU-Bench: https://huggingface.co/datasets/MLLMMU/MLLMU-Bench
