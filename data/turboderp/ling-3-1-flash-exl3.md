# turboderp/Ling-3.1-flash-exl3

## Resumen

Ling-3.1-flash-exl3 es una colección de cuantizaciones EXL3 del modelo Ling-3.1-flash, desarrollado originalmente por inclusionAI. La ficha corresponde al trabajo de cuantización publicado por turboderp, creador de ExLlamaV3, no al modelo original. El repositorio contiene pesos comprimidos en tres tasas de bits (2,10, 2,60 y 3,10 bits por peso) pensados para su uso con ExLlamaV3, la librería de inferencia optimizada para GPU de consumo.

El modelo base Ling-3.1-flash es un modelo de generación de texto de la familia Ling de inclusionAI. La información disponible en esta ficha no incluye detalles sobre su arquitectura, número de parámetros ni longitud de contexto, por lo que esos datos se marcan como no disponibles. El interés de esta publicación es práctico: permite ejecutar un modelo de gran tamaño en hardware más modesto gracias a la cuantización de muy baja precisión que ofrece EXL3.

El repositorio tiene un tamaño de 566,9 GB, lo que sugiere que el modelo base es de escala grande (probablemente en el rango de cientos de miles de millones de parámetros, aunque no se confirma). La licencia MIT del modelo base se mantiene en la cuantización. La relevancia actual radica en la posibilidad de desplegar modelos de gran escala con requisitos de VRAM reducidos mediante EXL3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: inclusionAI/Ling-3.1-flash) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 a 2,10, 2,60 y 3,10 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | EXL3 (requiere ExLlamaV3 v1.6.3 o rama dev) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Ling-3.1-flash en la documentación proporcionada. La model card de esta publicación se limita a describir el proceso de cuantización EXL3 y las tasas de bits disponibles, sin detallar la arquitectura subyacente, los datos de entrenamiento ni si hubo fases de RLHF o DPO.

La innovación técnica de esta publicación es la propia cuantización EXL3, un esquema de compresión de pesos desarrollado por turboderp que permite reducir la precisión de los pesos a valores tan bajos como 2,10 bits por peso manteniendo una calidad razonable, medida mediante divergencia KL (KLD). La model card incluye una gráfica de KLD que compara las distintas tasas de bits, aunque no se proporcionan los valores numéricos en el texto.

## Capacidades

- Generación de texto: el modelo base está etiquetado como text-generation.
- Las capacidades específicas del modelo base (razonamiento, código, matemáticas, visión, tool calling, agentes, multilingüismo) no están documentadas en la información disponible.
- No se confirma soporte de function calling ni de modos de razonamiento extendido.
- La cuantización EXL3 preserva las capacidades del modelo base en la medida en que la compresión lo permite; a 2,10 bits por peso es esperable cierta degradación de calidad respecto al modelo original.

## Casos de uso

- Despliegue en GPU de consumo: gracias a las cuantizaciones de 2,10 a 3,10 bits por peso, es posible cargar un modelo de gran escala en tarjetas con VRAM limitada usando ExLlamaV3, algo inviable con los pesos originales.
- Inferencia de baja latencia en local: ExLlamaV3 está optimizado para GPU, por lo que este formato es adecuado para prototipos y pruebas de generación de texto en estaciones de trabajo con una o varias GPU.
- Evaluación comparativa de cuantizaciones: los tres niveles de bits permiten medir el compromiso entre calidad (KLD) y uso de memoria para elegir el punto óptimo en una aplicación concreta.
- Investigación sobre compresión de modelos: útil para estudiar el impacto de la cuantización agresiva en las capacidades del modelo base.
- Servicio de generación de texto autoalojado: con la licencia MIT, se puede integrar en servicios internos sin restricciones de uso comercial.
- Experimentación con modelos de gran escala en entornos con presupuesto de hardware ajustado, sustituyendo el modelo completo por una versión cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente una gráfica de divergencia KL por tasa de bits, sin valores numéricos en el texto.

## Requisitos de hardware

- Software: ExLlamaV3 v1.6.3 o la rama `dev` es obligatorio; otras librerías (llama.cpp, vLLM, TGI, Ollama) no soportan el formato EXL3.
- VRAM estimada: depende del número de parámetros del modelo base, que no se confirma. El repositorio completo ocupa 566,9 GB, pero cada rama de cuantización contiene solo una tasa de bits; a 2,10 bpw el peso en VRAM sería aproximadamente una cuarta parte del tamaño en fp16 del modelo base.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es probable que requiera múltiples GPU de datacenter (A100, H100) o configuraciones multi-GPU, aunque no se confirma.
- GPU de consumo: la viabilidad en RTX 4090 u otras tarjetas consumer depende del tamaño real del modelo base; no se puede afirmar sin ese dato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.1-flash-exl3 (esta ficha) | no disponible | no disponible | EXL3 2,10-3,10 bpw | MIT | Hugging Face |
| Ling-3.1-flash (original) | no disponible | no disponible | fp16/bf16 | MIT | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | no disponible | no disponible | variable | MIT | no disponible en la información |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 2,10 bits por peso puede degradar la calidad respecto al modelo original; la model card solo ofrece una gráfica de KLD sin cifras.
- Requiere ExLlamaV3 v1.6.3 o rama `dev`; no es compatible con otras herramientas de inferencia habituales.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base en la información disponible.
- El repositorio es grande (566,9 GB) y contiene varias ramas; conviene descargar solo la rama de la tasa de bits deseada.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- No hay garantías de soporte a largo plazo para la rama `dev` de ExLlamaV3.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/turboderp/Ling-3.1-flash-exl3
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.1-flash
- Rama 2,10 bpw: https://huggingface.co/turboderp/Ling-3.1-flash-exl3/tree/2.10bpw
- Rama 2,60 bpw: https://huggingface.co/turboderp/Ling-3.1-flash-exl3/tree/2.60bpw
- Rama 3,10 bpw: https://huggingface.co/turboderp/Ling-3.1-flash-exl3/tree/3.10bpw
