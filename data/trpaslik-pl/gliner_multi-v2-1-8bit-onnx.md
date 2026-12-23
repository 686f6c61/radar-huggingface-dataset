# trpaslik-pl/gliner_multi-v2.1-8bit-onnx

## Resumen

Este repositorio contiene una exportación a ONNX de 8 bits del modelo GLiNER multi-v2.1, originalmente desarrollado por urchade. GLiNER (Generalist and Lightweight Model for Named Entity Recognition) es un modelo de reconocimiento de entidades nombradas (NER) de tipo zero-shot que permite extraer entidades arbitrarias definidas en tiempo de inferencia mediante etiquetas en lenguaje natural, sin necesidad de reentrenamiento. La conversión a ONNX con cuantización int8 simétrica por canal reduce el tamaño del repositorio a 0,3 GB, lo que facilita su despliegue en entornos con recursos limitados.

La relevancia de esta ficha radica en que se trata de una réplica derivada (no oficial) orientada a la inferencia optimizada mediante el formato ONNX, lo que permite ejecutar el modelo con runtimes como ONNX Runtime en CPU o GPU sin depender de PyTorch. El modelo base GLiNER multi-v2.1 es conocido en la comunidad por su capacidad de realizar NER zero-shot multilingüe con un coste computacional mucho menor que los LLM de gran tamaño.

No se dispone de información detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la información proporcionada, por lo que varios campos se marcarán como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLiNER multi-v2.1, tipo encoder transformer; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 simetrica por canal (pesos), aritmetica float |
| Idiomas soportados | no disponible (el nombre "multi" sugiere multilingue, pero no se confirma en la informacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información proporcionada indica únicamente que se trata de una conversión a ONNX con cuantización de pesos int8 simétrica por canal y aritmética float, sin otros cambios respecto al modelo original `urchade/gliner_multi-v2.1`. No se detalla la arquitectura interna, el número de parámetros, la composición del dataset de entrenamiento ni si se aplicaron técnicas como RLHF o DPO.

El modelo base GLiNER es un modelo de reconocimiento de entidades nombradas de tipo zero-shot, diseñado para extraer entidades a partir de etiquetas proporcionadas en tiempo de inferencia. Sin embargo, los detalles técnicos concretos sobre capas, atención, tokenizador o proceso de entrenamiento no están disponibles en la información suministrada.

## Capacidades

- Reconocimiento de entidades nombradas (NER) de tipo zero-shot: permite definir entidades arbitrarias mediante etiquetas en lenguaje natural en tiempo de inferencia.
- Extracción de entidades sin reentrenamiento, lo que facilita su adaptación a dominios nuevos.
- Ejecución mediante ONNX Runtime, compatible con CPU y GPU, con pesos cuantizados a int8 para reducir el uso de memoria.
- Capacidad multilingüe probable por el sufijo "multi" del modelo base, aunque no confirmada en la información disponible.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Extracción de entidades en documentos legales: el modelo puede identificar partes, fechas, importes y cláusulas definiendo las etiquetas en tiempo de inferencia, sin necesidad de un dataset etiquetado específico.
- Procesamiento de currículums y candidatos: permite extraer nombres, cargos, empresas y fechas de experiencia laboral de forma zero-shot, adaptándose a distintos formatos de CV.
- Análisis de reseñas y opiniones: se pueden definir entidades como producto, marca, sentimiento o ubicación para estructurar información no etiquetada previamente.
- Enriquecimiento de datos en pipelines ETL: integrar el modelo ONNX en flujos de procesamiento para anotar registros de texto con entidades personalizadas antes de almacenarlos en bases de datos.
- Despliegue en entornos con recursos limitados: gracias a la cuantización int8 y al formato ONNX, el modelo puede ejecutarse en servidores sin GPU o en dispositivos edge mediante ONNX Runtime.
- Filtrado y moderación de contenido: definir etiquetas como "dato personal", "insulto" o "referencia a marca" para detectar y clasificar fragmentos de texto en tiempo real.
- Investigación en NLP: uso como línea base para experimentos de NER zero-shot y comparación con modelos basados en LLM, con menor coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,3 GB, por lo que el modelo cuantizado a int8 debería caber holgadamente en GPUs de consumo (estimación orientativa, no confirmada).
- GPU recomendadas: no disponible; al ser un modelo ONNX de pequeño tamaño, debería ejecutarse en cualquier GPU con soporte de ONNX Runtime, así como en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, aunque no se confirma en la información.
- Opciones de despliegue: ONNX Runtime (CPU/GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables directamente a un modelo NER ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Formato |
|---|---|---|---|---|---|
| trpaslik-pl/gliner_multi-v2.1-8bit-onnx | no disponible | no disponible | NER zero-shot | Apache-2.0 | ONNX int8 |
| urchade/gliner_multi-v2.1 (original) | no disponible | no disponible | NER zero-shot | Apache-2.0 | PyTorch (no confirmado) |
| Otros modelos NER zero-shot | no disponible | no disponible | NER | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Es una réplica derivada no oficial; el autor original es urchade y esta conversión no añade cambios funcionales, pero tampoco garantías de soporte.
- La cuantización int8 puede introducir una ligera pérdida de precisión frente al modelo original en PyTorch, aunque no se cuantifica en la información.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma o contexto.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y atribución.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; conviene verificar su funcionamiento antes de usarlo en producción.
- No se especifica el pipeline de Hugging Face, por lo que la integración con `transformers` puede no ser directa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trpaslik-pl/gliner_multi-v2.1-8bit-onnx
- Modelo original (referenciado en la model card): https://huggingface.co/urchade/gliner_multi-v2.1
