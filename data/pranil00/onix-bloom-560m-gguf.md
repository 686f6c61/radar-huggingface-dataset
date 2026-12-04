# pranil00/ONIX-bloom-560m-GGUF

## Resumen

ONIX-bloom-560m-GGUF es una conversión a formato GGUF del modelo base bigscience/bloom-560m, publicada por el autor pranil00 bajo el paraguas de la denominada "ONIX Community". Se trata, por tanto, de un artefacto de cuantización y no de un modelo entrenado desde cero: el trabajo realizado consiste en convertir los pesos originales de BLOOM-560M a formato GGUF con cuantización Q8_0 y verificar la integridad de la conversión mediante llama.cpp.

El modelo subyacente, BLOOM-560M, es un transformer decoder-only de 559.214.592 parámetros desarrollado por BigScience, con licencia Apache 2.0. Esta versión cuantizada a 8 bits ocupa aproximadamente 0,57 GB en disco, lo que la hace manejable en hardware muy modesto y adecuada para experimentación local, prototipado rápido y despliegue en entornos con recursos limitados.

La relevancia de esta ficha es acotada: al no existir descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta), y al tratarse de una cuantización de un modelo de 2022 de tamaño reducido, su interés práctico se limita a quienes necesiten ejecutar BLOOM-560M en formato GGUF con llama.cpp u Ollama. No se dispone de información sobre idiomas soportados ni de resultados de evaluación propios de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (BLOOM, basado en Megatron-LM con ALiBi) |
| Parametros totales | 559.214.592 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BLOOM soporta hasta 2048 tokens) |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base BLOOM-560M es un transformer decoder-only con atención causal, desarrollado por BigScience como parte del proyecto BLOOM. Emplea ALiBi (Attention with Linear Biases) para la codificación posicional, lo que permite cierta extrapolación a secuencias más largas que las vistas en entrenamiento, y utiliza embeddings de tokens y de posición. El modelo original fue entrenado sobre el corpus ROOTS, un conjunto multilingüe de datos textuales, y forma parte de la familia BLOOM junto a variantes de mayor tamaño (1B, 3B, 7B, 176B).

Sobre el proceso de cuantización: la model card indica que los pesos GGUF fueron cuantizados en Apple Silicon con Metal y verificados mediante llama.cpp como conversión auténtica de tensores. No se proporciona información sobre el dataset exacto de entrenamiento del modelo base, el número de tokens procesados, ni si hubo fases de RLHF o DPO. No se documentan innovaciones técnicas adicionales más allá de la propia conversión a GGUF.

## Capacidades

- Generación de texto autoregresiva en formato decoder-only.
- Razonamiento básico y completado de texto, limitado por el tamaño reducido del modelo (560M parámetros).
- Capacidades multilingües heredadas del corpus ROOTS del modelo base, aunque no se documenta la lista concreta de idiomas en esta conversión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Compatible con endpoints (tag endpoints_compatible), lo que sugiere posibilidad de servir vía infraestructura de inferencia estándar.

## Casos de uso

- Experimentación local con llama.cpp: el modelo puede cargarse con `llama-cli -m bloom-560m-Q8_0.gguf -p "Hello" -n 128` para pruebas rápidas de generación de texto en máquinas sin GPU dedicada, gracias a su tamaño de 0,57 GB.
- Prototipado de pipelines de generación de texto: sirve como modelo de referencia barato para validar integraciones con Ollama o llama.cpp antes de migrar a modelos mayores.
- Pruebas de cuantización y evaluación de formatos: útil para comparar la calidad de salida de Q8_0 frente a otros niveles de cuantización sobre el mismo modelo base.
- Entornos educativos: adecuado para demostrar el funcionamiento interno de un transformer decoder-only y el flujo de conversión a GGUF en cursos o talleres.
- Despliegue en dispositivos con recursos muy limitados: al caber en menos de 1 GB, puede ejecutarse en Raspberry Pi o contenedores pequeños para tareas de generación de texto triviales.
- Benchmarking de infraestructura de inferencia: permite medir latencia y throughput de llama.cpp u Ollama con un modelo pequeño y reproducible antes de escalar a modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,8 GB en Q8_0, dependiendo del backend y del contexto configurado.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona también en CPU sin GPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en iGPU y Apple Silicon.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run pranil00/ONIX-bloom-560m-GGUF`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 560M en Q8_0, se espera baja latencia en CPU y muy alta en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-bloom-560m-GGUF (esta ficha) | 559M | no disponible | GGUF Q8_0 | Apache 2.0 | Hugging Face, 0 descargas |
| bigscience/bloom-560m (base) | 559M | 2048 tokens | safetensors | Apache 2.0 | Hugging Face, ampliamente usado |
| bigscience/bloom-1b1 | 1.1B | 2048 tokens | safetensors | Apache 2.0 | Hugging Face |
| bigscience/bloom-3b | 3B | 2048 tokens | safetensors | Apache 2.0 | Hugging Face |

La comparación directa más relevante es con el modelo base original, del que esta conversión hereda todas las capacidades y limitaciones, con la diferencia del formato GGUF y la cuantización Q8_0. Frente a variantes mayores de BLOOM, esta versión ofrece menor calidad pero requisitos de hardware mínimos.

## Limitaciones y advertencias

- Modelo de 560M parámetros: capacidad de razonamiento y coherencia limitadas en comparación con modelos actuales; propenso a generar texto incoherente en tareas complejas.
- Riesgo de alucinación elevado, especialmente en tareas de conocimiento factual.
- Idiomas soportados no documentados en esta conversión; el modelo base es multilingüe pero con calidad desigual según el idioma.
- Longitud de contexto no especificada en la model card; el modelo base soporta hasta 2048 tokens.
- Sin validación comunitaria: 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni informes de calidad de la cuantización.
- La cuantización Q8_0 introduce una pérdida mínima pero no nula respecto a los pesos originales en safetensors.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de la conversión al no tratarse de un artefacto oficial de BigScience.
- No soporta tool calling, agentes ni modos de razonamiento extendido, lo que limita su uso en pipelines modernos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/ONIX-bloom-560m-GGUF
- Modelo base: https://huggingface.co/bigscience/bloom-560m
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
