# undead55/nimble-orchard

## Resumen

Nimble-orchard es un modelo de lenguaje publicado en Hugging Face por el usuario undead55 bajo licencia Apache 2.0. Los metadatos lo etiquetan como perteneciente a la familia "gemma4", lo que sugiere que se trata de un modelo derivado, ajustado o reempaquetado a partir de la arquitectura Gemma de Google, aunque no se dispone de documentación oficial que confirme el linaje exacto ni el proceso de entrenamiento aplicado. El repositorio tiene un tamaño de 62,6 GB y contiene pesos en formato safetensors con 31.273.088.876 parámetros totales, lo que lo sitúa en la franja de los modelos de aproximadamente 31 mil millones de parámetros.

El modelo se distribuye con acceso restringido (gated), de modo que cualquier uso requiere aceptar previamente las condiciones establecidas por el autor en Hugging Face. No se han publicado datos sobre longitud de contexto, idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks, y el repositorio no registra descargas ni interacciones en el momento de redactar esta ficha.

Por su tamaño y su licencia permisiva, resulta relevante para equipos que necesiten desplegar un modelo de ~31B en infraestructura propia con fines comerciales, pero la ausencia de documentación técnica obliga a validar su comportamiento empíricamente antes de considerarlo en producción. La etiqueta "gemma4" debe tratarse como indicio, no como garantía, de compatibilidad con el ecosistema Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta "gemma4" sugiere base tipo transformer decoder-only de la familia Gemma; sin confirmar) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos originales en safetensors; cuantizaciones GGUF/AWQ no publicadas en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo más allá de la etiqueta "gemma4" asociada al repositorio. Si esa etiqueta es correcta, cabría esperar un transformer decoder-only con atención multi-cabeza, normalización RMSNorm y activaciones GeGLU, siguiendo el diseño habitual de la familia Gemma, pero no hay confirmación documental de que se mantengan esas decisiones ni de si se han introducido modificaciones estructurales.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del corpus, la existencia de fases de ajuste supervisado, RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. Cualquier afirmación al respecto sería especulativa y no debe tomarse como base para decisiones de ingeniería.

## Capacidades

- Generación de texto autoregresiva: capacidad esperable en un modelo de 31B parámetros, si bien no se ha documentado oficialmente.
- Razonamiento y matemáticas: no disponible; no hay evaluaciones publicadas.
- Generación de código: no disponible; no se confirma soporte ni calidad.
- Tool calling / function calling: no disponible; no se documenta plantilla de chat ni formato de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas está vacío en los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación interna de modelos de ~31B: el modelo puede desplegarse en un entorno controlado para medir su calidad frente a alternativas consolidadas antes de adoptarlo en un pipeline, dado que su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.
- Fine-tuning sobre dominio propio: con 31B parámetros y pesos en safetensors, es viable aplicar LoRA o QLoRA sobre datos corporativos (legal, sanitario, financiero) para especializar el modelo, siempre que se valide primero su calidad base.
- Generación de texto asistida en herramientas internas: integración en asistentes de documentación o redacción técnica dentro de una organización, aprovechando la licencia permisiva para evitar dependencias de proveedores externos.
- Investigación sobre linaje Gemma: útil para estudiar diferencias entre variantes derivadas y el modelo original Gemma, comparando comportamientos con la misma tokenizer si se confirma compatibilidad.
- Base para experimentos de cuantización: al tratarse de un checkpoint de 31B, sirve como banco de pruebas para evaluar técnicas de cuantización (GPTQ, AWQ, GGUF) y medir la degradación de calidad resultante.
- Despliegue on-premise con requisitos de soberanía de datos: organizaciones que no pueden enviar información a APIs externas pueden alojar el modelo en su propia infraestructura, aceptando las condiciones de acceso del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62,5 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: en torno a 32-35 GB, viable en una A100 40GB o H100 80GB.
- VRAM estimada en cuantización de 4 bits: en torno a 16-20 GB, lo que permitiría su ejecución en una RTX 4090 (24 GB) con contexto limitado.
- GPU recomendadas: H100 80GB, A100 80GB o A100 40GB (con cuantización); configuraciones multi-GPU para FP16 sin cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantización de 4 bits y ventana de contexto reducida; no en FP16.
- Opciones de despliegue: vLLM, TGI y llama.cpp son compatibles en principio con safetensors, pero al no publicarse cuantizaciones GGUF en el repo habría que generarlas localmente. Ollama requeriría conversión previa.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks publicados |
|---|---|---|---|---|---|
| undead55/nimble-orchard | 31,27B | No disponible | Apache 2.0 | Gated en HF | No |
| Gemma 2 27B (Google) | 27B | 8K tokens | Gemma Terms | Abierto en HF | Sí (MMLU, GSM8K, HumanEval) |
| Mistral Small 24B | 24B | 32K-128K tokens | Apache 2.0 | Abierto en HF | Sí |
| Qwen 2.5 32B | 32,5B | 128K tokens | Apache 2.0 (variantes) | Abierto en HF | Sí |

La comparación es aproximada: nimble-orchard carece de documentación que permita equipararlo en contexto o rendimiento con las alternativas citadas. Su principal ventaja diferencial es la licencia Apache 2.0 combinada con un tamaño de 31B, pero la falta de benchmarks y de plantilla de chat documentada lo sitúa por detrás en madurez frente a Gemma 2 27B, Mistral Small 24B o Qwen 2.5 32B.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay model card con detalles de entrenamiento, tokenizer, plantilla de chat ni contexto máximo, lo que dificulta su integración fiable en producción.
- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos; conviene revisar dichas condiciones por si imponen restricciones adicionales más allá de Apache 2.0.
- Riesgo de alucinación: no cuantificado; sin evaluaciones publicadas no es posible estimar la tasa de errores factuales.
- Sesgos: desconocidos, al no documentarse la composición del dataset ni procesos de alineación.
- Idiomas: el campo de idiomas está vacío; no se garantiza un rendimiento multilingüe equilibrado.
- Linaje incierto: la etiqueta "gemma4" no confirma compatibilidad con herramientas, tokenizers o recetas de fine-tuning del ecosistema Gemma oficial.
- Sin actividad comunitaria: cero descargas y cero likes en el momento de la ficha, lo que reduce la probabilidad de encontrar soporte o incidencias resueltas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor podría imponer condiciones adicionales en el formulario de acceso; verificar antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/undead55/nimble-orchard
- No se han encontrado papers, blogs, repositorios de código ni demos asociados al modelo en la información disponible.
