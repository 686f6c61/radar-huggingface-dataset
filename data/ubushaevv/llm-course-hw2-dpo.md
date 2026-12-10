# ubushaevv/llm-course-hw2-dpo

## Resumen

`ubushaevv/llm-course-hw2-dpo` es un ajuste fino por DPO (Direct Preference Optimization) del modelo `HuggingFaceTB/SmolLM-135M-Instruct`, desarrollado por el usuario ubushaevv como entrega de un trabajo de curso (HW2) sobre entrenamiento de modelos de lenguaje. No se trata de un modelo de propósito general nuevo, sino de un ejercicio académico que aplica DPO "desde cero" sobre el dataset `HumanLLMs/Human-Like-DPO-Dataset`, usando el propio SmolLM-135M-Instruct como política y como referencia congelada.

El modelo resuelve un problema muy acotado: demostrar la implementación correcta de la pérdida DPO, el formateo de chat, la tokenización y el enmascarado de log-probabilidades de secuencia. Su relevancia es, por tanto, didáctica y de reproducibilidad: sirve como referencia mínima (135 millones de parámetros, ~0,5 GB en safetensors) para quien quiera estudiar cómo se alinea un modelo pequeño con preferencias humanas sin infraestructura pesada.

Arquitectura transformer decoder-only de SmolLM, 134.515.008 parámetros totales y licencia no especificada en la model card. Al no publicarse resultados cuantitativos, idiomas soportados ni detalles del dataset más allá de su nombre, la ficha se limita a lo verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la del modelo base SmolLM-135M-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM-135M-Instruct`, un transformer decoder-only de 135 millones de parámetros. Sobre esa base se aplica un entrenamiento DPO en el que el modelo base actúa simultáneamente como política inicial y como referencia congelada, de modo que la optimización empuja la política a preferir las respuestas elegidas frente a las rechazadas del dataset `HumanLLMs/Human-Like-DPO-Dataset`. El notebook asociado implementa el formateo de chat, la tokenización, la pérdida DPO y el cálculo de log-probabilidades de secuencia enmascaradas, lo que indica que el enmascarado se aplica sobre los tokens de prompt para computar solo los tokens de respuesta.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros (beta de DPO, tasa de aprendizaje, épocas) ni si hubo etapas previas de SFT. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.); el interés técnico reside en la implementación correcta del pipeline DPO sobre un modelo pequeño.

## Capacidades

- Generación de texto conversacional, heredada del modelo base instruido.
- Alineación de preferencias mediante DPO: el modelo ha sido optimizado para preferir respuestas del estilo del dataset `Human-Like-DPO-Dataset`.
- Formateo de chat soportado por el tokenizer incluido en el repositorio.
- Compatibilidad con `transformers`, `text-generation-inference` y endpoints compatibles (según los tags del repositorio).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles (no declaradas).
- No se documenta ningún modo "thinking" ni etiquetas think.

## Casos de uso

- Estudio de DPO en un entorno mínimo: usar el repositorio como referencia reproducible para entender la pérdida DPO, el enmascarado de log-probabilidades y el formateo de pares elegido/rechazado en un modelo de 135 M.
- Docencia y trabajos de curso: servir de ejemplo completo (código + pesos + tokenizer) para asignaturas de ajuste fino y alineación.
- Experimentos de alineación a pequeña escala: comparar cualitativamente las respuestas del modelo base frente a las del modelo tras DPO para medir el efecto del entrenamiento.
- Prototipado de pipelines de preferencias: validar infraestructura de entrenamiento DPO (data loading, tokenización, cálculo de recompensas implícitas) antes de escalar a modelos mayores.
- Inferencia ligera en CPU o GPU de gama baja: con ~0,5 GB de pesos, es viable para demos y pruebas de integración con `transformers` o `text-generation-inference`.
- Pruebas de integración de endpoints compatibles: validar el despliegue de un modelo conversacional pequeño en entornos de CI o sandbox sin coste de GPU significativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, ~0,54 GB solo de pesos (134,5 M × 4 bytes); en fp16/bf16, ~0,27 GB; en cuantización de 8 bits, ~0,14 GB. El consumo real añade memoria para el contexto y el runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU para inferencia de baja concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (AutoModelForCausalLM + AutoTokenizer), `text-generation-inference` (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se han publicado pesos GGUF, por lo que llama.cpp/Ollama requerirían conversión propia.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ubushaevv/llm-course-hw2-dpo | 134,5 M | no disponible | no disponible | Hugging Face | DPO académico sobre SmolLM-135M-Instruct |
| HuggingFaceTB/SmolLM-135M-Instruct | 135 M | no confirmado en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base instruido, sin DPO adicional |
| SmolLM2-135M-Instruct | 135 M | no confirmado en esta ficha | no disponible en esta ficha | Hugging Face | Generación posterior de SmolLM; referencia de la familia |

No se dispone de datos de rendimiento comparativo para este modelo; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de 135 M de parámetros: capacidad de razonamiento, conocimiento factual y coherencia limitadas en comparación con modelos de mayor tamaño.
- Riesgo elevado de alucinación, inherente a modelos pequeños y agravado por la falta de evaluación publicada.
- Licencia no especificada: no puede asumirse uso comercial; es necesario contactar con el autor o consultar el repositorio antes de cualquier despliegue en producción.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Entrenamiento académico sobre un único dataset de preferencias: posible sobreajuste al estilo de `Human-Like-DPO-Dataset` y sesgos heredados del modelo base y del dataset.
- Sin benchmarks ni evaluaciones cuantitativas publicadas: no hay evidencia de mejora medible frente al modelo base.
- Sin pesos cuantizados publicados: el despliegue en llama.cpp/Ollama requiere conversión manual.
- Contexto máximo no documentado en la model card; conviene verificar la configuración del tokenizer y del modelo base antes de usarlo con secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ubushaevv/llm-course-hw2-dpo
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-135M-Instruct
- Dataset de preferencias: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
