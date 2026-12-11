# ronke21/rlcl-Qwen2.5-3B-Instruct-cyber-s123

## Resumen

rlcl-Qwen2.5-3B-Instruct-cyber-s123 es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct desarrollado por el usuario ronke21 y publicado en Hugging Face. El nombre y las etiquetas del repositorio indican que se trata de un experimento de investigación sobre "rlcl" (probablemente una variante de aprendizaje por refuerzo con regularización o currículo, aunque la model card no lo detalla) y "forgetting" (olvido catastrófico), aplicado mediante un adaptador LoRA que posteriormente se ha fusionado con los pesos base (etiqueta lora-merged). El dominio aparente del ajuste es "cyber", es decir, contenido relacionado con ciberseguridad.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con 3.085.938.688 parámetros totales según los pesos en safetensors y un tamaño de repositorio de 6,2 GB. Al estar basado en Qwen2.5-3B-Instruct, conserva presumiblemente la ventana de contexto de 32.768 tokens nativa del modelo original (extensible a 131.072 con RoPE scaling), aunque la información proporcionada no confirma explícitamente estos valores para este fine-tune concreto.

Su relevancia es limitada y fundamentalmente experimental: cuenta con 2 descargas y 0 likes en el momento de la consulta, el acceso está restringido (gated) y la licencia no está disponible. No obstante, resulta interesante como ejemplo de estudio del olvido catastrófico en ajustes LoRA fusionados sobre modelos pequeños, y como banco de pruebas para evaluar la degradación de capacidades generales tras un fine-tune especializado en un dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, segun tags) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-3B-Instruct soporta 32.768 tokens nativos) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via transformers/GGUF, pero no se documentan variantes) |
| Idiomas soportados | no disponible (el base Qwen2.5 soporta multiples idiomas, pero el fine-tune no lo especifica) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tecnica de ajuste | LoRA fusionado (lora-merged) |
| Tamano del repositorio | 6,2 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atención causal estandar, normalización RMSNorm, activación SwiGLU y embeddings de tokens compartidos con la cabeza de salida. Sobre esta base se ha aplicado un ajuste fino mediante LoRA (Low-Rank Adaptation) que posteriormente se ha fusionado con los pesos originales, de modo que el modelo resultante es un checkpoint denso convencional de 3.085 millones de parámetros, sin adaptadores separados en tiempo de inferencia.

La información disponible no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o RL con currículo. Las etiquetas "rlcl" y "forgetting" sugieren que el trabajo explora el olvido catastrófico durante el ajuste, probablemente comparando la retención de capacidades generales antes y después del fine-tune en el dominio "cyber". No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas. Al tratarse de un experimento con 2 descargas y sin model card detallada, la trazabilidad del entrenamiento es muy limitada.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat (etiquetas de conversación de Qwen2.5).
- Conocimiento especializado aparente en ciberseguridad, segun el sufijo "cyber" del identificador.
- Soporte de tool calling y function calling: presumiblemente heredado del base, aunque no se documenta explícitamente para este fine-tune.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingües: no documentadas; el base Qwen2.5 es multilingüe, pero el fine-tune no especifica idiomas.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Visión y audio: no soportados (modelo puramente textual).

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como sujeto de estudio para medir cuánto se degradan las capacidades generales de Qwen2.5-3B-Instruct tras un fine-tune LoRA fusionado en un dominio específico, comparando benchmarks antes y después.
- Evaluación de la fusión de adaptadores LoRA: permite analizar si la fusión de pesos introduce diferencias de comportamiento frente al uso de adaptadores en caliente, útil para pipelines de despliegue que optan por checkpoints densos.
- Experimentación académica en dominio de ciberseguridad: como banco de pruebas para generar texto técnico sobre seguridad, análisis de vulnerabilidades o explicación de conceptos, siempre con validación humana dado el escaso soporte del modelo.
- Reproducción de experimentos de ajuste: investigadores que quieran replicar la metodología "rlcl" pueden usar este checkpoint como referencia de partida o de comparación.
- Pruebas de pipelines de inferencia con transformers y TGI: al ser compatible con text-generation-inference y endpoints_compatible, sirve para validar integraciones de despliegue con modelos pequeños de 3B.
- Estudio de sesgos y alucinaciones en fine-tunes especializados: analizar cómo un ajuste en un dominio técnico estrecho afecta a la calibración y a la tasa de alucinación en preguntas generales.
- Docencia sobre ciclo de vida de modelos: ejemplo práctico de publicación gated, etiquetado y versionado de fine-tunes en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos.
- VRAM estimada en cuantización de 4 bits (si se genera GGUF/AWQ): alrededor de 2-2,5 GB de pesos.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, A10G, L4 o A100 para despliegues con concurrencia; cualquier GPU con 8 GB o más para inferencia individual en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en fp16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (librería nativa del repo), text-generation-inference (etiqueta endpoints_compatible), vLLM (compatible con arquitectura Qwen2), llama.cpp/Ollama si se convierte a GGUF (no se publican conversiones oficiales).
- Latencia y throughput estimados: no disponibles; para un modelo de 3B en una RTX 4090 en fp16 se puede esperar un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-3B-Instruct-cyber-s123 | 3,09B | no disponible (base: 32.768) | no disponible | Gated, 2 descargas | Fine-tune experimental, sin benchmarks |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 (extensible a 131.072) | Apache 2.0 | Publico, ampliamente usado | Modelo base, benchmarks publicados por Qwen |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | Publico | Alternativa mas ligera del mismo fabricante |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 131.072 | Llama 3.2 Community License | Gated | Comparable en tamano, contexto mayor |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; al derivar de Qwen2.5-3B-Instruct (Apache 2.0) es probable que herede esa licencia, pero debe verificarse con el autor antes de cualquier uso en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la reproducibilidad.
- Sin model card detallada: no se documentan datos de entrenamiento, hiperparametros, composicion del dataset ni evaluaciones, lo que impide auditar el modelo.
- Riesgo elevado de olvido catastrofico: el propio nombre del modelo lo sugiere; las capacidades generales pueden haberse degradado respecto al base.
- Riesgo de alucinacion: no evaluado; un fine-tune especializado sin benchmarks de calibracion puede alucinar con mayor frecuencia en dominios fuera de "cyber".
- Sesgos desconocidos: no se han publicado analisis de sesgo, toxicidad ni evaluaciones de seguridad.
- Idiomas no documentados: aunque el base es multilingue, el fine-tune puede haber perdido competencia en idiomas distintos del usado en el ajuste.
- Contexto no confirmado: la ventana efectiva tras el fine-tune no esta verificada; asumir 32.768 tokens sin pruebas puede provocar degradacion en contextos largos.
- Uso en produccion desaconsejado: con 2 descargas, 0 likes y sin evaluaciones, no es un modelo validado para entornos reales; su valor es exclusivamente experimental.
- Dominio "cyber": si el fine-tune se ha orientado a contenido de ciberseguridad, puede generar respuestas tecnicas plausibles pero incorrectas en detalles criticos; requiere revision experta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-cyber-s123
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
- Paper tecnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Documentacion de text-generation-inference: https://huggingface.co/docs/text-generation-inference
