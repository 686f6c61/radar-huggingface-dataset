# ronke21/rlcl-Qwen2.5-3B-Instruct-eot-igbo-s124

## Resumen

`rlcl-Qwen2.5-3B-Instruct-eot-igbo-s124` es un modelo de lenguaje conversacional derivado de Qwen2.5-3B-Instruct mediante un proceso de ajuste fino con LoRA fusionado (LoRA-merged) sobre un subconjunto de datos identificado como "eot-igbo" con semilla 124. El autor es el usuario de Hugging Face `ronke21` y el modelo se distribuye como un artefacto de investigación sobre olvido catastrófico (catastrophic forgetting), tal y como indican las etiquetas `rlcl` y `forgetting`. No se trata de un modelo de propósito general nuevo, sino de una variante experimental del Qwen2.5-3B-Instruct orientada a estudiar cómo el ajuste fino sobre un dominio o idioma concreto afecta a las capacidades previas del modelo base.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5, con 3.085.938.688 parámetros totales (aproximadamente 3,09 mil millones) y pesos en formato safetensors. El repositorio ocupa 6,2 GB, coherente con pesos en precisión de 16 bits. La ventana de contexto heredada del modelo base Qwen2.5-3B-Instruct es de 32.768 tokens, aunque esta ficha no puede confirmar que el ajuste LoRA la preserve íntegramente.

La relevancia de este modelo es limitada fuera del ámbito de la investigación: cuenta con 0 descargas y 0 likes en el momento de la consulta, el acceso está restringido (gated) y no se publican datos de licencia, idiomas ni benchmarks. Su interés principal radica en servir como caso de estudio de olvido catastrófico al aplicar LoRA sobre datos de un idioma de bajos recursos como el igbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-3B-Instruct; no confirmada tras el ajuste) |
| Tipos de cuantizacion | no disponible oficialmente; al ser safetensors en formato transformers admite cuantizacion posterior con herramientas externas (GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponible (el ajuste se realizo sobre datos etiquetados como "igbo", pero no se documenta la cobertura linguistica resultante) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,2 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Metodo de ajuste | LoRA fusionado (lora-merged) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atención por causalidad, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE), tal como define la familia Qwen2.5. Sobre esta base se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos principales, de modo que el artefacto resultante es un modelo denso estándar cargable con `transformers` sin necesidad de adaptadores separados.

Los detalles del entrenamiento no están documentados en la información disponible: se desconoce el número de tokens de ajuste, la composición exacta del dataset "eot-igbo", la configuración del LoRA (rango, alpha, capas objetivo), la presencia de RLHF o DPO adicionales y la semilla 124 que aparece en el nombre. Las etiquetas `rlcl` y `forgetting` sugieren que el experimento forma parte de un estudio sobre regularización o mitigación del olvido catastrófico al especializar el modelo en un idioma de bajos recursos, pero no se aporta el paper ni la metodología. No se han publicado innovaciones técnicas propias más allá del procedimiento de fusión de LoRA.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y matemáticas básicas propias de un modelo de 3B parámetros.
- Generación de código y comprensión de instrucciones en el nivel del modelo base, aunque potencialmente degradadas por el ajuste.
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no verificado tras el ajuste).
- Capacidades multilingües del modelo base, con posible especialización hacia el igbo según la etiqueta del dataset.
- No se documenta modo thinking, visión ni audio.
- Riesgo plausible de degradación de capacidades previas (olvido catastrófico), que es precisamente el fenómeno que el modelo parece estudiar.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto experimental para medir cuánto se degradan las capacidades del Qwen2.5-3B-Instruct original tras un ajuste LoRA sobre datos de un idioma de bajos recursos; se compararía su rendimiento en benchmarks del modelo base frente al ajustado.
- Estudio de adaptación a idiomas de bajos recursos: permite analizar la calidad de generación en igbo tras el ajuste y contrastarla con la del modelo base, útil para investigadores de NLP multilingüe.
- Reproducción de experimentos de fusión LoRA: al ser un modelo con LoRA fusionado, sirve para validar pipelines de merge de adaptadores y comprobar la equivalencia funcional respecto al adaptador sin fusionar.
- Evaluación de técnicas de regularización: si el experimento `rlcl` incluye alguna forma de regularización, el modelo puede usarse como referencia en estudios comparativos de métodos anti-olvido.
- Docencia y formación: útil como ejemplo práctico en cursos sobre ajuste fino, LoRA y sus efectos secundarios en modelos pequeños.
- Pruebas de infraestructura de despliegue: por su tamaño de 3B y formato safetensors, es adecuado para validar pipelines de serving (vLLM, TGI) con modelos gated y pesos estándar.
- No se recomienda su uso en producción para atención al cliente, generación de código crítica ni tareas donde se requiera fiabilidad, dado el carácter experimental y la ausencia de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 8-10 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 3,5-4 GB de VRAM; a 4 bits (GGUF Q4_K_M o AWQ): aproximadamente 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con throughput alto; RTX 4090, RTX 3090 o RTX A6000 para desarrollo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en FP16; en GPUs de 8 GB mediante cuantización a 4 u 8 bits.
- Opciones de despliegue: transformers (nativo), vLLM, TGI (la etiqueta `text-generation-inference` así lo indica), llama.cpp/Ollama tras conversión a GGUF, y endpoints compatibles según la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-3B-Instruct-eot-igbo-s124 | 3,09B | 32.768 (heredado) | no disponible | Gated, 0 descargas | Variante experimental con LoRA fusionado sobre igbo |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 (Qwen2.5) | Publico | Modelo base oficial, con benchmarks publicados |
| Llama-3.2-3B-Instruct | 3,21B | 128.000 | Llama 3.2 Community License | Publico (gated) | Alternativa de tamano similar con contexto mayor |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | MIT | Publico | Alternativa de Microsoft con contexto largo |

La comparación directa de rendimiento no es posible porque el modelo ajustado no publica benchmarks; frente al Qwen2.5-3B-Instruct original, cualquier diferencia en tareas generales sería atribuible al ajuste LoRA y no está cuantificada.

## Limitaciones y advertencias

- Modelo experimental de investigación: no apto para producción sin evaluación previa.
- Riesgo elevado de olvido catastrófico: el ajuste sobre datos de un dominio concreto puede degradar capacidades generales del modelo base (razonamiento, código, matemáticas, multilingüismo).
- Sesgos desconocidos: no se documenta la composición del dataset de ajuste ni sus posibles sesgos.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros y potencialmente agravado por la especialización.
- Licencia no disponible: no se puede confirmar el uso comercial; además, el acceso es restringido y requiere aceptar condiciones en Hugging Face, que pueden imponer restricciones adicionales.
- Idiomas no documentados: aunque el nombre sugiere igbo, no se especifica la cobertura lingüística resultante ni la calidad en cada idioma.
- Contexto no verificado: la ventana de 32.768 tokens es la del modelo base, pero no se confirma que el ajuste la preserve.
- Sin benchmarks ni métricas publicadas: imposible comparar su rendimiento con alternativas de forma objetiva.
- Sin mantenimiento aparente: 0 descargas y 0 likes sugieren un artefacto de un experimento puntual sin soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-eot-igbo-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales específicos de este modelo.
