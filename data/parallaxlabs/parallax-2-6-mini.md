# parallaxlabs/parallax-2.6-mini

## Resumen

Parallax 2.6 Mini es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por Parallax Labs, distribuido bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tuning) de Parallax 2.5 Mini, que a su vez deriva de Qwen3.5-4B, orientado a mejorar la calidad conversacional, el razonamiento, el seguimiento de instrucciones y la consistencia de la identidad del modelo respecto a su predecesor.

El modelo emplea la arquitectura híbrida de Qwen3.5, que combina capas Gated DeltaNet (un mecanismo de atención lineal recurrente) con capas de atención completa tradicional. Esta combinación busca reducir el coste computacional de la atención en contextos largos manteniendo la calidad de un transformer estándar, lo que lo hace adecuado para inferencia local en dispositivos de escritorio y móviles.

Su relevancia actual radica en que ofrece un modelo compacto, con licencia permisiva y cuantizaciones GGUF desde Q2_K hasta BF16, pensado para despliegue on-device. El autor reporta velocidades superiores a 170 tokens por segundo en cuantización Q3_K_M sobre una RTX 5070, lo que lo posiciona como candidato para aplicaciones locales con requisitos moderados de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + atención completa (hereda de Qwen3.5) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K a BF16 (incluye Q3_K_M) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido basado en Qwen3.5-4B, que intercala capas Gated DeltaNet con capas de atención completa. Gated DeltaNet es una variante de atención lineal con compuertas que reduce la complejidad cuadrática de la atención estándar, permitiendo contextos más largos con menor coste de memoria y cómputo. No se dispone de información sobre el número de capas, dimensiones ocultas ni la longitud de contexto nativa, ya que la model card no los detalla.

El entrenamiento se realizó mediante LoRA en precisión de 16 bits con rango r=32 y alpha=64 sobre el modelo base Parallax 2.5 Mini. El proceso de ajuste supervisado (SFT) constó de dos pasadas: la primera con 15.000 ejemplos curados durante 1 época, y la segunda con 300 ejemplos personalizados de identidad y 400 ejemplos de replay durante 2 épocas, sumando un total de 15.700 ejemplos. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación por preferencias. Tampoco se especifica la composición detallada del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional con foco en naturalidad y expresividad.
- Razonamiento e instrucciones: el ajuste se orientó a mejorar el seguimiento de instrucciones y el razonamiento.
- Matemáticas y código: se añadió entrenamiento adicional en ambas áreas, aunque no se reportan benchmarks.
- Consistencia de identidad del modelo: se entrenaron 300 ejemplos específicos para reforzar que el modelo se identifique como Parallax 2.6 Mini.
- Inferencia eficiente on-device: arquitectura híbrida y cuantizaciones GGUF pensadas para escritorio y móvil.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con APIs de estilo OpenAI.
- Modo conversacional: etiqueta `conversational` en el Hub.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en aplicaciones de escritorio o móvil gracias a su tamaño de 4,2 B y a las cuantizaciones GGUF de bajo bit, que permiten ejecutarlo en hardware de consumo sin conexión a la nube.
- Chatbot de atención al cliente on-premise: por su licencia Apache 2.0 y su foco en calidad conversacional, es adecuado para despliegues privados donde no se quieren enviar datos a terceros; la longitud de contexto debe verificarse antes de usarlo con historiales largos.
- Generación de código asistida en IDE local: el entrenamiento adicional en código permite autocompletado y explicación de fragmentos dentro de entornos con GPU modesta, aprovechando la velocidad reportada de más de 170 tokens/s en Q3_K_M.
- Prototipado rápido de aplicaciones LLM: la disponibilidad de formatos safetensors y GGUF, junto con la compatibilidad con endpoints, facilita integrarlo en pipelines de desarrollo con vLLM, llama.cpp u Ollama.
- Educación y tutoría matemática: el refuerzo en matemáticas lo hace utilizable para explicar problemas paso a paso en aplicaciones educativas locales, siempre con supervisión humana por el riesgo de alucinación.
- Experimentación en investigación sobre arquitecturas híbridas: al combinar Gated DeltaNet con atención completa, sirve como base para estudiar el comportamiento de modelos lineales híbridos en tareas de razonamiento y conversación.
- Despliegue en dispositivos móviles: las cuantizaciones Q2_K y Q3_K_M permiten inferencia en smartphones o equipos con poca VRAM, útil para asistentes personales offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comparativas cuantitativas frente a modelos Parallax anteriores están pendientes de publicación. El único dato de rendimiento disponible es la velocidad de generación superior a 170 tokens por segundo en cuantización Q3_K_M sobre una RTX 5070.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 8,4 GB solo para pesos (4,2 B × 2 bytes), más overhead de contexto y KV cache; en Q3_K_M, alrededor de 2 GB de pesos; en Q2_K, en torno a 1,5 GB.
- GPU recomendadas: la RTX 5070 se cita como referencia de rendimiento (>170 tokens/s en Q3_K_M). Por tamaño, cabría esperar buen rendimiento en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100 y L40S, aunque no se han publicado mediciones para estas tarjetas.
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q5_K_M en GPUs con 4-8 GB de VRAM; en BF16 requiere al menos 10-12 GB para contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI (los dos últimos con safetensors); la etiqueta `endpoints_compatible` sugiere compatibilidad con servidores de API de estilo OpenAI.
- Latencia y throughput estimados: más de 170 tokens/s en Q3_K_M sobre RTX 5070 según el autor; no hay datos de latencia de primer token ni de otras cuantizaciones o GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Parallax 2.6 Mini | ~4,2 B | No disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) | Híbrido Gated DeltaNet + atención completa; fine-tune de Qwen3.5-4B |
| Qwen3.5-4B | ~4 B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Modelo base del que deriva Parallax 2.6 Mini |
| Parallax 2.5 Mini | ~4,2 B (presumible) | No disponible | Apache 2.0 (presumible) | No disponible en esta ficha | Predecesor directo; 2.6 Mini añade SFT adicional |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría (por ejemplo, Llama 3.2 3B, Gemma 2 2B o Phi-3.5 Mini), ya que no se han publicado benchmarks del modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen3.5-4B y entrenarse con 15.700 ejemplos, es probable que herede sesgos del modelo base y del dataset, pero no hay análisis publicado.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad; como todo LLM de 4 B, puede generar contenido plausible pero incorrecto, especialmente en matemáticas y código.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada y los idiomas soportados figuran como "no disponibles"; no se debe asumir multilingüismo sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base Qwen3.5-4B si impone condiciones adicionales.
- Caveats para producción: el modelo tiene 0 descargas y 1 like en el Hub en el momento de la consulta, lo que indica una validación comunitaria muy limitada; no hay benchmarks publicados, ni ficha de contexto, ni evaluación de seguridad. Se recomienda evaluar exhaustivamente antes de desplegarlo en entornos productivos.
- Entrenamiento con dataset pequeño (15.700 ejemplos) y LoRA de rango 32: el ajuste puede ser superficial y no corregir limitaciones estructurales del modelo base.
- El modelo está orientado a conversación; su rendimiento en tareas de razonamiento complejo o agentes no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/parallaxlabs/parallax-2.6-mini
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
