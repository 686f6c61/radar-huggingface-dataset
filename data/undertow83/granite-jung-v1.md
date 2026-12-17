# undertow83/granite-jung-v1

## Resumen

`undertow83/granite-jung-v1` es un adaptador LoRA (PEFT) publicado por el usuario undertow83 sobre el modelo base `ibm-granite/granite-4.2-8b` de IBM. El adaptador está orientado a generación de texto conversacional en inglés con temática de psicología y psicología analítica junguiana, según indican las etiquetas del repositorio (jung, psychology, rag, conversational).

El entrenamiento se realizó mediante SFT (supervised fine-tuning) con las librerías TRL y PEFT, empleando cuantización QLoRA. El repositorio pesa aproximadamente 0,1 GB, lo que confirma que se trata únicamente de los pesos del adaptador y no de una copia completa del modelo base de 8 000 millones de parámetros.

Su relevancia es limitada: se trata de un adaptador experimental con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia Apache 2.0 y con acceso restringido (gated) en Hugging Face. No se dispone de model card detallada, datos de entrenamiento ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base: ibm-granite/granite-4.2-8b) |
| Parametros totales | No disponible (el adaptador LoRA ocupa ~0,1 GB en disco; el modelo base tiene 8B según su nombre) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base granite-4.2-8b, no especificada en la información disponible) |
| Tipos de cuantizacion | No disponible (el entrenamiento usó QLoRA; no se especifican cuantizaciones de inferencia publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado con PEFT sobre `ibm-granite/granite-4.2-8b`, un modelo transformer decoder-only de IBM de la familia Granite. El entrenamiento se realizó mediante SFT (supervised fine-tuning) con TRL y QLoRA, lo que implica que el modelo base se cargó cuantizado en 4 bits durante el ajuste y que solo se actualizaron los pesos de los adaptadores de bajo rango.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango del adaptador, la tasa de aprendizaje ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. Las etiquetas sugieren un enfoque en contenido de psicología junguiana y posiblemente recuperación aumentada (RAG), pero no hay documentación que lo confirme. No se describe ninguna innovación técnica destacable más allá del uso estándar de LoRA/QLoRA.

## Capacidades

- Generación de texto conversacional en inglés, presumiblemente orientada a temática de psicología y psicología analítica junguiana.
- Capacidad de razonamiento, código y matemáticas heredada del modelo base Granite 4.2 8B, aunque no evaluada en este adaptador.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada (dependerá del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional de temática psicológica: el adaptador puede emplearse para mantener diálogos multi-turno en inglés sobre conceptos junguianos (arquetipos, inconsciente colectivo, individuación), aprovechando el ajuste SFT sobre el modelo base.
- Prototipado de chatbots especializados en salud mental o counselling: útil como base experimental para construir asistentes de orientación psicológica, siempre con supervisión profesional y advertencias claras de que no sustituye terapia real.
- Sistemas RAG sobre corpus de psicología analítica: la etiqueta `rag` sugiere que el adaptador se entrenó para responder a partir de contexto recuperado; encaja en pipelines de pregunta-respuesta sobre textos de Jung y literatura relacionada.
- Generación de material divulgativo: redacción de resúmenes, explicaciones y artículos introductorios sobre conceptos psicológicos en inglés.
- Investigación académica en NLP aplicado a psicología: banco de pruebas para estudiar cómo el fine-tuning LoRA modifica el comportamiento de un modelo base de 8B en un dominio específico.
- Evaluación comparativa de adaptadores LoRA: por su tamaño reducido (~0,1 GB) y licencia Apache 2.0, sirve como ejemplo reproducible de SFT con TRL y QLoRA para experimentos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA se carga junto con el modelo base Granite 4.2 8B. En cuantización de 4 bits el modelo base requiere aproximadamente 5-6 GB de VRAM; en FP16, alrededor de 16 GB. El adaptador añade una sobrecarga mínima (<0,5 GB).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para FP16; RTX 3090/4080 o superiores para cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más si se cuantiza el modelo base a 4 bits (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4090).
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA (PEFT); llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF; transformers con peft para prototipado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| undertow83/granite-jung-v1 | Adaptador LoRA sobre 8B | No disponible | No evaluado | Apache 2.0 | Gated, 0 descargas |
| ibm-granite/granite-4.2-8b (modelo base) | 8B | No disponible en esta ficha | Benchmarks publicados por IBM | Apache 2.0 | Público en Hugging Face |
| Adaptadores LoRA de dominio sobre Llama 3 8B | 8B base | 8 192 tokens (típico en Llama 3) | Variable según adaptador | Llama 3 Community License | Amplia disponibilidad |

La comparativa es limitada porque el adaptador no publica métricas propias. Frente al modelo base, la única diferencia documentada es el ajuste SFT en temática psicológica; frente a adaptadores LoRA sobre Llama 3 8B, la principal ventaja es la licencia Apache 2.0 del modelo base Granite, más permisiva que la licencia comunitaria de Llama.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un adaptador sobre un modelo base entrenado con datos web, hereda los sesgos del modelo original.
- Riesgo de alucinación: presente, como en cualquier modelo de 8B; especialmente delicado en un dominio de psicología donde las afirmaciones erróneas pueden tener consecuencias reales.
- Limitaciones de contexto o idioma: solo inglés según la etiqueta del repositorio; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: no hay model card detallada, ni datos de entrenamiento, ni evaluación; el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad. No debe usarse en aplicaciones de salud mental sin supervisión profesional y sin validación exhaustiva.
- Al ser un adaptador LoRA, requiere cargar el modelo base `ibm-granite/granite-4.2-8b` para su uso; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/undertow83/granite-jung-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
