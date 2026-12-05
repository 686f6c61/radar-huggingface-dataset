# S280D/Jigglypuff-1.1-gguf

## Resumen

Jigglypuff-1.1-gguf es una conversión al formato GGUF de un modelo de la familia Qwen3.5, concretamente una variante de 4B parámetros (el nombre de los ficheros, Qwen3.5-4B, así lo indica). El autor del repositorio, S280D, no ha publicado información sobre el proceso de ajuste fino ni sobre qué distingue a "Jigglypuff-1.1" del modelo base, por lo que la ficha se limita a lo que puede deducirse de los metadatos y de los ficheros incluidos.

El paquete está pensado para inferencia local con llama.cpp y está etiquetado como vision-language-model, con lo que incluye un proyector multimodal (mmproj) además de los pesos del modelo de lenguaje. Esto lo sitúa en la categoría de modelos pequeños con capacidad de visión, adecuados para despliegues en hardware de consumo.

El interés práctico del repositorio es que ofrece una ruta directa a un modelo conversacional multimodal de ~4.300 millones de parámetros en cuantización Q4_K_M y BF16, ejecutable con `llama-cli` y `llama-mtmd-cli`. La ausencia de descargas, de licencia declarada y de documentación adicional obliga a tratar esta ficha como una evaluación preliminar de disponibilidad más que de rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tags y nombres de fichero); detalles no disponibles |
| Parámetros totales | 4.326.350.848 (~4,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (proyector multimodal `mmproj`) y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Los metadatos confirman una arquitectura de tipo transformer perteneciente a la familia Qwen3.5, con un tamaño de 4,3 mil millones de parámetros. El repositorio incluye dos artefactos: `Qwen3.5-4B.Q4_K_M.gguf`, que contiene los pesos del modelo de lenguaje en cuantización de 4 bits, y `Qwen3.5-4B.BF16-mmproj.gguf`, que contiene el proyector multimodal en precisión BF16 necesario para el procesamiento de imágenes con `llama-mtmd-cli`. La etiqueta vision-language-model confirma que el modelo base es multimodal.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre qué ajuste adicional aplicó el autor bajo el nombre "Jigglypuff-1.1". La conversión a GGUF se realizó con Unsloth, según la model card. Cualquier afirmación sobre innovaciones técnicas (atención lineal, decodificación especulativa, modos de razonamiento) sería especulativa y no se recoge aquí.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Procesamiento de imágenes: el fichero mmproj y la etiqueta `vision-language-model` indican entrada multimodal (imagen + texto).
- Compatibilidad con llama.cpp mediante plantilla Jinja (`--jinja`), lo que habilita el formato de chat del modelo base.
- Inferencia multimodal mediante `llama-mtmd-cli`.
- Capacidades de tool calling, agentes, matemáticas o código: no disponibles en la información proporcionada; es plausible que el modelo base Qwen3.5 las soporte, pero no se puede confirmar para esta conversión concreta.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local: al ser un modelo de ~4B en Q4_K_M, cabe en equipos de consumo y permite mantener un chatbot privado sin conexión, usando `llama-cli` con la plantilla Jinja.
- Descripción y análisis de imágenes en local: con `llama-mtmd-cli` y el fichero mmproj se puede procesar una imagen junto a una pregunta de texto, útil para prototipos de accesibilidad o etiquetado asistido.
- Evaluación de modelos pequeños multimodales: el repositorio sirve como banco de pruebas para comparar la calidad de un Qwen3.5-4B cuantizado frente a alternativas de tamaño similar antes de comprometerse con un despliegue mayor.
- Integración en aplicaciones de escritorio: el formato GGUF y la compatibilidad con llama.cpp permiten embeber el modelo en herramientas de escritorio sin dependencias de servicios en la nube.
- Prototipado rápido de pipelines RAG con entrada visual: combinando recuperación de documentos e imágenes, el modelo puede responder preguntas sobre capturas o diagramas en entornos de desarrollo.
- Pruebas de cuantización: comparar la salida de Q4_K_M frente a BF16 en tareas de visión permite medir la degradación introducida por la cuantización de 4 bits en este modelo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa una fracción del repositorio de 3,5 GB (que incluye también el mmproj en BF16); se puede estimar un consumo de unos 3-4 GB de VRAM para el modelo de lenguaje en Q4_K_M más el proyector multimodal. Cifra orientativa, no confirmada por el autor.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para la variante Q4_K_M con visión; para BF16 completo se necesitarían del orden de 9-10 GB solo para los pesos del modelo de lenguaje.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en tarjetas de 8 GB puede requerir descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y por extensión entornos compatibles con GGUF como Ollama o LM Studio, aunque no están documentados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Jigglypuff-1.1-gguf | ~4,3B | no disponible | Sí (mmproj) | no disponible | GGUF |
| Qwen2.5-VL-3B (referencia de la familia) | ~3B | no disponible en esta ficha | Sí | no disponible | safetensors/GGUF |
| Llama 3.2 3B Instruct | ~3B | no disponible en esta ficha | No (variante 11B sí) | no disponible | safetensors/GGUF |

La comparación con alternativas concretas no puede completarse con rigor porque no se dispone de datos de rendimiento ni de licencia del modelo evaluado. Se recomienda contrastar directamente con el modelo base Qwen3.5-4B una vez publicada su documentación oficial.

## Limitaciones y advertencias

- No se declara licencia: no se puede asumir uso comercial permitido; hay que verificar la licencia del modelo base Qwen3.5 antes de cualquier despliegue en producción.
- El autor no documenta el ajuste "Jigglypuff-1.1": se desconoce si introduce cambios de comportamiento, sesgos o restricciones respecto al modelo base.
- Sin datos de benchmarks ni de evaluación, no hay evidencia de calidad en tareas concretas.
- Riesgo de alucinación inherente a los modelos de ~4B, especialmente en razonamiento multi-paso y matemáticas.
- La cuantización Q4_K_M puede degradar tareas sensibles a precisión, como la lectura de texto en imágenes.
- Idiomas soportados no declarados: el rendimiento en castellano no está verificado.
- Repositorio sin descargas ni validación de la comunidad: conviene verificar la integridad de los ficheros GGUF antes de usarlos.
- Longitud de contexto desconocida: no se debe asumir una ventana amplia en aplicaciones con documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/S280D/Jigglypuff-1.1-gguf
- Unsloth (herramienta de conversión a GGUF): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
