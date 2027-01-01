# Zephyr-M/saltic-coder

## Resumen

Saltic Coder es un ajuste fino (fine-tuning) del modelo Gemma 4 E2B de Google, desarrollado por el usuario Zephyr-M, especializado en la generación de código en Saltic, un lenguaje de programación compilado a código nativo del procesador. El modelo parte de la base `unsloth/gemma-4-E2B-it` y se ha entrenado mediante QLoRA con Unsloth y refuerzo con GRPO sobre datos generados y curriculares de Saltic.

La propuesta principal es que el conocimiento del lenguaje resida en los pesos del modelo, de modo que no sea necesario incluir documentación ni ejemplos en el contexto para generar programas correctos. La versión publicada `full-v0.2` reporta un 85,7 % de pass@1 y un 92,9 % de pass@4 en la primera etapa del benchmark propio `saltic-bench-r1` (14 tareas), frente a un 0 % de la base sin ajustar.

El modelo se distribuye en formato GGUF en precisión BF16 (8,7 GB) y como adaptador LoRA de rango 64, con licencia Apache 2.0 y soporte de los idiomas ruso e inglés. Es relevante para quienes trabajan con lenguajes de programación de nicho y quieren desplegar un asistente de código pequeño y local, sin depender de documentación en contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), ajuste fino con QLoRA y GRPO |
| Parametros totales | Aproximadamente 2 mil millones de parametros activos (base Gemma 4 E2B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (nativa); el autor indica que las cuantizaciones agresivas como 4 bits degradan el sintaxis de Saltic |
| Idiomas soportados | Ruso (ru) e ingles (en); el codigo generado es en Saltic |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16) y adaptador LoRA (safetensors) |

## Arquitectura y entrenamiento

El modelo se construye sobre Gemma 4 E2B, un transformer de aproximadamente 2 mil millones de parámetros activos. El ajuste se realizó con QLoRA mediante Unsloth, con rango 64 en la versión `full-v0.2`, y un proceso de autoaprendizaje con GRPO (Group Relative Policy Optimization) de 150 minutos. El entrenamiento se llevó a cabo en una GPU T4 gratuita de Kaggle.

El conjunto de datos inicial (v0.1) constaba de unas 200 mil líneas de código Saltic y 4.466 ejemplos de tipo «archivo» y «habilidad». Versiones posteriores incorporaron 205 programas canónicos de entrenamiento, 400 ejemplos antiguos, 205 tareas y 408 correcciones basadas en errores reales del compilador. El autor documenta que el conocimiento del lenguaje reside principalmente en el adaptador LoRA de bajo rango y que las cuantizaciones agresivas (como 4 bits) dañan primero esa capa, provocando confusión de sintaxis.

## Capacidades

- Generación de código en el lenguaje Saltic, compilable a código nativo del procesador.
- Conocimiento del lenguaje incorporado en los pesos, sin necesidad de documentación en el contexto.
- Soporte de generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad multilingüe en ruso e inglés para instrucciones y diálogo.
- Entrenamiento con GRPO sobre recompensa basada en compilación correcta y resolución de tareas del benchmark.
- Entrega como adaptador LoRA reutilizable sobre la base Gemma 4 E2B-it.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso explícito.

## Casos de uso

- Generación de programas Saltic en pipelines de desarrollo: el modelo puede producir código compilable (96,4 % de tasa de compilación en la etapa 1 del benchmark) sin que el desarrollador tenga que adjuntar documentación del lenguaje.
- Asistente local de código para lenguajes de nicho: al ser un modelo de aproximadamente 2 mil millones de parámetros en GGUF BF16 de 8,7 GB, puede ejecutarse en una estación de trabajo sin conexión y generar código Saltic en entornos aislados.
- Educación y prototipado con Saltic: el modelo puede servir para generar ejemplos y ejercicios del lenguaje, útil para autores de documentación o cursos que necesitan muestras canónicas de código.
- Validación automática en CI: al integrarse con el compilador de Saltic, las salidas del modelo pueden compilarse y verificarse, permitiendo filtrar generaciones antes de incorporarlas a un repositorio.
- Fine-tuning posterior: el adaptador LoRA de rango 64 publicado permite continuar el entrenamiento sobre datos propios de proyectos Saltic sin partir de la base.
- Experimentación en investigación sobre autoaprendizaje con refuerzo: el autor documenta curvas de recompensa GRPO y comparativas entre versiones, lo que convierte al modelo en un caso práctico para estudiar GRPO en modelos pequeños.
- Evaluación de técnicas QLoRA/Unsloth en hardware de bajo coste: el entrenamiento se realizó en una T4 gratuita, por lo que el modelo puede replicarse como referencia para quienes quieran ajustar modelos de 2B en recursos limitados.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) en el benchmark `saltic-bench-r1`, etapa 1 (14 tareas):

| Metrica | Valor |
|---|---|
| pass@1 | 85,7 % |
| pass@4 | 92,9 % |
| Tasa de compilacion | 96,4 % |

Comparativa de versiones documentada por el autor (etapa 1 · conjunto completo de 50 tareas):

| Version | Pass@1 etapa 1 · 50 tareas | Compila etapa 1 · 50 tareas |
|---|---|---|
| full-v0.2 | 86 % · 42 % | 86 % |
| full-v0.1 | 61 % · 31 % | 76 % |
| v0.7 | 73 % · 42 % | 85 % |
| v0.6 | 79 % · 40 % | 88 % |
| v0.5 | 79 % · 44 % | 95 % · 77 % |
| v0.4 | 64 % · 41 % | 82 % · 78 % |
| v0.4-r64-sft | 68 % | 89 % |
| v0.3 | 57 % | 86 % |
| v0.2 | 50 % | 73 % |
| v0.1 | 0 % | 39 % |
| Base Gemma 4 E2B | 0 % | 0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo BF16 GGUF ocupa 8,7 GB; se requiere aproximadamente 10-12 GB de VRAM en GPUs con margen para el contexto. No se documentan cuantizaciones oficiales más pequeñas; el autor indica que las cuantizaciones agresivas (4 bits) degradan la sintaxis de Saltic.
- GPU recomendadas: cualquier GPU con 12 GB o más de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). El entrenamiento original se realizó en una T4 de 16 GB (Kaggle).
- Cabe en GPU de consumo: sí, en GPUs con al menos 12 GB de VRAM ejecutando BF16.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, vLLM y llama-quantize para generar cuantizaciones propias a partir del BF16. El adaptador LoRA puede cargarse con bibliotecas compatibles con PEFT sobre Gemma 4 E2B-it.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Especializacion |
|---|---|---|---|---|---|
| Saltic Coder (full-v0.2) | ~2B activos | No disponible | Apache 2.0 | Hugging Face (GGUF + LoRA) | Codigo en Saltic sobre Gemma 4 E2B |
| Gemma 4 E2B-it (base) | ~2B activos | No disponible | Terminos de Gemma | Hugging Face | Proposito general, sin conocimiento de Saltic (0 % en benchmark) |
| Saltic Coder v0.5 | ~2B activos | No disponible | Apache 2.0 | Hugging Face (tag v0.5) | Version anterior con mejor pass@1 en 50 tareas (44 %) |
| Modelos de codigo de ~2B (genericos) | ~2B | No disponible | Variable | HF / Ollama | No entrenados en Saltic |

Los benchmarks comparativos estándar no están disponibles para ninguna de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento altamente especializado: el modelo está entrenado específicamente en Saltic; su rendimiento fuera de ese lenguaje no está documentado.
- Cuantización sensible: el autor advierte que las cuantizaciones agresivas como 4 bits degradan el sintaxis y que las cuantizaciones deben hacerse a partir del BF16 con llama-quantize.
- Resultados no verificados: los benchmarks `pass@1`, `pass@4` y tasa de compilación están marcados como no verificados y provienen del autor.
- Riesgo de alucinación de sintaxis: en versiones tempranas (v0.1) el modelo inventaba sintaxis; versiones más recientes lo corrigen pero la naturaleza del lenguaje de nicho implica riesgo persistente.
- Idioma: el soporte bilingüe se limita a ruso e inglés; no hay evidencia de soporte en castellano u otros idiomas.
- Longitud de contexto no documentada, lo que complica estimar comportamiento en tareas de código extensas.
- Tamaño del repositorio de 123,4 GB, lo que incluye múltiples versiones históricas en tags; el archivo de la versión principal es de 8,7 GB.
- El ajuste se realizó sobre hardware modesto (T4 gratuita), lo que puede limitar el alcance y la calidad de los datos de entrenamiento.
- Licencia Apache 2.0 declarada por el autor; aunque la base Gemma 4 E2B-it está sujeta a los términos de Gemma, el autor ha declarado Apache 2.0, lo que conviene verificar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zephyr-M/saltic-coder
- Repositorio del lenguaje Saltic: https://github.com/zephyr-m/saltic
- Adaptador LoRA: https://huggingface.co/Zephyr-M/saltic-coder/tree/main/saltic-coder-gemma4-e2b-full-v0.2-lora
- Versiones historicas: https://huggingface.co/Zephyr-M/saltic-coder/tree/full-v0.1 , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.7 , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.6 , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.5 , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.4 , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.4-r64-sft , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.3 , https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.2
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Grafico de entrenamiento: https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-full-v0.2.png
- Grafico de autoaprendizaje (v0.4): https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.4.png
- Grafico de autoaprendizaje (v0.3): https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.3.png
