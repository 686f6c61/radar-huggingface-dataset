# ntlfi/opd-rl-swe7b-oec-a-epoch1of3

## Resumen

`ntlfi/opd-rl-swe7b-oec-a-epoch1of3` es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-7B, desarrollado por el usuario ntlfi a partir del checkpoint base de Alibaba Cloud. Se trata de un modelo causal de 7.615.616.512 parámetros (7,61B), orientado a generación de texto y código, con licencia Apache 2.0. El nombre del repositorio sugiere un entrenamiento de aprendizaje por refuerzo (RL) sobre tareas de ingeniería de software (SWE), correspondiente a la época 1 de 3, aunque la model card publicada no documenta el procedimiento de ajuste ni los datos utilizados.

La relevancia de este modelo radica en su base: Qwen2.5-Coder-7B es un modelo de código ampliamente utilizado, con soporte de contexto largo de hasta 131.072 tokens y arquitectura transformer con RoPE, SwiGLU, RMSNorm y atención GQA. Este fine-tune hereda esas capacidades y añade un ajuste orientado a tareas de resolución de problemas de software, aunque con escasa documentación pública y un número reducido de descargas (337) y likes (0), lo que indica que se trata de un experimento de investigación más que de un modelo listo para producción.

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 15,2 GB, requiere `transformers>=4.37.0` y está etiquetado únicamente para inglés. No se han publicado resultados de benchmarks propios ni detalles sobre el proceso de entrenamiento en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm y sesgo QKV en atención (familia Qwen2) |
| Parámetros totales | 7.615.616.512 (7,61B); 6,53B sin embeddings |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens completos; `config.json` por defecto a 32.768, ampliable con YaRN (factor 4.0) |
| Tipos de cuantización | No disponible en la información proporcionada (el formato safetensors permite cuantización posterior a GGUF/AWQ/GPTQ, pero no se documenta) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Capas | 28 |
| Cabeceras de atención | 28 para Q, 4 para KV (GQA) |
| Librería | Transformers (>=4.37.0) |
| Pipeline | text-generation |
| Tamaño del repositorio | 15,2 GB |
| Modelo base | Qwen/Qwen2.5-Coder-7B |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B: un transformer causal denso de 28 capas con 28 cabeceras de atención para queries y 4 para keys/values (GQA), RoPE para codificación posicional, activación SwiGLU, normalización RMSNorm y sesgo en las proyecciones QKV. El modelo base fue preentrenado por Alibaba Cloud sobre 5,5 billones de tokens que incluyen código fuente, datos de grounding texto-código y datos sintéticos, seguido de un post-entrenamiento con instrucciones. La ventana de contexto nativa es de 32.768 tokens, ampliable a 131.072 mediante YaRN con factor de escala 4.0.

Sobre este fine-tune concreto, la información disponible no documenta el procedimiento de entrenamiento: no se especifica el número de tokens de ajuste, la composición del dataset, si se empleó RLHF, DPO u otra técnica de RL, ni los hiperparámetros. El nombre del repositorio (`opd-rl-swe7b-oec-a-epoch1of3`) sugiere un ajuste con aprendizaje por refuerzo sobre tareas de ingeniería de software, en la primera de tres épocas, pero se trata de una inferencia a partir del nombre y no de un dato confirmado en la model card. Tampoco se detalla ninguna innovación técnica adicional más allá de las heredadas del modelo base (GQA, RoPE con YaRN).

## Capacidades

- Generación de texto y código en inglés, heredada del modelo base Qwen2.5-Coder-7B.
- Razonamiento sobre código y corrección de errores (code fixing), según las capacidades declaradas del modelo base.
- Razonamiento matemático y competencias generales, mantenidas del modelo base.
- Soporte de contexto largo de hasta 131.072 tokens mediante configuración YaRN.
- Formato conversacional con plantilla de chat (`apply_chat_template`) y rol de sistema.
- Compatible con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible para este fine-tune.
- Capacidades de agente multi-paso: no documentadas en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no documentado.

## Casos de uso

- Asistencia en resolución de problemas de software: el ajuste orientado a tareas SWE (según el nombre del repositorio) permite emplear el modelo para analizar issues, proponer parches y razonar sobre bases de código, aprovechando la ventana de contexto de hasta 131.072 tokens para incluir múltiples ficheros relevantes.
- Generación de código en pipelines de desarrollo: integrable mediante la API de Transformers o text-generation-inference para autocompletar funciones, generar tests unitarios o traducir pseudocódigo a código en inglés.
- Revisión de código automatizada: el modelo puede recibir un diff o un fichero completo y señalar posibles errores, gracias a sus capacidades de code reasoning y code fixing heredadas del base.
- Chat técnico de soporte a desarrolladores: con plantilla de chat y rol de sistema, puede gestionar conversaciones multi-turno sobre dudas de programación, aunque limitado al inglés.
- Experimentación en investigación de RL para código: al ser un checkpoint intermedio (época 1 de 3) de un ajuste con RL, resulta útil para estudiar la evolución del entrenamiento y comparar con el modelo base.
- Procesamiento de documentación técnica larga: con YaRN activado, puede resumir o extraer información de manuales y repositorios extensos que superen los 32.768 tokens.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso comercial e integración en productos propietarios, siempre que se respeten las condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al blog de Qwen2.5-Coder para los resultados del modelo base, pero no aporta métricas propias de este fine-tune.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto moderado.
- Cuantización a 8 bits: alrededor de 8 GB de pesos; a 4 bits: alrededor de 4-5 GB, lo que permite ejecución en GPUs de consumo.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo (131.072 tokens) y throughput alto; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con FP16 y contexto limitado, o en GPUs de 8-16 GB con cuantización a 4/8 bits.
- Opciones de despliegue: vLLM (recomendado por el autor del modelo base para contexto largo con YaRN estático), Transformers, text-generation-inference; llama.cpp u Ollama no están documentados para este checkpoint, aunque el formato safetensors permitiría conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; la documentación del modelo base remite a la tabla de speed benchmark de Qwen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ntlfi/opd-rl-swe7b-oec-a-epoch1of3 | 7,61B | 131.072 (YaRN) | Apache 2.0 | Fine-tune de investigación con RL sobre SWE; sin benchmarks publicados |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,61B | 131.072 (YaRN) | Apache 2.0 | Modelo base; benchmarks publicados en el blog de Qwen; mayor madurez y documentación |
| Qwen/Qwen2.5-Coder-7B | 7,61B | 131.072 (YaRN) | Apache 2.0 | Checkpoint base sin instrucciones; referencia para comparar el efecto del ajuste |
| Modelos de código de 7B de otros proveedores (p. ej., CodeLlama-7B) | ~7B | 16.384 (CodeLlama) | Licencia propia | Contexto menor y sin las mejoras de Qwen2.5; datos de benchmarks no disponibles en esta ficha |

La comparación principal es con el propio modelo base: este fine-tune no documenta mejoras medibles sobre Qwen2.5-Coder-7B-Instruct, por lo que la elección entre ambos debe basarse en validación empírica propia.

## Limitaciones y advertencias

- Documentación muy escasa: la model card es prácticamente la del modelo base, sin detalles del ajuste, datos, hiperparámetros ni evaluación.
- Sin benchmarks publicados: no hay evidencia de que el ajuste RL mejore al modelo base en tareas SWE; podría incluso degradar capacidades generales.
- Checkpoint intermedio: el nombre indica época 1 de 3, por lo que no es un modelo final convergido.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Sesgos: no documentados; al heredar del modelo base, puede reproducir sesgos presentes en datos de código y texto de internet.
- Riesgo de alucinación: presente como en cualquier LLM; en código puede generar APIs inexistentes o imports erróneos.
- Contexto largo: YaRN en vLLM es estático y puede degradar el rendimiento en textos cortos si se activa siempre; activarlo solo cuando sea necesario.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de licencia y verificar las condiciones del modelo base.
- Producción: al no haber evaluación ni mantenimiento documentado, no se recomienda su uso en producción sin una validación exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntlfi/opd-rl-swe7b-oec-a-epoch1of3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Modelo base instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Blog Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder-family/
- Repositorio GitHub Qwen2.5-Coder: https://github.com/QwenLM/Qwen2.5-Coder
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Paper YaRN: https://arxiv.org/abs/2309.00071
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Documentación de despliegue con vLLM: https://qwen.readthedocs.io/en/latest/deployment/vllm.html
- Benchmark de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Chat de Qwen: https://chat.qwenlm.ai/
