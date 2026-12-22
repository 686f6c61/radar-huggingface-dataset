# OSMIA1/OPO-IA-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

OPO-IA-Qwen4-35B-A3B-Uncensored-GGUF es una redistribución en formato GGUF del modelo Qwen4-35B-A3B Uncensored publicado por AtomicChat, subida a Hugging Face por el usuario OSMIA1. Se trata de una variante "abliterated" (con las capas de rechazo suprimidas mediante abliteration) del modelo base Qwen/Qwen4-35B-A3B, cuantizada con el método imatrix de AtomicChat para su ejecución en llama.cpp y Atomic Chat.

El modelo conserva la naturaleza multimodal del original (pipeline image-text-to-text) y se distribuye en dos versiones de cuantización (v1.8 original y v6 actual con Repair LoRA opcional), en ocho formatos GGUF que van desde AD-IQ2_XXS hasta cuantizaciones de mayor precisión. El repositorio ocupa 517,5 GB, lo que refleja la acumulación de múltiples shards y versiones.

Su relevancia radica en ofrecer una alternativa sin filtros de contenido para despliegue local en hardware de consumo, manteniendo el soporte de texto e imagen del modelo Qwen4. Los datos de parámetros activos y contexto no están verificados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; probablemente MoE por la nomenclatura A3B, sin confirmar) |
| Parámetros totales | no disponible (el nombre sugiere 35B, sin verificar) |
| Parámetros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS y otros formatos del conjunto de ocho; también safetensors BF16, FP8 y NVFP4 en la versión 1.8; MLX 4-bit en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors, MLX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La nomenclatura "35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, pero esto no está confirmado en la documentación proporcionada.

La variante Uncensored se ha obtenido mediante abliteration, una técnica que identifica y suprime las direcciones de activación asociadas al rechazo de contenido. La cuantización se realizó con imatrix (importance matrix) de AtomicChat. La versión v6 incorpora un Repair LoRA separado que, según el autor, reduce el consumo de tokens de salida en un 19,1% y el tiempo de ejecución en un 17,1% frente a la versión 1.8 en 2.400 ejecuciones emparejadas.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline image-text-to-text).
- Conversación multi-turno mediante plantilla de chat compatible con llama.cpp.
- Ejecución local en llama.cpp y Atomic Chat.
- Versión sin filtros de contenido (abliterated), orientada a casos donde el rechazo del modelo base resulta limitante.
- Soporte de cuantizaciones de baja precisión (hasta IQ2) para hardware con poca VRAM.
- Capacidades de código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el Qwen4-35B-A3B original en tareas de evaluación de rechazo.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas que el modelo base rechazaría, ejecutada localmente con llama.cpp.
- Análisis de imágenes en local: al conservar el pipeline image-text-to-text, puede describir o extraer información de imágenes sin enviar datos a servicios en la nube.
- Despliegue en hardware de consumo: las cuantizaciones IQ2 e IQ3 permiten ejecutar un modelo de la familia 35B en GPUs con VRAM limitada mediante llama.cpp.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece ocho formatos GGUF y dos versiones (v1.8 y v6) para medir el impacto de la cuantización en calidad y velocidad.
- Integración en flujos de trabajo con Atomic Chat: el modelo está empaquetado para funcionar directamente en la aplicación Atomic Chat con el Repair LoRA opcional.
- Red-teaming y pruebas de robustez: útil para generar casos adversarios y evaluar filtros de seguridad en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la comparación interna entre versiones: en 2.400 ejecuciones emparejadas, v6 con Repair LoRA usó un 19,1% menos de tokens de salida y tardó un 17,1% menos que v1.8.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamaño del repo (517,5 GB) incluye múltiples cuantizaciones y versiones, por lo que no debe usarse para inferir el tamaño de un shard concreto.
- GPU recomendadas: no disponible. Las cuantizaciones IQ2 e IQ3 están pensadas para reducir requisitos de memoria, pero no se especifican GPUs concretas.
- Compatibilidad con GPU de consumo: probable en cuantizaciones bajas (IQ2/IQ3) si el modelo es MoE con ~3B activos, pero no confirmado.
- Opciones de despliegue: llama.cpp (formato GGUF), Atomic Chat, MLX (repositorio separado de 4 bits), safetensors para otros runtimes.
- Latencia y throughput: no disponible; solo se conoce la mejora relativa de v6 frente a v1.8 (17,1% menos tiempo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OPO-IA-Qwen4-35B-A3B-Uncensored-GGUF | no disponible (nombre sugiere 35B/A3B) | no disponible | apache-2.0 | GGUF, safetensors, MLX |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (origen) | no disponible | no disponible | apache-2.0 | GGUF, safetensors, MLX |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos alternativos en la información proporcionada, por lo que la comparativa se limita a la relación de origen y redistribución.

## Limitaciones y advertencias

- Al tratarse de una redistribución, la ficha del repositorio original (AtomicChat) es la fuente autoritativa; esta copia puede quedar desactualizada.
- La abliteration elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, ilegal o sesgado; no es apta para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados y contexto máximo: no disponibles, lo que impide garantizar su comportamiento multilingüe.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen4-35B-A3B comparta condiciones compatibles.
- El tamaño del repositorio (517,5 GB) y la coexistencia de versiones v1.8 y v6 con los mismos nombres de fichero exigen separar directorios para evitar mezclar shards.
- El recuento de parámetros no está verificado; no deben inferirse requisitos de VRAM a partir del nombre del modelo.
- La versión v6 requiere el Repair LoRA separado para reproducir los resultados de rendimiento publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio original: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Repair LoRA (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Versión MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- API de prueba: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Discord del autor: https://discord.gg/hKrYsatX9X
