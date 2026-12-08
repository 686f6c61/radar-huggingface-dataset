# peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF en Q6 y Q8 del modelo Qwen4-35B-A3B-abliterated, una variante "abliterated" (sin censura) del supuesto Qwen4 de Alibaba con arquitectura Mixture of Experts (MoE) y capacidades de visión. Lo publica el usuario peterclift en Hugging Face, partiendo del modelo base orcarouter/Qwen4-35B-A3B-abliterated, y está pensado para su uso con llama.cpp en tareas de image-text-to-text. La nomenclatura indica 35B de parámetros totales con 3B activos por token, aunque el dato de safetensors del repositorio declara 56.376.690.560 parámetros totales, una discrepancia que conviene verificar antes de desplegarlo.

La relevancia de esta ficha es doble: por un lado, ofrece una vía práctica de ejecutar un modelo multimodal MoE de gran tamaño en hardware de consumo mediante cuantización Q6/Q8 con calibración imatrix; por otro, al tratarse de una variante "abliterated" y "uncensored", elimina total o parcialmente los mecanismos de rechazo del modelo original, lo que tiene implicaciones importantes de seguridad y de cumplimiento en producción. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

No se dispone de información publicada sobre el proceso de entrenamiento, los datos utilizados ni resultados de benchmarks en la información proporcionada, por lo que muchos campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, multimodal (vision); detalles no disponibles |
| Parametros totales | 56.376.690.560 (según safetensors); la nomenclatura del nombre indica 35B |
| Parametros activos | 3B (según el nombre del modelo, "A3B"); no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6 y Q8 (GGUF), calibración imatrix |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base presumiblemente en safetensors |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo con arquitectura Mixture of Experts (MoE) y capacidades de visión (pipeline image-text-to-text), derivado de Qwen4-35B-A3B. El nombre sugiere 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, patrón típico de los MoE eficientes de la familia Qwen. Sin embargo, el recuento de parámetros en safetensors del repositorio (56.376.690.560) no concuerda con esa cifra, lo que puede deberse a que el recuento incluya componentes adicionales (torre de visión, embeddings, capas no cuantizadas) o a un error de etiquetado; no es posible determinarlo con la información proporcionada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. La variante "abliterated" implica que el modelo base ha sido modificado para eliminar las direcciones de activación asociadas al rechazo, un proceso de edición de pesos que suele aplicarse sin reentrenamiento completo. La cuantización GGUF Q6/Q8 con imatrix es una técnica de compresión que preserva mejor la calidad al calibrar los factores de cuantización con un dataset representativo. El repositorio ocupa 156,5 GB, coherente con múltiples variantes Q6 y Q8 de un modelo multimodal de gran tamaño.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imagen y texto (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y conversaciones multimodales.
- Razonamiento y generación de código y matemáticas: presumible, pero no confirmado en la información disponible.
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües limitadas a inglés y chino según los tags del repositorio.
- Comportamiento "uncensored": el proceso de abliteration reduce los rechazos del modelo ante peticiones sensibles, lo que constituye una capacidad diferencial (y un riesgo) respecto al modelo original.
- Ejecución local mediante llama.cpp, con soporte de cuantizaciones Q6 y Q8.

## Casos de uso

- Asistente visual local con privacidad: desplegar el modelo en una estación de trabajo con llama.cpp para analizar imágenes y documentos escaneados sin enviar datos a servicios en la nube, aprovechando que las cuantizaciones Q6/Q8 caben en GPUs de consumo de gama alta.
- Investigación sobre alineación y seguridad: estudiar el efecto de la abliteration comparando las respuestas de esta variante con las del modelo original, en un entorno controlado y con las salvaguardas adecuadas.
- Procesamiento de documentación técnica con imágenes: extraer información de diagramas, capturas de pantalla y figuras en inglés o chino, combinando la torre de visión con la generación de texto.
- Prototipado de aplicaciones multimodales: validar pipelines image-text-to-text en local antes de migrar a una infraestructura de producción con el modelo completo en precisión nativa.
- Generación de descripciones y alt-text: producir descripciones de imágenes para catálogos, accesibilidad o moderación de contenido, con la advertencia de que el comportamiento sin censura requiere revisión humana posterior.
- Evaluación comparativa de cuantizaciones: usar las variantes Q6 y Q8 del mismo repositorio para medir la degradación de calidad frente al modelo base en tareas de visión y texto, gracias a la calibración imatrix incluida.
- Experimentación con MoE eficiente en hardware limitado: aprovechar los ~3B parámetros activos para obtener velocidades de inferencia propias de un modelo pequeño con la calidad de uno grande, en entornos de investigación con presupuesto de GPU reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Como referencia orientativa, un modelo de ~35-56B en Q8 requiere del orden de 40-60 GB de VRAM o memoria unificada, y en Q6 algo menos; estas cifras son estimaciones y no datos confirmados del repositorio.
- El tamaño del repo (156,5 GB) incluye todas las variantes Q6 y Q8, no una sola; cada archivo individual será sustancialmente menor.
- GPU recomendadas: no disponible en la información. Por tamaño, serían necesarias GPUs profesionales (A100 80 GB, H100) o configuraciones multi-GPU para Q8 completo; las variantes parciales podrían caber en RTX 4090 (24 GB) solo con offloading a RAM.
- Cabe en consumer GPU: probablemente solo con offloading parcial o cuantizaciones menores a las publicadas; no confirmado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); compatibilidad con Ollama, vLLM o TGI no confirmada en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF | 35B/3B activos (según nombre); 56,4B en safetensors | no disponible | apache-2.0 | Gated en HF |
| orcarouter/Qwen4-35B-A3B-abliterated (modelo base) | 35B/3B activos (según nombre) | no disponible | no disponible | HF |
| Modelo Qwen4-35B-A3B original | 35B/3B activos (según nombre) | no disponible | no disponible | HF |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (MoE multimodal abliterated) para establecer una comparativa de rendimiento. Los datos de la tabla se limitan a lo indicado en los tags del repositorio.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": los mecanismos de rechazo han sido eliminados o reducidos, lo que puede producir contenido inapropiado, peligroso o ilegal. No es apto para aplicaciones de cara al público sin filtros adicionales y revisión humana.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.
- Discrepancia en el recuento de parámetros: el nombre indica 35B totales y el safetensors declara 56,4B; verificar antes de dimensionar la infraestructura.
- Idiomas limitados a inglés y chino según los tags; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos específicos de evaluación en la información disponible.
- Sesgos: no documentados en la información proporcionada; los modelos derivados de Qwen suelen heredar sesgos de sus datos de entrenamiento.
- Licencia apache-2.0 declarada, pero el modelo base podría tener condiciones adicionales; verificar la licencia del modelo original antes de uso comercial.
- La cuantización Q6/Q8 introduce degradación de calidad respecto al modelo en precisión nativa; no se han publicado métricas de esa degradación.
- No hay información sobre longitud de contexto, tool calling ni soporte de agentes, lo que limita la planificación de casos de uso avanzados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peterclift/Qwen4-35B-A3B-abliterated-Q6-Q8-vision-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
