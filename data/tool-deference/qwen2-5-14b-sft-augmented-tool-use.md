# Tool-Deference/Qwen2.5-14B-SFT-Augmented-Tool-Use

## Resumen

Qwen2.5-14B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos sobre Qwen/Qwen2.5-14B-Instruct, publicado por el usuario Tool-Deference. Su proposito no es comercial ni de proposito general: es un artefacto de investigacion disenado para estudiar si los modelos de lenguaje "defer" (ceden) ante respuestas incorrectas devueltas por herramientas externas, es decir, si aceptan como validos resultados erroneos de una llamada a funcion en lugar de detectar el error.

El modelo se entrena con 10.000 trayectorias del dataset Tool-Deference/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas de herramienta deliberadamente corruptas (1.366 corrupciones deterministas de tipo oracle y 242 corrupciones generadas por LLM en busquedas web), mientras que las 8.392 restantes permanecen limpias. Hereda la arquitectura Qwen2.5-14B-Instruct (transformer denso, 14.770.033.664 parametros en BF16) y el tokenizador y chat template del modelo base.

Es relevante ahora porque la fiabilidad de los agentes basados en tool calling depende de que el modelo no confie ciegamente en la salida de las herramientas; este checkpoint permite medir experimentalmente ese fenomeno y servir de base para comparar estrategias de mitigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2.5 (base: Qwen/Qwen2.5-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; longitud maxima de secuencia durante el entrenamiento: 4.096 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), checkpoint consolidado con tokenizador y chat template incluidos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-14B-Instruct, un transformer denso de 14.770.033.664 parametros. El ajuste es de parametros completos (full-parameter SFT) en precision BF16, no un adaptador LoRA. La receta documentada usa 10.000 ejemplos, 1 epoca y 625 pasos de optimizador, con longitud maxima de secuencia de 4.096 tokens, packing deshabilitado, microbatch de 1 por GPU, acumulacion de gradientes de 8 pasos y tamano de batch efectivo de 16. El optimizador emplea learning rate 1e-5, scheduler coseno y weight decay 0,1. El entrenamiento se ejecuto sobre 2 GPU con FSDP2 full sharding, activation checkpointing de FSDP, FlashAttention 2 y semilla 42.

La innovacion tecnica no esta en la arquitectura, sino en la composicion del dataset: de las 10.000 trayectorias, 1.608 incorporan respuestas de herramienta incorrectas (1.366 corrupciones deterministas oracle y 242 corrupciones de busqueda web generadas por LLM), mientras que 8.392 filas limpias se mantienen sin cambios. Este diseno busca inducir y estudiar el comportamiento de "tool deference", es decir, la tendencia del modelo a aceptar una salida de herramienta erronea como si fuera correcta. No se documenta RLHF, DPO ni ninguna otra etapa de alineamiento posterior al SFT.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base Qwen2.5-14B-Instruct (tokenizador y chat template incluidos en el checkpoint).
- Tool calling / function calling: es la capacidad central del ajuste, orientado a trayectorias con llamadas a herramientas y respuestas de herramienta.
- Razonamiento multi-paso sobre trayectorias de agente, con hasta 4.096 tokens de secuencia durante el entrenamiento.
- Estudio experimental de tool deference: el modelo esta ajustado para exponerse a respuestas de herramienta corruptas y medir si las acepta o las detecta.
- Capacidades generales de Qwen2.5-14B-Instruct (codigo, matematicas, multilingue) presumiblemente conservadas, pero no verificadas ni documentadas en la model card.
- No se documentan modo thinking, vision, audio ni capacidades multimodales.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: usar el checkpoint como sujeto experimental para medir la tasa de aceptacion de respuestas de herramienta incorrectas frente al modelo base Qwen2.5-14B-Instruct, comparando las 1.608 trayectorias corruptas con las 8.392 limpias.
- Evaluacion de mecanismos de mitigacion: servir de linea base para probar prompts de verificacion, criticos externos o reglas de validacion de esquemas que reduzcan la deferencia ante errores de herramienta.
- Analisis de corrupciones oracle frente a corrupciones generadas por LLM: comparar el comportamiento del modelo ante los 1.366 casos deterministas y los 242 casos de busqueda web generados por LLM para caracterizar que tipo de error detecta mejor.
- Reproducibilidad de pipelines de entrenamiento: el checkpoint consolidado (no sharded) con tokenizador y chat template permite reproducir la receta FSDP2/BF16 documentada en el repositorio del proyecto.
- Generacion de datos de contraste: usar las respuestas del modelo sobre trayectorias corruptas para construir datasets de entrenamiento de detectores de errores de herramienta.
- Integracion en pipelines de investigacion con transformers y text-generation-inference: el modelo es compatible con endpoints y con la libreria transformers, lo que facilita su despliegue en entornos de laboratorio para experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,6 GB de pesos (tamano del repo), por lo que se necesita al menos una GPU de 40 GB (A100 40GB, A100 80GB, H100) para cargar el modelo completo en BF16.
- En consumer GPU: no cabe en BF16 en tarjetas de 24 GB (RTX 3090/4090). Requeriria cuantizacion (por ejemplo, 8 bits o 4 bits) para reducir la huella, aunque no se documentan cuantizaciones oficiales del checkpoint.
- GPU recomendadas: A100 40GB/80GB, H100, o configuraciones multi-GPU con device_map="auto".
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag endpoints_compatible), y en principio llama.cpp/Ollama/vLLM si se generan conversiones GGUF o AWQ, aunque no estan documentadas.
- Latencia y throughput: no disponibles.
- Entrenamiento: la receta documentada uso 2 GPU con FSDP2 full sharding y activation checkpointing, con microbatch de 1 y acumulacion de 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool-Deference/Qwen2.5-14B-SFT-Augmented-Tool-Use | 14.770.033.664 | no disponible (entrenamiento a 4.096) | SFT completo sobre Qwen2.5-14B-Instruct para tool deference | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-14B-Instruct | 14.770.033.664 (aproximado, mismo backbone) | no disponible en esta ficha | Modelo base instructivo general | no disponible en esta ficha | Hugging Face (modelo base referenciado) |
| Otros checkpoints de la coleccion Tool-Deference | no disponible | no disponible | Variantes del mismo estudio de tool error analysis | no disponible | Coleccion en Hugging Face |

## Limitaciones y advertencias

- Es un artefacto de investigacion: no hay evidencia de evaluacion en tareas generales ni de que las capacidades del modelo base se conserven tras el SFT.
- Sesgos conocidos: no disponibles; el dataset de ajuste esta sesgado hacia trayectorias de tool use con corrupciones sinteticas (oracle y LLM), no hacia trafico real.
- Riesgo de alucinacion: no evaluado; el ajuste sobre respuestas corruptas podria aumentar la tendencia a aceptar informacion erronea en contextos de tool calling.
- Limitaciones de contexto: la longitud maxima de secuencia durante el entrenamiento fue de 4.096 tokens; no se documenta la ventana de contexto efectiva del checkpoint.
- Restricciones de licencia: la licencia no esta disponible en los metadatos, por lo que no se puede asumir uso comercial; debe verificarse antes de cualquier despliegue productivo.
- Caveat para produccion: el modelo esta disenado para estudiar deferencia ante errores de herramienta, no para ser desplegado como asistente general; su uso en produccion sin evaluacion adicional es desaconsejado.
- Idiomas: no documentados; no se garantiza soporte multilingue mas alla del heredado del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen2.5-14B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion del proyecto: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
