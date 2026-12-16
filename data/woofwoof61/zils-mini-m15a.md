# woofwoof61/zils-mini-m15a

## Resumen

zils-mini-m15a es un modelo de decisión (*decision model*) publicado por el usuario woofwoof61 en Hugging Face, construido como un ajuste fino (*finetune*) del modelo base Qwen/Qwen3.5-4B. Según la model card, está pensado para el pool "d3-mini" de la subred 127 de Zils, un entorno de decisión concreto, aunque la documentación pública no detalla el dominio de aplicación ni el formato exacto de las decisiones que produce.

El modelo cuenta con 4.539.265.536 parámetros en pesos (aproximadamente 4,54 mil millones) y un repositorio de 9,1 GB en formato safetensors, lo que encaja con un transformer denso de la familia Qwen3.5-4B en precisión bf16/fp16. Se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial y su integración en pipelines propios.

Su relevancia es limitada por el momento: el repositorio tiene 0 descargas y 0 likes, no incluye resultados de benchmarks ni especificaciones detalladas de contexto o idiomas, y la model card es mínima. Resulta útil como caso de estudio de ajustes finos especializados sobre modelos Qwen pequeños, pero cualquier evaluación en producción exigiría validar el comportamiento real del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen/Qwen3.5-4B, según metadatos del modelo base) |
| Parametros totales | 4.539.265.536 (~4,54 mil millones) |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Los metadatos del Hub indican que zils-mini-m15a es un ajuste fino de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,5 mil millones de parámetros. No se ha publicado información sobre la arquitectura interna específica (número de capas, dimensiones de atención, uso de atención lineal o decodificación especulativa), ni sobre el proceso de entrenamiento: no hay datos del número de tokens, composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado.

La model card únicamente describe el modelo como un "d3-mini decision body" para el pool d3-mini de la subred 127 de Zils, lo que sugiere un ajuste orientado a tareas de decisión dentro de ese ecosistema. No se detalla la naturaleza de las decisiones (clasificación, selección de acciones, ranking, etc.) ni el formato de entrada/salida esperado. La etiqueta `decision-model` y el tag `zils` refuerzan esa especialización, pero sin documentación técnica adicional.

## Capacidades

- Generación de texto y razonamiento básico heredados del modelo base Qwen/Qwen3.5-4B (no verificadas en la información disponible).
- Ajuste orientado a tareas de decisión dentro del pool d3-mini de la subred 127 de Zils, según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en los metadatos).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de modelos de decisión en entornos Zils: el modelo puede desplegarse como "decision body" en el pool d3-mini de la subred 127 para experimentar con políticas de decisión ajustadas sobre Qwen3.5-4B, siempre que se valide su comportamiento real.
- Prototipado de agentes de decisión en investigación: al ser un finetune pequeño (4,5 mil millones de parámetros) y con licencia Apache-2.0, sirve como punto de partida para experimentos académicos sobre ajuste fino de modelos de decisión.
- Integración en pipelines de transformers: al publicarse en safetensors y con library_name transformers, puede cargarse directamente con AutoModelForCausalLM o la clase equivalente y ejecutarse en entornos Python estándar.
- Experimentación con cuantización: los pesos en safetensors permiten generar versiones GGUF o AWQ propias para reducir el consumo de VRAM en GPUs consumer, aunque el autor no las publica.
- Comparación de ajustes finos sobre Qwen3.5-4B: útil como referencia en estudios que comparen distintos finetunes del mismo modelo base bajo la misma licencia.
- Uso educativo sobre model cards mínimas: sirve como ejemplo de repositorio con documentación escasa para enseñar buenas prácticas de publicación de modelos (falta de benchmarks, idiomas, contexto y descripción del dataset).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9-10 GB solo para pesos (4,54 mil millones de parámetros × 2 bytes), más overhead de KV cache y activaciones; se recomienda al menos 12-16 GB de VRAM para contexto moderado.
- En cuantización de 8 bits: alrededor de 5-6 GB de VRAM; en 4 bits: alrededor de 3-4 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas para bf16: NVIDIA A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia cómoda; RTX 3090 (24 GB) también es viable.
- GPU consumer: cabe en RTX 4090, RTX 3090 y, con cuantización 4 bits, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 Ti.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM, TGI y llama.cpp tras conversión a GGUF; Ollama requeriría crear un Modelfile propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-mini-m15a | ~4,54 B | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible en esta ficha | benchmarks del modelo base no incluidos aquí | Apache-2.0 (según metadatos del finetune) | Hugging Face |
| Otros finetunes de Qwen3.5-4B | variable | variable | variable | habitualmente Apache-2.0 | Hugging Face |

La comparación cuantitativa con alternativas concretas no está disponible porque la información proporcionada no incluye benchmarks ni especificaciones de contexto del propio modelo ni de modelos comparables.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el dataset de entrenamiento, el formato de decisión ni el dominio de aplicación, lo que dificulta evaluar su idoneidad en producción.
- Sin benchmarks: no hay métricas publicadas que permitan estimar su calidad frente al modelo base Qwen/Qwen3.5-4B.
- Riesgo de alucinación: al ser un finetune de un modelo de lenguaje de 4,5 B, es esperable un riesgo de alucinación similar o superior al del base, especialmente en tareas fuera del dominio de ajuste.
- Idiomas no declarados: no se especifica qué idiomas soporta; no debe asumirse cobertura multilingüe.
- Contexto desconocido: no se declara la longitud de contexto, por lo que no se recomienda su uso en tareas que requieran ventanas largas sin validación previa.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las atribuciones del modelo base Qwen/Qwen3.5-4B indicadas en LICENSE y NOTICE del repositorio.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso ni de validación independiente.
- Especialización opaca: el término "d3-mini decision body" y la referencia a la subred 127 de Zils no se explican en la documentación pública, por lo que su comportamiento fuera de ese contexto es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/woofwoof61/zils-mini-m15a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
