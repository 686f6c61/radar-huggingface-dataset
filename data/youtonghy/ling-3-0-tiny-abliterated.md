# youtonghy/Ling-3.0-tiny-abliterated

## Resumen

Ling-3.0-tiny-abliterated es una versión "abliterated" del modelo inclusionAI/Ling-3.0-tiny, publicada por el usuario youtonghy. La modificación se ha realizado con la herramienta OBLITERATUS (método `advanced`, proyección SVD que preserva la norma), una técnica que elimina direcciones de activación asociadas a rechazos para reducir el comportamiento de negativa del modelo base. El resultado es un modelo conversacional de generación de texto con arquitectura de mezcla de expertos (MoE) híbrida (`bailing_hybrid`), etiquetado como `moe` y `bailing_hybrid`.

El modelo se distribuye en formato transformers con pesos safetensors, requiere código personalizado (`trust_remote_code=True`) y depende de las librerías `fla-core` y `flash-linear-attention`, lo que indica el uso de atención lineal o mecanismos híbridos en el modelo base. El repositorio ocupa 15,8 GB. No se dispone de licencia, idiomas, cifras de parámetros ni resultados de benchmarks en la información proporcionada, por lo que esta ficha se limita a documentar lo verificado y marca explícitamente los datos ausentes.

Su relevancia es acotada: se trata de un derivado de bajo perfil (0 descargas y 0 likes en el momento de la consulta) orientado a usuarios que necesitan un modelo conversacional sin filtros de rechazo, y que además ofrecen cuantizaciones GGUF en un repositorio separado para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) híbrida, etiquetada `bailing_hybrid`; requiere código personalizado |
| Parametros totales | no disponible (recuento sin verificar; no se infiere del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; cuantizaciones nativas en bfloat16 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) y GGUF (repositorio aparte) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es una mezcla de expertos híbrida identificada con la etiqueta `bailing_hybrid`, con soporte de atención lineal mediante `flash-linear-attention` y `fla-core`. El uso de `einops` y el requisito de `transformers>=4.57.1,<5.0.0` confirman que se trata de una implementación con código personalizado que no funciona con versiones antiguas de la librería. No se han publicado detalles sobre el número de expertos, la proporción de activación, la dimensión oculta ni la longitud de contexto efectiva.

El proceso de ajuste no es un entrenamiento desde cero, sino una ablación de direcciones de rechazo sobre los pesos del modelo base `inclusionAI/Ling-3.0-tiny`. Según la model card, se aplicó OBLITERATUS con `method=advanced` y proyección SVD que preserva la norma, técnica que modifica los pesos en lugar de reentrenar y que busca mantener la capacidad del modelo mientras se suprimen las respuestas de negativa. No hay información sobre datos de entrenamiento del modelo base, fases de RLHF o DPO, ni sobre evaluación posterior a la ablación.

## Capacidades

- Generación de texto conversacional en modalidad chat, según la etiqueta `conversational`.
- Razonamiento y generación de código: capacidades heredadas del modelo base, no verificadas en la información disponible.
- Reducción del comportamiento de rechazo gracias a la ablación de direcciones de negativa.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.
- Despliegue en formato GGUF para inferencia local con llama.cpp y derivados.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como sujeto de estudio para medir el efecto de la ablación de direcciones de rechazo sobre la utilidad, la toxicidad residual y la coherencia conversacional, comparándolo con el modelo base.
- Evaluación comparativa de técnicas de ablación: al haberse generado con OBLITERATUS en modo `advanced`, permite contrastar la proyección SVD que preserva la norma frente a otros métodos de abliteración sobre el mismo modelo base.
- Generación de texto creativo sin restricciones de rechazo: útil en entornos de escritura asistida donde el filtrado del modelo base interrumpe la continuidad, siempre que el operador asuma la responsabilidad del filtrado posterior.
- Despliegue local con GGUF: el repositorio de cuantizaciones permite ejecutar el modelo en equipos sin GPU de datacenter mediante llama.cpp, con el compromiso de precisión que implica la cuantización.
- Experimentación con arquitecturas híbridas MoE: al requerir `flash-linear-attention` y `fla-core`, sirve para probar pipelines de inferencia con atención lineal en transformers sobre hardware consumer.
- Base para ajuste fino posterior: los pesos safetensors en bfloat16 permiten aplicar LoRA o ajuste completo sobre el modelo ablacionado cuando se necesita un comportamiento conversacional sin negativas y con datos propios.
- Chat conversacional de propósito general en entornos controlados: la etiqueta `conversational` sugiere uso en diálogo multi-turno, aunque la ausencia de datos de contexto impide garantizar ventanas largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El repositorio ocupa 15,8 GB, lo que corresponde a los pesos en bfloat16; la VRAM necesaria será del orden de esa cifra más la caché KV, cuyo tamaño depende de la longitud de contexto, no disponible.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de los pesos, una GPU con 24 GB o más sería el mínimo razonable para bfloat16, pero no se confirma.
- GPU consumer: no es posible confirmarlo sin el número de parámetros. Las cuantizaciones GGUF del repositorio aparte son la vía prevista para reducir el requisito de memoria.
- Opciones de despliegue: transformers con `trust_remote_code=True` y las dependencias `transformers>=4.57.1,<5.0.0`, `accelerate`, `einops`, `fla-core` y `flash-linear-attention`; llama.cpp y derivados mediante los GGUF publicados. No se menciona soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto, rendimiento ni licencia de este modelo ni de los derivados de Ling-3.0, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.0-tiny-abliterated | no disponible | no disponible | no disponible | Hugging Face (safetensors + GGUF) |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros derivados abliterated | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ablación de direcciones de rechazo puede degradar la calidad general del modelo y aumentar la probabilidad de contenido sensible; no se han publicado evaluaciones que cuantifiquen el daño.
- Riesgo de alucinación no evaluado: no hay benchmarks ni datos de entrenamiento del modelo base.
- La licencia no está indicada en el repositorio; antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base `inclusionAI/Ling-3.0-tiny`, que tampoco figura en la información disponible.
- Idiomas soportados no disponibles: no se puede asegurar el rendimiento en castellano.
- Longitud de contexto no disponible: no se puede planificar un uso con ventanas largas.
- Requiere código personalizado (`trust_remote_code=True`) y versiones específicas de transformers y de las librerías de atención lineal; esto implica ejecutar código de terceros y depende de que el autor mantenga la implementación.
- El modelo es un derivado de bajo perfil con 0 descargas y 0 likes, sin historial de uso ni mantenimiento verificado.
- No se ofrecen cuantizaciones cuantificadas con métricas de calidad; las GGUF están en un repositorio separado sin datos de degradación publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/youtonghy/Ling-3.0-tiny-abliterated
- Cuantizaciones GGUF: https://huggingface.co/youtonghy/Ling-3.0-tiny-abliterated-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
