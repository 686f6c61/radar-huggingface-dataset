# OmTheLast/jee-solver-experimental-mlx-adapters

## Resumen

Jee-solver-experimental-mlx-adapters es un archivo de investigación publicado por el usuario OmTheLast que contiene cinco adaptadores LoRA entrenados sobre la versión cuantizada a 4 bits del modelo Qwen3.5-9B para MLX (mlx-community/Qwen3.5-9B-4bit). El objetivo del proyecto es explorar si un ajuste fino ligero puede mejorar la resolución de problemas del examen de ingreso a ingeniería indio (JEE), cubriendo matemáticas, física y química. El autor declara explícitamente que ningún checkpoint de esta serie ha sido promovido como un solucionador mejorado: es un archivo de progresión experimental, incluidas las regresiones.

El modelo base es un transformer multimodal de 9.000 millones de parámetros con capacidades de imagen-texto-a-texto (pipeline image-text-to-text), lo que permite procesar enunciados con figuras o diagramas. Los adaptadores son específicos de MLX-VLM, no adaptadores PEFT estándar, y el codificador visual y los pesos base permanecieron congelados durante todo el entrenamiento. El repositorio no aloja el modelo base: solo los tensores LoRA entrenables, la configuración del adaptador y scripts de carga local para Apple Silicon.

La relevancia de esta ficha es doble: por un lado, documenta un caso de estudio metodológico sobre evaluación rigurosa de adaptadores (reglas de selección congeladas, umbrales predeclarados, separación entre selección local y promoción); por otro, sirve como referencia práctica para quien quiera reproducir el flujo de carga de adaptadores LoRA sobre MLX-VLM en un Mac con Apple Silicon. La licencia Apache-2.0 del modelo base se mantiene, aunque el paquete contiene únicamente adaptadores y código auxiliar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con adaptadores LoRA sobre Qwen3.5-9B; el codificador visual y los pesos base permanecen congelados |
| Parametros totales | 9.000 millones (modelo base); los adaptadores LoRA son de rango 4 y ocupan un espacio reducido |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la evaluación usó un límite de 4.096 tokens de salida) |
| Tipos de cuantizacion | base en 4 bits (MLX); los adaptadores se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter.safetensors) más configuración JSON propia del proyecto (jee_adapter.json), no compatible con PEFT estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Qwen3.5 con 9.000 millones de parámetros, cuantizado a 4 bits para su ejecución en MLX. Sobre él se entrenaron cinco adaptadores LoRA de rango 4 aplicados a capas MLP seleccionadas del modelo de lenguaje; el codificador visual y el resto de pesos permanecieron congelados. La configuración exacta del alcance, rango y escala de cada adaptador se recoge en el archivo jee_adapter.json, que es específico de MLX-VLM y no sigue el formato PEFT.

Los datos de entrenamiento consistieron en 30 o 60 familias de preguntas de JEE revisadas por el autor, repartidas entre matemáticas, física y química y equilibradas entre los niveles Main y Advanced. No se especifica el número de tokens ni la composición detallada del dataset. La evaluación se realizó sobre una porción de desarrollo de 12 preguntas (Validation01) con semilla 0, temperatura 0, límite de 4.096 tokens de salida y un plazo de 240 segundos. Las variantes exploradas incluyen reliable01 (30 familias, 3 capas, pasos 30/60/90), coverage16 (30 familias, 16 capas, paso 60) y data60 (60 familias, 3 capas, paso 60). No se empleó RLHF ni DPO; el ajuste es supervisado mediante LoRA.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa enunciados de imagen y texto combinados, adecuado para problemas con diagramas o figuras.
- Resolución de problemas de matemáticas, física y química de nivel JEE, con respuestas finales estrictas y puntuación de procedimiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modelo base puede razonar, pero los adaptadores no han sido validados para flujos agénticos.
- Capacidades multilingües: no disponibles en la información proporcionada; el entrenamiento se centró en preguntas de JEE en inglés.
- Capacidad especial: modo de razonamiento del modelo base Qwen3.5 (etiquetas think), no evaluado de forma específica en los adaptadores.

## Casos de uso

- Investigación sobre ajuste fino eficiente: el repositorio permite reproducir el entrenamiento de adaptadores LoRA de rango 4 sobre un modelo de 9B cuantizado a 4 bits en MLX, útil para estudiar el impacto del alcance de capas y del número de familias de datos.
- Evaluación metodológica de checkpoints: sirve como ejemplo de diseño de reglas de selección congeladas y umbrales predeclarados, útil para equipos que necesiten evitar la selección oportunista de checkpoints.
- Tutoría de problemas de JEE en local: un Mac con Apple Silicon puede cargar el modelo base y un adaptador para generar explicaciones paso a paso de problemas de matemáticas, física y química, sin depender de una API externa.
- Prototipado de asistentes educativos multimodales: el pipeline image-text-to-text permite procesar fotografías de enunciados con figuras, un escenario habitual en exámenes de ingeniería.
- Reproducción de entornos MLX-VLM: el script load_mlx.py y las comprobaciones de nombres y formas de tensores sirven para validar la compatibilidad de adaptadores en versiones concretas de MLX (0.32.2) y MLX-VLM (0.7.1).
- Docencia e investigación sobre evaluación de LLM: la tabla de progresión con regresiones y el historial de experimentos son material útil para cursos sobre evaluación rigurosa de modelos.
- Despliegue web experimental: la conversión a ONNX WebGPU publicada en un repositorio separado permite probar el modelo base y los adaptadores en navegador, aunque el soporte móvil no está verificado.

## Benchmarks y rendimiento

Los resultados proceden de una porción de desarrollo de 12 preguntas (Validation01) con semilla 0, temperatura 0, límite de 4.096 tokens de salida y plazo de 240 segundos. La puntuación de procedimiento es una valoración del coordinador (válido=2, parcial=1, inválido=0), no una certificación externa. Las puntuaciones de respuestas son estrictas.

| Condición | Exposición de entrenamiento | Respuestas estrictas | Puntos de procedimiento | Límites de tokens |
|---|---|---:|---:|---:|
| Base sin cambios | — | 7/12 | 17/24 | 5 |
| reliable01-step030 | 30 familias · 3 capas · paso 30 | 7/12 | 16/24 | 4 |
| reliable01-step060 | 30 familias · 3 capas · paso 60 | 7/12 | 18/24 | 5 |
| reliable01-step090 | 30 familias · 3 capas · paso 90 | 7/12 | 17/24 | 5 |
| coverage16-step060 | 30 familias · 16 capas · paso 60 | 8/12 | 14/24 | 2 |
| data60-step060 | 60 familias · 3 capas · paso 60 | 7/12 | 16/24 | 5 |

Ningún adaptador superó el umbral predeclarado de 21/24 en puntos de procedimiento para desempatar con la base en respuestas. La muestra de 12 preguntas es demasiado pequeña para sostener afirmaciones amplias de precisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 9B en 4 bits requiere aproximadamente 5-6 GB de memoria unificada, más overhead del runtime MLX y del codificador visual; los adaptadores añaden un consumo despreciable.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (el autor verificó en un Mac de 64 GiB); no se proporcionan datos para A100, H100 o RTX 4090, ya que el paquete es específico de MLX.
- Compatibilidad con GPU de consumo: sí, en Macs con Apple Silicon; no está pensado para GPUs NVIDIA de consumo en su formato actual.
- Opciones de despliegue: MLX y MLX-VLM en local (versiones probadas MLX 0.32.2 y MLX-VLM 0.7.1); conversión separada a ONNX Runtime WebGPU para navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación usó un plazo de 240 segundos por pregunta y un límite de 4.096 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jee-solver-experimental-mlx-adapters | 9B (base) + LoRA rango 4 | no disponible | imagen-texto-a-texto | Apache-2.0 | Adaptadores en Hugging Face; base en mlx-community |
| Qwen3.5-9B (base sin cambios) | 9B | no disponible | imagen-texto-a-texto | Apache-2.0 | Hugging Face (Qwen/Qwen3.5-9B) |
| Qwen3.5-9B-4bit (MLX) | 9B | no disponible | imagen-texto-a-texto | Apache-2.0 | Hugging Face (mlx-community) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Ningún checkpoint de esta serie ha sido promovido como solucionador de JEE validado; los cinco adaptadores son experimentales y el autor recomienda no elegir uno solo porque una métrica parezca mejor.
- La muestra de evaluación es de 12 preguntas, insuficiente para sostener afirmaciones generales de precisión; además, se usó repetidamente para seleccionar checkpoints, por lo que no constituye evidencia independiente.
- Los adaptadores son específicos de MLX-VLM y no son compatibles con PEFT estándar; requieren el modelo base fijado en la revisión 8b2b98c00a6b4d291155e4890773ca8f769aee53.
- El codificador visual y los pesos base permanecieron congelados, por lo que los errores de imagen del modelo original persisten.
- No se incluyen preguntas originales del examen ni soluciones; el repositorio contiene solo tensores LoRA, configuración y código auxiliar.
- La certificación por expertos de las materias y las pruebas de generalización más amplias están pendientes.
- El soporte para móviles en la versión web no está verificado; la verificación de escritorio se hizo en un Mac de 64 GiB.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; al tratarse de un modelo base de propósito general, persisten los sesgos del preentrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para producción educativa sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/OmTheLast/jee-solver-experimental-mlx-adapters
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3.5-9B-4bit
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Pesos y comprobaciones para navegador (ONNX WebGPU): https://huggingface.co/OmTheLast/LlamaJEE-9B-ONNX-WebGPU
- Demo web: https://ompatnaik.com/llamajee/
- Historial de experimentos: EXPERIMENT_HISTORY.md (incluido en el repositorio)
- Script de carga local: load_mlx.py (incluido en el repositorio)
