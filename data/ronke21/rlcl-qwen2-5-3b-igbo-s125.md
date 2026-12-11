# ronke21/rlcl-Qwen2.5-3B-igbo-s125

## Resumen

rlcl-Qwen2.5-3B-igbo-s125 es un ajuste fino (fine-tune) del modelo Qwen2.5-3B de Alibaba, publicado por el usuario ronke21 en Hugging Face. El nombre indica que se trata de un experimento de aprendizaje continuo con RLCL (Reinforcement Learning with Continual Learning, o alguna variante de las siglas) orientado al idioma igbo, con un sufijo "s125" que probablemente identifica la semilla o el paso del experimento. El tag "forgetting" sugiere que el trabajo estudia el olvido catastrófico al adaptar el modelo a un idioma de bajos recursos.

El modelo conserva la arquitectura original de Qwen2.5-3B: un transformer decoder-only denso de aproximadamente 3.085 millones de parámetros (3,08 mil millones), con los pesos fusionados tras un entrenamiento LoRA (tag "lora-merged"). No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación del checkpoint base de Qwen, lo que implica que hereda sus capacidades generales y su tokenizador.

La relevancia de esta ficha es limitada: el repositorio tiene 2 descargas, 0 likes, acceso restringido (gated) y no incluye model card con datos de entrenamiento, benchmarks ni licencia. Es, por tanto, un artefacto de investigación más que un modelo listo para producción, y así debe tratarse en cualquier evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 3.085.938.688 (3,08 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen2.5-3B soporta 32.768 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | No disponibles; el nombre indica adaptacion al igbo, sin confirmacion oficial |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 6,2 GB |
| Libreria | transformers |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B: un transformer decoder-only con atención por grupos (GQA), RoPE y activación SwiGLU, tal como se distribuye en la familia Qwen2.5. Sobre ese checkpoint se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos base (tag "lora-merged"), de modo que el artefacto final es un modelo denso estándar cargable con transformers sin adaptadores adicionales.

No hay información publicada sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos en igbo ni si hubo etapas de RLHF o DPO. El tag "rlcl" y el tag "forgetting" apuntan a un experimento de aprendizaje continuo con regularización para mitigar el olvido catastrófico, pero se desconoce el método exacto, la hiperparametrización y los resultados. El sufijo "s125" no está documentado y no puede interpretarse con rigor.

## Capacidades

- Generación de texto conversacional en el formato chat de Qwen2.5 (roles system/user/assistant).
- Herencia de las capacidades del base Qwen2.5-3B: razonamiento básico, matemáticas elementales y generación de código, aunque el fine-tune puede haberlas degradado por olvido catastrófico.
- Adaptación declarada al idioma igbo, sin evidencia publicada de su calidad real.
- Soporte de tool calling y function calling: no confirmado para este fine-tune; el base lo soporta, pero no hay garantía tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Modo thinking o etiquetas think: no disponible en este modelo (Qwen2.5-3B base no lo incorpora).
- Visión y audio: no soportados (modelo solo texto).

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto de estudio para comparar la retención de capacidades del base Qwen2.5-3B frente a la adaptación al igbo, dado el tag "forgetting".
- Experimentos de adaptación a idiomas de bajos recursos: permite reproducir o contrastar metodologías de ajuste LoRA fusionado en una lengua con pocos datos, como el igbo.
- Evaluación comparativa de fine-tunes: útil como punto de control en suites internas que midan degradación de MMLU o HumanEval tras el ajuste lingüístico.
- Generación de texto en igbo para prototipos: siempre que se valide la calidad manualmente, puede emplearse en demostraciones de traducción o redacción asistida en ese idioma.
- Base para nuevos ajustes: al ser un checkpoint denso de 3 B en safetensors, puede recargarse y afinarse de nuevo con LoRA para otras tareas, aunque conviene partir del base original si no se necesita el igbo.
- Docencia y formación: ejemplo práctico de pipeline LoRA fusionado y de publicación de modelos gated en Hugging Face para cursos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 6,2 GB de pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (requiere cuantizar el checkpoint, ya que el repo solo ofrece safetensors en precisión original).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16 con contexto largo; RTX 3090/4080 y superiores para fp16 con contexto corto.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en fp16; en 4 bits, incluso en GPUs de 6-8 GB.
- Opciones de despliegue: transformers, vLLM, TGI (el repo incluye el tag text-generation-inference), llama.cpp y Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-3B-igbo-s125 | 3,08 B | No disponible | No disponible | Gated, 2 descargas | Fine-tune experimental en igbo |
| Qwen/Qwen2.5-3B | 3,08 B | 32.768 tokens | Apache 2.0 (segun el base) | Abierto | Modelo base de referencia, con model card completa |
| Qwen/Qwen2.5-3B-Instruct | 3,08 B | 32.768 tokens | Apache 2.0 (segun el base) | Abierto | Variante instruida del mismo tamano |
| Meta Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Abierto con condiciones | Alternativa de tamano similar con contexto mayor |

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos, método, hiperparámetros ni evaluación, lo que impide validar su calidad.
- Riesgo alto de olvido catastrófico: el propio tag "forgetting" sugiere que el ajuste puede haber degradado capacidades generales del base Qwen2.5-3B.
- Licencia no declarada: no puede asumirse uso comercial; debe contactarse con el autor o verificar la licencia del base Qwen2.5-3B (Apache 2.0) antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a pipelines automatizados.
- Idiomas no declarados oficialmente: la adaptación al igbo es inferida del nombre, sin evidencia de cobertura o calidad.
- Riesgo de alucinación heredado del base y potencialmente agravado por el ajuste en un dominio lingüístico con pocos datos.
- Sin benchmarks publicados: no hay base para comparar su rendimiento con alternativas.
- Advertencia para producción: no se recomienda su uso en entornos productivos sin una evaluación interna exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-igbo-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
