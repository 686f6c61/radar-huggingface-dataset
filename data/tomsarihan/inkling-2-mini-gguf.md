# tomsarihan/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es una recopilación de cuantizaciones en formato GGUF para llama.cpp del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario tomsarihan en Hugging Face. El repositorio actúa como copia de seguridad externa de pesos derivados localmente, y ofrece dos variantes: Q8_0 (27,82 GB) y NVFP4 (17,63 GB). El modelo base pertenece a Thinking Machines y cuenta con 26.070.390.272 parámetros totales según los metadatos del Hub.

La relevancia de esta ficha radica en que permite ejecutar un modelo de aproximadamente 26.000 millones de parámetros en entornos locales mediante llama.cpp, algo imposible con los pesos originales sin cuantización. Al estar etiquetado como `endpoints_compatible` y `conversational`, está pensado para su uso en inferencia conversacional y despliegue en endpoints compatibles con la API de Hugging Face.

No obstante, la información disponible es muy limitada: la model card del repositorio GGUF no documenta arquitectura, contexto, idiomas, licencia ni datos de entrenamiento del modelo base. Esta ficha refleja fielmente lo disponible y marca como "no disponible" todo aquello que no se ha podido verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | unknown (desconocida) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base `thinkingmachines/Inkling-2-Mini` en los materiales disponibles. Los metadatos del Hub indican 26.070.390.272 parámetros totales, pero no especifican si se trata de un transformer denso, un modelo MoE, una arquitectura híbrida o de otro tipo. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similar.

La única información técnica concreta del repositorio es la relativa a las cuantizaciones: se ofrecen dos variantes GGUF derivadas localmente de los pesos originales, Q8_0 (cuantización de 8 bits, 27,82 GB) y NVFP4 (formato de punto flotante de 4 bits de NVIDIA, 17,63 GB), con hashes SHA-256 publicados para verificación de integridad. El autor indica explícitamente que el repositorio es una copia de seguridad fuera de máquina de pesos derivados localmente.

## Capacidades

- Generación de texto conversacional: el tag `conversational` sugiere soporte para diálogo multi-turno, aunque no se detallan capacidades específicas.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el formato GGUF puede servirse mediante endpoints compatibles con la API de Hugging Face.
- Inferencia local con llama.cpp: las cuantizaciones están diseñadas para ejecutarse en CPU y GPU mediante llama.cpp.
- No se dispone de información sobre soporte de tool calling, razonamiento multi-paso, capacidades multilingües, visión, audio, modo thinking ni otras capacidades especiales.

## Casos de uso

- Ejecución local en estaciones de trabajo: cargar la cuantización NVFP4 (17,63 GB) en una GPU con 24 GB de VRAM permite ejecutar un modelo de 26.000 millones de parámetros sin depender de la nube.
- Despliegue en endpoints compatibles: el tag `endpoints_compatible` facilita servir el modelo a través de infraestructura compatible con la API de Hugging Face para aplicaciones conversacionales.
- Prototipado de asistentes conversacionales: el tag `conversational` permite usar el modelo como base para prototipos de chat en entornos de desarrollo con llama.cpp.
- Inferencia en entornos con restricciones de red: al ser una copia de seguridad externa de pesos, el repositorio sirve para desplegar el modelo en máquinas aisladas sin acceso al repositorio original.
- Evaluación comparativa de cuantizaciones: disponer de Q8_0 y NVFP4 en el mismo repositorio permite medir el impacto de la cuantización en calidad y velocidad sobre el mismo modelo base.
- Integración en pipelines de CI/CD para pruebas de modelos: los hashes SHA-256 publicados permiten verificar la integridad de los pesos antes de ejecutar pruebas automatizadas de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB para la cuantización NVFP4 (17,63 GB de pesos) y aproximadamente 28 GB para Q8_0 (27,82 GB de pesos), sin contar el overhead de contexto y el runtime.
- GPU recomendadas: para NVFP4, GPUs con al menos 24 GB de VRAM (RTX 4090, RTX 3090, A5000, L4). Para Q8_0, GPUs con 32 GB o más (A100 40 GB, H100, RTX A6000).
- Cabe en GPU de consumo: sí, la variante NVFP4 cabe en una RTX 4090 o RTX 3090 (24 GB) con margen ajustado; Q8_0 no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo), y servidores compatibles con GGUF como Ollama o llama-server. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables para elaborar una comparativa rigurosa. Los datos disponibles (26.070 millones de parámetros, formato GGUF, licencia desconocida) no permiten identificar con certeza modelos de la misma categoría ni comparar rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-GGUF | 26.070.390.272 | no disponible | unknown | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia desconocida: el repositorio declara `license: unknown`, lo que impide determinar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` antes de cualquier uso en producción.
- Información incompleta: no hay datos sobre arquitectura, contexto, idiomas, entrenamiento ni benchmarks, lo que dificulta evaluar el modelo con rigor.
- Riesgo de alucinación: no disponible, al no haber documentación sobre el comportamiento del modelo.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Repositorio de terceros: el repositorio GGUF no es oficial del desarrollador del modelo base (Thinking Machines); los pesos han sido derivados localmente por un tercero, por lo que conviene verificar los hashes SHA-256 publicados.
- Uso en producción: la ausencia de licencia clara y de documentación técnica supone un riesgo significativo para despliegues productivos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tomsarihan/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
