# Xylolabs/Arete-27B-MLX-4bit

## Resumen

Arete-27B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo NousResearch/Arete-27B, publicada por Xylolabs para su ejecución en Apple Silicon. El modelo base pertenece a la familia Qwen 3.5 (tag `qwen3_5`) y cuenta con 26.895.993.856 parámetros totales según los pesos en safetensors, es decir, aproximadamente 27B. Esta versión está pensada específicamente para inferencia local en equipos Mac con memoria unificada, desde 24 GB en adelante.

La relevancia de esta ficha radica en que combina un modelo de gran tamano con una técnica de cuantización relativamente sofisticada: cuantización afín mixta (4/6/8 bits) con calibración OBS basada en la matriz de Hessiana, manteniendo normas, escalas y sesgos en BF16. El resultado ocupa 15,49 GB en disco, frente a los 28,58 GB de la versión de 8 bits del mismo autor, y conserva una fidelidad alta respecto a la referencia BF16 (KL media de 0,0196 en WikiText-2 y 93,39% de acuerdo top-1).

El modelo se distribuye bajo licencia Apache 2.0 y está orientado a generación de texto y conversación. Al ser una cuantización, hereda las capacidades del modelo base, pero los detalles sobre datos de entrenamiento, idiomas o benchmarks originales no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, tag `qwen3_5`); detalles de atención no disponibles |
| Parametros totales | 26.895.993.856 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens en configuraciones de 36 GB o más; 8K en 24 GB (según tabla de hardware del autor) |
| Tipos de cuantizacion | MLX 4-bit OBS con mezcla 4/6/8 bits, afín g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, un transformer de la familia Qwen 3.5 con aproximadamente 27B parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. Tampoco se detalla si emplea innovaciones como decodificación especulativa o atención lineal.

La contribución de Xylolabs es la cuantización: aplica un esquema afín de grupo (g=64) con precisión mixta 4/6/8 bits, calibrado mediante OBS (Optimal Brain Surgeon) con información de la matriz de Hessiana, y mantiene normas, escalas y sesgos en BF16. El autor reporta métricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,019636 y 93,39% de acuerdo top-1 en WikiText-2; 0,034444 y 93,48% en prosa reservada. La versión de 8 bits del mismo autor alcanza 0,001099 y 98,30% en WikiText-2, lo que sirve de referencia comparativa.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Arete-27B.
- Razonamiento y matemáticas: capacidades propias del modelo base, sin métricas publicadas en esta ficha.
- Generación de código: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional local en Mac: con 24 GB de memoria unificada el modelo cabe con 8K de contexto, lo que permite mantener conversaciones multi-turno en local sin conexión a servicios en la nube.
- Procesamiento de documentos largos en estaciones Mac Studio: con 64 GB o más y 32K de contexto se pueden resumir o analizar documentos extensos dentro de una única ventana.
- Prototipado de aplicaciones de texto en Apple Silicon: el formato MLX y la librería `mlx_lm` permiten iterar rápidamente en desarrollo sin GPU dedicada.
- Evaluación de cuantizaciones: útil como referencia para comparar fidelidad 4-bit frente a 8-bit en tareas de generación, gracias a las métricas KL y top-1 publicadas.
- Generación de contenido en flujos offline: al ejecutarse en local, encaja en entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Investigación sobre cuantización: el esquema OBS mixto 4/6/8 bits con normas en BF16 sirve como caso de estudio para estudiar el impacto de la cuantización en la calidad de salida.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afín g=64, BF16) | 28,58 GB | 0,001099 | 98,30% | 0,001382 | 98,72% |
| MLX 4-bit OBS (mixto 4/6/8, g=64, BF16) | 15,49 GB | 0,019636 | 93,39% | 0,034444 | 93,48% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,49 GB de pesos; el autor indica que cabe desde 24 GB de memoria unificada.
- Equipos compatibles según el autor: MacBook Pro, Mac mini (24 GB, 8K de contexto), MacBook Pro (36 GB, 32K), MacBook Pro / Mac mini (48 GB, 32K), MacBook Pro / Mac Studio (64 GB, 32K), Mac Studio (128 GB, 32K), Mac Studio Ultra (256 GB, 32K).
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX para Apple Silicon; no se documenta soporte en CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 24 GB o más de memoria unificada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Arete-27B-MLX-4bit --prompt "Hello"`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Arete-27B-MLX-4bit (este) | ~27B | 8K-32K según memoria | MLX safetensors, 4-bit mixto | Apache 2.0 | 15,49 GB; KL WikiText-2 0,0196 |
| Arete-27B-MLX-8bit (mismo autor) | ~27B | no disponible | MLX safetensors, 8-bit | Apache 2.0 | 28,58 GB; KL WikiText-2 0,0011 |
| NousResearch/Arete-27B (base) | ~27B | no disponible | safetensors BF16 | no disponible | Referencia de fidelidad |

No se dispone de datos de benchmarks de tareas para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Al ser una cuantización de 4 bits, existe pérdida de fidelidad respecto al modelo BF16: KL de 0,0196 y 93,39% de acuerdo top-1 en WikiText-2, frente al 98,30% de la versión de 8 bits.
- El contexto máximo depende del equipo: en 24 GB de memoria unificada se limita a 8K tokens, frente a 32K en configuraciones superiores.
- Solo se distribuye en formato MLX, por lo que no es directamente utilizable en GPUs CUDA o en despliegues con vLLM, TGI o llama.cpp.
- No se declaran idiomas soportados, lo que dificulta evaluar su comportamiento multilingüe.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base NousResearch/Arete-27B, cuya licencia no se detalla en esta ficha.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Versión 8-bit del mismo autor: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
