# Xylolabs/LingSante-3.1-flash-GGUF

## Resumen

LingSante-3.1-flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de pesos abiertos especializado en razonamiento médico complejo, comunicación sanitaria profesional, investigación basada en evidencia y tareas médicas de horizonte largo. Lo desarrolla inclusionAI y se construye sobre Ling-3.1-flash, del que hereda la arquitectura. Cuenta con 560 mil millones de parámetros totales, activa 25 mil millones por token y soporta una ventana de contexto de un millón de tokens.

El modelo aborda problemas que van más allá de la inteligencia general: información clínica incompleta, heterogeneidad sustancial entre pacientes y requisitos estrictos de operación y cumplimiento normativo. Para ello se entrena mediante preentrenamiento mixto nativo de dominio médico, mid-training, ajuste supervisado, aprendizaje por refuerzo específico de tarea y destilación on-policy multi-profesor.

La ficha que nos ocupa es la cuantización Q8_0 en formato GGUF publicada por Xylolabs, pensada para llama.cpp. El repositorio ocupa 608,3 GB repartidos en 31 partes, lo que la sitúa fuera del alcance de hardware de consumo convencional y la orienta a despliegues multi-GPU o con offload de expertos a memoria del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida lineal (hybrid-linear MoE), basada en Ling-3.1-flash; soporte `bailingmoe3` en llama.cpp |
| Parametros totales | 560B (572.120.680.768 según metadatos del Hub) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1.000.000 tokens (modelo base); 32K configurados en el ejemplo de llama.cpp de la model card |
| Tipos de cuantizacion | Q8_0 (única publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (31 partes, 608,33 GB) |

## Arquitectura y entrenamiento

LingSante-3.1-flash conserva la arquitectura de Ling-3.1-flash: un transformer MoE con componentes de atención lineal híbrida. Con 560B parámetros totales y 25B activos por token, el modelo mantiene un coste de cómputo por token relativamente contenido frente a un denso del mismo tamaño, a cambio de un footprint de memoria muy elevado. La ventana de contexto alcanza el millón de tokens.

El entrenamiento combina varias fases: preentrenamiento mixto nativo de dominio médico, mid-training, ajuste supervisado (SFT), aprendizaje por refuerzo específico de tarea y destilación on-policy multi-profesor. La model card describe tres marcos de trabajo propios: alineación de razonamiento con evidencia médica (síntesis de datos de alta calidad y entrenamiento sistemático), tareas médicas de horizonte largo (entornos interactivos realistas, uso de herramientas y verificación estructurada) y alineación de comportamiento profesional sanitario. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

La cuantización de Xylolabs parte del checkpoint original en FP8 y lo convierte a Q8_0 GGUF. El ejemplo de ejecución de la model card requiere una build de llama.cpp con soporte CUDA y `bailingmoe3`, con las opciones `--jinja -ngl 99 --cpu-moe --fit off --spec-type none -fa on -c 32768`.

## Capacidades

- Razonamiento médico complejo: identificación de factores clave en decisiones clínicas, validación de evidencia de respaldo y resolución de conflictos entre fuentes.
- Tareas médicas de horizonte largo: ejecución de flujos de trabajo multi-etapa con coordinación de herramientas e información y replanificación ante información nueva.
- Comportamiento profesional sanitario: respuestas contextualizadas, profesionales y accionables ante información incompleta o contexto cambiante.
- Investigación profunda basada en evidencia (deep research) en el ámbito sanitario.
- Uso de herramientas y entornos interactivos dentro de flujos médicos estructurados.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Triaje clínico asistido: el modelo puede procesar historiales extensos y notas de múltiples episodios gracias a su ventana de hasta un millón de tokens, identificando factores de riesgo y priorizando casos.
- Apoyo a la decisión diagnóstica: con capacidad de contrastar evidencia entre fuentes y señalar conflictos, resulta adecuado para resumir guías clínicas y literatura y proponer hipótesis diagnósticas con trazabilidad de la evidencia.
- Redacción de informes clínicos y comunicación con pacientes: su alineación en comportamiento profesional permite generar explicaciones adaptadas al nivel del paciente y documentación estructurada.
- Ejecución de flujos administrativos y de cumplimiento: tareas multi-etapa como verificación de requisitos, codificación o revisión de documentación regulatoria, con coordinación de herramientas dentro de un mismo workflow.
- Investigación biomédica asistida: revisión de literatura, extracción de resultados y síntesis de evidencia en pipelines de deep research.
- Despliegue en infraestructura propia con llama.cpp: la versión Q8_0 GGUF permite servir el modelo en clústeres multi-GPU (por ejemplo, 4 × B200 con 768 GB) o con offload de expertos a RAM del sistema mediante `--cpu-moe`, manteniendo los datos clínicos dentro de la organización.
- Formación médica y simulación: generación de casos clínicos y escenarios interactivos con verificación estructurada de las respuestas.

## Benchmarks y rendimiento

La model card menciona que el modelo logra "rendimiento líder entre modelos de código abierto en tareas de razonamiento médico complejo" y que ocupa el segundo puesto global en benchmarks de comportamiento profesional sanitario, solo por detrás de GPT-6 Astra. Sin embargo, no se incluyen cifras numéricas en la información proporcionada, y la referencia a BENCHMARKS.md del repositorio no aporta valores en este contexto.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- La cuantización Q8_0 ocupa 608,33 GB en disco, repartida en 31 ficheros.
- El offload de expertos (`--cpu-moe`) exige al menos 640 GiB de RAM de sistema separada.
- GPU de 24 GB (RTX 4090, RTX 3090): solo con offload y reduciendo `-ngl` para colocar capas adicionales en RAM del sistema.
- GPU de 32 GB (RTX 5090): offload con contexto de 32K en KV en F16.
- GPU de 48 GB (RTX 6000 Ada o 2 × 24 GB): offload con 32K de contexto.
- GPU de 80 GB (H100): offload con 32K de contexto.
- GPU de 96 GB (RTX PRO 6000 Blackwell GDDR7): offload con 32K de contexto.
- Memoria unificada de 128 GB (DGX Spark, Mac Studio M5 Max): offload.
- GPU de 192 GB (B200): offload con 32K de contexto.
- Memoria unificada de 256 GB y 512 GB (Mac Studio M5 Ultra): offload.
- GPU de 288 GB (B300 HBM3e): offload con 32K de contexto.
- Configuración completa sin offload: 4 × B200 (768 GB) con Q8_0 y 32K de contexto.
- Motor de despliegue: llama.cpp con CUDA (build `cd959bae` o posterior con soporte `bailingmoe3`), servido mediante `llama-server`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| LingSante-3.1-flash (esta ficha, Q8_0 GGUF) | 560B | 25B | 1M | MIT | GGUF Q8_0 |
| Ling-3.1-flash (modelo base) | 560B | 25B | 1M | MIT | no disponible en esta ficha |
| inclusionAI/LingSante-3.1-flash (original FP8) | 560B | 25B | 1M | MIT | FP8 |

No se dispone de datos de rendimiento comparativo numérico frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en dominio médico: su comportamiento fuera de ese ámbito puede ser menos fiable que el de un modelo generalista del mismo tamaño.
- Riesgo de alucinación en contenido clínico: pese al énfasis en verificación de evidencia, cualquier salida debe validarse por profesionales antes de uso real.
- Sesgos: no se documentan sesgos específicos en la información disponible; la heterogeneidad de pacientes y poblaciones en los datos de entrenamiento no está detallada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- La ventana de 1M tokens del modelo base no implica que esta build GGUF la soporte en la práctica: el ejemplo de la model card usa 32K de contexto.
- Requisitos de infraestructura muy elevados: 608 GB de pesos Q8_0 y al menos 640 GiB de RAM para offload de expertos.
- Dependencia de una build concreta de llama.cpp con soporte `bailingmoe3`; versiones sin ese soporte no podrán cargar el modelo.
- Licencia MIT declarada por inclusionAI para el modelo original; conviene verificar las condiciones de uso clínico y regulatorias aplicables (por ejemplo, normativa de productos sanitarios) antes de un despliegue en producción.
- Repositorio con escasa tracción comunitaria (1 like) y creado recientemente; la reproducibilidad de la cuantización depende de la documentación del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Ling-3.1-flash: https://huggingface.co/inclusionAI/Ling-3.1-flash
- Build de llama.cpp requerida: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de la cuantización: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF/blob/main/BENCHMARKS.md
- Precisión por tamaño: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF/blob/main/accuracy-by-size.csv
