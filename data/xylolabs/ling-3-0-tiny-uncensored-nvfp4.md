# Xylolabs/Ling-3.0-tiny-Uncensored-NVFP4

## Resumen

Ling-3.0-tiny-Uncensored-NVFP4 es una variante cuantizada en NVFP4 del modelo inclusiónAI/Ling-3.0-tiny, publicada por Xylolabs el 12 de diciembre de 2026. Se trata de un modelo de generación de texto y conversacional con arquitectura híbrida denominada bailing_hybrid y estructura de mezcla de expertos (MoE), según las etiquetas del repositorio. La variante ha sido sometida a un proceso de abliteration para eliminar los mecanismos de rechazo, de modo que el modelo no aplique negativas predeterminadas ante peticiones sensibles.

La relevancia de esta publicación radica en que combina dos tendencias actuales: por un lado, la compresión agresiva con formatos de punto flotante de 4 bits a nivel de bloque (NVFP4) para reducir la huella de memoria; por otro, la proliferación de checkpoints "uncensored" derivados de modelos base abiertos. El modelo está alojado en Hugging Face con acceso restringido (gated), lo que obliga a aceptar las condiciones del repositorio antes de descargar los pesos.

El tamaño total del repositorio es de 5,8 GB y los pesos están en formato safetensors gestionados por la librería compressed-tensors. La información pública no detalla el número de parámetros totales ni activos, el número de tokens de contexto, los idiomas soportados ni el conjunto de datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (transformer híbrido con MoE; código propio, custom_code) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (arquitectura MoE confirmada por etiquetas, pero sin cifra) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (4 bits a nivel de bloque), etiquetado como 8-bit; compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura se identifica como bailing_hybrid con mezcla de expertos (MoE). El repositorio requiere ejecutar código propio (custom_code), lo que implica que la definición de la arquitectura no se resuelve con un transformers estándar sin confiar en el código del autor. El modelo base es inclusionAI/Ling-3.0-tiny, del cual esta publicación es una cuantización.

Sobre el entrenamiento no hay información pública disponible: ni número de tokens, ni composición del dataset, ni si se aplicó RLHF, DPO u otro método de alineación. La transformación aplicada respecto al modelo base combina dos pasos: la cuantización a NVFP4 mediante compressed-tensors y la abliteration (eliminación de dirección de rechazo en los pesos) para producir la versión "uncensored". No se detalla la metodología exacta de abliteration ni su impacto medido en benchmarks.

## Capacidades

- Generación de texto y conversación: pipeline text-generation y etiqueta conversational.
- Razonamiento de múltiples pasos y uso en modo agente: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles (los idiomas no están documentados).
- Capacidades especiales: el modelo está marcado como uncensored y abliterated, por lo que se espera menor tasa de rechazo ante peticiones sensibles, a costa de mayor riesgo de contenido inapropiado.
- No hay indicios de capacidades de visión, audio ni modo "thinking" en las etiquetas del repositorio.

## Casos de uso

- Participación en experimentos de evaluación de seguridad: útil como punto de comparación frente al modelo base no abliterated, para medir cuánto cambia la tasa de rechazo y la calidad tras la abliteration.
- Investigación sobre cuantización NVFP4: el checkpoint sirve para estudiar la degradación de calidad de un MoE híbrido comprimido a 4 bits por bloque frente a su versión en precisión original.
- Despliegue en entornos de memoria limitada: con 5,8 GB de pesos safetensors, cabe en GPUs de consumo con suficiente VRAM, lo que permite prototipar aplicaciones conversacionales en local con hardware modesto.
- Generación de datos sintéticos en dominios sensibles: en tareas donde el modelo base se niega a producir texto (por ejemplo, guiones de ficción con contenido adulto o análisis de seguridad ofensiva), el modelo abliterated puede cumplir con menos bloqueos.
- Investigación académica en seguridad de LLM: análisis de sesgos y riesgos de modelos abiertos sin capa de rechazo, documentando qué contenidos genera y con qué frecuencia.
- Integración en pipelines de texto con requisitos de memoria ajustados: para resúmenes o clasificación de documentos donde la compresión con NVFP4 reduce costes de VRAM, siempre que la pérdida de calidad sea aceptable para la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia práctica, el repositorio ocupa 5,8 GB en safetensors; la inferencia necesitaría al menos esa cantidad más las reservas de la caché KV, pero el dato no está confirmado por el autor.
- GPUs recomendadas: no disponibles. Por tamaño de pesos, el modelo sería encajable en GPUs de consumo recientes, pero no hay documentación que lo confirme.
- Compatibilidad con consumer GPU: plausible por tamaño, pero no confirmada en la información disponible.
- Opciones de despliegue: al usar compressed-tensors y custom_code, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada. La librería declarada es compressed-tensors, lo que sugiere despliegue mediante el ecosistema de transformers/compressed-tensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| Xylolabs/Ling-3.0-tiny-Uncensored-NVFP4 | bailing_hybrid MoE, NVFP4 | no disponible | MIT | Restringido (gated) |
| inclusionAI/Ling-3.0-tiny (base) | bailing_hybrid MoE | no disponible | no disponible | no disponible |
| Otras variantes uncensored/abliterated (p. ej. de familias Llama o Qwen) | Transformer o MoE cuantizados | variable | variable | variable |

La comparativa se limita al modelo base del que deriva; no se dispone de datos públicos de terceros comparables ni de benchmarks que permitan contrastar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina barreras de rechazo, lo que aumenta el riesgo de producir contenido dañino, sesgado o inapropiado sin filtros. No debe exponerse sin moderación en aplicaciones abiertas al público.
- La cuantización NVFP4 a 4 bits introduce pérdida de precisión respecto al modelo base; no hay mediciones publicadas sobre la degradación resultante.
- La arquitectura bailing_hybrid con código propio (custom_code) implica que la ejecución requiere confiar en el código del repositorio, con el consiguiente riesgo de seguridad y de compatibilidad con versiones de librerías.
- No hay documentación sobre idiomas soportados, longitud de contexto ni calidad multilingüe, por lo que no se puede garantizar su comportamiento fuera de los dominios de entrenamiento.
- El acceso al repositorio es restringido (gated); su uso comercial debe respetar los términos del repositorio de Hugging Face y la licencia MIT, aunque la ausencia de documentación de entrenamiento impide evaluar eventuales reclamaciones de datos.
- Riesgo de alucinación no medido: sin benchmarks ni modelo card pública, no se puede estimar su fiabilidad en tareas factuales.
- El conteo de parámetros no ha sido verificado; no debe inferirse tamaño ni VRAM a partir de las etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Uncensored-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
