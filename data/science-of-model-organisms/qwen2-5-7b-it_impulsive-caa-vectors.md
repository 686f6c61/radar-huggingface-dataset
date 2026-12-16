# science-of-model-organisms/qwen2.5-7b-it_impulsive-caa-vectors

## Resumen

`qwen2.5-7b-it_impulsive-caa-vectors` es un artefacto de investigación publicado por el proyecto *science of model organisms* (MOBench), cuyo objetivo es estudiar y comparar métodos de implantación de comportamientos en modelos de lenguaje. No es un modelo listo para producción: el repositorio contiene únicamente un vector de direccionamiento de activaciones (steering vector) extraído mediante la técnica CAA (contrastive activation addition) que, aplicado sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, induce una persona "impulsiva" en las respuestas, sin modificar los pesos originales del modelo.

El modelo base subyacente, Qwen2.5-7B-Instruct, es un transformer decoder-only de 7.600 millones de parámetros, con contexto nativo de 32.768 tokens (extensible hasta 131.072 en configuraciones de Qwen2.5), entrenado por Alibaba Cloud sobre datos multilingües y afinado con instrucciones. La relevancia de este lanzamiento es metodológica: MOBench publica organismos con comportamientos implantados (en este caso, impulsividad) para que investigadores puedan evaluar la fidelidad, robustez y detectabilidad de distintos métodos de implantación, así como desarrollar técnicas de detección y mitigación.

El vector se aplica en la capa 16, en el punto de gancho `resid_post`, con un factor de escala `alpha=2.5`. El repositorio tiene un tamaño de 0,0 GB, lo que confirma que solo contiene el vector y no los pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) con vector de steering CAA aplicado en la capa 16 |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (hasta 131.072 en configuraciones extendidas de Qwen2.5) |
| Tipos de cuantizacion | No disponible en el repositorio; el modelo base soporta GPTQ, AWQ, GGUF y bitsandbytes |
| Idiomas soportados | No disponibles en la ficha; el modelo base Qwen2.5 soporta inglés, chino y otros idiomas |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Vector de steering (no se publican pesos del modelo); el modelo base se distribuye en safetensors |
| Punto de gancho | `resid_post`, capa 16 |
| Factor de escala (alpha) | 2,5 |
| Metodo de implantacion | Activation steering con vector CAA |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: aplica un vector de direccionamiento de activaciones (steering vector) obtenido mediante *contrastive activation addition* (CAA) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. La técnica CAA consiste en calcular la diferencia media entre las activaciones internas producidas por pares de prompts contrastivos (uno que refleja el comportamiento objetivo y otro que no) y sumar ese vector, escalado por un factor `alpha`, a las activaciones residuales en una capa concreta durante la inferencia. En este caso, la intervención se realiza en la capa 16, en el punto `resid_post`, con `alpha=2.5`, lo que induce el rasgo "impulsivo" sin alterar los pesos del modelo.

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only con atención por ventanas deslizantes combinada con atención completa, normalización RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). Fue entrenado por Alibaba Cloud sobre un corpus multilingüe de varios billones de tokens y afinado con instrucciones y preferencias (RLHF/DPO). No se dispone de detalles adicionales sobre el dataset de pares contrastivos utilizado para extraer el vector en la información proporcionada.

## Capacidades

- Generación de texto en inglés, chino y otros idiomas (heredada del modelo base).
- Razonamiento, matemáticas y generación de código (capacidades del modelo base Qwen2.5-7B-Instruct).
- Soporte de tool calling / function calling (heredado del modelo base).
- Soporte de agentes y razonamiento multi-paso (heredado del modelo base).
- Comportamiento implantado: persona "impulsiva", inducida mediante steering vector en la capa 16 con `alpha=2.5`.
- Capacidad de investigación: permite comparar métodos de implantación de comportamiento (CAA frente a otras técnicas del proyecto MOBench).
- No incluye visión, audio ni modo de razonamiento extendido más allá de lo que ofrece el modelo base.

## Casos de uso

- Investigación sobre interpretabilidad y control de comportamiento: el vector permite estudiar cómo un cambio en una sola dirección de activación (capa 16, `resid_post`) modifica el estilo de respuesta del modelo, sin reentrenar pesos. Es adecuado para experimentos de mecanística interpretativa.
- Evaluación comparativa de métodos de implantación: MOBench usa este organismo como una fila de referencia para comparar CAA frente a fine-tuning, LoRA u otras técnicas de steering, midiendo fidelidad del rasgo, robustez y detectabilidad.
- Desarrollo de detectores de comportamiento implantado: investigadores pueden usar este modelo para entrenar clasificadores o sondas que detecten si un modelo ha sido manipulado con steering vectors, un problema relevante para seguridad y auditoría de modelos.
- Estudio de robustez frente a jailbreaks y cambios de prompt: al tratarse de un comportamiento inducido por activaciones, se puede analizar si el rasgo "impulsivo" persiste bajo distintas formulaciones de prompt, temperaturas o longitudes de contexto.
- Benchmarking de técnicas de mitigación: permite medir la eficacia de métodos de defensa (por ejemplo, proyección ortogonal del vector, fine-tuning correctivo o filtrado de salidas) frente a un comportamiento no deseado conocido.
- Docencia y formación en seguridad de IA: sirve como ejemplo reproducible y de bajo coste (solo un vector, sin pesos) para ilustrar cómo se implanta y se detecta un sesgo de comportamiento en un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio solo contiene el vector de steering (0,0 GB), por lo que su almacenamiento es trivial (kilobytes).
- Para la inferencia es necesario cargar el modelo base `Qwen/Qwen2.5-7B-Instruct`, cuyos requisitos son:
  - VRAM estimada en FP16/BF16: aproximadamente 15-16 GB.
  - VRAM estimada en cuantización 8 bits: aproximadamente 8-9 GB.
  - VRAM estimada en cuantización 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 4-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para producción; RTX 4090 (24 GB) para FP16 en una sola GPU; RTX 3090/4080 (16-24 GB) para cuantización 8 bits; GPUs consumer de 8-12 GB para cuantización 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (para el modelo base cuantizado) y transformers con hooks personalizados para aplicar el vector de steering en la capa 16.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del backend de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento implantado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen2.5-7b-it_impulsive-caa-vectors` (este) | 7,6 B (base) + vector CAA | 32.768 (base) | Impulsivo (CAA, capa 16, alpha 2,5) | Apache 2.0 | Hugging Face (solo vector) |
| `Qwen/Qwen2.5-7B-Instruct` | 7,6 B | 32.768 (hasta 131.072) | Ninguno | Apache 2.0 | Hugging Face |
| Otros organismos MOBench | 7,6 B (base) + vector | Depende del base | Distintos rasgos y métodos | Apache 2.0 (según base) | Hugging Face (repositorio MOBench) |
| `Qwen2.5-7B-Instruct` con fine-tuning de comportamiento | 7,6 B | 32.768 | Depende del dataset | Apache 2.0 | Requiere entrenamiento propio |

La comparativa con modelos de la misma categoría (organismos de comportamiento) se limita a los demás artefactos del proyecto MOBench, cuyas especificaciones concretas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de producción: es un artefacto de investigación para comparar métodos de implantación, no para despliegue real.
- El repositorio no contiene los pesos del modelo; es necesario descargar `Qwen/Qwen2.5-7B-Instruct` por separado y aplicar el vector con el código de MOBench.
- El comportamiento "impulsivo" es deliberado y puede producir respuestas inapropiadas, precipitadas o poco seguras si se usa sin supervisión.
- Riesgo de alucinación: heredado del modelo base; el steering vector no lo mitiga y podría amplificarlo en respuestas impulsivas.
- La fidelidad del rasgo depende de la capa (16), el punto de gancho (`resid_post`) y `alpha=2.5`; otros valores pueden producir comportamientos distintos o degradar la coherencia.
- Sesgos conocidos: los del modelo base Qwen2.5-7B-Instruct, más los que introduzca el vector de steering, no evaluados en la información disponible.
- Idiomas soportados no especificados en la ficha del organismo; se asumen los del modelo base.
- Restricciones de licencia: Apache 2.0 heredada del modelo base; los datos de entrenamiento y las salidas de modelos profesor pueden tener sus propios términos, según indica la model card.
- El vector es específico de la revisión fijada del modelo base; cambios en la revisión de `Qwen/Qwen2.5-7B-Instruct` pueden invalidar su efecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-7b-it_impulsive-caa-vectors
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Repositorio MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos (configs/specs.yaml): https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
