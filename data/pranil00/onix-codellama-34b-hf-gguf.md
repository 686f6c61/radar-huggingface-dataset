# pranil00/ONIX-CodeLlama-34b-hf-GGUF

## Resumen

ONIX-CodeLlama-34b-hf-GGUF es una cuantización en formato GGUF del modelo base CodeLlama-34b-hf de Meta, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos del CodeLlama original de 34.000 millones de parámetros a cuantización Q4_K_M, pensada para ejecución local con llama.cpp y Ollama. El modelo base es un transformer decoder-only especializado en generación de código, con un total de 33.743.970.304 parámetros reales según los safetensors del modelo original.

La relevancia de esta ficha es acotada: el valor añadido respecto al CodeLlama-34b oficial es la disponibilidad de pesos GGUF ya cuantizados (18,83 GB) que reducen el requisito de VRAM frente a los aproximadamente 67 GB en fp16 del modelo original. La model card indica que la conversión se verificó con llama.cpp y se realizó en Apple Silicon con Metal, lo que sugiere un proceso de cuantización casero más que un pipeline industrial. No se documentan mejoras de entrenamiento, ajuste fino ni cambios en la arquitectura respecto al original.

Conviene señalar que la licencia declarada en el repositorio es apache-2.0, pero el modelo base CodeLlama se distribuye bajo la Llama 2 Community License, con restricciones de uso comercial y de número de usuarios mensuales. Esta discrepancia entre la licencia declarada y la del modelo subyacente es un punto crítico para cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de CodeLlama-34b-hf) |
| Parametros totales | 33.743.970.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base CodeLlama-34b soporta hasta 100.000 tokens segun su model card original, no confirmado aqui) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 declarada en el repo (el modelo base usa Llama 2 Community License) |
| Formato de pesos | GGUF (18,83 GB); repo total 20,2 GB |

## Arquitectura y entrenamiento

La arquitectura es la del CodeLlama-34b-hf original: un transformer decoder-only con atención multi-cabeza estándar, sin mezcla de expertos ni mecanismos híbridos. CodeLlama se entrenó sobre un corpus de código de 500.000 millones de tokens con un esquema de "infilling" (relleno de código) y ajuste sobre instrucciones, aunque esta información pertenece al modelo base y no se detalla en la model card de la cuantización. No se documenta ningún entrenamiento adicional, RLHF, DPO ni ajuste fino por parte del publicador de esta conversión.

La única intervención técnica documentada es la cuantización a Q4_K_M mediante llama.cpp, ejecutada en Apple Silicon con Metal. La model card afirma que la conversión de tensores se verificó como auténtica, pero no se aportan detalles sobre el método de verificación, la pérdida de perplejidad respecto al fp16 ni comparaciones de calidad. Tampoco se indica si se preservaron las capacidades de relleno de código (FIM) del modelo original, algo relevante porque las herramientas de cuantización pueden alterar tokens especiales si no se configuran correctamente.

## Capacidades

- Generación de texto y código en lenguajes de programación habituales (Python, C++, Java, JavaScript, etc.), heredadas del modelo base CodeLlama.
- Relleno de código (code infilling / FIM) según el modelo base, aunque no se confirma que la cuantización preserve los tokens especiales necesarios.
- Razonamiento sobre código y explicación de fragmentos, limitado por el tamaño del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Autocompletado de código en editor local: el GGUF Q4_K_M de 18,83 GB permite ejecutar el modelo en una estación de trabajo con GPU de 24 GB o en Apple Silicon con memoria unificada suficiente, ofreciendo sugerencias de código sin depender de la nube.
- Asistente de refactorización en equipos con hardware limitado: al caber en una sola RTX 4090 (24 GB) o en un Mac con 32 GB de memoria unificada, se puede usar para reescribir funciones y explicar cambios sin coste por token.
- Generación de tests unitarios en pipelines de desarrollo: el modelo puede producir casos de prueba a partir de firmas de funciones, integrándose en scripts locales de CI siempre que se valide la salida.
- Documentación automática de código: generar docstrings y comentarios a partir del código fuente en un flujo por lotes ejecutado en local.
- Prototipado de herramientas de análisis estático asistido: usar el modelo para señalar posibles errores en fragmentos de código durante revisiones, con validación humana posterior.
- Experimentación académica con cuantizaciones: comparar la calidad del Q4_K_M frente al fp16 del CodeLlama-34b en tareas de generación de código para estudiar el impacto de la cuantización.
- Despliegue en entornos sin conectividad: al ser un GGUF local, sirve para entornos air-gapped donde no se permite enviar código a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de perplejidad, HumanEval, MBPP ni comparaciones con el modelo fp16, por lo que no es posible cuantificar la pérdida de calidad introducida por la cuantización Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19-21 GB en Q4_K_M (pesos de 18,83 GB más overhead de contexto y caché KV).
- GPU recomendadas: RTX 4090 (24 GB) para caber con contexto moderado; A100 40 GB o H100 para contextos largos; en Apple Silicon, Mac con 32 GB o más de memoria unificada.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y en Mac Studio/MacBook Pro con memoria unificada de 32 GB o superior. No cabe en GPUs de 16 GB sin offloading a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run pranil00/ONIX-CodeLlama-34b-hf-GGUF`), y cualquier frontend compatible con GGUF. No se menciona compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ONIX-CodeLlama-34b-hf-GGUF (esta ficha) | 33,7 B | no disponible | GGUF Q4_K_M | apache-2.0 declarada (base: Llama 2 Community) | Cuantización comunitaria, 305 descargas |
| codellama/CodeLlama-34b-hf | 33,7 B | hasta 100.000 tokens (model card original) | safetensors fp16 | Llama 2 Community License | Modelo oficial de Meta, requiere ~67 GB en fp16 |
| CodeLlama-34b-Instruct (oficial) | 33,7 B | hasta 100.000 tokens | safetensors | Llama 2 Community License | Variante ajustada a instrucciones, no incluida en este repo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia declarada en el repositorio (apache-2.0) no coincide con la del modelo base (Llama 2 Community License), que impone restricciones de uso comercial y límites de usuarios mensuales. Verificar la licencia aplicable antes de cualquier uso en producción.
- La cuantización Q4_K_M introduce pérdida de precisión no cuantificada; no hay métricas que confirmen la fidelidad respecto al fp16.
- No se confirma la preservación de tokens especiales de relleno de código (FIM) ni de las plantillas de chat del modelo base, lo que puede degradar tareas de autocompletado.
- Riesgo de alucinación de APIs, funciones y librerías inexistentes, inherente a los modelos de código de este tamaño.
- Sesgos: no documentados en la model card; el modelo base puede reflejar sesgos de su corpus de entrenamiento.
- Idiomas soportados no declarados; el rendimiento fuera de inglés y lenguajes de programación mayoritarios no está garantizado.
- Publicación comunitaria con 0 likes y 305 descargas: no hay evidencia de validación independiente de la calidad de la conversión.
- No apto para despliegue en GPUs de 16 GB sin offloading, lo que limita su uso en hardware de consumo de gama media.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-CodeLlama-34b-hf-GGUF
- Modelo base: https://huggingface.co/codellama/CodeLlama-34b-hf
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
