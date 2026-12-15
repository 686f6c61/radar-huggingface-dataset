# soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2

## Resumen

El modelo `soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2` es una publicación de la comunidad alojada en Hugging Face por el usuario soyaakinohara. Por el nombre del repositorio se deduce que se trata de un derivado de la familia Qwen 4, con una configuración MoE de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos (35B-A3B), sometido a un proceso de destilación desde DeepSeek y a un ajuste orientado a eliminar restricciones de contenido ("uncensored"), con etiquetas que sugieren especialización en japonés ("enpitsu-ja") en su versión 2.

La model card publicada es prácticamente vacía: solo contiene la declaración de licencia Apache 2.0, sin descripción técnica, datos de entrenamiento, benchmarks ni instrucciones de uso. No hay información sobre arquitectura exacta, longitud de contexto, cuantizaciones disponibles ni idiomas soportados más allá de las inferencias razonables a partir del nombre del repositorio.

Su relevancia es limitada desde el punto de vista técnico: se trata de un modelo con cero descargas y cero "likes" en el momento de la consulta, sin documentación asociada, por lo que cualquier evaluación rigurosa requeriría inspeccionar directamente los archivos de pesos y la configuración del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere MoE de la familia Qwen 4) |
| Parámetros totales | No disponible (el nombre sugiere ~35B) |
| Parámetros activos | No disponible (el nombre sugiere ~3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (el nombre sugiere japonés e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. El identificador del repositorio sugiere una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, heredada de la familia Qwen 4, pero no hay confirmación documental en la información disponible.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. El sufijo "Deepseek-distilled" indica que el modelo habría sido destilado a partir de un modelo de DeepSeek, y "Uncensored" sugiere un ajuste para reducir rechazos de contenido, pero ninguno de estos extremos está respaldado por documentación técnica en la model card.

## Capacidades

- Generación de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no está documentada.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el nombre sugiere soporte de japonés e inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación en investigación sobre destilación y ajuste "uncensored": el modelo puede servir como objeto de estudio para analizar cómo los procesos de destilación desde DeepSeek y los ajustes de alineación laxa afectan al comportamiento del modelo base Qwen 4.
- Evaluación comparativa de derivados comunitarios: útil para comparar el impacto de ajustes "uncensored" frente al modelo Qwen 4 original en tareas de generación abierta.
- Generación de texto en japonés (hipótesis): si el sufijo "ja" se confirma, podría emplearse en tareas de generación creativa o conversacional en japonés, aunque sin garantías de calidad al no haber benchmarks.
- Prototipado de asistentes conversacionales sin filtros: para casos donde se requiera un modelo que no rechace contenido sensible, con las advertencias legales y éticas correspondientes.
- Fine-tuning posterior: al estar bajo Apache 2.0, puede utilizarse como base para ajustes específicos de dominio.
- Investigación sobre seguridad y alineación: como ejemplo de modelo con alineación reducida para estudiar riesgos de contenido dañino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un modelo MoE de ~35B totales y ~3B activos requeriría aproximadamente 70 GB en FP16, ~35 GB en 8 bits y ~18-20 GB en 4 bits, pero estos cálculos son estimaciones basadas en el nombre del repositorio y no en datos confirmados.
- GPU recomendadas: no disponible. Por el tamaño estimado, serían necesarias A100 80GB, H100 o configuraciones multi-GPU para precisión completa; en cuantización 4 bits podría caber en una RTX 4090 de 24 GB.
- Cabe en GPU de consumo: posiblemente en RTX 4090 o RTX 3090 con cuantización de 4 bits, sujeto a confirmación.
- Opciones de despliegue: no disponible (vLLM, llama.cpp, Ollama, TGI, etc., en función del formato de pesos que se publique).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2 | No disponible (~35B totales / ~3B activos según nombre) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen 4 (modelo base oficial) | No disponible en esta ficha | No disponible | No disponible | Hugging Face |
| DeepSeek (modelo origen de la destilación) | No disponible en esta ficha | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: la model card solo contiene la licencia, lo que impide conocer arquitectura, datos de entrenamiento, contexto o rendimiento real.
- Riesgo elevado de alucinación y comportamiento impredecible al no existir benchmarks ni evaluación publicada.
- El ajuste "uncensored" implica probablemente una reducción de las salvaguardas de seguridad, con el consiguiente riesgo de generar contenido dañino, sesgado o inapropiado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el origen de los datos de entrenamiento ni sobre el cumplimiento de las licencias de los modelos base y de destilación.
- Cero descargas y cero "likes" en el momento de la consulta: no hay evidencia de uso comunitario ni de validación por terceros.
- Idiomas y capacidades no confirmados: cualquier uso en producción en japonés o inglés requeriría validación previa.
- Fecha de creación y actualización en 2026: conviene verificar la vigencia del repositorio y la disponibilidad de los archivos de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/soyaakinohara/Qwen4-35BA3B-Uncensored-Deepseek-distilled-enpitsu-ja-v2
