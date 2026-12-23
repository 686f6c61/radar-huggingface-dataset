# tangxinyao/Ling-3.2-air-GGUF

## Resumen

Ling-3.2-air-GGUF es la conversión a formato GGUF del modelo inclusionAI/Ling-3.2-air, un modelo multimodal de mezcla de expertos (MoE) híbrido desarrollado por inclusionAI (Ant Group). El modelo original cuenta con 124.000 millones de parámetros totales y 5.500 millones de parámetros activos por token, lo que permite una inferencia mucho más eficiente que un modelo denso de tamaño equivalente. La arquitectura propietaria se denomina `bailingmoe3` e incorpora soporte multimodal mediante un proyector de visión independiente (LING3VL).

Esta ficha se centra en el repositorio de cuantización publicado por el usuario tangxinyao, que ofrece una versión Q4_K_M del modelo en un único archivo de 72 GiB, junto con el proyector de visión en BF16 (838 MiB). La conversión parte de pesos originales en FP8 E4M3 (13 shards safetensors, 129 GB) y se ha realizado con llama.cpp mediante doble cuantización FP8 → Q8_0 → Q4_K_M.

La relevancia de esta publicación radica en que facilita el despliegue local del modelo en hardware con VRAM limitada, algo inviable con los pesos originales en FP8. El repositorio se distribuye bajo licencia MIT, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmoe3 (MoE híbrido multimodal) |
| Parametros totales | 124B |
| Parametros activos | 5.5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (texto + MTP), BF16 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (938 tensores en el archivo Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `bailingmoe3`, una variante de mezcla de expertos híbrida con 124B de parámetros totales y 5.5B activos. La denominación "híbrida" y la estructura de 42 + 1 capas del archivo GGUF (con MTP, multi-token prediction) sugieren una combinación de capas de atención y mecanismos recurrentes o de estado, aunque la información disponible no detalla la composición exacta de las capas. El modelo incorpora capacidades multimodales mediante un proyector de visión separado (LING3VL), que se distribuye como archivo `mmproj` en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura MoE híbrida y el soporte de multi-token prediction (MTP) implícito en la estructura del archivo GGUF.

## Capacidades

- Generación de texto y razonamiento en el modelo base (capacidades detalladas no documentadas en la información disponible).
- Capacidad multimodal: procesamiento de imágenes mediante el proyector de visión LING3VL incluido en el repositorio.
- Multi-token prediction (MTP): la estructura del archivo GGUF (42 + 1 capas) indica soporte para predicción de múltiples tokens, lo que puede acelerar la decodificación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo multimodal de gran escala: la cuantización Q4_K_M de 72 GiB permite ejecutar un modelo de 124B parámetros totales en estaciones de trabajo con 80 GB de VRAM (por ejemplo, una A100 80GB o una H100), algo imposible con los pesos originales en FP8 de 129 GB.
- Procesamiento de imágenes con descripción textual: el proyector de visión LING3VL en BF16 permite tareas de image captioning, respuesta a preguntas sobre imágenes y extracción de información visual, integrándose con el modelo de texto mediante llama.cpp.
- Inferencia eficiente en entornos con presupuesto de cómputo ajustado: con solo 5.5B parámetros activos por token, el modelo ofrece un throughput notablemente superior al de un modelo denso de 124B, adecuado para servicios de generación de texto con requisitos de latencia moderados.
- Evaluación e investigación de arquitecturas MoE híbridas: el formato GGUF y la disponibilidad de llama.cpp facilitan la experimentación académica con la arquitectura bailingmoe3 sin necesidad de infraestructura de entrenamiento.
- Prototipado de aplicaciones multimodales en local: investigadores y desarrolladores pueden integrar el modelo en pipelines de visión-lenguaje usando llama.cpp o Gufo, ambos compatibles con el mismo archivo Q4_K_M.
- Fine-tuning y adaptación posteriores: al estar bajo licencia MIT y en formato GGUF, el modelo puede servir como base para experimentos de destilación o evaluación comparativa frente a otros MoE de tamaño similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 72 GiB para el archivo Q4_K_M de texto, más 838 MiB para el proyector de visión BF16, más overhead de contexto KV cache (variable según longitud de contexto, no disponible).
- GPU recomendadas: A100 80GB, H100 80GB o GPUs con al menos 80 GB de VRAM para cargar el modelo completo en memoria.
- Cabe en consumer GPU: no, el archivo Q4_K_M de 72 GiB excede la VRAM de cualquier GPU de consumo actual (máximo 24 GB en RTX 4090). Sería necesario el uso de memoria del sistema (offloading) o cuantizaciones más agresivas no disponibles en este repositorio.
- Opciones de despliegue: llama.cpp y Gufo (ambos leen el mismo archivo Q4_K_M de 938 tensores). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato GGUF disponible |
|---|---|---|---|---|---|
| Ling-3.2-air (este repo) | 124B | 5.5B | no disponible | MIT | Sí (Q4_K_M) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (MoE multimodal de ~100B+ parámetros) en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo de lenguaje, existe riesgo inherente.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en esta ficha.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución. El modelo y los pesos originales son obra de inclusionAI (Ant Group); la cuantización y el repackaging GGUF son trabajo de tangxinyao.
- El tokenizer no está incluido en el repositorio; es necesario obtener `tokenizer.json` del repositorio original `inclusionAI/Ling-3.2-air`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales en FP8; para tareas sensibles a la precisión podría ser necesario usar los pesos originales.
- El tamaño de 72 GiB requiere hardware de gama alta (80 GB de VRAM) o técnicas de offloading que degradan el rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tangxinyao/Ling-3.2-air-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
