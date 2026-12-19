# offline-ai-lab/Paulina

## Resumen
Paulina es un ajuste fino (finetune) del modelo Qwen2.5-1.5B-Instruct, publicado por offline-ai-lab y distribuido en formato GGUF para su uso con llama.cpp y Ollama. El modelo cuenta con 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) y está orientado a tareas conversacionales, según la etiqueta "conversational" del repositorio. Su relevancia radica en que ofrece una variante ligera y cuantizada lista para desplegar en entornos con recursos limitados, sin necesidad de infraestructura de GPU de gran tamaño.

El repositorio incluye un único archivo de pesos cuantizado en Q4_K_M, con un tamaño total de 1,0 GB, y una plantilla de Modelfile para Ollama. El ajuste fino y la conversión a GGUF se realizaron con Unsloth, una herramienta que acelera el entrenamiento y la exportación de modelos. La licencia es Apache 2.0, lo que permite uso comercial y modificación sin restricciones adicionales significativas.

No se dispone de información detallada sobre el dataset de ajuste fino, el número de tokens de entrenamiento ni los idiomas soportados más allá de los heredados del modelo base Qwen2.5-1.5B-Instruct. La model card es mínima y se centra en las instrucciones de uso con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Paulina es un ajuste fino de Qwen2.5-1.5B-Instruct, un modelo transformer denso de aproximadamente 1,5 mil millones de parámetros. La arquitectura subyacente corresponde a la familia Qwen2.5, que emplea atención estándar con mecanismos de normalización y activación propios de la serie. El ajuste fino y la conversión a GGUF se realizaron mediante Unsloth, que según la model card permitió un entrenamiento 2x más rápido.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino, ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se detallan innovaciones técnicas adicionales más allá del uso de Unsloth para la exportación. La model card menciona que el modelo es conversacional, lo que sugiere un ajuste orientado a diálogo, pero no se especifica el formato de las conversaciones ni las etiquetas de razonamiento utilizadas.

## Capacidades
- Generación de texto conversacional en múltiples turnos, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a preguntas, limitado por el tamaño de 1,5B parámetros.
- Generación de código y matemáticas a nivel básico, según las capacidades típicas de Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling: no disponible explícitamente en la model card, pero probablemente heredado del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponibles; se desconoce si el ajuste fino preserva los idiomas del modelo base.
- Capacidades especiales: no se mencionan modos de pensamiento, visión ni audio. La model card incluye una referencia a llama-mtmd-cli para modelos multimodales, pero no confirma que Paulina sea multimodal.

## Casos de uso
- Atención al cliente automatizada en entornos con recursos limitados: el modelo puede gestionar conversaciones multi-turno gracias a su naturaleza conversacional y su tamaño reducido, aunque se desconoce la longitud de contexto exacta.
- Asistente local en dispositivos de borde: al estar en formato GGUF Q4_K_M con 1,0 GB, puede ejecutarse en CPU o GPU de gama baja mediante llama.cpp u Ollama, ideal para prototipos offline.
- Generación de texto en aplicaciones de escritorio: integración sencilla con llama-cli o la API de Ollama para tareas de redacción, resúmenes o respuestas rápidas sin conexión.
- Chatbot educativo o de soporte técnico básico: el modelo puede responder preguntas frecuentes y mantener diálogos simples, aunque su capacidad de razonamiento complejo es limitada por el tamaño.
- Pruebas de concepto de ajuste fino: sirve como ejemplo de cómo Unsloth permite adaptar y cuantizar modelos Qwen2.5 para despliegue local, útil para desarrolladores que quieran replicar el flujo.
- Integración en pipelines de CI/CD para generación de documentación o comentarios de código: el modelo puede producir texto técnico breve, aunque no se garantiza precisión en tareas de código complejas.
- Despliegue en contenedores sin GPU: al ser un GGUF de 1 GB, puede ejecutarse en entornos con CPU y memoria RAM moderada, adecuado para microservicios ligeros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB en cuantización Q4_K_M, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, como GTX 1050 Ti, RTX 3050 o superiores. También puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, GTX 1660 y similares con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (incluye Modelfile), y potencialmente otros backends compatibles con GGUF como llama-cpp-python o text-generation-webui.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 1,5B en Q4_K_M, se espera una latencia baja en GPU de consumo y throughput moderado en CPU, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Paulina (offline-ai-lab) | 1,5B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (según documentación de Qwen) | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |
| Gemma-2-2B-it | 2,6B | 8K | Gemma Terms of Use | safetensors, GGUF | Hugging Face |

Nota: los datos de contexto de los modelos comparables provienen de documentación pública conocida, no de la información proporcionada en esta ficha. Paulina es un finetune de Qwen2.5-1.5B-Instruct, por lo que su rendimiento base debería ser similar al de este último, aunque no hay benchmarks publicados para confirmarlo.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al ser un finetune de Qwen2.5-1.5B-Instruct, hereda los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinación: presente, como en todos los modelos de lenguaje de tamaño reducido; la falta de benchmarks impide cuantificarlo.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados. El modelo base Qwen2.5-1.5B-Instruct soporta múltiples idiomas, pero el ajuste fino podría haber reducido esa capacidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de licencia y la atribución correspondiente.
- Caveats para producción: la model card es mínima y no documenta el dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo o seguridad. No se han publicado evaluaciones de rendimiento. El modelo está etiquetado como conversacional, pero no se detalla el formato de prompt recomendado más allá de `--jinja`. La referencia a llama-mtmd-cli sugiere que podría ser multimodal, pero no se confirma; si se usa como texto, es seguro, pero no se debe asumir visión sin verificación.

## Enlaces
- Hugging Face: https://huggingface.co/offline-ai-lab/Paulina
- Unsloth (herramienta de entrenamiento y conversión): https://github.com/unslothai/unsloth
- llama.cpp (backend de inferencia): no se proporciona enlace en la información, pero es el backend referenciado.
- Ollama (despliegue): no se proporciona enlace en la información, pero se menciona el Modelfile incluido.
