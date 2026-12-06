# Raja526/TopoVision-2B-GGUF

## Resumen

TopoVision-2B-GGUF es una conversión al formato GGUF de un modelo de lenguaje y visión de aproximadamente 1.940 millones de parámetros, publicado por el usuario Raja526 en Hugging Face. El modelo parte de la familia Qwen3.5 (según la etiqueta `qwen3_5` y los nombres de fichero `Qwen3.5-2B.*.gguf`) y ha sido afinado y convertido a GGUF mediante Unsloth, una herramienta que acelera el ajuste fino y la exportación de pesos cuantizados para llama.cpp.

El modelo está pensado para su uso con llama.cpp: los ficheros incluyen tanto los pesos del modelo base (en cuantización Q8_0) como un proyector multimodal (mmproj en F16), lo que permite inferencia texto e imagen mediante el binario `llama-mtmd-cli`. Resuelve el problema de desplegar un modelo visión-lenguaje pequeño en hardware modesto sin necesidad de infraestructura de GPU dedicada, a costa de una cuantización de 8 bits.

La información publicada por el autor es mínima: no hay model card detallada, ni datos de entrenamiento, ni licencia explícita, ni idiomas declarados. La ficha se completa con los datos disponibles y marca explícitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con proyector multimodal (base Qwen3.5-2B, según etiqueta y nombres de fichero); detalles no disponibles |
| Parametros totales | 1.942.653.248 (aprox. 1,94 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (pesos del modelo) y F16 (proyector multimodal mmproj) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 de 2B parámetros, un transformer decoder-only con capacidad multimodal mediante un proyector que conecta un codificador visual con el espacio de representaciones del modelo de lenguaje. El repositorio contiene dos ficheros: `Qwen3.5-2B.Q8_0.gguf` con los pesos cuantizados a 8 bits y `Qwen3.5-2B.F16-mmproj.gguf` con el proyector multimodal en precisión F16, lo que es el patrón habitual en llama.cpp para modelos visión-lenguaje.

El autor indica que el modelo fue afinado y convertido a GGUF con Unsloth, pero no especifica el dataset de ajuste fino, el número de tokens de entrenamiento, la composición de los datos, ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional más allá de la propia cuantización Q8_0 y la separación del proyector multimodal.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational`).
- Comprensión de imágenes y respuesta multimodal, mediante el proyector mmproj y el binario `llama-mtmd-cli`.
- Compatibilidad con plantillas de chat Jinja (`--jinja`), lo que permite usar plantillas de conversación definidas en el propio GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), es decir, puede servirse a través de la infraestructura de inferencia de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse con `llama-cli` en un equipo de sobremesa y mantener conversaciones multi-turno, útil para prototipos y demos sin coste de API.
- Descripción de imágenes en local: con `llama-mtmd-cli` y el fichero mmproj, se puede pasar una imagen y obtener una descripción en lenguaje natural, por ejemplo para etiquetado automático de fotos o accesibilidad.
- Extracción de información de documentos escaneados: al combinar visión y texto, puede procesar capturas o páginas de PDF convertidas a imagen y devolver datos estructurados, siempre que la calidad del OCR visual sea suficiente.
- Moderación de contenido visual: análisis de imágenes para detectar contenido inapropiado en pipelines de moderación, con la ventaja de que el modelo cabe en hardware de gama media.
- Prototipado de aplicaciones de visión-lenguaje: al ser un GGUF pequeño, sirve para validar ideas de producto antes de pasar a modelos mayores, con un coste de inferencia bajo.
- Despliegue en entornos con GPU limitada: la cuantización Q8_0 y el tamaño de 2,7 GB del repositorio permiten ejecutarlo en GPUs de consumo o incluso en CPU con llama.cpp, útil para entornos de borde o sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa aproximadamente 2 GB y el mmproj F16 alrededor de 0,5-0,7 GB; en total, unos 3 GB de VRAM para cargar ambos, más el espacio de contexto (KV cache), que depende de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores; también A100/H100 si se quiere servir a varios usuarios, aunque el modelo es pequeño para esas GPUs.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs de gama media con 6 GB o más; también puede ejecutarse en CPU con llama.cpp, a menor velocidad.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), Ollama (si se importa el GGUF), y cualquier frontend compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que no se recomiendan como primera opción.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| TopoVision-2B-GGUF | 1,94 B | No disponible | Sí (mmproj) | No disponible | GGUF |
| Qwen2-VL-2B-Instruct | 2,2 B | 32.768 tokens (según model card del original) | Sí | Apache 2.0 (según el original) | Safetensors, GGUF |
| SmolVLM-2B-Instruct | 2,25 B | 8.192 tokens (según model card del original) | Sí | Apache 2.0 (según el original) | Safetensors, GGUF |
| InternVL2-2B | 2,2 B | 8.192 tokens (según model card del original) | Sí | MIT (según el original) | Safetensors |

Nota: los datos de los modelos comparables corresponden a sus model cards públicas; no se dispone de benchmarks de TopoVision-2B-GGUF para comparar rendimiento.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no documenta dataset de entrenamiento, licencia, idiomas ni limitaciones, lo que dificulta evaluar su idoneidad para producción.
- La licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Al ser un ajuste fino de Qwen3.5-2B, hereda los sesgos y riesgos de alucinación del modelo base, pero no se han documentado evaluaciones específicas.
- La cuantización Q8_0 introduce una pérdida de precisión respecto al modelo original en F16/BF16, que puede afectar a tareas de visión fina.
- No hay información sobre la longitud de contexto soportada, lo que impide planificar aplicaciones con documentos largos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en la comunidad ni reportes de calidad.
- La fecha de creación del repositorio (2026-12-06) es posterior a la fecha actual en muchos entornos, lo que sugiere que los metadatos pueden ser inconsistentes o que el modelo es muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/Raja526/TopoVision-2B-GGUF
- Unsloth (herramienta de ajuste fino y conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
