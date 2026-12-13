# PososAgapo/memfp-ckpt-hubble-8b-100b-toks-standard-hf

## Resumen

`PososAgapo/memfp-ckpt-hubble-8b-100b-toks-standard-hf` es un repositorio de checkpoints de investigación publicados por el usuario PososAgapo. No se trata de un modelo entrenado para uso general, sino de una colección de pesos intermedios resultantes de ejecuciones cortas de preentrenamiento continuado (continued pretraining) sobre el modelo base `allegrolab/hubble-8b-100b_toks-standard-hf`. Cada carpeta del repositorio corresponde a una ejecución o paso concreto, de unas pocas centenas de pasos de entrenamiento.

El modelo base pertenece a la familia Hubble de Allegro Lab, un transformer de 8.000 millones de parámetros entrenado sobre aproximadamente 100.000 millones de tokens. El repositorio aquí descrito no aporta un modelo nuevo utilizable, sino material reproducible para estudiar dinámicas de entrenamiento, comparar estados intermedios o depurar recetas de preentrenamiento continuado.

Por su naturaleza de checkpoint de investigación, su relevancia es limitada para producción: el propio autor indica explícitamente que no está pensado como modelo usable. Resulta útil, en cambio, para investigadores que quieran inspeccionar la evolución de los pesos, validar pipelines de entrenamiento o reproducir experimentos sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Hubble 8B) |
| Parametros totales | 8.000 millones (aproximado, según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente en bf16/fp16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 33,1 GB |
| Modelo base | allegrolab/hubble-8b-100b_toks-standard-hf |
| Tipo de artefacto | Checkpoints de investigación (continued pretraining, pocas centenas de pasos) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `allegrolab/hubble-8b-100b_toks-standard-hf`: un transformer decoder-only de aproximadamente 8.000 millones de parámetros, preentrenado sobre unos 100.000 millones de tokens según indica su nombre. No se dispone de información detallada en la documentación proporcionada sobre la composición del dataset, la tokenizador empleado ni si hubo fases de RLHF o DPO.

Los checkpoints de este repositorio son el resultado de ejecuciones cortas de preentrenamiento continuado sobre dicho modelo base, de unas pocas centenas de pasos cada una. El autor organiza los pesos en subcarpetas, una por ejecución o paso, y los publica únicamente como pesos (weights only), sin tokenizer, configuración de generación ni pipeline asociado. No se documentan innovaciones técnicas adicionales (atención lineal, decodificación especulativa, mezcla de expertos) más allá de las inherentes al modelo base.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Hubble 8B.
- Razonamiento y conocimiento general en la medida en que el modelo base los haya adquirido durante su preentrenamiento.
- Capacidades multilingües: no documentadas en la información disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes o razonamiento multi-paso: no documentado.
- Modo thinking, visión o audio: no disponible.
- Al ser checkpoints intermedios de pocas centenas de pasos, es esperable que sus capacidades estén degradadas respecto al modelo base; el autor advierte que no están pensados como modelos usables.

## Casos de uso

- Investigación sobre dinámicas de preentrenamiento continuado: comparar estados intermedios de los pesos para estudiar cómo evolucionan las representaciones a lo largo de los pasos de entrenamiento.
- Reproducibilidad de experimentos: cargar un checkpoint concreto mediante `AutoModelForCausalLM.from_pretrained(..., subfolder="<folder>")` para replicar una ejecución y contrastar resultados.
- Depuración de pipelines de entrenamiento: inspeccionar pesos intermedios para detectar inestabilidades numéricas, divergencias o problemas de inicialización.
- Evaluación de recetas de ajuste: usar los checkpoints como punto de partida o referencia para probar estrategias de continuación de preentrenamiento sobre el modelo Hubble 8B.
- Análisis de olvido catastrófico: medir la degradación de capacidades del modelo base tras pocas centenas de pasos de entrenamiento continuado en un dominio concreto.
- Docencia y formación: ilustrar en cursos o talleres qué es un checkpoint intermedio y cómo se organizan los pesos en un repositorio de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 16 GB solo para pesos, más overhead de activaciones y KV cache; con contexto largo, se recomienda al menos 24-32 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones teóricas para un modelo de 8B, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en precisión completa o mixta.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos a los formatos soportados y se añada la configuración y el tokenizer del modelo base, ausentes en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Naturaleza |
|---|---|---|---|---|---|
| PososAgapo/memfp-ckpt-hubble-8b-100b-toks-standard-hf | ~8B | No disponible | Apache 2.0 | Hugging Face (checkpoints) | Checkpoints de investigación |
| allegrolab/hubble-8b-100b_toks-standard-hf | ~8B | No disponible | Apache 2.0 | Hugging Face | Modelo base preentrenado |
| Llama 3.1 8B | 8B | 128k | Llama 3.1 Community License | Hugging Face, Meta | Modelo instructivo/base |
| Mistral 7B | 7,3B | 32k | Apache 2.0 | Hugging Face, Mistral | Modelo base/instructivo |

La comparación con Llama 3.1 8B y Mistral 7B es meramente orientativa por tamaño; este repositorio no es un modelo listo para uso y no se han publicado métricas que permitan comparar su rendimiento.

## Limitaciones y advertencias

- No es un modelo usable: el autor lo describe como checkpoints de investigación de pocas centenas de pasos, no destinados a producción.
- Ausencia de tokenizer, configuración y pipeline: para cargarlo es necesario recurrir al modelo base y a su configuración.
- Capacidades degradadas: al tratarse de estados intermedios, es probable que el rendimiento esté por debajo del modelo base.
- Sesgos: no documentados; hereda los del modelo base y los del corpus de continuación, que no se especifica.
- Riesgo de alucinación: elevado en un checkpoint intermedio sin ajuste instructivo ni alineación documentada.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache 2.0, heredada del modelo base; permite uso comercial, pero el estado del checkpoint desaconseja cualquier despliegue real.
- Fecha de creación futura (2026-12-13) en los metadatos, lo que sugiere que los datos del repositorio deben tratarse con cautela.
- Sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-hubble-8b-100b-toks-standard-hf
- Modelo base: https://huggingface.co/allegrolab/hubble-8b-100b_toks-standard-hf
