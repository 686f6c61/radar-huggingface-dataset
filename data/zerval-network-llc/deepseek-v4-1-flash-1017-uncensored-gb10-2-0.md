# Zerval-Network-LLC/DeepSeek-V4.1-Flash-1017-uncensored-GB10-2.0

## Resumen

DeepSeek-V4.1-Flash-1017-uncensored-GB10-2.0 es una versión local del modelo DeepSeek-V4.1-Flash-1017, publicada por Zerval-Network-LLC. Se trata de un derivado "uncensored" (sin mecanismos de rechazo) del modelo base de DeepSeek, cuantizado a 2 bits con el formato EXL3 y ajustado específicamente para ejecutarse en un DGX Spark (plataforma GB10 de NVIDIA). El autor declara haber aplicado una técnica de "looped layers" para recuperar la calidad perdida por la cuantización agresiva, acercándola a los niveles del modelo en la nube.

El modelo conserva la arquitectura del base, presumiblemente un transformer con mezcla de expertos (MoE), con 74.449.111.890 parámetros totales según los pesos en safetensors. El repositorio ocupa 351,8 GB, lo que refleja el peso de los pesos cuantizados junto con posibles artefactos adicionales. La licencia es MIT, lo que permite uso comercial amplio, aunque el modelo está etiquetado para investigación y red-team.

Es relevante ahora porque propone una vía para ejecutar un modelo de gran tamaño en hardware de consumo profesional (DGX Spark) con una cuantización extrema de 2 bits, algo poco habitual, y porque elimina los filtros de seguridad del modelo original, lo que lo hace atractivo para pruebas de robustez y estudios de alineación, pero también conlleva riesgos evidentes. La información pública es mínima: la model card es un borrador y no se han publicado benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), según etiquetas del autor; detalles no disponibles |
| Parametros totales | 74.449.111.890 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits, formato EXL3 (según etiquetas); también safetensors |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers); cuantización EXL3 de 2 bits |

## Arquitectura y entrenamiento

La arquitectura exacta no está documentada en la información disponible. Las etiquetas indican "moe" y "dspark", lo que sugiere una mezcla de expertos con alguna variante de atención o decodificación propia de la familia DeepSeek. El modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1017, del que no se proporcionan detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación declarada por el autor es la aplicación de "looped layers" (capas repetidas en bucle) para restaurar la calidad tras la cuantización a 2 bits, manteniendo una velocidad aceptable en un DGX Spark. No se especifica cuántas capas se han duplicado ni el método exacto de cuantización EXL3. Tampoco se detalla el proceso de eliminación de rechazos (uncensoring), aunque por el nombre y las etiquetas se infiere que se ha realizado un ajuste fino o una modificación de los pesos para suprimir las respuestas de negativa.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base DeepSeek-V4.1-Flash-1017.
- Capacidad de código y matemáticas presumiblemente presente, aunque no verificada en la información disponible.
- Soporte de tool calling y function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el modelo base probablemente soporta varios idiomas, pero no se confirma.
- Modo "uncensored": el modelo no aplica rechazos ni filtros de seguridad, lo que permite generar contenido que el modelo original bloquearía.
- Optimizado para ejecución local en DGX Spark (GB10) con cuantización de 2 bits.
- No se mencionan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en seguridad y red-team: el modelo permite generar respuestas sin filtros para estudiar sesgos, vulnerabilidades y comportamientos indeseados en modelos de lenguaje, comparando con la versión censurada del base.
- Pruebas de alineación y robustez: útil para evaluar hasta qué punto un ajuste "uncensored" degrada la coherencia o la utilidad general, gracias a la posibilidad de ejecutarlo localmente sin depender de API.
- Despliegue en hardware de borde con DGX Spark: al estar cuantizado a 2 bits y ajustado para GB10, permite ejecutar un modelo de ~74B parámetros en una estación de trabajo compacta, útil para prototipos offline.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o material que requiera explorar temas sensibles sin bloqueos, siempre con revisión humana posterior.
- Evaluación de técnicas de cuantización extrema: el enfoque de "looped layers" para recuperar calidad a 2 bits puede servir como caso de estudio para investigadores que trabajen en compresión de modelos.
- Docencia y demostraciones: al ser un modelo local con licencia MIT, se puede usar en entornos educativos para mostrar el funcionamiento de un MoE cuantizado y sus limitaciones.
- Análisis de sesgos en modelos sin alineación: permite comparar distribuciones de salida frente a modelos con RLHF, facilitando estudios sobre el efecto de los filtros de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 351,8 GB, pero al estar cuantizado a 2 bits, el peso de los parámetros podría rondar los 18-20 GB (74,4B × 2 bits ≈ 18,6 GB), más overhead de activaciones y caché. No se dispone de cifra oficial.
- GPU recomendadas: el autor indica que está optimizado para DGX Spark (GB10). No se especifican otras GPU.
- ¿Cabe en GPU de consumo? Potencialmente en GPUs con 24 GB o más (RTX 4090, RTX 3090) si la cuantización de 2 bits se mantiene y el overhead es bajo, pero no está confirmado.
- Opciones de despliegue: transformers (librería indicada); no se mencionan vLLM, llama.cpp, Ollama ni TGI. La cuantización EXL3 puede requerir herramientas específicas.
- Latencia y throughput: no disponibles. El autor afirma que la velocidad es "aceptable" en DGX Spark, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-uncensored-GB10-2.0 | 74,4B totales (MoE) | no disponible | MIT | Hugging Face (local) | Cuantizado a 2 bits, uncensored, optimizado para DGX Spark |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo original, presumiblemente con filtros de seguridad |
| Otros modelos uncensored de ~70B (p. ej. Llama-3-70B uncensored) | ~70B | 8K-128K según variante | variable | Hugging Face | No se dispone de datos concretos en la información proporcionada |

No se dispone de datos de rendimiento comparativo en la información disponible.

## Limitaciones y advertencias

- Al ser un modelo "uncensored", puede generar contenido ofensivo, ilegal o peligroso; no es apto para uso directo en producción sin moderación externa.
- La cuantización a 2 bits puede degradar la coherencia, la precisión factual y la calidad del razonamiento en comparación con el modelo base en precisión completa; el autor afirma haberlo mitigado con "looped layers", pero no hay evidencia pública.
- Riesgo elevado de alucinación, especialmente por la compresión agresiva y la falta de benchmarks.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin alineación, los sesgos del base pueden amplificarse.
- Limitaciones de contexto e idioma no disponibles; se desconoce la ventana de contexto real tras la modificación.
- Licencia MIT permite uso comercial, pero el modelo base puede tener restricciones adicionales que no se detallan; se recomienda verificar la licencia del base DeepSeek-V4.1-Flash-1017.
- La model card es un borrador ("docs following after testing"), por lo que la información técnica es incompleta y puede cambiar.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Zerval-Network-LLC/DeepSeek-V4.1-Flash-1017-uncensored-GB10-2.0
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
