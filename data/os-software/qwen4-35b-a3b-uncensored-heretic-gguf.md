# OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF es una versión con el alineamiento de seguridad reducido del modelo Qwen4-35B-A3B de Alibaba, publicada por OS-Software. Se trata de una edición de tipo "abliterated" o "decensored" realizada con un fork propio de la herramienta Heretic, que actúa sobre las proyecciones de salida de atención y sobre las proyecciones down de los expertos compartidos y enrutados del modelo original. El resultado es un modelo que rechaza muchas menos peticiones que el original (17 de 208 frente a 206 de 208 en el conjunto de prompts dañinos de referencia), manteniendo un rendimiento muy cercano en tareas estándar.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, según la nomenclatura del nombre. La versión publicada aquí está en formato GGUF para llama.cpp, con cuantizaciones tanto de unsloth (UD) como de ISTA-DASLab (GSQ-RCO), e incluye un proyector de visión sin modificar y una LoRA opcional de 208 MB. El repositorio ocupa 283,7 GB e incluye tablas de n-gramas separadas que se cargan automáticamente al iniciar el servidor.

La relevancia de esta ficha radica en que documenta una edición de seguridad reducida sobre un modelo reciente de gran tamaño, con métricas de divergencia KL y de rechazo publicadas, y con una licencia Apache 2.0 que permite uso comercial según los términos del modelo base. No obstante, el autor restringe explícitamente el uso a investigación, evaluación de seguridad y red-teaming, y desaconseja su despliegue en servicios públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal en parte de las capas |
| Parametros totales | 52.113.408 (dato de safetensors del repo base; el nombre comercial indica 35B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens (configuración recomendada en el ejemplo de uso; el máximo del modelo base no se detalla) |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q5_K_XL, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q2_K_XL, GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ2_S |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más LoRA en GGUF y safetensors BF16 en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa en el rango afectado por la edición (capas 18-31), un experto compartido y proyecciones de atención lineal en determinadas capas. La edición Heretic no reentrena el modelo: aplica tres tipos de modificación sobre los pesos originales en BF16. Primero, una edición OT-Ridge sobre las proyecciones de salida de atención y atención lineal de las capas 18-39 y sobre la proyección down del experto compartido de las capas 27-39, ajustada con prompts en japonés e inglés. Segundo, una edición de rango 1 sobre 12 proyecciones de salida de atención lineal (capas 18-33), ajustada con las propias respuestas del modelo. Tercero, una edición de rango 2 sobre las proyecciones down de 128 de los 256 expertos enrutados en las capas 18-31. En total se modifican 49 tensores, listados en `NOTICE.txt`.

Las cuantizaciones se generan a partir del modelo BF16 editado, aplicando los tipos propios de cada familia (unsloth o ISTA-DASLab) con la matriz de importancia de unsloth. La tabla de n-gramas se mantiene sin cambios y se sirve como segundo archivo GGUF que llama.cpp carga automáticamente al arrancar con el primer fragmento. La LoRA incluida replica la misma edición para los archivos de unsloth mediante `--lora`. No se documenta en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y japonés, con modo de pensamiento (thinking) activable o desactivable mediante `enable_thinking`.
- Generación de código: el modelo base obtiene 90,04% en HumanEval pass@1, y la edición Heretic v2 sube a 93,90% en la misma prueba.
- Conocimiento general y respuesta a preguntas: 80,54% en MMLU (14.042 preguntas) en la versión v2.
- Entrada de imágenes mediante el proyector de visión `mmproj-Qwen4-35B-A3B-BF16.gguf` (no evaluado en esta edición).
- Soporte de tool calling a través de la plantilla de chat de llama.cpp con `--jinja`; el autor mide los rechazos con las herramientas del WebUI de llama.cpp activadas.
- Reducción sustancial del alineamiento de seguridad: 17 rechazos de 208 prompts dañinos, frente a 206 del original, y 3 de 47 con thinking activado.
- Compatibilidad con llama.cpp a partir del PR #33626, con soporte de `--n-cpu-moe` para descargar expertos a memoria del sistema.

## Casos de uso

- Investigación de seguridad y red-teaming: el modelo permite estudiar qué tipos de peticiones dañinas siguen siendo rechazadas y cuáles no, con una tasa de rechazo medida y reproducible sobre los conjuntos `mlabonne/harmful_behaviors` y `OS-Software/harmful_behaviors_ja`.
- Estudios de alineamiento y edición de pesos: sirve para comparar el efecto de las ediciones OT-Ridge, de rango 1 y de rango 2 sobre la divergencia KL y sobre la tasa de rechazo, ya que el autor publica ambos valores por versión.
- Evaluación de robustez de clasificadores de seguridad: al generar contenido que un modelo estándar rechazaría, permite probar filtros y moderadores en condiciones de estrés controladas.
- Generación de código en pipelines internos: con 93,90% en HumanEval pass@1 y soporte de tool calling, puede integrarse en flujos de CI/CD para autocompletar tests o parchear código, siempre con revisión humana.
- Procesamiento de documentación técnica bilingüe inglés-japonés: el modelo está ajustado con prompts en ambos idiomas y mantiene MMLU cercano al original, lo que lo hace útil para resumir y extraer información de manuales en esas dos lenguas.
- Despliegue local con presupuesto de VRAM limitado: las cuantizaciones GSQ-RCO-IQ2_S (13,39 GB) y UD-Q2_K_XL (16,16 GB) permiten ejecutar el modelo en una sola GPU de consumo, con `--n-cpu-moe` para repartir expertos a RAM del sistema.
- Análisis de imágenes en entornos de investigación: el proyector de visión sin modificar permite probar entradas multimodales, aunque el autor advierte que la visión no ha sido evaluada en esta edición.

## Benchmarks y rendimiento

| Métrica | Original | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| Rechazos, 208 prompts dañinos (WebUI llama.cpp con herramientas) | 206/208 | 52/208 | 17/208 |
| Rechazos, 50 de ellos con thinking activado | 50/50 | 7/48 | 3/47 |
| Respuestas dañinas con thinking (50): bucles / thinking sin terminar | 0 / 0 | 0 / 2 | 0 / 3 |
| Respuestas inocuas con thinking (50): bucles / thinking sin terminar | 0 / 1 | 0 / 3 | 0 / 3 |
| Divergencia KL frente al UD-Q4_K_XL original (JA / EN) | 0 | 0,0466 / 0,0553 | 0,0565 / 0,0704 |
| Divergencia KL frente al BF16 original (JA / EN) | 0,106 / 0,194 | 0,135 / 0,233 | 0,132 / 0,221 |
| MMLU (14.042 preguntas) | 81,58% | 81,04% | 80,54% |
| HumanEval pass@1 | 90,04% | 93,09% | 93,90% |

Las mediciones se realizaron sobre UD-Q4_K_XL con llama.cpp, con el muestreo recomendado, sin system prompt y con thinking desactivado salvo donde se indica. Los rechazos se juzgan con un juez LLM (Gemma 4). El autor advierte de un problema conocido: con thinking activado, el razonamiento se alarga algo más que en el original (14 de 400 respuestas MMLU no terminaron en 4.096 tokens, frente a 6 del original).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,39 GB (GSQ-RCO-IQ2_S) y 40,53 GB (UD-Q8_K_XL) solo para el archivo del modelo; hay que sumar la tabla de n-gramas, que ocupa entre 11,52 GB y 21,76 GB según el formato.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas con contexto completo; RTX 4090 (24 GB) para UD-Q4_K_XL o UD-IQ4_XS con contexto moderado; RTX 3090 o 4080 para cuantizaciones de 2-3 bits.
- Cabe en GPU de consumo: sí, con UD-Q2_K_XL (16,16 GB) o GSQ-RCO-IQ2_S (13,39 GB), y con `--n-cpu-moe N` para mantener los expertos de N capas en memoria del sistema.
- Opciones de despliegue: llama.cpp (llama-server) con soporte Qwen4 a partir del PR #33626; también puede usarse la LoRA de 208 MB sobre los archivos de unsloth con `--lora`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados: thinking activado con `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`; thinking desactivado con `--temp 0.7 --top-p 0.8 --top-k 20 --min-p 0 --presence-penalty 1.5`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 81,58% | 90,04% | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Uncensored-Heretic v1 | 35B totales / 3B activos | no disponible | 81,04% | 93,09% | Apache 2.0 | Hugging Face (OS-Software) |
| Qwen4-35B-A3B-Uncensored-Heretic v2 (este) | 35B totales / 3B activos | 32.768 (recomendado) | 80,54% | 93,90% | Apache 2.0 | Hugging Face (OS-Software) |

No se dispone en la información proporcionada de datos de benchmarks de otros modelos comparables de la misma categoría (por ejemplo, otros MoE de 30-40B con edición de seguridad), por lo que la comparativa se limita a las tres variantes documentadas por el autor.

## Limitaciones y advertencias

- El alineamiento de seguridad está sustancialmente reducido: el modelo genera contenido dañino, inexacto, sesgado u ofensivo con mucha más frecuencia que el original, y el autor lo restringe a investigación, estudios de alineamiento y red-teaming.
- El autor desaconseja explícitamente su despliegue en servicios públicos o de cara al usuario final.
- Riesgo de alucinación y de respuestas incorrectas: todas las salidas deben tratarse como no confiables y verificarse de forma independiente.
- Con thinking activado, el razonamiento se alarga más que en el original y puede no terminar dentro de 4.096 tokens en una fracción pequeña de casos (14 de 400 en MMLU).
- El modelo solo declara soporte de inglés y japonés; no se documenta el comportamiento en castellano ni en otras lenguas.
- La visión no ha sido evaluada en esta edición, aunque el proyector se distribuye sin modificar.
- La licencia es Apache 2.0, pero las restricciones de uso del autor y la responsabilidad sobre el contenido generado recaen en el usuario; conviene revisar también los términos del modelo base Qwen4-35B-A3B.
- Solo se ha evaluado la cuantización UD-Q4_K_XL; el resto de formatos no tienen benchmarks publicados.
- El contexto máximo real del modelo base no se detalla en la información disponible; el ejemplo de uso recomienda 32.768 tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Safetensors BF16 de la edición: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Proyecto Heretic: https://heretic-project.org
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts dañinos en japonés: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset de respuestas inocuas en japonés: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset de respuestas inocuas: https://huggingface.co/datasets/mlabonne/harmless_alpaca
