# reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF

## Resumen

Qwen3.5-0.8-Cyber-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario reaperdoesntknow dentro de su colección CIx de modelos orientados a ciberseguridad. El repositorio ofrece una escalera de cuantizaciones (BF16, Q8_0, Q6_K, Q4_K_M y Q2_K_L) pensada para inferencia local con llama.cpp y Ollama, además de un artefacto mmproj en BF16 para el proyector multimodal.

El modelo base tiene 752.393.024 parámetros (aproximadamente 0,75 mil millones), lo que lo sitúa en la categoría de modelos ultraligeros para entornos con recursos limitados (edge, CPU, prototipado). La etiqueta "Cyber" debe interpretarse como nombre de la variante del repositorio: la model card no documenta el dataset de ajuste fino ni resultados de evaluación, por lo que no constituye una afirmación verificada de capacidades específicas de ciberseguridad.

Su relevancia actual radica en que permite ejecutar un modelo conversacional de la familia Qwen3.5 en hardware muy modesto, con opciones de cuantización que van desde 1,52 GB (BF16) hasta 484 MB (Q2_K_L), y con compatibilidad directa con el ecosistema llama.cpp y Ollama. El repositorio acumula 19.576 descargas y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 752.393.024 (~0,75B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q2_K_L |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El repositorio deriva del modelo base Qwen/Qwen3.5-0.8B, un transformer de 0,75B parámetros de la familia Qwen3.5. No se dispone de información pública en la model card sobre la arquitectura interna detallada (número de capas, dimensiones de atención, mecanismos de atención lineal o híbridos), ni sobre el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO.

La model card indica explícitamente que el dataset de ajuste fino y la receta de entrenamiento no están documentados en los archivos públicos revisados. La conversión a GGUF se realizó con herramientas de Unsloth / llama.cpp, y el repositorio incluye un artefacto mmproj en BF16 (207 MB) junto con componentes de visión en la configuración, aunque la propia card advierte de que la ruta multimodal extremo a extremo no está validada para esta release.

## Capacidades

- Generación de texto conversacional en formato multi-turno (pipeline text-generation).
- Compatibilidad con llama.cpp y Ollama mediante plantillas Jinja (`--jinja`).
- Ruta multimodal potencial mediante el artefacto mmproj en BF16, pendiente de verificación local según la model card.
- Etiquetas think: la model card menciona la familia Qwen3.5, pero no se confirma explícitamente el modo de razonamiento en esta variante.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles (idiomas no especificados en los metadatos).
- Capacidad especial de ciberseguridad: no verificada; "Cyber" es solo el nombre de la variante del repositorio.

## Casos de uso

- Prototipado en CPU y entornos con memoria limitada: la cuantización Q4_K_M (529 MB) permite ejecutar el modelo en máquinas sin GPU dedicada mediante llama.cpp, útil para pruebas de concepto y validación de pipelines antes de escalar a modelos mayores.
- Comparación reproducible de niveles de cuantización: el repositorio incluye cinco variantes (BF16 a Q2_K_L) que permiten medir el impacto de la cuantización en calidad y latencia sobre el mismo modelo base, un caso de uso de investigación aplicada.
- Asistentes conversacionales locales de bajo coste: el modelo puede gestionar diálogos multi-turno en aplicaciones de escritorio o dispositivos edge donde no es viable desplegar modelos de mayor tamaño.
- Integración en aplicaciones de escritorio con Ollama: el comando `ollama run hf.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF:Q4_K_M` permite incorporar un chatbot local a herramientas de escritorio sin infraestructura de servidor.
- Evaluación de la ruta multimodal en entornos de laboratorio: el artefacto mmproj en BF16 permite experimentar con entrada de imágenes, siempre que se verifique localmente el funcionamiento extremo a extremo antes de depender de ella.
- Educación y demostraciones de inferencia cuantizada: la variante Q2_K_L (484 MB) sirve para ilustrar en talleres o cursos cómo funcionan las cuantizaciones GGUF y qué compromisos de calidad introducen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay resultados de evaluación ni líneas base de comparación publicadas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 484 MB (Q2_K_L) y 1,52 GB (BF16) solo para los pesos; el consumo real en memoria es algo superior por el contexto y los buffers de inferencia.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con memoria compartida.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también es viable en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... --jinja`) y Ollama (`ollama run hf.co/...`). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8-Cyber-GGUF | ~0,75B | No disponible | Apache-2.0 | GGUF (este repo) | Cuantizaciones múltiples; sin benchmarks publicados |
| Qwen/Qwen3.5-0.8B (base) | ~0,75B | No disponible | Apache-2.0 | Hugging Face | Modelo original sin cuantizar |
| Alternativas de ~0,5-1B (p. ej. familias Llama, Gemma) | ~0,5-1B | Variable | Variable | Variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; la model card advierte de que las salidas pueden ser incorrectas, incompletas, sesgadas o inseguras.
- Riesgo de alucinación: presente; la card recomienda no tratar el modelo como fuente autoritativa para decisiones de seguridad, legales, médicas u operativas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en los metadatos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-0.8B.
- La etiqueta "Cyber" no está respaldada por evaluación verificada; no asumir capacidades específicas de ciberseguridad.
- La cuantización reduce el uso de memoria pero puede alterar la calidad de las salidas, especialmente en Q2_K_L.
- La ruta multimodal (mmproj) requiere verificación independiente antes de usarla en producción.
- El dataset de ajuste fino y la receta de entrenamiento no están documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Colección CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
