# skymizer/Llama-3.2-1B-Instruct-HT3

## Resumen

Llama-3.2-1B-Instruct-HT3 es una compilación previa ("precompiled loadable") del modelo meta-llama/Llama-3.2-1B-Instruct, publicada por Skymizer para su acelerador de hardware HTX301. No es un modelo entrenado desde cero ni un fine-tuning: se trata de un artefacto listo para cargar en las tarjetas HTX301 de Skymizer a través de su SDK, con cada variante construida, validada y medida sobre hardware real. El repositorio ocupa 0,8 GB y se distribuye en formato GGUF.

El modelo subyacente es Llama 3.2 1B Instruct, un transformer denso de 1.200 millones de parámetros de Meta, orientado a generación de texto conversacional y con soporte multilingüe declarado para ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés). La relevancia de esta ficha es acotada: solo tiene sentido para quien disponga de una tarjeta HTX301 y quiera desplegar Llama 3.2 1B sin pasar por el proceso de compilación propio del SDK.

La licencia es la Llama 3.2 Community License, con las restricciones habituales de Meta, incluida su política de uso aceptable. El repositorio es de bajo perfil (49 descargas, 0 likes en el momento de la consulta), lo que sugiere un uso muy nicho ligado al ecosistema de hardware de Skymizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 1B Instruct) |
| Parametros totales | 1.200 millones (1B, según el modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2 1B soporta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (se distribuye en GGUF; el nivel de cuantización concreto no se especifica) |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español y tailandés (según la model card) |
| Licencia | Llama 3.2 Community License (Meta Platforms) |
| Formato de pesos | GGUF (loadables precompilados para HTX301) |

## Arquitectura y entrenamiento

El artefacto es un paquete precompilado del modelo base meta-llama/Llama-3.2-1B-Instruct. La arquitectura subyacente es un transformer denso de tipo decoder-only con 1.200 millones de parámetros, la variante más pequeña de la familia Llama 3.2 de Meta. No hay información en la model card sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos se consideran no disponibles en esta ficha.

La innovación técnica de este repositorio no está en el modelo sino en el empaquetado: Skymizer publica loadables ya compilados para sus tarjetas HTX301, validados y medidos en hardware real, que se consumen mediante el Skymizer SDK. Esto evita al usuario el paso de compilación y ajuste específico para el acelerador, a cambio de quedar ligado a ese ecosistema de hardware y software.

## Capacidades

- Generación de texto conversacional en modo instruct, heredada del modelo base Llama 3.2 1B Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad baja a media, limitado por el tamaño de 1B parámetros.
- Generación de código y tareas de matemáticas sencillas, con el techo de capacidad propio de un modelo de 1.200 millones de parámetros.
- Capacidad multilingüe declarada en ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Ejecución en tarjetas Skymizer HTX301 mediante el Skymizer SDK, con loadables precompilados y validados en hardware real.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Despliegue en tarjetas Skymizer HTX301: el caso principal y casi exclusivo de este repositorio. Un equipo con hardware HTX301 puede cargar el loadable directamente con el SDK de Skymizer sin compilar ni convertir pesos, reduciendo el tiempo de puesta en marcha.
- Prototipado de asistentes conversacionales en entornos con aceleradores HTX301: el modelo base está ajustado para instrucciones y mantiene conversaciones multi-turno, adecuado para validar flujos de chat antes de escalar a modelos mayores.
- Generación de texto en aplicaciones embebidas o de borde con hardware Skymizer: el tamaño de 1B parámetros y el formato GGUF facilitan la integración en dispositivos con recursos limitados donde no cabe un modelo de mayor tamaño.
- Clasificación y etiquetado de texto en varios idiomas: los ocho idiomas declarados permiten usar el modelo para tareas de categorización o resumen en inglés, español, francés, alemán, italiano, portugués, hindi y tailandés.
- Evaluación comparativa de rendimiento del hardware HTX301: al tratarse de loadables medidos en tarjeta real, sirven como referencia para medir latencia y throughput del acelerador con un modelo conocido.
- Educación y experimentación con Llama 3.2: investigadores que quieran estudiar el comportamiento de la variante 1B de Llama 3.2 sobre hardware alternativo pueden usar este paquete sin gestionar la conversión de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,8 GB, lo que da una cota inferior del espacio de almacenamiento necesario. El consumo real en memoria depende de la cuantización concreta del GGUF y de la longitud de contexto, datos no especificados.
- GPU recomendadas: el destino declarado es la tarjeta Skymizer HTX301, no GPUs convencionales. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el artefacto está orientado a HTX301 y no se indica que funcione en GPUs consumer.
- Opciones de despliegue: Skymizer SDK (vía Getting Started guide de Skymizer). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, aunque el formato GGUF podría ser compatible con algunas de estas herramientas si el archivo no tiene particularidades del SDK; no se confirma en la información disponible.
- Latencia y throughput estimados: no disponibles; la model card menciona que las variantes fueron "medidas" en tarjeta real, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-HT3 (este) | 1.200 M | No disponible | Llama 3.2 Community License | Hugging Face (repo Skymizer) | Precompilado para HTX301, formato GGUF |
| meta-llama/Llama-3.2-1B-Instruct | 1.200 M | 128K tokens (según Meta) | Llama 3.2 Community License | Hugging Face (oficial) | Modelo base original, pesos safetensors, ejecutable en GPUs convencionales |
| Llama-3.2-3B-Instruct | 3.200 M | 128K tokens (según Meta) | Llama 3.2 Community License | Hugging Face (oficial) | Misma familia, mayor capacidad, requiere más recursos |

Frente al modelo base oficial, este repositorio no añade capacidad sino portabilidad a hardware HTX301. Frente a Llama 3.2 3B, el 1B es más ligero pero con menor rendimiento en razonamiento y código; la elección depende del presupuesto de cómputo y del hardware disponible.

## Limitaciones y advertencias

- El artefacto está atado al hardware Skymizer HTX301 y al Skymizer SDK; fuera de ese ecosistema su utilidad práctica es dudosa y no se documenta compatibilidad con GPUs convencionales.
- Al ser un modelo de 1.200 millones de parámetros, el riesgo de alucinación es alto en tareas de conocimiento factual, razonamiento complejo y matemáticas, y la calidad de generación de código es limitada.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obliga a cumplir la política de uso aceptable de Meta; conviene revisar el texto completo antes de desplegar en producción.
- No se especifica el nivel de cuantización del GGUF ni la longitud de contexto efectiva del loadable, lo que dificulta estimar el consumo de memoria y la calidad real de las respuestas.
- El repositorio tiene un historial muy reducido (49 descargas, 0 likes) y no hay evidencia pública de uso en producción ni de mantenimiento continuado.
- Los datos de benchmarks y rendimiento medido en HTX301 no se publican en la model card, pese a mencionarse que las variantes fueron medidas en tarjeta real.
- La model card no documenta capacidades de tool calling, agentes ni razonamiento multi-paso; no deben asumirse en diseños de producción.
- El modelo base Llama 3.2 1B tiene sesgos conocidos heredados de los datos de entrenamiento de Meta, no evaluados en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/skymizer/Llama-3.2-1B-Instruct-HT3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Guía de inicio de Skymizer HTX301: https://skymizer.ai/docs/htx301/getting-started/
- Licencia y política de uso aceptable de Llama 3.2: referenciadas en el repositorio (LICENSE, NOTICE y USE_POLICY.md)
