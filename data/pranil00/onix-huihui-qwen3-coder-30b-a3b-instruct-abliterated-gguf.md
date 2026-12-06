# pranil00/ONIX-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF

## Resumen

ONIX-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated, publicado por el usuario pranil00 bajo la etiqueta de la comunidad ONIX. El modelo subyacente deriva del Qwen3-Coder-30B-A3B-Instruct de Alibaba, un transformer de tipo Mixture of Experts (MoE) con 30.532 millones de parámetros totales y aproximadamente 3.000 millones activos por token, especializado en generación de código y tareas de razonamiento técnico. La variante "abliterated" de huihui-ai elimina los mecanismos de rechazo del modelo original, de modo que responde a solicitudes que el modelo base declinaría.

Esta ficha se centra en el artefacto cuantizado publicado, que pesa 17,28 GB en disco y está pensado para inferencia local mediante llama.cpp u Ollama. La cuantización Q4_K_M reduce los requisitos de memoria respecto a los pesos en precisión completa, permitiendo ejecutar un modelo de 30B en hardware de consumo de gama alta. La licencia es Apache 2.0, lo que facilita su uso comercial, si bien la naturaleza "abliterated" introduce consideraciones éticas y de seguridad que se detallan más abajo.

El modelo resulta relevante para desarrolladores que necesitan un asistente de código local, sin dependencia de API, con una ventana de contexto amplia heredada de la familia Qwen3 y capacidad de tool calling. La información pública disponible sobre este repositorio concreto es limitada: no se publican resultados de benchmarks propios ni detalles del dataset de entrenamiento de la variante abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen3-Coder |
| Parametros totales | 30.532.122.624 |
| Parametros activos | Aproximadamente 3.000 millones por token (según nomenclatura A3B) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-Coder) |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente emplea una arquitectura Mixture of Experts con 30.532 millones de parámetros totales y enrutamiento que activa aproximadamente 3.000 millones por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La variante Qwen3-Coder está orientada a tareas de generación y comprensión de código, y la familia Qwen3 incorpora modos de razonamiento extendido mediante etiquetas think, además de soporte para tool calling y razonamiento multi-paso.

La variante "abliterated" de huihui-ai se obtiene mediante técnicas de ablación de dirección (direction ablation) que eliminan las representaciones internas asociadas al rechazo de solicitudes, sin reentrenar el modelo desde cero. Este proceso altera el comportamiento de seguridad del modelo original. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantización Q4_K_M ha sido realizada, según la model card, sobre Apple Silicon con Metal y verificada mediante llama.cpp.

## Capacidades

- Generación de código en múltiples lenguajes de programación, heredada del modelo Qwen3-Coder.
- Razonamiento técnico y resolución de problemas de programación.
- Modo de razonamiento extendido mediante etiquetas think (heredado de Qwen3).
- Soporte de tool calling y function calling, según las capacidades del modelo base.
- Razonamiento multi-paso y flujos de agente.
- Conversación multi-turno con contexto largo (longitud exacta no disponible).
- Capacidades multilingües: no confirmadas en la información proporcionada.
- Comportamiento sin rechazo ante solicitudes que el modelo original declinaría, debido a la ablación.

## Casos de uso

- Asistente de código local sin conexión: el modelo puede ejecutarse con llama.cpp u Ollama en una estación de trabajo con GPU de consumo, ofreciendo autocompletado y generación de funciones sin enviar código a servicios externos.
- Revisión de código en pipelines de CI/CD: gracias al soporte de tool calling y razonamiento multi-paso, puede integrarse en flujos automatizados que analizan diffs y proponen correcciones.
- Generación de tests unitarios: el modelo puede producir casos de prueba a partir de firmas de funciones y documentación, aprovechando su especialización en código.
- Refactorización asistida: con contexto multi-turno, puede mantener el estado de una conversación sobre un módulo y aplicar transformaciones sucesivas.
- Prototipado de agentes autónomos de desarrollo: su capacidad de razonamiento multi-paso y tool calling permite construir agentes que consultan repositorios, ejecutan comandos y validan resultados.
- Investigación sobre alineación y seguridad: la variante abliterated es útil para estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando respuestas frente al modelo original.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse localmente, encaja en organizaciones que no pueden usar APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,28 GB de pesos en Q4_K_M, más overhead de contexto KV; se recomienda al menos 20-24 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB). Para contexto largo, preferir 40 GB o más.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 con cuantización Q4_K_M; en GPUs de 16 GB requeriría cuantizaciones más agresivas no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; al ser MoE con ~3B activos, se espera un throughput superior al de un modelo denso de 30B, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF Q4_K_M | Variante abliterated, cuantizada |
| Qwen3-Coder-30B-A3B-Instruct (original) | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo base con mecanismos de rechazo |
| Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors | Variante abliterated sin cuantizar |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina los mecanismos de rechazo del modelo original, por lo que puede generar contenido dañino, ilegal o inseguro; no es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en afirmaciones factuales y APIs de código inexistentes.
- No se dispone de información sobre sesgos específicos de esta variante; hereda los del modelo base Qwen3-Coder.
- Longitud de contexto e idiomas soportados no confirmados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza abliterated puede incumplir políticas de uso aceptable de plataformas de despliegue.
- Solo se publica cuantización Q4_K_M; no hay variantes Q5, Q8 ni de menor tamaño en este repositorio.
- El repositorio tiene pocas descargas (175) y cero likes, sin validación comunitaria extensa.
- Verificar la autenticidad de los pesos antes de usarlos en producción, dado que la model card afirma verificación mediante llama.cpp pero no se aportan hashes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated
