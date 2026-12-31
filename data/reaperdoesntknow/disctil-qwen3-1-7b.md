# reaperdoesntknow/Disctil-Qwen3-1.7B

## Resumen

Disctil-Qwen3-1.7B es un ajuste fino por supervisión (SFT) del modelo reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, publicado por el usuario reaperdoesntknow en Hugging Face. Forma parte de la colección DistilQwen, una serie de modelos destilados a partir de Qwen3-30B-A3B y orientados a despliegue en entornos de borde (edge). El modelo se presenta como el nodo "refinado con DISC" de esa cadena de destilación, donde DISC hace referencia a un marco matemático propio denominado Discrepancy Calculus.

El repositorio tiene 2.031.739.904 parámetros según los metadatos del Hub, lo que concuerda con la nomenclatura de 1.7B del modelo base Qwen3. El peso del repositorio es de 4,1 GB en formato safetensors, y el pipeline declarado es text-generation. Se ha entrenado con TRL 0.29.1 sobre Transformers 5.0.0 y PyTorch 2.10.0+cu128.

Su relevancia actual es limitada pero identificable: se trata de un modelo pequeño, con casi 2.000 descargas y solo 1 like, útil como caso de estudio de destilación de conocimiento aplicada a modelos de 1.7B para hardware modesto. La model card no documenta datos de entrenamiento, benchmarks ni licencia explícita, por lo que su evaluación rigurosa requiere precaución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun la nomenclatura y los tags; detalles no disponibles) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye el campo `licence: license` sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, que a su vez pertenece a la serie DistilQwen, descrita por el autor como destilación ponderada por pruebas ("proof-weighted distillation") desde Qwen3-30B-A3B hacia modelos de 1.7B y 0.6B. La model card indica que el entrenamiento se realizó mediante SFT con TRL 0.29.1, Transformers 5.0.0, PyTorch 2.10.0+cu128, Datasets 4.0.0 y Tokenizers 0.22.2. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación declarada por el autor es el "refinamiento DISC" (Discrepancy Calculus), un marco de teoría de la medida que cuantifica el desajuste entre integración y diferenciación mediante un operador de discrepancia. Según la model card, este refinamiento aplica una descomposición de identidad fundamental del mallado (componentes absolutamente continuas, saltos y Cantor) al espacio de pesos del modelo para identificar y preservar fronteras estructurales que el ajuste fino estándar difumina. El autor cita el teorema de meta-discrepancia (Th. 11.15) para argumentar que la optimización suave clásica no puede capturar toda la estructura cuando la medida de brecha y la energía de discrepancia son positivas. Esta metodología no está validada de forma independiente en la información disponible.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` y el pipeline `text-generation`.
- Ajuste para instrucciones mediante SFT (tag `sft`).
- Destilación de conocimiento desde un modelo mayor (tags `distillation` y `knowledge-distillation`).
- Orientación a despliegue en borde (tag `edge`) y modelos pequeños.
- Compatibilidad con text-generation-inference y endpoints (tags `text-generation-inference`, `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio, razonamiento multi-paso ni modo de pensamiento en la información disponible.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en local: con 2.031.739.904 parámetros y pesos safetensors de 4,1 GB, el modelo cabe en una GPU de consumo y permite iterar en entornos de desarrollo sin infraestructura en la nube.
- Evaluación de técnicas de destilación: sirve como caso de estudio reproducible de la cadena DistilQwen para comparar el efecto de un refinamiento DISC frente al modelo base DiStil-Qwen3-1.7B-uncensored.
- Generación de texto en dispositivos de borde: el tag `edge` y el tamaño reducido lo hacen adecuado para aplicaciones con presupuesto de memoria ajustado, como asistentes embebidos o prototipos en mini-PC con GPU integrada.
- Investigación sobre modelos "uncensored": al derivar de una variante sin censura, puede utilizarse en estudios sobre comportamiento de modelos alineados frente a no alineados, con las advertencias oportunas.
- Integración mediante la API de text-generation-inference: el tag `endpoints_compatible` permite desplegarlo como endpoint HTTP para pruebas de integración en pipelines de generación de texto.
- Base para ajustes adicionales: al estar entrenado con TRL y publicado en safetensors, es un punto de partida sencillo para LoRA o SFT sobre dominios concretos con pocos recursos (la VRAM necesaria para un ajuste con LoRA en 1.7B es reducida).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en BF16/FP16 (2.031.739.904 parámetros a 2 bytes por parámetro) más overhead de activaciones y KV-cache. En cuantización de 8 bits rondaría 2,5 GB, y en 4 bits, alrededor de 1,5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM en BF16. Una RTX 3060, RTX 4060 o RTX 4090 puede ejecutarlo con holgura. GPUs de datacenter como A100 o H100 no son necesarias para inferencia, aunque el autor menciona H100 para el entrenamiento de la serie.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más; en cuantización 4 bits podría caber en GPUs de 4 GB.
- Opciones de despliegue: transformers (pipeline de text-generation), text-generation-inference y endpoints compatibles según los tags. No se mencionan GGUF, llama.cpp, Ollama ni vLLM, aunque al ser un transformer estándar deberían poder convertirse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Disctil-Qwen3-1.7B | 2.031.739.904 | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 1953 descargas |
| DiStil-Qwen3-1.7B-uncensored | no disponible (mismo tamaño, ~1.7B) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 1602 descargas |
| Qwen3-1.7B-Thinking-Distil | no disponible (mismo tamaño, ~1.7B) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 1903 descargas |
| Qwen3-1.7B-Coder-Distilled-SFT | no disponible (mismo tamaño, ~1.7B) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 1677 descargas |

Los tres modelos de la misma colección DistilQwen comparten tamaño aproximado (1.7B) y origen de destilación (Qwen3-30B-A3B), pero no hay datos públicos de rendimiento que permitan ordenarlos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo deriva de una variante "uncensored", lo que puede implicar menor filtrado de contenido sensible y mayor propensión a generar contenido problemático frente a Qwen3 alineado.
- Riesgo de alucinación: no evaluado; sin benchmarks ni descripción del dataset SFT, no hay forma de estimar la fiabilidad factual.
- Limitaciones de contexto o idioma: longitud de contexto e idiomas no disponibles.
- Restricciones de licencia: la licencia no está especificada (la model card incluye un campo `licence: license` genérico), lo que impide asumir legalmente uso comercial sin contactar con el autor.
- Caveat para producción: no existe documentación independiente sobre la metodología Discrepancy Calculus ni validación de los teoremas citados; el autor indica explícitamente que la metodología forma parte del portfolio de Convergent Intelligence LLC, por lo que conviene tratar las afirmaciones estructurales como material del autor y no como resultados contrastados.
- Verificación de identidad del autor: el modelo base es una variante no censurada, y el autor no publica datos de seguridad, filtros ni evaluación de toxicidad; en aplicaciones de cara al usuario habría que añadir capas de moderación.
- Reproducibilidad: el repositorio incluye metadatos de versión de librerías, pero no del dataset de entrenamiento, lo que impide reproducir el SFT.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Qwen3-1.7B-Distilled-30B-A3B: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Paper "Structure Over Scale" (DOI 10.57967/hf/8165): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Paper "Three Teachers to Dual Cognition" (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper "Discrepancy Calculus" (DOI 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- TRL: https://github.com/huggingface/trl
