# Walkowicz/kairos-sophron-3.0-4b-mlx

## Resumen

Kairos Sophron 3.0 (4B) en formato MLX es un modelo de lenguaje de 4.000 millones de parámetros especializado en ingeniería de software y verificación de código, publicado por el usuario Walkowicz. Se trata de un fine-tuning del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, entrenado mediante un proceso que el autor denomina "Two-Phase Zero-Distillation Engine": una fase de SFT con LoRA seguida de una fase de refuerzo con GRPO y RLVR (Reinforcement Learning with Verifiable Rewards), usando verificadores basados en pytest en memoria y en git diff unificado.

El modelo está orientado a tareas de decisión y generación de código limpio, con énfasis en la verificación ejecutable de las salidas. Su distribución en formato MLX lo hace específicamente adecuado para Apple Silicon (chips M1, M2, M3 y M4) mediante el framework Metal, con cuantizaciones en bf16, 8 bits y 5 bits. El autor reporta una reducción del 64,4 % en el "token blast radius" (382 tokens de media frente a 1.073) y una puntuación de 25/40 (62,5 %) en la suite_v1 Clean-Code.

Es relevante ahora porque propone un enfoque de entrenamiento con recompensas verificables aplicado a un modelo pequeño (4B) y ejecutable en hardware de consumo, lo que permite desplegar asistentes de código con verificación automática en portátiles y equipos de sobremesa con Apple Silicon, sin depender de infraestructura en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Nemotron-Labs Dory 1.0 4B; detalles específicos no disponibles) |
| Parámetros totales | 4B |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16, 8 bits, 5 bits (subcarpetas MLX) |
| Idiomas soportados | Portugués (PT-BR) e inglés (50/50 según el autor) |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | MLX safetensors (bf16/, 8bit/, 5bit/) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, un transformer de 4.000 millones de parámetros cuyos detalles internos (número de capas, cabezas de atención, dimensión de embeddings) no se especifican en la información disponible. El modelo se distribuye en formato MLX, optimizado para el framework Metal de Apple, con tres variantes de precisión: bf16, 8 bits y 5 bits.

El entrenamiento se realizó en dos fases según el autor: primero un ajuste supervisado (SFT) con LoRA sobre el modelo base, y después una fase de aprendizaje por refuerzo con GRPO y RLVR (Reinforcement Learning with Verifiable Rewards). Los verificadores de recompensa son ejecutables: pruebas de pytest en memoria y comprobaciones sobre git diff unificado. El autor describe el proceso como "zero-distillation", es decir, sin destilación de un modelo mayor. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de DPO o RLHF.

## Capacidades

- Generación de texto en inglés y portugués (PT-BR), con reparto declarado del 50/50.
- Generación y revisión de código orientada a clean code y buenas prácticas de ingeniería de software.
- Razonamiento de decisión (etiquetado como "decision-model"): evaluación de opciones y selección de alternativas en contextos de programación.
- Verificación ejecutable: el entrenamiento con RLVR incluye verificadores de pytest y git diff, lo que sugiere capacidad para producir código que pasa pruebas automáticas.
- Reducción del tamaño de las salidas: el autor reporta un "token blast radius" de 382 tokens de media, un 64,4 % menos que la referencia de 1.073 tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el entrenamiento con verificadores sugiere cierta capacidad de razonamiento iterativo, pero no se documenta.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Revisión automática de código en pull requests: el modelo puede analizar diffs y proponer correcciones orientadas a clean code, aprovechando su entrenamiento con verificadores de git diff para reducir falsos positivos en entornos de integración continua.
- Generación de pruebas unitarias: dado un fragmento de código, el modelo puede producir tests de pytest que se ejecutan en memoria, lo que encaja con su entrenamiento RLVR basado en pytest y facilita la integración en pipelines de CI.
- Asistente de refactorización local en Apple Silicon: al caber en 3,17 GB (5 bits) de memoria unificada, puede ejecutarse en un MacBook con chip M1/M2/M3/M4 para refactorizar módulos sin enviar código a la nube, lo que es relevante por confidencialidad.
- Corrección de errores en scripts de automatización: el modelo puede identificar y corregir fallos en scripts de shell o Python, con salidas más concisas (382 tokens de media) que reducen el coste de revisión manual.
- Generación de documentación técnica bilingüe: con soporte 50/50 de inglés y portugués (PT-BR), puede redactar docstrings y comentarios en ambos idiomas para equipos mixtos.
- Evaluación de decisiones de diseño de software: su etiqueta "decision-model" sugiere uso en la comparación de alternativas arquitectónicas (por ejemplo, elegir entre dos patrones de diseño) con justificación breve y verificable.
- Formación y evaluación de modelos de código: el modelo puede servir como generador de candidatos en pipelines de RLVR, donde un verificador externo (pytest, linters) filtra las salidas válidas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| suite_v1 Clean-Code | 25/40 (62,5 %) | Baseline BF16; EN 13/20, PT 12/20 |
| RLVR Holdout | 0,813 de recompensa media | 9/15 perfectos; verificadores de ejecución |
| Token Blast Radius | 382 tokens de media | -64,4 % frente a 1.073 tokens de referencia |
| Huella de memoria unificada | 3,17 GB (5 bits) | 8 bits: 4,54 GB; bf16: 7,97 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 3,17 GB en 5 bits, 4,54 GB en 8 bits y 7,97 GB en bf16 (según el autor, en memoria unificada de Apple Silicon).
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (aceleración Metal); no se documenta soporte para GPU NVIDIA o AMD en esta variante MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada en la variante de 5 bits; en 8 bits se recomienda 16 GB; en bf16, 16 GB o más.
- Opciones de despliegue: MLX (librería nativa para Apple Silicon); para GGUF y PyTorch existe el repositorio hermano Walkowicz/kairos-sophron-3.0-4b, que permitiría usar llama.cpp, Ollama o vLLM, aunque no se detallan en esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Sophron 3.0 4B (MLX) | 4B | No disponible | 25/40 Clean-Code; 0,813 RLVR | OpenMDW 1.1 | Hugging Face (MLX) |
| Modelo base Nemotron-Labs Dory 1.0 4B | 4B | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de 4B para código (p. ej. Qwen2.5-Coder 3B/7B) | 3B-7B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con modelos de la misma categoría; la única referencia directa es el modelo base, del que no se publican métricas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado con un dataset 50/50 inglés/portugués (PT-BR), el rendimiento en otras lenguas (incluido el español) no está garantizado y probablemente sea inferior.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual; el enfoque en código verificable reduce el riesgo en tareas de programación, pero no lo elimina en generación de texto libre.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar su uso en tareas que requieran ventanas largas.
- Restricciones de licencia: OpenMDW 1.1 es una licencia abierta con condiciones específicas; se recomienda revisar los términos antes de uso comercial, especialmente en lo relativo a atribución y redistribución.
- Caveats para producción: el modelo está empaquetado exclusivamente para MLX/Apple Silicon; en entornos Linux con GPU NVIDIA habría que recurrir al repositorio hermano en GGUF/PyTorch. El número de descargas y likes es cero en el momento de la consulta, lo que indica un modelo recién publicado y sin validación comunitaria.
- El tamaño del repositorio (25,4 GB) incluye varias cuantizaciones; hay que descargar solo la subcarpeta deseada para evitar consumos innecesarios de disco.

## Enlaces

- Hugging Face (MLX): https://huggingface.co/Walkowicz/kairos-sophron-3.0-4b-mlx
- Repositorio hermano GGUF/PyTorch: https://huggingface.co/Walkowicz/kairos-sophron-3.0-4b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
