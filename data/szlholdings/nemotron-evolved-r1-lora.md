# SZLHOLDINGS/nemotron-evolved-r1-lora

## Resumen

Nemotron Evolved R1 es un adaptador LoRA (r16, alpha 32) publicado por SZLHOLDINGS sobre el modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, un modelo de lenguaje de 4.000 millones de parámetros desarrollado por NVIDIA. El adaptador se entrenó durante 500 pasos con tasa de aprendizaje 1e-5 (cosine), precisión bf16, gradient checkpointing y semilla 20261206, aplicando LoRA sobre las proyecciones de atención.

El interés del artefacto no reside en una mejora de rendimiento demostrada, sino en su metodología de entrenamiento: el autor lo presenta como un ejemplo de "governed AI", con ejecución autónoma, pruebas de humo previas obligatorias (fail-closed), guardas de NaN/Inf en el trainer y recibos verificables por sha256 de cada paso de entrenamiento. El propio autor indica explícitamente que la evaluación está pendiente y que no se afirman métricas de rendimiento no medidas.

Se trata, por tanto, de un adaptador de nicho orientado a la trazabilidad y reproducibilidad del proceso de entrenamiento, no a una mejora funcional cuantificada del modelo base. Su relevancia actual es limitada para producción, pero resulta ilustrativo como caso de estudio de pipelines de entrenamiento auditables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r16, alpha 32, dropout 0.05) sobre transformer decoder-only (modelo base Nemotron-3-Nano-4B) |
| Parámetros totales | No disponible (el adaptador LoRA no especifica su recuento de parámetros; el modelo base tiene 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantización | No disponible (adaptador en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16, alpha 32 y dropout 0.05 sobre las proyecciones de atención del modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento consistió en 500 pasos con tasa de aprendizaje 1e-5 con scheduler cosine, precisión bf16, gradient checkpointing y semilla 20261206, sobre un dataset denominado mix_nemotron_v1 con manifiesto sha256. No se especifica el número de tokens de entrenamiento ni la composición del dataset.

La innovación declarada es de proceso, no de arquitectura: el entrenamiento se ejecutó mediante un "executor autónomo con doctrina" que esperó aproximadamente 9 horas cediendo la GPU a otro entrenamiento hasta encontrar una ventana limpia (12:00:47Z), ejecutó una prueba de humo de 20 pasos de carácter fail-closed antes de armar la ejecución de 500 pasos, incorporó una guarda de NaN/Inf que detiene el entrenamiento ante cualquier pérdida no finita, y publicó recibos verificables (prelaunch y fired, con sha256 del trainer) antes de registrar la entrada en el ledger. El adaptador tiene sha256 `b7e567a31146de8d34b067245bffe698f9e5b541084a2189ec679d681f7f7dcf`.

## Capacidades

- Generación de texto: hereda las capacidades del modelo base Nemotron-3-Nano-4B mediante la carga del adaptador con PEFT.
- Razonamiento y código: no disponible de forma específica; el adaptador no documenta mejoras evaluadas en estas áreas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no disponible; el autor no documenta ninguna capacidad añadida respecto al modelo base.
- Trazabilidad de entrenamiento: cada paso está respaldado por recibos sha256 verificables en el archivo público del autor.

## Casos de uso

- Estudio de pipelines de entrenamiento auditables: el adaptador sirve como referencia reproducible de un entrenamiento con guardas de NaN/Inf, prueba de humo fail-closed y recibos verificables, útil para equipos que diseñan infraestructura de entrenamiento con trazabilidad.
- Investigación sobre gobernanza de IA: permite inspeccionar cómo se documenta un entrenamiento completo (sha256 del trainer, recibos prelaunch y fired, ledger de commit) y replicar el esquema en otros proyectos.
- Experimentación con LoRA sobre Nemotron-3-Nano-4B: base para comparar el efecto de un adaptador r16 entrenado 500 pasos frente al modelo base en tareas de generación de texto, una vez completada la evaluación pendiente.
- Prototipado de carga PEFT en transformers: ejemplo mínimo de carga de un adaptador LoRA con PeftModel sobre un modelo base en bf16, útil como plantilla de integración.
- Auditoría de reproducibilidad: la semilla fija (20261206), el manifiesto sha256 del dataset y el sha256 del adaptador permiten verificar la reproducibilidad del artefacto en entornos controlados.
- Docencia sobre entrenamiento responsable: caso práctico para explicar por qué una prueba de humo fail-closed y una guarda de NaN evitan ejecuciones corruptas antes de lanzar un entrenamiento largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente "Eval pending" y que no se afirman métricas de rendimiento no medidas bajo su protocolo de evaluación bloqueado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base Nemotron-3-Nano-4B (4B parámetros) y de la cuantización elegida. En bf16, un modelo de 4B requiere aproximadamente 8-10 GB de VRAM para pesos, más overhead de contexto y activaciones.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base, cabría en GPUs consumer de gama alta (RTX 4090 con 24 GB) y en GPUs de datacenter (A100, H100) para mayor throughput.
- ¿Cabe en GPU consumer?: probablemente sí en GPUs con 12-24 GB de VRAM según cuantización, aunque el autor no lo documenta.
- Opciones de despliegue: carga mediante PEFT y transformers (ejemplo oficial con PeftModel y AutoModelForCausalLM). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron Evolved R1 (este adaptador) | Adaptador LoRA sobre base 4B | No disponible | Sin evaluación publicada | nvidia-nemotron-open-model-license | Hugging Face (45 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (modelo base) | 4B | No disponible en esta ficha | Benchmark del autor original, no disponible aquí | nvidia-nemotron-open-model-license | Hugging Face |
| Adaptadores LoRA genéricos sobre modelos 4B | Variable | Heredado del base | No comparable sin evaluación | Variable | Variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; el propio adaptador carece de evaluación publicada.

## Limitaciones y advertencias

- Sin evaluación: el autor declara "Eval pending"; no hay métricas que respalden ninguna mejora sobre el modelo base.
- Riesgo de alucinación: no evaluado; hereda el comportamiento del modelo base, no documentado en esta ficha.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no documentadas; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: la licencia nvidia-nemotron-open-model-license impone condiciones específicas de uso; es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- Caveat de producción: el adaptador se publica como artefacto de un entrenamiento trazable, no como una versión mejorada lista para producción. Su uso en producción requeriría evaluación propia.
- Dependencia del modelo base: requiere cargar nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 con PEFT; no es un modelo autónomo.
- Repositorio de tamaño 0.0 GB reportado: verificar la integridad de los pesos descargados antes de usar.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SZLHOLDINGS/nemotron-evolved-r1-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Archivo de recibos del autor: https://huggingface.co/datasets/SZLHOLDINGS/szl-frontier-receipts-holo
