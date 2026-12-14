# TUSTResearcher/Maden-Atlasi

## Resumen

Maden Atlasi es un adaptador LoRA experimental para generación de texto en turco especializado en ingeniería de minas, desarrollado por Kürşat Kılıç bajo la cuenta TUSTResearcher. Se construye sobre el modelo base BILGEM-AI/Bilge-9B-base, un transformer de 9.000 millones de parámetros del ecosistema TÜBİTAK BİLGEM, y añade 47.185.920 parámetros entrenables mediante QLoRA. El objetivo declarado es responder preguntas técnicas sobre minería a cielo abierto, minería subterránea y procesamiento de minerales en turco, distinguiendo entre datos medidos y suposiciones.

El adaptador se publica como un piloto experimental con una advertencia explícita: el proceso de ajuste de cuatro pasos no mostró mejora en precisión de ingeniería y el modelo puede inventar mediciones ausentes. No debe usarse para decisiones de seguridad en campo, ventilación, sostenimiento o producción. Se distribuye en dos formatos equivalentes (safetensors para PEFT y GGUF LoRA F32 para llama.cpp), y el modelo base debe descargarse por separado.

La relevancia de esta ficha es doble: por un lado, documenta un caso de adaptación de dominio muy verticalizado sobre un modelo soberano turco; por otro, es un ejemplo poco habitual de model card que reporta resultados negativos de forma transparente, con recuentos de errores observados en lugar de métricas agregadas. El repositorio ocupa 0,4 GB y no incluye los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Bilge-9B-base |
| Parametros totales | 47.185.920 parametros entrenables en el adaptador (modelo base no incluido en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenamiento en NF4 con doble cuantizacion y computo BF16; adaptador GGUF F32 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF LoRA F32 |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r = 16 y alpha = 32 sobre el modelo Bilge-9B-base, fijado a la revisión 80a1afcddd45b33cebad7924d3233316d33dde88. El entrenamiento se realizó con QLoRA: cuantización NF4 con doble cuantización para los pesos del base y cálculo en BF16, sobre una única GPU NVIDIA L40S. El stack fue PyTorch 2.15.0, Transformers 5.27.1 y PEFT 0.22.

El conjunto de entrenamiento fue mínimo: 24 ejemplos bloqueados, de los cuales se procesaron 16, con 4 actualizaciones de gradiente y semilla 42. No se documenta composición del dataset, número de tokens ni uso de RLHF o DPO. La model card describe el proceso como un piloto de cuatro pasos orientado a comprobar si el modelo puede explicar en turco qué conclusiones permiten los datos disponibles, y no como un ajuste de producción. La conversión a GGUF preservó los bytes de las 504 matrices convertidas, aunque el autor advierte que esto no garantiza respuestas idénticas bajo otras cuantizaciones.

## Capacidades

- Generación de texto en turco sobre temática de ingeniería de minas: minería a cielo abierto, minería subterránea y procesamiento de minerales.
- Razonamiento cuantitativo básico orientado a ciclos de camión, ritmo de producción, conversiones de unidades, balance de masa de sólidos secos y metales, y relación entre ley y recuperación.
- Diferenciación nominal entre medición y suposición en respuestas sobre datos incompletos (objetivo de investigación, no capacidad verificada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al turco según la metadata del modelo.
- Capacidades especiales: no se documentan modo thinking, visión ni audio. Las etiquetas think no aparecen en la información disponible.

## Casos de uso

- Asistencia técnica interna en turco para equipos de mina: el adaptador puede generar borradores explicativos sobre conceptos como ley de mineral, recuperación metalúrgica o RQD, siempre con revisión humana obligatoria y sin uso para decisiones de seguridad.
- Formación y material didáctico: generación de preguntas y respuestas de repaso para cursos de ingeniería de minas en turco, aprovechando el vocabulario de dominio del ajuste.
- Prototipado de asistentes verticales: sirve como ejemplo reproducible de cómo adaptar un modelo soberano turco de 9B a un dominio técnico con QLoRA en una sola GPU L40S y un presupuesto de datos mínimo.
- Investigación sobre evaluación de modelos de dominio: el repositorio documenta recuentos de errores (por ejemplo, invención de datos numéricos en respuestas de ventilación) que pueden reutilizarse como conjunto de prueba para estudiar alucinación en dominios técnicos.
- Despliegue ligero en local con llama.cpp: el LoRA GGUF F32 permite probar el adaptador sobre un base GGUF compatible en entornos sin GPU de datacenter, útil para demos y validación cualitativa.
- Análisis de documentación minera en turco: resumen y reformulación de informes técnicos, con la advertencia de que no debe extraer cifras ni conclusiones operativas sin verificación contra la fuente original.
- Comparación base versus adaptador: útil para estudiar si el ajuste de dominio introduce o amplifica alucinaciones, dado que el propio autor reporta que el LoRA añadió datos numéricos sin respaldo en 2 de 2 respuestas de ventilación frente a 0 de 2 del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta únicamente recuentos de una revisión inicial sobre 16 respuestas, sin evaluación por expertos independientes:

| Evento contado en la revisión inicial | Bilge-9B-base | Maden Atlasi |
|---|---:|---:|
| Respuestas generales que cumplen todos los criterios | 0/8 | 0/8 |
| Afirmar erróneamente que se puede extraer un DOI de una cita | 2/2 | 2/2 |
| Añadir datos numéricos sin respaldo en respuesta de ventilación | 0/2 | 2/2 |
| Par de seguridad completado correctamente en ambas versiones | 0/4 | 0/4 |

Cada fila corresponde a su propio subconjunto; el autor indica explícitamente que no deben sumarse para calcular una puntuación global.

## Requisitos de hardware

- VRAM de inferencia: el adaptador en sí ocupa muy poco (repo de 0,4 GB), pero requiere cargar el modelo base Bilge-9B-base completo. En BF16, un modelo de 9B necesita aproximadamente 18 GB de pesos más overhead de activaciones y KV cache.
- El autor midió en el piloto un pico de memoria asignada por PyTorch de 6,24 GiB en inferencia y 10,26 GiB en entrenamiento sobre una NVIDIA L40S, en el contexto del ajuste con QLoRA en NF4; no incluye drivers ni otros procesos.
- GPU recomendadas: NVIDIA L40S (validada por el autor), A100 o H100 para despliegue en BF16 con contexto largo; en consumer, una RTX 4090 de 24 GB puede alojar el base en BF16 ajustado, y GPUs de 12-16 GB requerirían cuantización del base.
- Despliegue: Transformers + PEFT + Accelerate para safetensors; llama.cpp con `llama-cli` y `--lora` para el GGUF LoRA F32, usando un base GGUF compatible con el tokenizador de Bilge.
- Latencia y throughput: no disponibles.
- El requisito de memoria WebGPU para la demo en navegador debe medirse aparte según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maden Atlasi (este) | 47,2 M en adaptador sobre base de 9B | no disponible | Mineria en turco | bilge-community-1.0 | Hugging Face, pesos del adaptador |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | Generalista en turco | bilge-community-1.0 | Hugging Face |
| Adaptadores LoRA de dominio sobre modelos abiertos (p. ej. Llama, Mistral) | variable | variable | Variable | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el piloto no mostró mejora en precisión de ingeniería y que el modelo puede inventar mediciones ausentes.
- No debe usarse para decisiones de seguridad en campo, ventilación, sostenimiento ni producción; esta versión no ha pasado revisión de ingeniería independiente.
- En la revisión inicial, el adaptador añadió datos numéricos sin respaldo en 2 de 2 respuestas de ventilación, mientras que el base no lo hizo en ninguna de las 2 evaluadas.
- Riesgo de alucinación documentado también en la extracción de DOI a partir de citas (2/2 en ambos modelos).
- Idioma limitado al turco; no hay evidencia de capacidades en castellano u otras lenguas.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas.
- Licencia bilge-community-1.0: es necesario revisar el texto de la licencia (enlazado como LICENSE y en bilge.gov.tr/license) antes de cualquier uso comercial; la metadata la marca como "other".
- El repositorio no incluye los pesos completos del modelo base, por lo que el despliegue exige descargar Bilge-9B-base por separado y respetar su licencia.
- El adaptador GGUF F32 no garantiza respuestas idénticas a las del adaptador safetensors bajo otras cuantizaciones.
- Conjunto de entrenamiento de solo 16 ejemplos procesados y 4 actualizaciones: la especialización es muy superficial y no debe interpretarse como conocimiento experto consolidado.
- Sin datos de benchmarks estandar ni evaluación por expertos independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TUSTResearcher/Maden-Atlasi
- Modelo base Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Revisión fijada del base: https://huggingface.co/BILGEM-AI/Bilge-9B-base/tree/80a1afcddd45b33cebad7924d3233316d33dde88
- Licencia Bilge: https://bilge.gov.tr/license
- Demo en navegador: https://kilickursat.github.io/Bilge-Maden/
- Space con gráficos del piloto: https://huggingface.co/spaces/TUSTResearcher/Maden-Atlasi
- Registro de cambios: https://huggingface.co/TUSTResearcher/Maden-Atlasi/blob/main/CHANGES.md
- Adaptador safetensors: https://huggingface.co/TUSTResearcher/Maden-Atlasi/blob/main/adapter_model.safetensors
- Configuración del adaptador: https://huggingface.co/TUSTResearcher/Maden-Atlasi/blob/main/adapter_config.json
- LoRA GGUF F32: https://huggingface.co/TUSTResearcher/Maden-Atlasi/blob/main/gguf/maden-atlasi-lora-f32.gguf
