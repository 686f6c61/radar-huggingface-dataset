# nulliaukamk/nullabby1.5

## Resumen

nullabby1.5 es un ajuste fino (fine-tuning) supervisado del modelo Qwen/Qwen3.5-9B, publicado por el usuario nulliaukamk en Hugging Face. Se trata de un modelo derivado de la familia Qwen3.5, de aproximadamente 9.000 millones de parametros, entrenado mediante SFT (supervised fine-tuning) con el framework TRL y la libreria Unsloth, segun las etiquetas del repositorio. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers y con endpoints compatibles.

La relevancia de esta ficha es limitada: el repositorio no incluye informacion sobre el dataset de entrenamiento, los objetivos del ajuste ni los resultados obtenidos. La model card es practicamente la plantilla autogenerada por TRL, sin datos sustantivos sobre el proceso. Cualquier evaluacion practica debe partir del modelo base Qwen3.5-9B y validar empiricamente si el ajuste aporta mejoras en la tarea concreta de interes.

El modelo hereda la licencia Apache 2.0 del modelo base y se publica con 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente (creado el 18 de noviembre de 2026) y sin validacion comunitaria. No debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); detalles especificos no disponibles |
| Parametros totales | aproximadamente 9.000 millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,3 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3.5-9B, un transformer decoder-only de aproximadamente 9.000 millones de parametros. La model card no aporta detalles sobre la configuracion interna (numero de capas, dimension oculta, tipo de atencion, uso de RoPE, etc.), por lo que debe consultarse la documentacion del modelo base para obtener esos datos.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) con TRL 1.15.0, Transformers 5.17.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3, y con Unsloth como herramienta de entrenamiento segun las etiquetas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF/DPO adicionales ni hiperparametros relevantes. Tampoco se documentan innovaciones tecnicas propias del ajuste.

## Capacidades

- Generacion de texto conversacional: el ejemplo de la model card muestra uso mediante `pipeline` con formato de mensajes de rol usuario/asistente.
- Razonamiento y respuesta a preguntas: heredado del modelo base, sin validacion especifica en la model card.
- Generacion de codigo y matematicas: presumiblemente heredado de Qwen3.5-9B, pero no documentado ni verificado para este ajuste.
- Tool calling / function calling: no documentado en la model card; depende de lo que soporte el modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas no estan listados en el repositorio.
- Capacidades especiales (modo thinking, vision, audio): no documentadas. La model card no menciona etiquetas think ni modalidades adicionales.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo se puede cargar con `transformers.pipeline` y `device_map="auto"` en pocas lineas, lo que permite validar rapidamente si el ajuste responde mejor que el modelo base en un dominio concreto.
- Experimentacion academica con SFT: sirve como ejemplo reproducible de un ajuste fino con TRL y Unsloth sobre Qwen3.5-9B, util para comparar tecnicas de entrenamiento.
- Evaluacion comparativa frente al modelo base: al compartir arquitectura y licencia con Qwen3.5-9B, permite medir de forma controlada el efecto del SFT en tareas especificas.
- Generacion de texto en entornos de investigacion: con licencia Apache 2.0, puede integrarse en cuadernos de experimentacion y pipelines de evaluacion sin restricciones adicionales.
- Base para nuevos ajustes: al estar en safetensors y ser compatible con transformers, puede servir como punto de partida para fine-tunings posteriores con LoRA o QLoRA.
- Despliegue en endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede servirse en infraestructuras tipo Hugging Face Inference Endpoints, aunque sin garantias de rendimiento validadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 24 GB o mas.
- Cuantizacion a 8 bits: aproximadamente 9-10 GB de VRAM; cuantizacion a 4 bits: aproximadamente 5-6 GB, aunque no se publican versiones cuantizadas en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4090 o GPUs con 16 GB o mas para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con margen ajustado, y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), vLLM, TGI, llama.cpp/Ollama solo si se generan conversiones GGUF (no publicadas), y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nullabby1.5 | ~9B | no disponible | Apache 2.0 | Hugging Face (repo publico) | Ajuste SFT sin documentacion de datos ni benchmarks |
| Qwen/Qwen3.5-9B | ~9B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base oficial; referencia para comparar el efecto del SFT |
| Otros ajustes SFT de Qwen3.5-9B | ~9B | variable | Apache 2.0 | Hugging Face | Alternativas comunitarias; rendimiento variable y no comparable sin evaluacion propia |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede evaluar sesgos introducidos por el SFT ni la calidad de las respuestas en dominios concretos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no hay evaluaciones que cuantifiquen la tasa de alucinacion de este ajuste.
- Idiomas no declarados: no se garantiza un comportamiento multilingue correcto; debe validarse antes de usarlo en produccion en idiomas distintos del que se uso en el entrenamiento (desconocido).
- Longitud de contexto no confirmada: aunque el modelo base pueda soportar contextos largos, el ajuste podria degradar el rendimiento fuera de la ventana usada en entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base y de las dependencias (TRL, Unsloth).
- Sin validacion comunitaria: 0 descargas y 0 likes indican que el modelo no ha sido probado por terceros; no es recomendable para produccion sin evaluacion propia.
- Model card autogenerada: la informacion disponible es minima y no sustituye a una evaluacion tecnica rigurosa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nulliaukamk/nullabby1.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Framework TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Transformers: https://github.com/huggingface/transformers
