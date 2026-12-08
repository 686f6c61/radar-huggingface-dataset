# netprojects/Qwen4-35B-A3B-Multilingual-Fix-LayerFit-MLX-3bit

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-LayerFit-MLX-3bit es una exportación cuantizada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario netprojects. Se trata de un derivado que combina tres intervenciones: la fusión de un adaptador LoRA de corrección multilingüe (rank 37, obra de LPFchan) en la cabeza de salida en BF16, una asignación mixta de cuantización por capas denominada LayerFit (2/3/4 bits) sobre el tronco del modelo, y una tabla n-gram cuantizada a 4 bits afín con grupo de 32. Los pesos de visión y de MTP (multi-token prediction) se conservan en BF16.

El modelo base es un Mixture of Experts con 35B de parámetros totales y 3B activos por token, orientado a generación de texto, razonamiento y capacidades multilingües. Esta exportación concreta está pensada para ejecutarse en el ecosistema MLX de Apple (Apple Silicon), no en GPUs convencionales, lo que la hace relevante para desarrolladores que quieran desplegar un MoE de gran tamaño en hardware de Apple con requisitos de memoria reducidos.

Es importante señalar que el autor advierte explícitamente de que esta exportación solo ha superado comprobaciones estructurales (paridad de bytes en la cabeza adaptada y en los tensores MTP), pero no se ha probado la calidad en tiempo de ejecución ni la calidad multilingüe sobre este derivado exacto. El recuento real de parámetros en safetensors (56.823.261.843) difiere del nominal del nombre (35B), lo que probablemente refleja la inclusión de pesos adicionales (visión, MTP, tabla n-gram) en el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (qwen4_moe) con pesos de visión y MTP; tronco cuantizado con asignación LayerFit mixta 2/3/4 bits |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (según el nombre A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit mixta 2/3/4 bits en el tronco; tabla n-gram 4-bit affine (grupo 32); visión y MTP en BF16; cabeza de salida en BF16 |
| Idiomas soportados | no disponible (el adaptador fusionado se denomina "Multilingual Fix") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: 35B de parámetros totales con 3B activos por token, lo que reduce el coste computacional por paso de decodificación manteniendo una capacidad de representación elevada. El checkpoint incorpora además pesos de visión y de MTP (multi-token prediction), lo que sugiere capacidades multimodales y decodificación especulativa en el modelo original.

Sobre esta base, el derivado aplica tres transformaciones. Primero, fusiona el adaptador LoRA "Multilingual Fix" de rank 37 (autor LPFchan) en la cabeza de salida en BF16, con el objetivo de mejorar el comportamiento multilingüe. Segundo, aplica una asignación de cuantización por capas denominada LayerFit, que asigna precisiones mixtas de 2, 3 y 4 bits al tronco según la sensibilidad de cada capa. Tercero, cuantiza la tabla n-gram a 4 bits afín con grupo de 32. Los pesos de visión y MTP se mantienen en BF16 para preservar su fidelidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si el modelo base empleó RLHF o DPO. El autor indica que la conversión se realizó con la versión 0.8.5 del runtime oMLX compatible con Qwen4, y que la exportación pasó comprobaciones estructurales, incluida la paridad de bytes en la cabeza adaptada y en los tensores MTP.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, con 3B de parámetros activos por token.
- Capacidades multilingües mejoradas: el adaptador fusionado "Multilingual Fix" está diseñado para corregir el comportamiento en idiomas distintos del inglés; el ejemplo de la model card usa una consulta en griego.
- Procesamiento multimodal: el checkpoint conserva pesos de visión en BF16, lo que apunta a capacidad de entrada de imágenes, aunque no se detalla su alcance.
- Decodificación especulativa: el modelo incorpora pesos MTP, aunque el helper incluido desactiva explícitamente el MTP especulativo por defecto.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización mixta 2/3/4 bits permiten ejecutar un MoE de gran tamaño en equipos con memoria unificada de Apple, aprovechando la asignación LayerFit para reducir el consumo de memoria del tronco.
- Asistentes multilingües: la fusión del adaptador "Multilingual Fix" hace que este derivado sea adecuado para aplicaciones de atención al usuario en varios idiomas, como demuestra el ejemplo en griego de la model card.
- Prototipado de investigación sobre cuantización: LayerFit constituye un caso de estudio práctico de asignación de precisión por capas en un MoE, útil para investigadores que evalúen el equilibrio entre memoria y calidad.
- Experimentación con decodificación especulativa: aunque el helper la desactiva por defecto, los pesos MTP en BF16 permiten a desarrolladores probar configuraciones de decodificación especulativa en el runtime oMLX.
- Tareas de visión experimental: los pesos de visión conservados en BF16 permiten explorar entradas multimodales, siempre con la advertencia de que la calidad no ha sido validada en este derivado.
- Evaluación comparativa de derivados comunitarios: sirve como referencia para medir el impacto de la fusión de LoRA y la cuantización LayerFit frente al modelo base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la calidad en tiempo de ejecución y la calidad multilingüe no se han probado sobre este derivado exacto, y remite a `UPSTREAM-ADAPTER.md` para la evaluación del autor del adaptador original.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 31,6 GB; se requiere al menos esa cantidad de memoria unificada para cargar el checkpoint completo.
- Hardware objetivo: Apple Silicon con MLX; el helper requiere el runtime oMLX compatible con Qwen4 (versión 0.8.5 usada en la conversión).
- GPU convencionales: no es el objetivo de esta exportación; el formato MLX no está pensado para CUDA.
- Opciones de despliegue: MLX y el helper `run_qwen4.py` incluido, que reutiliza el runner y el procesador fijado de la build estándar de NetProjects Qwen4. El helper selecciona explícitamente `mmap` para la tabla n-gram y desactiva el MTP especulativo; los clientes MLX genéricos pueden no aplicar esas opciones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors (BF16) | apache-2.0 | Modelo original de Qwen; mayor fidelidad, mayor requisito de memoria |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA (LPFchan) | adaptador LoRA rank 37 | no disponible | LoRA | no disponible | Adaptador multilingüe sin fusionar; requiere el modelo base |
| Este derivado (LayerFit MLX 3-bit) | 56,8B en safetensors | no disponible | safetensors MLX cuantizado | apache-2.0 | Cuantización mixta 2/3/4 bits, adaptador fusionado, orientado a Apple Silicon |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Calidad no validada: el autor advierte de que la calidad en tiempo de ejecución y multilingüe no se ha probado sobre este derivado exacto; solo se han verificado comprobaciones estructurales.
- Dependencia de runtime: requiere el runtime oMLX compatible con Qwen4 y el procesador incluido; los clientes MLX genéricos pueden no aplicar la configuración de `mmap` ni la desactivación del MTP especulativo.
- Cuantización agresiva: la asignación mixta de 2 bits en algunas capas puede degradar la calidad frente al modelo base en BF16; no hay datos publicados que cuantifiquen esa pérdida.
- Plataforma restringida: el formato MLX limita su uso a Apple Silicon; no es directamente desplegable en CUDA ni en servidores x86 convencionales.
- Idiomas: aunque el adaptador se denomine "Multilingual Fix", no se documenta la lista de idiomas soportados ni la cobertura real.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación para este derivado; se heredan los riesgos del modelo base, no evaluados aquí.
- Licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador original antes de producción.
- Recuento de parámetros: la discrepancia entre el nombre (35B) y el recuento real en safetensors (56,8B) debe tenerse en cuenta al planificar memoria y despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-Multilingual-Fix-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Adaptador LoRA multilingüe original: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/b34eb577a3a488f593a992c8f7a2f82cbf940a67
