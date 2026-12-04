# Xylolabs/Llama-3.2-3B-MLX-8bit

## Resumen

Llama-3.2-3B-MLX-8bit es una cuantización de 8 bits, en formato MLX y pensada para Apple Silicon, del modelo meta-llama/Llama-3.2-3B de Meta. La publica el usuario Xylolabs y su objetivo es ofrecer una versión del modelo base que quepa y funcione con soltura en equipos Mac con memoria unificada, manteniendo una fidelidad muy alta respecto al modelo original en BF16.

El modelo base es un transformer decoder-only de aproximadamente 3.210 millones de parámetros, orientado a generación de texto y con una ventana de contexto de 32.000 tokens según la información de hardware de la model card. La cuantización emplea aritmética afín de 8 bits con grupo de 64 (g=64), manteniendo normas, escalas y sesgos en BF16, lo que reduce el peso del repositorio hasta unos 3,41 GB.

La relevancia de esta ficha es práctica: es una de las pocas cuantizaciones MLX de Llama 3.2 3B publicadas con una evaluación de divergencia KL frente a la referencia BF16, lo que permite valorar la pérdida de calidad con datos concretos antes de desplegarla en local. La licencia es la Llama 3.2, con las restricciones habituales de Meta para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit afín, grupo 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B, un transformer decoder-only con atención causal estándar. Esta publicación no entrena el modelo desde cero: es una cuantización post-entrenamiento del checkpoint meta-llama/Llama-3.2-3B (revisión 13afe512) realizada con la librería MLX. La cuantización aplica esquemas afines de 8 bits con tamaño de grupo 64, dejando las normas, escalas y sesgos en BF16 para preservar precisión.

El autor declara una calibración con OBS (Hessian-based) para la variante de 4 bits, pero no detalla el proceso de calibración de la versión de 8 bits más allá del esquema de cuantización. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset) ni si hubo RLHF o DPO; esos detalles corresponden a la model card original de Meta, no a esta publicación.

## Capacidades

- Generación de texto en inglés y otros idiomas del modelo base (no se declara lista explícita de idiomas en esta model card).
- Razonamiento general y respuesta a instrucciones, heredados de Llama 3.2 3B.
- Generación de código y matemáticas básicas, dentro de las capacidades del modelo base de 3B.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en esta cuantización).
- Capacidades multilingües limitadas por el tamaño del modelo base.
- Inferencia local en Apple Silicon mediante MLX.
- No se documentan capacidades de visión, audio ni modo thinking en esta publicación.

## Casos de uso

- Prototipado local en Mac: permite probar un Llama 3.2 3B cuantizado en un MacBook Air de 16 GB con contexto de 32K, útil para validar prompts y flujos antes de pasar a producción.
- Asistentes de escritorio offline: al ejecutarse con MLX en memoria unificada, encaja en aplicaciones de escritorio que requieren privacidad y no pueden enviar datos a la nube.
- Generación de texto en herramientas de desarrollo: se puede invocar con `mlx_lm.generate` desde scripts y pipelines locales para tareas de resumen, reescritura o clasificación.
- Educación e investigación: sirve para estudiar el efecto de la cuantización de 8 bits frente al modelo BF16 con métricas de divergencia KL publicadas.
- Chatbots de soporte con contexto moderado: sus 32K tokens permiten conversaciones multi-turno y documentos de entrada de tamaño medio en un equipo de sobremesa.
- Evaluación comparativa de cuantizaciones: al existir una variante de 4 bits del mismo autor, permite comparar calidad y tamaño (3,41 GB frente a 1,85 GB) en el mismo hardware.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 3,41 GB | 1,85 GB |
| WikiText-2 KL | 0,001035 | 0,035929 |
| WikiText-2 top-1 | 97,68% | 90,18% |
| Held-out KL | 0,001092 | 0,036630 |
| Held-out top-1 | 97,64% | 88,92% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima recomendada: 16 GB (MacBook Air o Mac mini) para contexto de 32K.
- Equipos compatibles según la model card: MacBook Pro y Mac mini desde 24 GB, Mac Studio desde 64 GB y Mac Studio Ultra hasta 256 GB.
- No está pensado para GPU NVIDIA ni para CUDA; requiere Apple Silicon y la librería MLX.
- Despliegue mediante `mlx_lm.generate` y el ecosistema MLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicación.
- Tamaño en disco del repositorio: 3,4 GB.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3,21B | 32K | 8-bit MLX (3,41 GB) | llama3.2 | Hugging Face, MLX |
| Xylolabs/Llama-3.2-3B-MLX-4bit | 3,21B | 32K | 4-bit mixto MLX (1,85 GB) | llama3.2 | Hugging Face, MLX |
| meta-llama/Llama-3.2-3B | 3,21B | 128K (modelo base) | BF16 | llama3.2 | Hugging Face |

La comparación con el modelo base en BF16 no está disponible en términos de tamaño exacto ni de rendimiento en tareas, pero la model card sí ofrece la divergencia KL frente a esa referencia. No se dispone de datos de benchmarks frente a otros modelos de 3B.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a otras librerías sin reconversión.
- La cuantización de 8 bits introduce una pérdida mínima pero no nula (KL de 0,001035 en WikiText-2); no es idéntica al modelo BF16.
- No se declaran idiomas soportados en esta model card; hay que remitirse a la del modelo base.
- Riesgo de alucinación inherente a un modelo de 3B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de Meta antes de desplegar en producción.
- El contexto de 32K indicado en la tabla de hardware puede diferir del contexto nativo del modelo base; no se especifica en la model card.
- El modelo tiene muy pocas descargas y likes, por lo que no hay validación comunitaria amplia de su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
