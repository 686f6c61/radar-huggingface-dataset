# YawtTechnologies/yawtllm

## Resumen

YawtLLM es una distribución de modelos cuantizados en formato GGUF derivada de la familia Qwen2.5-Coder, publicada por Yawt Technologies Private Limited. No se trata de un modelo entrenado desde cero, sino de una conversión y empaquetado de los pesos originales de Qwen2.5-Coder en cuantizaciones Q4_K_M orientadas a inferencia local en CPU mediante llama.cpp y el runtime propietario YawtAI Neural Engine. El repositorio incluye variantes nominales de 7B, 14B y 32B, aunque solo las dos primeras están disponibles en el momento de la publicación.

El modelo resuelve el problema de ejecutar generación de código asistida por IA en entornos sin GPU o con recursos limitados, ofreciendo pesos ya cuantizados y listos para consumir con llama.cpp. La relevancia actual radica en la proliferación de flujos de trabajo de desarrollo local y privado, donde el envío de código a APIs de terceros no es aceptable por motivos de confidencialidad. La ficha técnica se centra en la variante de 14B, cuyos parámetros totales declarados en safetensors son 14.770.033.664.

La arquitectura subyacente corresponde a un transformer decoder-only de Qwen2.5-Coder, con licencia Apache 2.0 heredada del modelo base. El contexto, los idiomas y los detalles de entrenamiento no se detallan en la model card del autor, por lo que se remiten a la documentación original de Qwen.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder) |
| Parametros totales | 14.770.033.664 (variante 14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card del autor |
| Tipos de cuantizacion | Q4_K_M (publicadas); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors en el repo, según metadatos) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-Coder, un transformer decoder-only con atención causal estándar, adaptado aquí mediante cuantización a Q4_K_M y conversión a GGUF. No hay entrenamiento adicional por parte de Yawt Technologies: la model card describe explícitamente las distribuciones como "quantized and converted derivatives of Qwen2.5-Coder foundation models". Por tanto, las innovaciones técnicas (tokenizador, RoPE, atención con sesgo QKV, etc.) son las del modelo base de Qwen.

Los datos de entrenamiento, el número de tokens, la composición del dataset y las fases de alineación (SFT, RLHF, DPO) no se detallan en la información proporcionada y deben consultarse en la documentación oficial de Qwen2.5-Coder. La model card menciona el uso de imatrix para la cuantización, técnica que calibra los pesos cuantizados con una matriz de importancia para preservar la calidad en precisiones bajas.

## Capacidades

- Generación de texto y código: hereda las capacidades de Qwen2.5-Coder para completar, generar y explicar código en múltiples lenguajes de programación.
- Razonamiento sobre código: depuración, explicación de fragmentos y refactorización según los casos de uso declarados por el autor.
- Inferencia local en CPU: diseñado para ejecutarse sin GPU mediante llama.cpp, llama-cpp-python o el runtime YawtAI Neural Engine.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integración con APIs compatibles con OpenAI, aunque no se detalla en la model card.
- Conversacional: la etiqueta conversational indica soporte de diálogo multi-turno.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en entornos air-gapped: el modelo se ejecuta íntegramente en local con llama.cpp, lo que permite autocompletar y explicar código en máquinas sin conexión a internet ni acceso a APIs externas, requisito habitual en sectores regulados.
- Revisión de código en CI/CD: integrado como paso de un pipeline mediante llama-cpp-python, puede generar resúmenes de diffs, detectar patrones sospechosos o proponer correcciones antes del merge, con la ventaja de no enviar código propietario a terceros.
- Formación y onboarding de desarrolladores: al ejecutarse en portátiles de gama media con cuantización Q4_K_M (8,99 GB), sirve como tutor de código local que explica fragmentos y responde dudas sin coste por token.
- Prototipado rápido de herramientas internas: equipos que construyen asistentes de código pueden usar el GGUF como backend de referencia en entornos de desarrollo antes de migrar a infraestructura GPU.
- Generación de documentación técnica: el modelo puede redactar docstrings y comentarios a partir de código fuente, ejecutándose en el mismo servidor que aloja el repositorio para mantener la confidencialidad.
- Evaluación de modelos en CPU: sirve como baseline cuantizado para comparar latencia y calidad frente a otras distribuciones GGUF de tamaño similar en hardware sin GPU.
- Despliegue en dispositivos edge: con 8,99 GB en Q4_K_M, puede ejecutarse en estaciones de trabajo con 16 GB de RAM, útil para entornos de campo o kioscos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del autor no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas de calidad tras la cuantización.

## Requisitos de hardware

- VRAM/RAM estimada: la variante 14B en Q4_K_M ocupa 8,99 GB, por lo que requiere al menos 10-12 GB de RAM libre para inferencia en CPU con contexto moderado; la variante 7B ocupa 4,68 GB.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU. Cualquier GPU con al menos 12 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) podría cargar la variante 14B con offloading parcial mediante llama.cpp.
- Cabe en GPU de consumo: la variante 7B Q4_K_M (4,68 GB) cabe en GPUs de 8 GB; la 14B requiere 12 GB o más para carga completa.
- Opciones de despliegue: llama.cpp, llama-cpp-python, YawtAI Neural Engine. No se mencionan vLLM, TGI ni Ollama en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YawtLLM 14B | 14,77B | no disponible | Q4_K_M GGUF | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder 14B (original) | 14,7B | 32.768 tokens (según documentación de Qwen) | safetensors, GPTQ, AWQ | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder 7B (original) | 7,6B | 32.768 tokens (según documentación de Qwen) | safetensors, GPTQ, AWQ | Apache 2.0 | Hugging Face |

La comparativa directa más relevante es con el modelo base original de Qwen, del que YawtLLM es una conversión. La diferencia principal es el formato GGUF ya cuantizado y el runtime propietario, frente a los pesos originales en safetensors que requieren cuantización propia. No se dispone de datos de rendimiento comparado para establecer diferencias de calidad tras la cuantización.

## Limitaciones y advertencias

- Es una conversión, no un modelo original: cualquier limitación de Qwen2.5-Coder (sesgos, alucinaciones en código, cobertura de lenguajes) se hereda íntegramente.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales; no se han publicado evaluaciones que cuantifiquen esa degradación.
- La model card no especifica la longitud de contexto soportada ni los idiomas, lo que dificulta planificar despliegues multilingües o con ventanas largas.
- No hay información sobre tool calling ni function calling, capacidades relevantes para agentes de código.
- El runtime YawtAI Neural Engine es propietario y su documentación no está enlazada en la información disponible; la portabilidad depende de llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a los requisitos de atribución de Qwen; conviene verificar el cumplimiento al redistribuir.
- El repositorio tiene 0 likes y 825 descargas, con creación y actualización en noviembre de 2026; es un proyecto reciente y con poca validación comunitaria.
- La variante 32B anunciada aún no está subida, por lo que no puede evaluarse.
- Riesgo de alucinación en APIs y librerías poco comunes, especialmente acentuado en cuantizaciones agresivas.

## Enlaces

- Hugging Face: https://huggingface.co/YawtTechnologies/yawtllm
- Modelo base Qwen2.5-Coder (familia original): no se proporciona enlace directo en la información disponible; buscar "Qwen2.5-Coder" en Hugging Face bajo la organización Qwen.
- llama.cpp: no se proporciona enlace en la información disponible.
- YawtAI Neural Engine: no se proporciona enlace en la información disponible.
