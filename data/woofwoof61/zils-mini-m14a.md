# woofwoof61/zils-mini-m14a

## Resumen

zils-mini-m14a es un modelo de decisión (decision-model) publicado en Hugging Face por el usuario woofwoof61, construido como un finetune del modelo base Qwen/Qwen3.5-4B. Según su model card, está pensado para el pool d3-mini de la subred 127 de Zils, lo que lo sitúa como una pieza especializada dentro de un ecosistema de modelos orientados a la toma de decisiones más que a la generación conversacional generalista.

El modelo cuenta con aproximadamente 4.539 millones de parámetros (4,54B) en pesos completos, se distribuye en formato safetensors bajo la librería transformers y ocupa un repositorio de 9,1 GB. La licencia declarada es Apache-2.0, lo que permite uso comercial y modificación siempre que se respeten las atribuciones del modelo base y del propio modelo.

Su relevancia es limitada pero específica: se trata de un checkpoint muy reciente (creado y actualizado el 14 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, y sin documentación técnica detallada más allá de la referencia al pool d3-mini de Zils. Resulta útil como ejemplo de finetune derivado de Qwen3.5-4B para tareas de decisión, pero la ausencia de benchmarks, idiomas declarados y detalles de entrenamiento obliga a tratar cualquier afirmación sobre su rendimiento como no verificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles específicos no disponibles) |
| Parámetros totales | 4.539.265.536 (aproximadamente 4,54B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ/GPTQ no indicadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,5B de parámetros. La model card no documenta cambios estructurales respecto al base, ni si se ha modificado el mecanismo de atención, la ventana de contexto o la tokenización. Tampoco se especifica si el finetune ha sido completo (full fine-tuning) o mediante técnicas de adaptación como LoRA o QLoRA, aunque el tamaño del repositorio (9,1 GB) y el recuento de parámetros completos apuntan a un checkpoint de pesos completos.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El único dato de entrenamiento explícito es el propósito declarado: servir como "decision body" para el pool d3-mini de la subred 127 de Zils. La ausencia de esta información impide evaluar la calidad del ajuste o su comportamiento fuera del dominio previsto.

## Capacidades

- Toma de decisiones dentro del contexto del pool d3-mini de Zils, según la model card.
- Generación de texto y razonamiento heredados del base Qwen/Qwen3.5-4B (no verificados en la documentación del finetune).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Decisión dentro del pool d3-mini de Zils: el modelo está explícitamente diseñado para actuar como "decision body" en la subred 127, por lo que su uso principal sería servir de componente de decisión en la infraestructura de esa subred.
- Evaluación de finetunes derivados de Qwen3.5-4B: útil como referencia para estudiar cómo se comporta un finetune de 4,5B orientado a decisión frente al modelo base en tareas de clasificación o selección.
- Prototipado de pipelines de decisión en transformadores: al cargarse con la librería transformers y pesos safetensors, puede integrarse en scripts de inferencia estándar para experimentar con decisiones automatizadas.
- Base para nuevos finetunes: su licencia Apache-2.0 y su tamaño moderado (4,5B) lo hacen candidato para ajustes posteriores en dominios específicos de decisión.
- Investigación sobre modelos pequeños de decisión: permite comparar el comportamiento de un modelo de 4,5B frente a alternativas mayores en tareas de selección o ranking.
- Despliegue en entornos con recursos limitados: con 4,5B de parámetros, es viable en GPUs de gama media si se cuantiza, aunque no se publican recetas de cuantización específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 4,5B en safetensors, la inferencia en fp16 requeriría del orden de 9-10 GB de VRAM, y en cuantizaciones de 8 bits o 4 bits podría reducirse aproximadamente a 5-6 GB y 3-4 GB respectivamente, aunque el autor no publica estas cifras.
- GPU recomendadas: no disponibles. Por tamaño, cabría en GPUs consumer de gama alta (por ejemplo, RTX 3090, RTX 4090) en fp16, y en GPUs de gama media con cuantización.
- Cabe en consumer GPU: previsiblemente sí en GPUs con 8-24 GB de VRAM según cuantización, pero no hay confirmación del autor.
- Opciones de despliegue: transformers (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-m14a | ~4,54B | No disponible | Apache-2.0 | Hugging Face (0 descargas) | Finetune de Qwen/Qwen3.5-4B para pool d3-mini de Zils |
| Qwen/Qwen3.5-4B (base) | ~4B (según denominación) | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base del que deriva zils-mini-m14a |
| Alternativas de 4-5B orientadas a decisión | No disponible | No disponible | No disponible | No disponible | No se identifican comparables directos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un finetune de Qwen3.5-4B, hereda los sesgos del base, que no se documentan en esta ficha.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni análisis de fiabilidad publicados.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados, por lo que no puede asumirse un comportamiento multilingüe ni una ventana concreta.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones del modelo base Qwen/Qwen3.5-4B y los ficheros LICENSE y NOTICE mencionados en la model card.
- Caveats para producción: el modelo tiene cero descargas y cero likes, no publica benchmarks ni detalles de entrenamiento, y su propósito declarado es muy específico (pool d3-mini de Zils). No se recomienda su uso en producción fuera de ese contexto sin una evaluación propia.
- Ausencia de cuantizaciones oficiales: no se ofrecen pesos GGUF ni otras cuantizaciones, lo que complica el despliegue en entornos con recursos limitados.
- Fecha de creación muy reciente (14 de diciembre de 2026): no existe historial de uso ni validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/woofwoof61/zils-mini-m14a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
