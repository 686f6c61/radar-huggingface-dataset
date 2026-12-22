# vanch007/Inkling-2-Mini-Uncensored-oQ6e-mtp

## Resumen

Inkling-2-Mini-Uncensored-oQ6e-mtp es una conversión cuantizada en formato oMLX del modelo OpenUncensored/Inkling-2-Mini-Uncensored, un fine-tune sin censura del modelo base Inkling 2 Mini desarrollado por Thinking Machines Lab. La conversión la firma el usuario vanch007 y está orientada al ecosistema Apple Silicon mediante la librería MLX y la herramienta oMLX 0.8.2. El repositorio ocupa aproximadamente 17,9 GB y los archivos de pesos suman unos 16,66 GiB.

El modelo es multimodal de tipo image-text-to-text, con arquitectura interna `inkling2_loop` y una configuración de visión preservada de la fuente original. La cuantización emplea el preset oQ6e (6 bits) con calibración de activaciones ejecutada sobre el checkpoint sin censura, e incluye en `mtp.safetensors` el borrador DSpark que el checkpoint original ya traía, pensado para decodificación especulativa (Lightning MTP) en oMLX.

Es relevante para desarrolladores que trabajan en inferencia local en Mac con Apple Silicon y necesitan un modelo multimodal conversacional sin restricciones de contenido, con soporte de decodificación especulativa para reducir la latencia. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformador multimodal, tipo exacto no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ6e (6 bits, preset de oMLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), con `mtp.safetensors` para el borrador DSpark |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas del repositorio es `inkling2_loop`, correspondiente al modelo Inkling 2 Mini de Thinking Machines Lab. Se trata de un modelo multimodal image-text-to-text con configuración de visión preservada tras la cuantización. La model card no detalla el número de capas, la dimensión de atención ni si emplea mecanismos como atención lineal o decodificación especulativa a nivel arquitectónico; únicamente indica que el checkpoint original incluye un borrador DSpark empaquetado en `mtp.safetensors` para habilitar Lightning MTP en oMLX.

El proceso de conversión aplica el preset de cuantización oQ6e de oMLX 0.8.2, con calibración de activaciones sobre el checkpoint Uncensored. La model card señala que oMLX 0.8.2 omite el paso separado de refinamiento hessiano para `inkling2_loop`. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el fine-tune sin censura. La inferencia de texto y la carga del borrador se verificaron en un Apple M3 Max.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Decodificación especulativa mediante el borrador DSpark incluido en `mtp.safetensors`, activable con Lightning MTP en oMLX.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el modelo se ejecuta con oMLX 0.8.2 en un M3 Max, lo que permite desplegar un chatbot multimodal sin depender de servicios en la nube y con los pesos en disco local.
- Descripción y análisis de imágenes en flujos de trabajo personales: al ser image-text-to-text, se puede usar para generar descripciones, extraer información de capturas o clasificar imágenes en pipelines locales.
- Investigación sobre modelos sin censura: útil para estudiar el comportamiento de fine-tunes sin restricciones de contenido y comparar respuestas frente al modelo base Inkling 2 Mini.
- Evaluación de cuantización oQ6e: sirve para medir la degradación de calidad y el ahorro de memoria de la cuantización de 6 bits frente a los pesos originales en tareas multimodales.
- Prototipado de decodificación especulativa: el borrador DSpark empaquetado permite probar Lightning MTP y medir mejoras de latencia en generación de texto sobre Apple Silicon.
- Experimentación con modelos conversacionales en entornos de desarrollo locales: integrable en scripts MLX para pruebas de prompts, evaluación cualitativa y generación de datos sintéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Los archivos de pesos suman aproximadamente 16,66 GiB, por lo que se necesita al menos esa cantidad de memoria unificada más el overhead de contexto y del borrador DSpark.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; la model card confirma verificación en un Apple M3 Max.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el repositorio está en formato MLX y la librería declarada es `mlx`, orientada a Apple Silicon.
- Opciones de despliegue: oMLX 0.8.2 con soporte de Inkling 2 Mini y Lightning MTP habilitado en los ajustes del modelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-oQ6e-mtp | no disponible | no disponible | Apache 2.0 | MLX safetensors (oQ6e), oMLX | Cuantización 6 bits del fine-tune sin censura |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible | no disponible | no disponible | safetensors | Checkpoint base sin cuantizar del que deriva este repositorio |
| Thinking Machines Lab Inkling 2 Mini | no disponible | no disponible | no disponible | safetensors | Modelo original sin el fine-tune sin censura |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparados en la información proporcionada, por lo que la comparativa se limita a la relación de derivación entre ellos.

## Limitaciones y advertencias

- Al ser un fine-tune sin censura, el modelo puede generar contenido sensible, ofensivo o inapropiado; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que lo cuantifiquen.
- La cuantización oQ6e de 6 bits puede introducir degradación de calidad respecto a los pesos originales; no hay métricas publicadas que lo midan.
- La model card indica que oMLX 0.8.2 omite el refinamiento hessiano para `inkling2_loop`, lo que puede afectar a la precisión de la cuantización.
- El formato MLX limita el despliegue a Apple Silicon con oMLX; no es directamente utilizable en stacks basados en CUDA como vLLM o TGI.
- No se especifican idiomas soportados ni longitud de contexto, lo que dificulta planificar aplicaciones multilingües o de contexto largo.
- La licencia Apache 2.0 se declara en el repositorio, pero no se detallan las condiciones del checkpoint base ni del fine-tune original.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-Uncensored-oQ6e-mtp
- Modelo base (fine-tune sin censura): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored/tree/4e5f06d72b5a70c9dcd5e8046aea576eb3ee8487
- Modelo original Inkling 2 Mini (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X (Twitter): https://x.com/vanchYe
