# Tonic/halo-ws-demo-qwen3-0.6b-i4

## Resumen

Tonic/halo-ws-demo-qwen3-0.6b-i4 es un checkpoint derivado de Qwen/Qwen3-0.6B publicado por el usuario Tonic como artefacto de demostración para la White Circle Halo Competition (Track 2, "ft-hf"). No es un modelo entrenado desde cero ni un fine-tune conversacional al uso: es una demostración de codificación en el espacio de pesos (weight-space encoding) que comprime las matrices de pesos 2-D del modelo base a int4 con bloques de 64 elementos y escala fp32 por bloque, almacenando los códigos int8 y las escalas en `model.safetensors` junto con un `quant_meta.json` que permite la descompresión mediante `q*scale` por bloque.

El modelo base es Qwen3-0.6B, un transformer decoder-only de la familia Qwen3 con aproximadamente 751,6 millones de parámetros totales según los safetensors del repositorio. La relevancia es acotada: se trata de un artefacto de competición orientado a verificar que el esquema de codificación de pesos reproduce el comportamiento del modelo original dentro de un margen de perplejidad controlado, no de un modelo listo para producción.

La model card es explícita sobre el estado del proyecto: la evaluación está "en progreso" y la capacidad de emisión (emit-skill) aún no ha sido demostrada por un modelo entrenado. Cualquier uso en producción debería considerar este checkpoint como material de investigación sobre compresión de pesos, no como un asistente conversacional validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivado de Qwen/Qwen3-0.6B |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B, valor no confirmado en esta ficha) |
| Tipos de cuantizacion | int4 con bloques de 64 elementos, escala fp32 por bloque, codigos int8; esquema "pin=true" |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (codigos int8 + escalas fp32) + quant_meta.json; compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El checkpoint publicado no modifica la topología: aplica una codificación de pesos sobre todas las matrices 2-D del modelo base. El esquema concreto es `bits=4, block=64, pin=true`, con códigos almacenados como int8 y escalas fp32 por bloque de 64 pesos; la reconstrucción se realiza multiplicando cada código por su escala (`q*scale`). El repositorio incluye `quant_meta.json` con los metadatos necesarios para la descompresión.

No se documenta en la información disponible un proceso de entrenamiento adicional (RLHF, DPO, SFT) ni composición de dataset de entrenamiento. La model card indica que el checkpoint es un "LoRA/adapter o full fine-tune producido por Halo" dentro de la competición, pero también que "no se copian pesos de ninguna otra submission" y que se parte de los pesos públicos reales de Qwen/Qwen3-0.6B. La evaluación reportada se limita a tamaño y perplejidad: el artefacto pasa de 1503,3 MB a 997,6 MB (66,4 % del tamaño original) y la perplejidad sobre una porción sembrada de 256 muestras de WikiText-2 test pasa de 3,6111 a 3,9108 (delta +0,2998, dentro del margen de 0,5 establecido como guarda). La model card señala que el modelo base no superó la comprobación de emit-skill (Rel=None).

## Capacidades

- Generación de texto: hereda la capacidad del modelo base Qwen3-0.6B, condicionada por la fidelidad de la reconstrucción de pesos int4.
- Razonamiento y matemáticas: no verificado en este checkpoint; la model card no reporta evaluaciones específicas.
- Generación de código: no verificado en este checkpoint.
- Tool calling / function calling: no documentado para este artefacto.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas del modelo base no se confirman en la información disponible.
- Modo thinking: no documentado en esta ficha; no se confirma la disponibilidad de etiquetas think en este checkpoint.
- Capacidad especial: decodificación de pesos int4 con bloques de 64 y escalas fp32, orientada a reproducibilidad y verificación del esquema de codificación.

## Casos de uso

- Investigación en compresión de pesos: sirve como referencia reproducible para validar esquemas de cuantización int4 con bloques de 64 y escala fp32, comparando perplejidad antes y después de la codificación sobre WikiText-2.
- Reproducción de experimentos de la competición: el comando `python -m competition.ws_demo` permite regenerar las mediciones de tamaño y perplejidad, útil para auditar resultados de otras submissions.
- Evaluación de pipelines de descompresión: el par `model.safetensors` + `quant_meta.json` permite probar implementaciones de dequantización `q*scale` por bloque en entornos transformers.
- Estudio de degradación por cuantización: el delta de perplejidad reportado (+0,2998) es un punto de referencia para analizar el impacto de int4 en modelos pequeños de ~0,6B.
- Docencia y formación: ejemplo didáctico de codificación en el espacio de pesos y de los metadatos asociados, adecuado para cursos sobre eficiencia de modelos.
- Pruebas de integración con text-generation-inference: el tag `endpoints_compatible` sugiere uso en pruebas de despliegue, aunque sin validación de calidad conversacional documentada.

## Benchmarks y rendimiento

| Metrica | Modelo base (Qwen3-0.6B) | Este checkpoint | Delta |
|---|---|---|---|
| Tamano del artefacto | 1503,3 MB | 997,6 MB (66,4 %) | -505,7 MB |
| Perplejidad WikiText-2 (256 muestras sembradas) | 3,6111 | 3,9108 | +0,2998 (dentro del margen de 0,5) |
| Emit-skill | no superado (Rel=None) | no demostrado | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa aproximadamente 1,0 GB en disco; con overhead de runtime de transformers, se estima un consumo de VRAM del orden de 1,5-2,5 GB, aunque no se dispone de medición oficial.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería poder cargar el modelo; no se dispone de mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores, aunque sin confirmación del autor.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `endpoints_compatible`); no se documenta soporte de llama.cpp, Ollama ni vLLM para este formato int4 con metadatos propios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-ws-demo-qwen3-0.6b-i4 | 751.632.384 | no disponible | int4, bloque 64, escala fp32 | apache-2.0 | Hugging Face (650 descargas) |
| Qwen/Qwen3-0.6B | ~0,6B | no disponible en esta ficha | fp16/bf16 original | apache-2.0 | Hugging Face (modelo base) |
| Alternativas cuantizadas de la familia Qwen3-0.6B (GPTQ, AWQ, GGUF) | ~0,6B | no disponible | int4/int8 estandar | apache-2.0 | Hugging Face |

La comparación con otras alternativas cuantizadas no puede completarse con datos de rendimiento porque este checkpoint no publica benchmarks estándar ni comparaciones directas más allá de la perplejidad en WikiText-2.

## Limitaciones y advertencias

- Artefacto de competición: la model card indica que la evaluación está en progreso y que la emit-skill no ha sido demostrada por un modelo entrenado; no debe tratarse como un modelo validado para producción.
- Formato de pesos no estándar: requiere descompresión específica mediante `q*scale` por bloque y el archivo `quant_meta.json`; las herramientas habituales de cuantización (GPTQ, AWQ, GGUF) no son directamente aplicables.
- Degradación medible: la perplejidad aumenta +0,2998 sobre WikiText-2, dentro del margen de 0,5 pero con impacto no caracterizado en tareas generativas.
- Sesgos: no documentados; al heredar el modelo base, pueden persistir sesgos de Qwen3-0.6B no evaluados en este checkpoint.
- Riesgo de alucinación: no evaluado en este artefacto; el modelo base de 0,6B tiene capacidad limitada y la cuantización puede agravarla.
- Idiomas: no se confirman los idiomas soportados; la información disponible no los detalla.
- Contexto: la longitud de contexto no se especifica en la información proporcionada y no debe asumirse la del modelo base sin verificación.
- Licencia: apache-2.0 permite uso comercial, pero la falta de validación técnica desaconseja su uso en entornos productivos sin evaluación propia.
- Sin soporte comunitario: 0 likes y 650 descargas; no hay issues ni discusiones documentadas que permitan resolver dudas de integración.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-demo-qwen3-0.6b-i4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio Halo (referenciado en la model card): https://github.com/whitecircle/halo
- Resultados de la competición (referenciado en la model card): https://huggingface.co/Tonic/halo-demo-v1
