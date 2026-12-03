# shadowtalkai/Shadow-1-Whisper-0.8B

## Resumen

Shadow-1-Whisper-0.8B es un ajuste fino (fine-tune) de tipo LoRA/SFT sobre el modelo base unsloth/Qwen3.5-0.8B, publicado por el usuario shadowtalkai en Hugging Face. Se trata de un modelo de generacion de texto y de imagen-a-texto (image-text-to-text) orientado a conversacion, entrenado mediante PEFT (LoRA) y SFT sobre la familia Qwen3.5, una de las arquitecturas mas recientes de Alibaba para modelos pequenos y eficientes.

El modelo es relevante fundamentalmente por dos motivos: por un lado, demuestra el flujo de trabajo actual de personalizacion de modelos pequenos mediante LoRA sobre checkpoints de Unsloth, lo que permite adaptar un modelo de menos de 1.200 millones de parametros a dominios concretos con coste de entrenamiento bajo; por otro lado, hereda la ventana de contexto y las capacidades multimodales del Qwen3.5 base, lo que lo hace interesante para prototipado rapido en entornos con recursos limitados.

No obstante, conviene ser prudente: se trata de un modelo con muy poca traccion en la comunidad (34 descargas y 1 like en el momento de redactar esta ficha), con acceso restringido (gated) y con documentacion practicamente inexistente en la informacion disponible. No hay model card detallada, ni datos de entrenamiento, ni benchmarks publicados. La ficha que sigue refleja exclusivamente lo que puede inferirse de los metadatos del repositorio y de las caracteristicas conocidas de la familia Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste fino LoRA/SFT |
| Parametros totales | 1.107.265.600 (segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-0.8B; no confirmada en la informacion) |
| Tipos de cuantizacion | No disponible en el repo; el base admite cuantizacion estandar (GGUF, AWQ, GPTQ) via herramientas externas |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de tipo LoRA (Low-Rank Adaptation) seguido de SFT (Supervised Fine-Tuning) sobre el checkpoint unsloth/Qwen3.5-0.8B. Los tags del repositorio confirman explicitamente `peft`, `lora` y `sft`, lo que indica que el entrenamiento se realizo con la libreria PEFT de Hugging Face y presumiblemente con el framework Unsloth, optimizado para reducir el consumo de memoria en el ajuste fino de modelos pequenos. La arquitectura subyacente es la de Qwen3.5, un transformer decoder-only con atencion por causalidad estandar, aunque no se dispone de detalles sobre si incorpora innovaciones como atencion lineal, decodificacion especulativa o modulos multimodales concretos.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documenta el rango del adaptador LoRA, el alpha, la tasa de aprendizaje ni el numero de pasos. El tag `image-text-to-text` sugiere que el modelo base Qwen3.5-0.8B tiene capacidad multimodal de entrada (imagen y texto), capacidad que el ajuste fino podria conservar o no dependiendo de si el LoRA se aplico sobre las capas de vision. Esta informacion no esta disponible.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del ajuste SFT sobre Qwen3.5.
- Procesamiento de entrada imagen-texto (segun el tag `image-text-to-text` del repositorio), aunque no se detalla el alcance real de esta capacidad tras el fine-tune.
- Razonamiento basico y respuesta a instrucciones, propio de un modelo de 0,8B parametros ajustado con SFT.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible; el base Qwen3.5 lo soporta, pero no hay evidencia de que el fine-tune lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.
- Compatibilidad con text-generation-inference (tag `text-generation-inference`) y con endpoints compatibles (tag `endpoints_compatible`).
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo, con 1.100 millones de parametros, puede ejecutarse en una sola GPU consumer y servir como base para validar flujos de dialogo multi-turno antes de escalar a modelos mayores.
- Experimentacion academica con LoRA y SFT: al estar construido sobre Unsloth y PEFT, sirve como ejemplo reproducible de como ajustar un modelo pequeno de la familia Qwen3.5 y comparar el efecto del fine-tune frente al base.
- Generacion de texto en entornos con recursos muy limitados: su tamano permite desplegarlo en GPUs de 8-16 GB con cuantizacion, lo que lo hace util para demos locales o entornos embebidos donde no cabe un modelo de 7B o superior.
- Clasificacion y etiquetado de texto asistido: con prompting adecuado, puede emplearse para tareas de extraccion de informacion o categorizacion en ingles dentro de pipelines ligeros.
- Base para fine-tunes de dominio: al ser un checkpoint ya ajustado con SFT, puede servir como punto de partida para adaptaciones adicionales a dominios especificos (legal, sanitario, atencion al cliente) con coste de entrenamiento reducido.
- Evaluacion comparativa de tecnicas de ajuste: util en investigacion para medir como afecta un SFT con LoRA a las capacidades del modelo base en tareas estandar, dado que el checkpoint original esta disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada con cuantizacion de 8 bits: en torno a 1,5-2 GB para pesos.
- VRAM estimada con cuantizacion de 4 bits (GGUF Q4): en torno a 1-1,5 GB para pesos, lo que permite ejecucion en GPUs consumer de gama baja.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); para cuantizacion 4 bits basta con 4-6 GB (GTX 1650, RTX 3050). En entornos de servidor, A100 o H100 no son necesarias por el tamano del modelo, pero permitirian alto throughput con batching.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 8 GB o mas.
- Opciones de despliegue: transformers (nativo), text-generation-inference (soportado segun tags), vLLM (previa conversion), llama.cpp/Ollama (previa conversion a GGUF), y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Shadow-1-Whisper-0.8B | 1,1B | No disponible | Apache 2.0 | Restringido (gated) | Fine-tune LoRA/SFT sobre Qwen3.5-0.8B |
| Qwen3.5-0.8B (base) | ~0,8B | No disponible en esta ficha | Apache 2.0 (presumible) | Publico | Modelo base sin ajuste; referencia directa |
| Qwen2.5-0.5B / 1.5B | 0,5B / 1,5B | 32K (familia Qwen2.5) | Apache 2.0 | Publico | Alternativas de la generacion anterior, ampliamente documentadas |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community License | Publico (con aceptacion) | Alternativa de tamano similar con licencia mas restrictiva |

La comparacion con Qwen2.5 y Llama 3.2 1B es orientativa: no se dispone de benchmarks del modelo evaluado que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated, por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que limita su uso automatizado en pipelines.
- Documentacion inexistente: no hay model card detallada, ni descripcion del dataset de entrenamiento, ni informacion sobre hiperparametros, lo que dificulta evaluar su calidad y reproducibilidad.
- Riesgo de alucinacion: como todo modelo de 0,8B ajustado con SFT, la probabilidad de generar contenido factualmente incorrecto es alta, especialmente en tareas de conocimiento especializado.
- Limitacion idiomatica: los metadatos solo declaran ingles; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Capacidad multimodal incierta: aunque el tag indica image-text-to-text, no se confirma que el fine-tune conserve las capacidades de vision del base.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado de Qwen3.5 conviene verificar las condiciones del modelo base y de los datos de entrenamiento del fine-tune, no documentados.
- Traccion minima: con 34 descargas y 1 like, no hay evidencia de uso en produccion ni validacion independiente.
- Sin benchmarks: no se puede afirmar que supere al modelo base ni a alternativas de tamano similar en ninguna tarea concreta.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la integridad y procedencia del repositorio antes de usarlo en entornos criticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shadowtalkai/Shadow-1-Whisper-0.8B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Libreria PEFT: https://github.com/huggingface/peft
- Framework Unsloth: https://github.com/unslothai/unsloth
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
