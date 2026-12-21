# zestech11/OrbAI-Custom-3B-GGUF

## Resumen

OrbAI-Custom-3B-GGUF es un modelo de lenguaje conversacional de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) derivado de la familia Qwen2.5-3B-Instruct, afinado y convertido a formato GGUF por el usuario zestech11 mediante Unsloth. El repositorio está orientado a la inferencia local con llama.cpp y Ollama, e incluye un archivo cuantizado en Q4_K_M junto con un Modelfile para despliegue sencillo.

El modelo se publica como un artefacto listo para ejecutar en entornos de consumo, con soporte para el motor llama.cpp mediante el parámetro `--jinja` y compatibilidad con endpoints. Su relevancia radica en que empaqueta un ajuste fino sobre una base Qwen2.5-3B-Instruct en un único archivo GGUF de aproximadamente 1,9 GB, lo que permite ejecutarlo en GPU de consumo o incluso en CPU con memoria limitada.

No obstante, la información pública disponible es muy escasa: no se documentan la licencia, los idiomas soportados, el pipeline, los datos de entrenamiento ni resultados de benchmarks. Cualquier evaluación rigurosa deberá realizarse a partir del propio artefacto y de la model card del modelo base Qwen2.5-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2 (según tags del repositorio y nombre del archivo base) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (único archivo GGUF publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (archivo `Qwen2.5-3B-Instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención completa y normalización RMSNorm, según se deduce del tag `qwen2` y del nombre del archivo base `Qwen2.5-3B-Instruct.Q4_K_M.gguf`. El ajuste fino y la conversión a GGUF se realizaron con Unsloth, una librería de entrenamiento optimizada que, según la model card, permitió entrenar "2x más rápido". No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT.

La única innovación técnica documentada es el uso de Unsloth para el afinado y la conversión a GGUF, junto con la inclusión de un Modelfile para Ollama. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones. Tampoco se detalla si el ajuste fino fue supervisado, por preferencias o de otro tipo.

## Capacidades

- Generación de texto conversacional en formato de chat, con soporte para plantillas Jinja mediante `--jinja`.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Qwen2.5-3B-Instruct (no verificable en la información disponible).
- Soporte de tool calling y function calling: no documentado explícitamente en la model card, aunque el modelo base Qwen2.5-Instruct lo incluye; debe validarse empíricamente.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el modelo base Qwen2.5 soporta múltiples idiomas, pero no se confirma en esta ficha.
- Capacidades especiales (modo thinking, visión, audio): no documentadas. La model card menciona `llama-mtmd-cli` para modelos multimodales como ejemplo genérico, pero no confirma que este modelo sea multimodal.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse con `llama-cli -hf zestech11/OrbAI-Custom-3B-GGUF --jinja` en un portátil o estación de trabajo, gestionando conversaciones multi-turno con un consumo de memoria reducido gracias a la cuantización Q4_K_M.
- Despliegue en Ollama: el repositorio incluye un Modelfile, lo que permite levantar el modelo con `ollama run` en entornos de desarrollo y prototipado rápido sin configuración adicional.
- Integración en pipelines de CI/CD para tareas de texto: al ser compatible con endpoints, puede conectarse a servicios que consuman la API de llama.cpp para generar resúmenes, clasificaciones o respuestas automáticas en flujos de integración.
- Prototipado de agentes conversacionales: el soporte de plantillas Jinja y el formato de chat permiten integrar el modelo en frameworks de agentes (LangChain, LlamaIndex) para pruebas de concepto con bajo coste de infraestructura.
- Generación de texto en entornos con recursos limitados: al ocupar aproximadamente 1,9 GB en disco y caber en GPU de consumo, es adecuado para aplicaciones de escritorio, demos offline o entornos sin conexión a internet.
- Evaluación comparativa de ajustes finos: investigadores pueden usar este GGUF como referencia para medir el efecto de ajustes finos sobre Qwen2.5-3B-Instruct frente al modelo base, aunque no se documentan los datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con cuantización Q4_K_M (el archivo pesa 1,9 GB; se añade overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 4060, RTX 4090, A100 o H100 (estas últimas sobredimensionadas para un modelo de 3B).
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), y potencialmente vLLM o TGI si se convierte a safetensors (no incluido en el repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OrbAI-Custom-3B-GGUF | 3,09B | No disponible | No disponible | GGUF (Q4_K_M) | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | 32K (según documentación pública del modelo base) | Apache 2.0 (según documentación pública del modelo base) | Safetensors, GGUF | Hugging Face |
| Llama-3.2-3B-Instruct | 3,21B | 128K (según documentación pública) | Llama 3.2 Community License | Safetensors, GGUF | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128K (según documentación pública) | MIT (según documentación pública) | Safetensors, GGUF | Hugging Face |

Nota: los datos de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta búsqueda; deben verificarse en las fuentes oficiales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-3B-Instruct, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de 3B suelen presentar mayor tasa de alucinación que modelos de mayor tamaño.
- Limitaciones de contexto o idioma: no documentadas; se desconoce la longitud de contexto efectiva tras el ajuste fino y los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no está disponible en el repositorio, lo que impide confirmar si el uso comercial está permitido. Se recomienda consultar la licencia del modelo base Qwen2.5-3B-Instruct (Apache 2.0 según documentación pública) y contactar con el autor.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; no hay benchmarks ni datos de entrenamiento; el único archivo GGUF es Q4_K_M, sin opciones de mayor precisión; la model card menciona `llama-mtmd-cli` para modelos multimodales como ejemplo genérico, pero no confirma que este modelo sea multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/zestech11/OrbAI-Custom-3B-GGUF
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-3B-Instruct (referencia): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
