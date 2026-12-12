# sauceyy909/Scout

## Resumen

Scout es un modelo de lenguaje multimodal de tipo image-text-to-text desarrollado por el usuario sauceyy909, obtenido mediante un ajuste fino con QLoRA y PEFT (herramientas de Unsloth) sobre el modelo base google/gemma-4-12B-it. Con 11.959.730.224 parámetros totales (aproximadamente 12B), hereda la arquitectura Gemma 4 y añade capacidades orientadas a tareas científicas (física cuántica, diagramas de Feynman, física de partículas) y a la calibración de confianza mediante el esquema que el autor denomina GRDU (separación de afirmaciones establecidas, dependientes del modelo y especulativas).

El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors y GGUF, lo que facilita su despliegue tanto en transformers como en llama.cpp u Ollama. Está pensado como motor de un asistente de escritorio (Scout Desktop) con capacidades agénticas: ejecución de comandos, lectura y escritura de ficheros, búsqueda web y razonamiento multi-paso. Su ventana de contexto declarada es de 262k tokens, lo que lo sitúa en la categoría de contexto largo.

La relevancia actual del modelo radica en su combinación de un backbone multimodal de 12B con un ajuste fino especializado en rigor científico y en el uso como agente autónomo dentro de una aplicación de escritorio para Windows y Linux. No obstante, la información pública disponible es limitada: no se han publicado resultados de benchmarks ni detalles exhaustivos del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), ajuste fino con QLoRA/PEFT |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262k tokens (declarado en tags) |
| Tipos de cuantizacion | GGUF (disponible en el repo); otras no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LoRA |

## Arquitectura y entrenamiento

Scout se construye sobre google/gemma-4-12B-it, un transformer multimodal de tipo image-text-to-text. El ajuste fino se realizó con QLoRA y PEFT usando Unsloth, lo que implica cuantización de 4 bits durante el entrenamiento y adaptadores de bajo rango sobre el modelo base. El pipeline declarado es image-text-to-text, y los tags incluyen "any-to-any" y "audio", aunque no se detalla en la información disponible qué modalidades de entrada y salida están realmente activas tras el ajuste.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Los tags sugieren un énfasis en datos de física cuántica, diagramas de Feynman, física de partículas y calibración de confianza (GRDU), pero se desconoce el volumen y la procedencia de esos datos. Tampoco se documentan innovaciones técnicas propias más allá del ajuste fino y la integración agéntica en la aplicación de escritorio.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento visible ("thinking mode") en la aplicación de escritorio.
- Procesamiento de imagen y texto (pipeline image-text-to-text); los tags mencionan audio y "any-to-any", aunque no se detalla su alcance.
- Razonamiento científico especializado: física cuántica, diagramas de Feynman y física de partículas.
- Calibración de confianza mediante el esquema GRDU: separación de afirmaciones establecidas, dependientes del modelo y especulativas.
- Ejecución de código y comandos de shell (PowerShell en Windows, bash en Linux) dentro de la aplicación Scout Desktop.
- Lectura y escritura de ficheros en el sistema local, con confirmación del usuario.
- Búsqueda web con citación de fuentes.
- Soporte de agentes y razonamiento multi-paso encadenado (escribir, ejecutar, leer el error, corregir, reintentar).
- Capacidades multilingües limitadas al inglés según el campo `language`.
- Generación de arte vectorial (mencionado en la model card como caso de uso de la app).

## Casos de uso

- Asistente de escritorio agéntico: Scout Desktop utiliza el modelo para interpretar peticiones del usuario, escribir scripts, ejecutarlos en un entorno controlado y reportar resultados, con confirmación previa de cada comando y fichero.
- Automatización de tareas locales: renombrado de fotos por fecha, conversión de CSV en informes, corrección de errores a partir de trazas de ejecución; el modelo encadena escritura de código, ejecución y verificación.
- Razonamiento científico asistido: explicación de procesos de física de partículas (por ejemplo, producción de pares e+e- → μ+μ-) y lectura de diagramas de Feynman con identificación de vértices y acoplamientos.
- Evaluación crítica de afirmaciones científicas: separación de lo establecido, lo dependiente del modelo y lo especulativo en temas como la radiación de Hawking, útil en divulgación y revisión.
- Búsqueda web aumentada: consultas sobre versiones recientes de software, precios o noticias, con recuperación de fuentes y respuesta citada.
- Generación de código en pipelines de desarrollo: el modelo puede integrarse en flujos de CI/CD para proponer parches, ejecutar pruebas y corregir errores de forma iterativa.
- Creación de arte vectorial: generación de logotipos e ilustraciones escalables a partir de una descripción textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~12B en FP16 se requieren aproximadamente 24 GB, y en cuantizaciones de 4 bits del orden de 7-8 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no especificadas; el servicio en la nube del autor emplea vLLM sobre GPU dedicada.
- Compatibilidad con GPU de consumo: probable en cuantización GGUF de 4 bits en GPUs con 8-12 GB de VRAM, si bien no se confirma en la información disponible.
- Opciones de despliegue: transformers, llama.cpp, Ollama (según tags), vLLM (usado por el servicio del autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Modalidad | Disponibilidad |
|---|---|---|---|---|---|
| Scout (sauceyy909) | ~12B | 262k | Apache 2.0 | image-text-to-text | Hugging Face (safetensors, GGUF, LoRA) |
| google/gemma-4-12B-it | ~12B | no disponible | no disponible | image-text-to-text | Hugging Face |
| Alternativas de ~12B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Scout con alternativas de la misma categoría.

## Limitaciones y advertencias

- Idiomas: el campo `language` solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar afirmaciones plausibles pero falsas, especialmente en dominios científicos especializados; el esquema GRDU mitiga pero no elimina este riesgo.
- Datos de entrenamiento no documentados: se desconoce la composición y el volumen del dataset, lo que dificulta evaluar sesgos y cobertura.
- Ausencia de benchmarks: no hay métricas publicadas que permitan validar el rendimiento frente al modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-12B-it, cuya licencia no se detalla en la información disponible.
- Ejecución de comandos: la capacidad agéntica de ejecutar shell y modificar ficheros introduce riesgos de seguridad; la aplicación mitiga con confirmaciones, pero en despliegues propios deben implementarse sandboxing y controles.
- Modalidades: aunque los tags mencionan audio y "any-to-any", no se confirma su funcionamiento real tras el ajuste fino.
- Madurez: el modelo se publicó en diciembre de 2026 y cuenta con 0 likes y 1165 descargas, lo que sugiere una adopción y validación comunitaria aún limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sauceyy909/Scout
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo Scout Cyan (variante de razonamiento prolongado): https://huggingface.co/sauceyy909/Scout-Cyan
- Consola de gestión de cuenta y tiempo: https://scoutconsole.surge.sh
- Política de privacidad: https://scoutconsole.surge.sh/privacy/
- Eliminación de cuenta: https://scoutconsole.surge.sh/delete/
- Descarga Scout Desktop para Windows: https://huggingface.co/sauceyy909/Scout/resolve/main/desktop/Scout-Setup-1.0.0.exe?download=true
- Descarga Scout Desktop para Linux (.deb): https://huggingface.co/sauceyy909/Scout/resolve/main/desktop/Scout-1.0.0-amd64.deb?download=true
- Sumas de verificación: https://huggingface.co/sauceyy909/Scout/tree/main/desktop/SHA256SUMS.txt
