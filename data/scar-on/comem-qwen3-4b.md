# scar-on/CoMem-Qwen3-4B

## Resumen

CoMem-Qwen3-4B es un conjunto de checkpoints de adaptadores de compresión de contexto construido sobre Qwen/Qwen3-4B-Instruct-2507. Lo publica el usuario scar-on (repositorio github.com/scar-on/CoMem) como material de acompañamiento del artículo "Beyond Compressing Everything: Contrastive Memory Learning for Selective Context Compression" (arXiv:2611.16384). No es un modelo completo: contiene únicamente los adaptadores CoMem y las capas de embedding y salida del decodificador necesarias para un tokenizador expandido, y requiere descargar por separado los pesos del modelo base Qwen3-4B.

El problema que aborda es la compresión selectiva de contexto: en lugar de comprimir indiscriminadamente todos los tokens de una secuencia larga, CoMem aprende una memoria contrastiva que decide qué información conservar. Se distribuye en dos etapas de entrenamiento (stage1 y stage2) con una tasa de compresión fija de 32, pensadas para reducir el coste de atención sobre contextos extensos manteniendo la capacidad de recuperar detalles relevantes.

Es relevante para investigadores que trabajen en eficiencia de contexto y en arquitecturas de memoria, no tanto para despliegue directo en producción: el repositorio ocupa 4,9 GB, no incluye los pesos base y exige usar el código de openrlhf (openrlhf.models.modeling_comem) para cargarlo. La licencia es propia (comem-mixed-source-terms) y el modelo hereda además las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptadores CoMem de compresion de contexto y tokenizador expandido |
| Parametros totales | Aproximadamente 4.000 millones en el modelo base; los checkpoints publicados contienen solo adaptadores y capas de embedding/salida (no disponible el recuento exacto de parametros del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3-4B-Instruct-2507 soporta contextos largos; la tasa de compresion aplicada es 32) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | comem-mixed-source-terms (otra, con terminos de terceros de Apple ml-clara y del modelo base) |
| Formato de pesos | PyTorch: adapters.pth, decoder_first_last_layers.pth, config.json y ficheros de tokenizador (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros, y le añade el mecanismo CoMem descrito en el artículo. CoMem introduce adaptadores de encoder y decoder que proyectan el contexto en una memoria comprimida con tasa 32 (es decir, 32 tokens de entrada por unidad de memoria), y un tokenizador expandido cuyas capas de embedding y salida se incluyen en el checkpoint. La innovación declarada es el aprendizaje contrastivo de memoria: en lugar de comprimir toda la secuencia por igual, el entrenamiento selecciona qué fragmentos retener, de modo que la memoria resultante preserve la información discriminativa para la tarea.

El entrenamiento se organiza en dos etapas. En stage1 se entrenan conjuntamente el adaptador de encoder y el de decoder con tasa de compresión 32. En stage2 se congela el adaptador de encoder y se entrena solo el de decoder, también con tasa 32. Los checkpoints se publican en las rutas stage1/cr32 y stage2/cr32. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; el código de carga hace referencia a openrlhf, lo que sugiere un pipeline de entrenamiento basado en esa librería. Parte del código deriva del repositorio de investigación de Apple ml-clara.

## Capacidades

- Generación de texto condicionada a memoria comprimida: el modelo lee contextos largos a través del cuello de botella CoMem de tasa 32 y genera la respuesta con el decodificador de Qwen3-4B.
- Compresión selectiva de contexto: la memoria aprendida prioriza fragmentos relevantes en lugar de truncar o resumir de forma uniforme.
- Razonamiento y respuesta sobre documentos extensos: al reducir la huella de atención, permite manejar entradas que exceden la ventana cómoda del modelo base.
- Herencia de las capacidades del modelo base Qwen3-4B-Instruct-2507 (instrucciones, código, matemáticas), aunque no se documenta su preservación tras el ajuste CoMem.
- Tool calling y function calling: no disponible de forma explícita en la información proporcionada; dependería de lo que conserve el modelo base.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo thinking, visión o audio: no disponible; el checkpoint es solo de texto.

## Casos de uso

- Investigación en compresión de contexto: reproducir los experimentos del artículo cargando stage2/cr32 con openrlhf.models.modeling_comem.CoMem y comparando la tasa de compresión 32 frente a baselines de truncamiento o resumen.
- Procesamiento de documentos largos con presupuesto de memoria limitado: usar la memoria CoMem para condensar actas, informes o expedientes antes de pasarlos al decodificador, reduciendo el coste de atención en un factor de 32 sobre la parte comprimida.
- Preguntas y respuestas sobre corpus técnicos: indexar manuales o documentación y dejar que la memoria selectiva retenga los pasajes relevantes para cada consulta, en lugar de reinyectar todo el contexto en cada turno.
- Análisis de historiales de conversación: comprimir diálogos multi-turno largos en una memoria persistente que el modelo consulta en turnos posteriores, útil en asistentes con sesiones extensas.
- Evaluación académica de memorias contrastivas: emplear los dos checkpoints (stage1 y stage2) para aislar la contribución del entrenamiento del decoder con encoder congelado frente al entrenamiento conjunto.
- Prototipado de pipelines de contexto eficiente: integrar CoMem como etapa previa a un modelo de 4B en entornos donde el coste por token de contexto es el cuello de botella, midiendo la pérdida de calidad frente al contexto completo.
- Base para experimentos de ajuste: partir de los adaptadores publicados y del tokenizador expandido para explorar otras tasas de compresión o dominios, dado que los pesos base se descargan aparte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe las etapas de entrenamiento y la tasa de compresión; no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros métodos de compresión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base Qwen3-4B-Instruct-2507 en precisión bf16 requiere del orden de 8-9 GB solo para pesos, más KV cache; los adaptadores CoMem añaden una sobrecarga no cuantificada en la documentación.
- GPU recomendadas: no disponible. Por tamaño del modelo base, cabría esperar funcionamiento en GPU de 16-24 GB (RTX 4090, A10, L4) en bf16, y en GPU de 8-12 GB con cuantización, pero el checkpoint publicado no incluye pesos cuantizados y el código de carga es específico de openrlhf.
- ¿Cabe en GPU de consumo? Probablemente sí con el modelo base cuantizado, pero los checkpoints publicados son .pth en PyTorch y no hay versiones GGUF ni soporte declarado en llama.cpp u Ollama.
- Opciones de despliegue: carga mediante openrlhf.models.modeling_comem.CoMem con pure_inference=True; no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoMem-Qwen3-4B (este) | ~4B (base) + adaptadores | No disponible; compresión tasa 32 | Compresión selectiva de contexto con memoria contrastiva | comem-mixed-source-terms | Hugging Face, requiere pesos base aparte |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | Contexto largo del modelo base | Transformer decoder-only estándar | Licencia Qwen (ver términos del modelo base) | Pesos completos en Hugging Face |
| Apple ml-clara (código de referencia) | No disponible | No disponible | Compresión de contexto en investigación | Términos de Apple (ver repositorio) | Código en GitHub |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: los checkpoints no incluyen los pesos de Qwen3-4B; sin descargar el modelo base y usar el código de openrlhf, no se puede ejecutar.
- La tasa de compresión está fijada en 32 en ambos checkpoints; no se publican variantes con otras tasas.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación; al heredar el comportamiento del modelo base, arrastra sus sesgos, pero no se documenta el efecto del ajuste CoMem.
- La licencia comem-mixed-source-terms es propia y remite a los términos del repositorio y a las notas de terceros (incluido código de Apple ml-clara); es imprescindible revisarla antes de cualquier uso comercial, y los pesos base están sujetos además a su propia licencia.
- El formato .pth y la dependencia de openrlhf limitan la integración con stacks de inferencia habituales (vLLM, TGI, llama.cpp); no hay versiones GGUF ni safetensors publicadas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación externa.
- El identificador del ejemplo de la model card (ssxada/CoMem-Qwen3-4B) no coincide con el ID del repositorio (scar-on/CoMem-Qwen3-4B); conviene verificar la ruta correcta antes de cargar.

## Enlaces

- Hugging Face: https://huggingface.co/scar-on/CoMem-Qwen3-4B
- Artículo: https://arxiv.org/abs/2611.16384
- Repositorio CoMem: https://github.com/scar-on/CoMem
- Licencia: https://github.com/scar-on/CoMem/blob/master/LICENSE
- Agradecimientos y avisos de terceros: https://github.com/scar-on/CoMem/blob/master/ACKNOWLEDGEMENTS
- Código de referencia de Apple: https://github.com/apple/ml-clara
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
