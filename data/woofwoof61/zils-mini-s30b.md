# woofwoof61/zils-mini-s30b

## Resumen

Zils d3-mini body es un checkpoint de pesos derivado de abhinand/Osler-4B, que a su vez es un fine-tune de Qwen/Qwen3.5-4B. Lo publica el usuario woofwoof61 como "body" (cuerpo) para el pool d3-mini de la subnet 127 de Zils, una red de modelos de decisión. El modelo conserva sin cambios los pesos de lenguaje y visión del modelo base y omite deliberadamente la capa de lectura (readout) original, ya que el pool ejecuta cada cuerpo con su propia capa de respuesta fijada.

Con 4.539.265.536 parámetros totales y un repositorio de 9,1 GB en safetensors, se trata de un transformer multimodal de aproximadamente 4B de parámetros, heredado de la familia Qwen3.5. Su relevancia es acotada: no es un modelo listo para uso general, sino un artefacto intermedio pensado para que los participantes de la subnet aporten cuerpos sobre los que se entrena o evalúa una cabeza de decisión común.

La licencia Apache-2.0 del modelo base se mantiene, y el autor remite explícitamente a los autores originales para la atribución de los pesos. No hay pipeline declarado ni idiomas especificados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje y visión), heredada de Qwen3.5-4B vía Osler-4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de abhinand/Osler-4B, que a su vez deriva de Qwen/Qwen3.5-4B. La model card indica que los pesos de lenguaje y visión están "unchanged", es decir, sin modificar respecto al modelo base citado (revisión 1f430b7e7f0126ce2fcd09e38c3c7686cce0f812). No se documenta ningún proceso de entrenamiento adicional, dataset, número de tokens ni técnicas de alineación como RLHF o DPO en la información proporcionada.

La particularidad técnica es que se excluye el readout original: el pool d3-mini de la subnet 127 ejecuta cada body con su propia capa de respuesta fijada. Esto convierte al checkpoint en un componente de un pipeline mayor, no en un modelo autónomo. No se dispone de detalles sobre innovaciones de atención, decodificación especulativa ni composición del dataset.

## Capacidades

- Generación de lenguaje y procesamiento multimodal (texto y visión), heredados del modelo base Qwen3.5-4B vía Osler-4B.
- Capacidad de decisión dentro del pool d3-mini de la subnet 127 de Zils, siempre que se le acople la capa de respuesta correspondiente.
- No se documentan capacidades específicas de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.
- Soporte multilingüe: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Participación en el pool d3-mini de la subnet 127 de Zils: el checkpoint se usa como cuerpo sobre el que el pool aplica su capa de respuesta fijada, de modo que los participantes pueden evaluar o entrenar cabezas de decisión sobre pesos de lenguaje y visión estables.
- Investigación sobre modelos de decisión: sirve como base reproducible para experimentar con readouts alternativos sin tener que reentrenar el cuerpo completo.
- Experimentación con arquitecturas multimodales de 4B: al conservar los pesos de visión y lenguaje de Qwen3.5-4B, permite estudiar el comportamiento del backbone en tareas de decisión con una cabeza propia.
- Reproducción de resultados del pool: al fijar la revisión del modelo base, facilita comparaciones controladas entre distintas cabezas de respuesta sobre el mismo cuerpo.
- Fine-tuning de cabezas ligeras: el cuerpo congelado de 4,5B permite entrenar solo el readout en GPUs de gama media, reduciendo el coste frente a ajustar el modelo completo.
- Evaluación de robustez de decisiones: útil para medir cómo varía el rendimiento de una misma capa de respuesta ante distintos cuerpos derivados de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV.
- En cuantización de 8 bits: alrededor de 4,5-5 GB; en 4 bits: alrededor de 2,5-3 GB (estimaciones según el número de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para fp16 sin restricciones; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con margen; GPUs de 8-12 GB solo con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs de 8 GB con cuantización a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se añada la capa de respuesta correspondiente; el checkpoint por sí solo no incluye readout.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zils d3-mini body | 4,54B | no disponible | Apache-2.0 | Hugging Face (woofwoof61) |
| abhinand/Osler-4B | ~4B | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | ~4B | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no incluye el readout original; sin una capa de respuesta compatible no produce salidas utilizables de forma directa.
- No se documentan sesgos conocidos, pero al heredar los pesos de Qwen3.5-4B arrastra los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas y longitud de contexto no especificados; no se debe asumir un soporte multilingüe concreto.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribución a los autores originales según LICENSE y NOTICE del repositorio.
- El modelo está pensado para el ecosistema Zils subnet 127; su uso fuera de ese contexto no está validado.
- Fecha de creación y actualización del repositorio (2026-11-30) posterior a la del modelo base; conviene verificar la revisión exacta antes de reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woofwoof61/zils-mini-s30b
- Modelo base: https://huggingface.co/abhinand/Osler-4B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
