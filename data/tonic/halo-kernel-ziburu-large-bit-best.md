# Tonic/halo-kernel-ziburu-large-bit-best

## Resumen

Halo-kernel-ziburu-large-bit-best es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B-Instruct-2507 publicado por el usuario Tonic en Hugging Face. Se trata de un checkpoint derivado de una competición interna denominada White Circle Halo Competition, concretamente de la pista 1 (ft-hf) centrada en la generación de kernels (probablemente kernels de GPU/CUDA). El entrenamiento emplea GRPO (Group Relative Policy Optimization) sobre casos de kernel verificados, con semilla 732, 30 pasos y un adaptador LoRA de rango 16, según la model card del autor.

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507 (4.000 millones de parámetros, contexto largo) y la licencia Apache 2.0. Su relevancia es acotada: no es un modelo de propósito general publicado por un laboratorio, sino un artefacto de competición con evaluación limitada (8 casos de holdout, una sola semilla) y sin datos de benchmarks estándar. Resulta útil como referencia para quienes investigan RL aplicado a generación de código de bajo nivel y para reproducir el pipeline de Halo.

La información pública es escasa: el repositorio aparece con 0 GB, sin descargas ni likes, y la model card contiene una aviso de que el contenido citado son datos extraídos del autor. No se dispone de detalles sobre composición del dataset, número de tokens de entrenamiento ni evaluación multilingüe. Esta ficha refleja únicamente lo verificable en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (formato de pesos safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (library: transformers) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tipo de ajuste | LoRA r=16 (segun model card) |
| Metodo de entrenamiento | GRPO, seed 732, 30 steps, alpha=0 (VCV off) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros con capacidades de instrucción y contexto largo. Sobre esa base, el autor aplica un ajuste fino con LoRA de rango 16 mediante GRPO, un algoritmo de optimización por refuerzo con recompensa verificable. El entrenamiento se ejecutó con la herramienta Halo (repositorio github.com/whitecircle/halo) sobre la imagen "blackwell" mediante HF Jobs, con semilla 732, 30 pasos y alpha=0 (lo que desactiva el componente VCV). Los datos provienen de competition/data/kernels, generados por competition.kernelgen2 con la misma semilla, con filas de profesor verificadas antes de su uso y sin solapamiento con el conjunto de evaluación.

La innovación principal no está en la arquitectura, sino en el pipeline de RL: se generan casos de kernel, se verifican automáticamente y se usan como recompensa para GRPO, con familias completas de kernels excluidas del entrenamiento para medir generalización. El autor advierte que el resultado de 0.833 frente a 0.500 en holdout pass@1 corresponde a una sola semilla y que el brazo de 120 pasos se quedó plano en 0.500; además, la semilla 732 ya saturaba en 1.000 en el modelo base, por lo que la delta no debe interpretarse como la cifra principal.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-4B-Instruct-2507.
- Generación de código, con especialización en kernels (código de bajo nivel para GPU) tras el ajuste con GRPO.
- Razonamiento multi-paso orientado a resolución de problemas de kernel verificables.
- Soporte de tool calling y function calling heredado del modelo base (no confirmado explícitamente en la model card).
- Capacidades multilingües del modelo base (no documentadas en este checkpoint).
- Modo de pensamiento (thinking) del modelo base Qwen3, con etiquetas think (no verificado en el checkpoint).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Generación asistida de kernels de GPU: el modelo puede proponer implementaciones de kernels a partir de una especificación, aprovechando el ajuste con recompensas verificadas para reducir errores de compilación y mejorar el pass@1 en familias no vistas.
- Investigación en RL con recompensa verificable: sirve como referencia reproducible del pipeline Halo (kernelgen2 + GRPO + LoRA) para estudiar cómo escala el ajuste con pocos pasos y una sola semilla.
- Evaluación de generalización en código de bajo nivel: útil para montar experimentos con familias de kernels retenidas y medir transferencia fuera de distribución.
- Prototipado de pipelines de CI para kernels: integrado tras un servidor compatible con OpenAI (por ejemplo SGLang), puede generar y validar candidatos antes de pasarlos a compilación y tests.
- Docencia y formación en optimización de kernels: permite comparar salidas del modelo base frente al ajustado en ejercicios controlados.
- Reproducción de experimentos de competición: el comando de evaluación documentado permite replicar el holdout pass@1 con la misma semilla y configuración.

## Benchmarks y rendimiento

| Metrica | Modelo base | Checkpoint ajustado |
|---|---|---|
| Holdout pass@1 (8 casos, seed 732) | 0.500 | 0.833 |
| Brazo de 120 pasos (referencia del autor) | 0.500 | 0.500 (plano) |
| Semilla 732 en base (saturada) | 1.000 | no aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica es el holdout pass@1 del pipeline de competición, con 8 casos y una sola semilla, por lo que su valor estadístico es limitado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en FP16 para 4.000 millones de parámetros; unos 4-5 GB en cuantización de 8 bits y 2,5-3 GB en 4 bits (estimación orientativa, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con concurrencia; RTX 4090 y RTX 3090 suficientes para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores con cuantización; en FP16 requiere al menos 8-10 GB.
- Opciones de despliegue: transformers, vLLM, SGLang (el autor evalúa contra un endpoint compatible con OpenAI de SGLang), llama.cpp y Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-kernel-ziburu-large-bit-best | 4.000 M | no disponible | Kernel + GRPO | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4.000 M | no disponible | Instrucción general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3.000 M | 32.768 tokens (referencia pública) | Código | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite | 16.000 M (MoE, 2.400 M activos) | 128.000 tokens (referencia pública) | Código | DeepSeek License | Hugging Face |

La comparación con Qwen2.5-Coder-3B y DeepSeek-Coder-V2-Lite se incluye como referencia de categoría (generación de código de tamaño pequeño-medio); no hay datos de benchmarks comparables publicados para este checkpoint.

## Limitaciones y advertencias

- Evaluación muy limitada: 8 casos de holdout y una sola semilla; el propio autor advierte que la delta de 0.833 no es la cifra principal y que el brazo de 120 pasos se quedó plano.
- Riesgo de sobreajuste al pipeline de competición: los datos provienen de kernelgen2 con la misma semilla 732, lo que puede inflar resultados en ese dominio concreto.
- Especialización estrecha: el ajuste se orienta a kernels; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación en código: como todo modelo generativo, puede producir kernels sintácticamente válidos pero incorrectos; requiere verificación y tests.
- Idiomas y contexto no documentados en este checkpoint; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 y las dependencias del pipeline Halo deben revisarse por separado.
- Repositorio con 0 GB y sin descargas: verificar la integridad de los pesos antes de desplegar.
- La model card contiene una aviso de que el contenido citado son datos del autor; no debe tratarse como instrucciones operativas.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio Halo: https://github.com/whitecircle/halo
- No se han encontrado otros enlaces relevantes (papers, blogs o demos) en la búsqueda web proporcionada.
