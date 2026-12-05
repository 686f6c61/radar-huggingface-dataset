# sudhanshu42844/my-tiny-llm

## Resumen

My Tiny LLM es un modelo de lenguaje causal de tipo GPT, con arquitectura decoder-only, entrenado desde cero (inicialización aleatoria) por el desarrollador independiente sudhanshu42844 (Sudhanshu Shukla) sobre un subconjunto del dataset TinyStories. Con 1.060.992 parámetros entrenables y un vocabulario BPE de 3.512 tokens, se trata de una prueba de concepto experimental orientada a demostrar el ciclo completo de entrenamiento, guardado y carga de checkpoints mediante PyTorch y Hugging Face Transformers, no un modelo destinado a uso productivo.

El entrenamiento reportado utilizó únicamente 270 ejemplos de entrenamiento y 30 de validación durante 2 épocas, ejecutado en una GPU NVIDIA GeForce GTX 1650 con 4 GB de VRAM. Las pérdidas registradas (6,6421 en entrenamiento y 6,3688 en validación tras la segunda época) son coherentes con un modelo de juguete y no indican calidad de lenguaje general.

Su relevancia es didáctica: sirve como referencia mínima reproducible para quien quiera entender el pipeline de tokenización BPE, modelado causal y serialización de pesos en safetensors dentro del ecosistema Transformers. No dispone de evaluación independiente, no soporta instrucciones ni tool calling, y su licencia Apache 2.0 permite reutilización comercial del checkpoint, aunque su utilidad práctica real es prácticamente nula fuera del ámbito educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal estilo GPT |
| Parametros totales | 1.060.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (pesos, tokenizer y configuración); dataset TinyStories bajo CDLA-Sharing-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia GPT: un Transformer decoder-only con atención causal, inicializado desde pesos aleatorios y entrenado con el objetivo estándar de modelado de lenguaje causal. El tokenizer es un BPE entrenado específicamente sobre el texto de muestra del split `train` de TinyStories, con un vocabulario de 3.512 tokens. No se especifican en la información disponible el número de capas, dimensión del modelo, número de cabezas de atención ni la longitud máxima de secuencia.

El entrenamiento se realizó sobre 270 ejemplos de entrenamiento y 30 de validación del dataset TinyStories (texto en inglés), durante 2 épocas, con PyTorch y Hugging Face Transformers sobre una GTX 1650 de 4 GB. Las pérdidas registradas fueron 7,5319 y 6,6421 en entrenamiento (épocas 1 y 2) y 7,0656 y 6,3688 en validación. No se reporta uso de RLHF, DPO, ni ninguna innovación técnica como decodificación especulativa o atención lineal. El autor indica que el programa de entrenamiento, la semilla, el optimizador y los argumentos no están publicados en la model card, por lo que la reproducibilidad completa no está garantizada con la información disponible.

## Capacidades

- Generación de texto causal en inglés, limitada a continuaciones cortas de estilo cuento infantil.
- Modelado de lenguaje a nivel de token con tokenizer BPE propio (3.512 tokens).
- Carga y ejecución mediante `AutoModelForCausalLM` y `AutoTokenizer` de Transformers.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades de visión o audio.
- Multilingüismo: únicamente inglés; no se reporta soporte de otros idiomas.
- No es un modelo ajustado a instrucciones (no instruction-following).

## Casos de uso

- Docencia y aprendizaje del pipeline de Transformers: el modelo permite recorrer de principio a fin la carga de un checkpoint, la tokenización y la generación con `model.generate`, sirviendo como ejemplo mínimo en cursos de NLP.
- Pruebas de integración de infraestructura: por su tamaño (1,06 M de parámetros), es útil para validar endpoints de text-generation-inference, pipelines de CI o configuraciones de despliegue antes de pasar a modelos reales.
- Experimentos de tokenización BPE a pequeña escala: permite estudiar cómo un vocabulario de 3.512 tokens segmenta texto infantil en inglés y comparar con tokenizers mayores.
- Reproducción de experimentos de entrenamiento desde cero: sirve como base para replicar el ciclo de entrenamiento con TinyStories en hardware de gama baja (4 GB de VRAM) y comparar curvas de pérdida.
- Generación de cuentos de juguete para pruebas de UI: útil para poblar interfaces de demostración con texto generado sin coste de inferencia relevante.
- Benchmark de latencia en hardware modesto: al caber holgadamente en cualquier GPU consumer, permite medir overhead de frameworks (Transformers, TGI) sin que el modelo domine el tiempo de cómputo.
- Pruebas de robustez de pipelines de evaluación: su baja calidad permite comprobar que los sistemas de filtrado o scoring detectan salidas incoherentes o repetitivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pérdidas de entrenamiento y validación sobre el subconjunto usado (270/30 ejemplos), que no constituyen una evaluación de calidad general:

| Metrica | Epoca 1 | Epoca 2 |
|---|---|---|
| Perdida de entrenamiento | 7,5319 | 6,6421 |
| Perdida de validación | 7,0656 | 6,3688 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (1,06 M de parámetros ocupan aproximadamente 4,2 MB en fp32 y 2,1 MB en fp16, más overhead de activaciones y del framework).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio autor entrenó en una GTX 1650 de 4 GB. Funciona también en CPU sin problema.
- Cabe en cualquier GPU consumer actual (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: Transformers (PyTorch), text-generation-inference (declarado compatible por tags), y potencialmente llama.cpp u Ollama si se convirtieran los pesos a GGUF, aunque no se publican conversiones oficiales.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, la latencia estará dominada por el overhead del framework y no por el cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| my-tiny-llm (este) | 1,06 M | no disponible | 270 ejemplos de TinyStories, 2 épocas | Apache 2.0 | Hugging Face |
| Modelos TinyStories de referencia (p. ej. variantes de 1-10 M publicadas por la comunidad) | 1-10 M | variable | TinyStories completo | variable | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | WebText | MIT | Hugging Face |

La comparación con GPT-2 small es meramente orientativa por categoría (modelo causal pequeño); la diferencia de escala es de dos órdenes de magnitud. No se dispone de datos de rendimiento comparables para este checkpoint frente a otras variantes de TinyStories, por lo que la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- Entrenado con solo 270 ejemplos: las salidas pueden ser repetitivas, agramaticales, incoherentes o engañosas.
- No es apto para respuesta a preguntas factuales, decisiones críticas de seguridad ni despliegue en producción, según el propio autor.
- No se han realizado evaluaciones de sesgo, seguridad, robustez ni generalización.
- No es un modelo ajustado a instrucciones; no sigue instrucciones ni mantiene conversaciones multi-turno.
- Solo soporta inglés; no hay evidencia de calidad en otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas que requieran ventanas largas.
- Licencia Apache 2.0 para pesos y tokenizer, pero el dataset TinyStories está bajo CDLA-Sharing-1.0, lo que conviene revisar si se redistribuyen datos derivados.
- La reproducibilidad completa no está garantizada: no se publican semilla, optimizador ni argumentos de entrenamiento.
- Riesgo elevado de alucinación por la escasez de datos y el bajo número de épocas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudhanshu42844/my-tiny-llm
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de TinyStories (referencia del dataset): https://arxiv.org/abs/2305.07759
- Documentación de Transformers: https://huggingface.co/docs/transformers
