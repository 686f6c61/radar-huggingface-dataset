# SoraionAI/Sora-Forge

## Resumen
Sora-Forge es un modelo de lenguaje con capacidades de visión (vision-language model) publicado por SoraionAI en el Hub de Hugging Face, derivado de la familia Qwen3.5 en su variante de 9B de parámetros. El autor indica que el modelo fue afinado (finetuned) y convertido a formato GGUF empleando Unsloth, lo que lo orienta a inferencia local con llama.cpp y llama-cpp. Los pesos ocupan 6,8 GB en el repositorio, coherentes con una cuantización Q4_K_M.

La relevancia práctica del artefacto reside en que se distribuye ya cuantizado y con un fichero de proyección multimodal separado (F16-mmproj), de modo que puede ejecutarse con `llama-cli` en modo texto y con `llama-mtmd-cli` en modo multimodal sin necesidad de reconvertir pesos. No obstante, la información publicada es muy escasa: no se declaran licencia, idiomas, pipeline ni parámetros activos, y el repositorio no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (arquitectura base heredada, detalles no disponibles); incluye proyección multimodal |
| Parametros totales | 9.197.093.888 (aprox. 9,2B), según metadatos del Hub |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (fichero principal) y F16 para el proyector multimodal (mmproj) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (compatible con llama.cpp); los archivos se denominan `Qwen3.5-9B.Q4_K_M.gguf` y `Qwen3.5-9B.F16-mmproj.gguf` |

## Arquitectura y entrenamiento
El modelo es un finetune de Qwen3.5-9B, una arquitectura transformer con componente de visión que, según la model card y los tags, se ha entrenado con dos componentes separados: los pesos del modelo principal (convertidos a Q4_K_M) y un proyector multimodal F16 (mmproj). Los tags del repositorio incluyen `vision-language-model`, lo que confirma la naturaleza multimodal, aunque no se especifica el tipo de codificador visual ni el método de fusión.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o un modo de pensamiento. Tampoco se detalla el procedimiento de cuantización más allá de remitir a Unsloth, con la afirmación del autor de que el entrenamiento fue "2x faster" con esa herramienta. Toda la información sobre datos de entrenamiento debe considerarse no disponible.

## Capacidades
- Generación de texto y conversación, con soporte para plantillas Jinja mediante la opción `--jinja` de llama-cli.
- Comprensión multimodal (imagen + texto) a través de `llama-mtmd-cli`, usando el fichero mmproj.
- Razonamiento y código: no confirmado por la model card, pero heredado potencialmente de la base Qwen3.5 (no disponible como dato verificado).
- Multilingüismo: no disponible; no se listan idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso
- Inferencia local de texto con llama.cpp: el fichero Q4_K_M permite ejecutar el modelo en portátiles o estaciones de trabajo sin GPU dedicada de gran tamaño, usando `llama-cli -hf SoraionAI/Sora-Forge --jinja`.
- Asistentes conversacionales con imágenes: el fichero mmproj permite atender consultas sobre capturas de pantalla, documentos escaneados o fotografías mediante `llama-mtmd-cli`, adecuado para prototipos de atención al usuario.
- Prototipado rápido de aplicaciones RAG: con pesos ya cuantizados y un contexto no documentado, el modelo sirve para experimentar con pipelines de recuperación y generación antes de pasar a modelos mayores.
- Evaluación de fine-tunes: útil para investigadores que quieran comparar el comportamiento de un finetune de Qwen3.5-9B frente a la base original en tareas concretas.
- Despliegue en entornos aislados sin acceso a la nube: al ser un artefacto GGUF descargable y ejecutable offline con llama.cpp, encaja en escenarios con requisitos de privacidad.
- Generación de descripciones y etiquetas sobre lotes de imágenes: uso por lotes con llama-mtmd-cli para catalogar contenido visual cuando no se requiere alta precisión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 5-6 GB para los pesos Q4_K_M (tamaño del repositorio 6,8 GB incluyendo el mmproj F16); el proyector multimodal añade aproximadamente 1-2 GB en F16. Cifras aproximadas, no publicadas por el autor.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, una RTX 3060 de 12 GB, RTX 4070 o RTX 4080 serían suficientes para la versión Q4_K_M; A100/H100 solo tendrían sentido para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, presumiblemente en GPUs con 8 GB o más para la versión Q4_K_M en texto; para multimodal se recomienda 12 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), llama-cpp (bindings). Ollama no soporta mmproj separado, por lo que el autor indica que debe crearse un modelo fusionado bf16 con un Modelfile; la model card no documenta la ruta exacta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sora-Forge | ~9,2B | no disponible | no disponible | GGUF + mmproj | Finetune de Qwen3.5-9B, multimodal |
| Qwen3.5-9B (base) | ~9,2B | no disponible | no disponible | safetensors/GGUF | Modelo original del que deriva |
| Alternativas de 7-9B (p. ej. Llama 3.x 8B, Gemma) | ~7-9B | no disponible | no disponible | GGUF/safetensors | Comparación no verificable con la información disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto o licencia frente a otras alternativas; los modelos citados son referencias de categoría y sus datos no se han verificado en esta búsqueda.

## Limitaciones y advertencias
- Licencia no declarada: no puede asumirse uso comercial; conviene contactar con el autor o consultar el repo original de Qwen3.5.
- Idiomas no especificados: el rendimiento multilingüe es desconocido.
- Contexto no documentado: no se puede planificar con seguridad el tamaño de ventana.
- Sin benchmarks: no existen métricas verificadas que respalden el rendimiento; la afirmación "2x faster" de Unsloth se refiere al entrenamiento, no a la inferencia.
- Repositorio sin descargas ni "likes": señales de madurez escasas; posible modelo experimental.
- Ollama no soporta mmproj separado: el flujo documentado para Ollama requiere fusionar pesos bf16, lo que aumenta los requisitos de hardware y no está detallado paso a paso.
- Riesgo de alucinación no evaluado; como cualquier modelo de 9B sin benchmarks publicados, en tareas críticas debe supervisarse.
- Sesgos desconocidos: al no publicarse composición del dataset, no se pueden anticipar sesgos específicos.

## Enlaces
- [Hugging Face: SoraionAI/Sora-Forge](https://huggingface.co/SoraionAI/Sora-Forge)
- [Unsloth (repositorio)](https://github.com/unslothai/unsloth)
- [Guía de API Design (resultado de búsqueda irrelevante para este modelo)](https://www.geeksforgeeks.org/blogs/api-design-roadmap/)
