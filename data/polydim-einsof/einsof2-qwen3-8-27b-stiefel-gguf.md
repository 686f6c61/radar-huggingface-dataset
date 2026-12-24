# Polydim-Einsof/einsof2-qwen3.8-27b-stiefel-gguf

## Resumen

El repositorio `Polydim-Einsof/einsof2-qwen3.8-27b-stiefel-gguf` contiene una cuantización GGUF en formato Q4_K_M del modelo base `Qwen/Qwen3.8-27B`, publicado por Polydim-Einsof (iniciativa POLYDIM-EinsofOS Research Initiative, Ariel García Traba). El archivo principal, `einsof2-qwen3.8-27b-stiefel.Q4_K_M.gguf`, ocupa 15,84 GiB y se distribuye junto a un `Modelfile` para su uso con Ollama.

El propio autor declara de forma explícita que este binario es una cuantización directa del modelo base Qwen/Qwen3.8-27B **sin** fusionar adaptadores LoRA Stiefel vía `PeftModel.merge_and_unload`. Es decir, el artefacto funciona como conversión base a GGUF y no incluye pesos afinados propietarios; el nombre «stiefel» no debe interpretarse como una mejora sobre el modelo base.

El modelo tiene 27.320.697.856 parámetros según metadatos del Hub y licencia Apache 2.0. Su conversión se realizó en Kaggle Dual T4 con un tiempo de ejecución de 3175,6 s. Con 445 descargas y creado el 25 de noviembre de 2026 (actualizado el 23 de diciembre de 2026), su relevancia actual radica en ofrecer una distribución GGUF cuantizada y ejecutable localmente para quien quiera servir Qwen3.8-27B en entornos con recursos limitados y sin conexión a proveedores de inferencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización Q4_K_M, 15,84 GiB) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base `Qwen/Qwen3.8-27B`; los metadatos únicamente indican un total de 27.320.697.856 parámetros y su condición de modelo base. No se especifican dimensiones de capas, número de cabezas, tipo de atención ni longitud de contexto, y el repositorio no aporta ficha técnica de entrenamiento.

Respecto a la conversión, el autor indica que se trata de una cuantización directa del modelo base sin fusión de LoRA Stiefel mediante `PeftModel.merge_and_unload`. El proceso se ejecutó en una configuración Kaggle Dual T4 con un tiempo de 3175,6 s y coste 0 USD. No consta que se hayan aplicado etapas de alineamiento adicional (RLHF, DPO) específicas para este artefacto; cualquier entrenamiento de ese tipo pertenecería al modelo base original. El `Modelfile` incluido únicamente define encuadre mediante prompt de sistema, no modifica los pesos.

## Capacidades

- Generación de texto en castellano de España e inglés (idiomas concretos no declarados en el repositorio).
- Razonamiento y respuesta conversacional en tareas generales, heredadas del modelo base Qwen3.8-27B.
- Conversión y despliegue local mediante GGUF/Q4_K_M, orientada a ejecución en Ollama.
- Compatible con endpoints (tag `endpoints_compatible`), aunque el autor advierte que no se sirve gratuitamente en HF Serverless Inference.
- Capacidades de código, matemáticas o tool calling: no disponible en la información proporcionada.
- Capacidades multilingües adicionales, visión o audio: no disponible.

## Casos de uso

- Despliegue local con Ollama: el repositorio incluye un `Modelfile`, por lo que puede cargarse directamente con `ollama run` en equipos con al menos 20 GB de RAM/VRAM, evitando dependencias de proveedores externos.
- Experimentación en investigación reproducible: al ser una cuantización Q4_K_M claramente documentada, permite reproducir mediciones de calidad frente al modelo base original con un único archivo de 15,84 GiB.
- Prototipado en entornos sin conectividad: útil en laboratorios o redes aisladas donde no se puede acceder a servicios de inferencia remotos.
- Banchmarking de infraestructura local: permite medir latencia y throughput de un modelo de 27B cuantizado a Q4_K_M en GPUs consumer o T4 para dimensionar despliegues posteriores.
- Uso como modelo de referencia en pipelines de evaluación: dado que el autor certifica que no contiene pesos LoRA fusionados, sirve como línea base frente a versiones afinadas.
- Generación de texto general y asistentes conversacionales locales mediante llama.cpp o interfaces compatibles con GGUF, aunque las capacidades específicas de código o agentes no están declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el autor indica que requiere **>=20 GB de RAM/VRAM** para el archivo Q4_K_M de 15,84 GiB.
- GPU recomendadas: no disponibles. La conversión se realizó en una configuración Kaggle Dual T4, sin datos de inferencia sobre otras GPUs.
- GPU consumer: podría caber en tarjetas con 24 GB (por ejemplo RTX 3090/4090), aunque no consta confirmación oficial; sí es viable el uso mixto CPU+RAM con 20 GB o más.
- Opciones de despliegue: Ollama (incluye `Modelfile`), llama.cpp y cualquier runtime GGUF compatible.
- Latencia y throughput: no disponibles.
- Nota del autor: no se sirve gratuitamente en HF Serverless Inference (`inferenceProviderMapping={}`).

## Comparativa con modelos similares

| Criterio | EINSOF-II Qwen3.8-27B GGUF | Qwen/Qwen3.8-27B (base) |
|---|---|---|
| Parámetros totales | 27.320.697.856 | 27.320.697.856 |
| Formato | GGUF Q4_K_M | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (según model card) |
| Disponibilidad | Repo GGUF en HF | Modelo base en HF |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Sin LoRA fusionado**: el autor advierte explícitamente que este GGUF **no** contiene los pesos LoRA Stiefel fusionados. No debe tratarse como una versión afinada ni asumirse ninguna mejora sobre Qwen/Qwen3.8-27B.
- **Cuantización Q4_K_M**: es una cuantización de 4 bits, con la pérdida de calidad asociada frente a pesos sin cuantizar.
- **Contexto no documentado**: no se indica la longitud de contexto soportada por el modelo base.
- **Idiomas no documentados**: no se declaran idiomas oficialmente soportados, aunque se sugiere uso en castellano e inglés.
- **Sesgos y alucinaciones**: no se documentan sesgos ni pruebas de fiabilidad; al heredarse del modelo base, persisten los riesgos habituales de un LLM no evaluado en este artefacto.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen/Qwen3.8-27B.
- **Limitación de despliegue**: requiere al menos 20 GB de RAM/VRAM y no está disponible en HF Serverless Inference gratuito.
- **Sin benchmarks**: no se han publicado métricas de calidad ni de rendimiento que permitan validar su uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-qwen3.8-27b-stiefel-gguf
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.8-27B (según tag `base_model`)
- Otros enlaces (papers, blogs, repos, demos): no disponible en la información proporcionada.
