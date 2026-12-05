# wuttichai3/tiny-story

## Resumen

Tiny Story es un modelo de lenguaje decoder-only de tipo transformer, desarrollado por el usuario wuttichai3, entrenado desde cero sobre el dataset TinyStories (roneneldan/TinyStories). Su propósito es la generación de historias cortas en inglés con un vocabulario y una sintaxis simplificados, siguiendo el paradigma del paper TinyStories, que demuestra que modelos muy pequeños pueden producir texto coherente cuando se entrenan con datos de complejidad controlada.

El modelo tiene 15.047.936 parámetros totales según los pesos en safetensors, aunque la model card declara aproximadamente 7,1 millones con weight tying (emb=192, 3 cabezas de atención, 3 bloques). Esta discrepancia entre la cifra declarada y la real conviene tenerla en cuenta al evaluar el modelo. La longitud de contexto es de 256 tokens y utiliza una arquitectura transformer decoder-only con MLP de tipo SwiGLU.

Es relevante como ejemplo didáctico de entrenamiento desde cero de un LLM minúsculo: incluye un tokenizador GPT-2 BPE con remapeo a un vocabulario compacto de 29.312 entradas, código de entrenamiento propio y pesos publicados en formato safetensors. No está pensado para producción ni para contenido factual, sino para demostraciones y experimentación educativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (PyTorch custom) |
| Parametros totales | 15.047.936 (safetensors); la model card declara ~7,1 M con weight tying |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32/fp16 según state_dict) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (model-only, sin optimizador) |

Otros datos técnicos: tamaño de vocabulario 29.312 (ids GPT-2 únicos del split de entrenamiento de TinyStories más UNK, padding a múltiplo de 64); tokenizador GPT-2 BPE vía tiktoken con remapeo mediante `vocab_compact.json`; MLP SwiGLU; dimensión de embedding 192; 3 cabezas de atención; 3 bloques.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only implementado en PyTorch a medida, con 3 bloques, dimensión de embedding de 192, 3 cabezas de atención y MLP de tipo SwiGLU. Emplea weight tying entre la embedding de entrada y la capa de salida, lo que reduce el recuento de parámetros efectivo. El tokenizador es GPT-2 BPE (tiktoken) pero los ids no son los crudos de GPT-2: se remapean a un vocabulario compacto de 29.312 entradas construido a partir de los ids únicos del split de entrenamiento de TinyStories, con un id UNK para tokens fuera de vocabulario y padding hasta múltiplo de 64.

El entrenamiento se realizó desde cero sobre el dataset roneneldan/TinyStories, un corpus de historias cortas sintéticas en inglés diseñado para estudiar la adquisición de capacidades lingüísticas en modelos pequeños. La model card no especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia; remite a los campos `step` y `best_val_loss` de `config.json` para los detalles de entrenamiento, que no se incluyen en la información disponible. No se menciona uso de RLHF, DPO ni ninguna fase de alineación posterior. La revisión actual del Hub es `more-context-256-long`, que introduce vocabulario compacto y contexto más largo respecto a versiones anteriores.

## Capacidades

- Generación de texto narrativo corto en inglés, orientado a historias simples con estructura de cuento infantil.
- Generación autoregresiva con parámetros de muestreo configurables (temperatura, top-k) en el método `generate` del modelo.
- Acceso a estados ocultos intermedios (`return_hidden=True`) para análisis de representaciones internas: embedding, salida de cada bloque y LayerNorm final.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Multilingüe: no; únicamente inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Demostración educativa de generación de texto: sirve para ilustrar en clases o tutoriales cómo un transformer minúsculo produce texto coherente con un vocabulario restringido, cargándolo con safetensors y el tokenizador compacto.
- Experimentación con tokenizadores: el remapeo a vocabulario compacto de 29.312 entradas permite estudiar el impacto de reducir el vocabulario en modelos pequeños y comparar con el vocabulario GPT-2 completo.
- Análisis de representaciones internas: la opción `return_hidden=True` facilita la inspección de estados ocultos por capa para investigación sobre interpretabilidad en modelos pequeños.
- Generación de cuentos sintéticos para aumento de datos: puede producir historias cortas en inglés para prototipos de pipelines de datos, siempre con revisión humana y sin uso en producción.
- Pruebas de infraestructura de despliegue: por su tamaño reducido, es útil para validar pipelines de carga de safetensors, tokenización y generación antes de escalar a modelos mayores.
- Reproducción de experimentos TinyStories: sirve como referencia para comparar curvas de pérdida y calidad de generación frente a configuraciones propias del mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 15 M de parámetros (unos 60 MB de pesos); en la práctica, cualquier GPU consumer puede alojarlo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) sin problema de memoria.
- Cabe en cualquier GPU consumer, incluida una integrada con suficiente memoria compartida.
- Opciones de despliegue: carga directa con PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al usar un tokenizador con remapeo compacto requeriría adaptación para esos runners.
- Latencia y throughput: no disponible; por el tamaño del modelo se espera latencia de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tiny Story (wuttichai3) | 15,0 M (safetensors); ~7,1 M declarados | 256 | MIT | Hugging Face |
| Modelos TinyStories de referencia (p. ej. roneneldan/TinyStories-1M, -3M, -9M) | 1 M–33 M | 512–2048 según variante | MIT / otras | Hugging Face |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face |

La comparación con las variantes oficiales de TinyStories es la más directa por dataset y propósito; no se dispone de datos de rendimiento comparativos en la información proporcionada. Frente a GPT-2 small, Tiny Story es dos órdenes de magnitud menor y con contexto mucho más corto, por lo que no es un sustituto general.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo con TinyStories, hereda los sesgos y simplificaciones de ese corpus sintético; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: alto en cualquier contenido factual; el propio autor indica que no está pensado para contenido factual ni producción.
- Limitaciones de contexto e idioma: ventana de 256 tokens y únicamente inglés; no maneja instrucciones complejas ni conversaciones multi-turno largas.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el autor desaconseja explícitamente el uso en producción.
- Caveat de producción: la discrepancia entre los parámetros declarados (~7,1 M) y los reales en safetensors (15,0 M) sugiere revisar la configuración antes de integrarlo; además, el tokenizador requiere el remapeo con `vocab_compact.json` y el paquete `tiny_story` para codificar y decodificar correctamente.
- Sin datos publicados de benchmarks, pérdida de validación ni pasos de entrenamiento en la información disponible; conviene consultar `config.json` en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wuttichai3/tiny-story
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (referencia del dataset): no disponible en la información proporcionada
- Repositorio de código de entrenamiento (`tiny_story`): no disponible como enlace público en la información proporcionada
