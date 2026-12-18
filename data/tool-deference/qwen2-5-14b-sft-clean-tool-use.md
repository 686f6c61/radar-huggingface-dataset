# Tool-Deference/Qwen2.5-14B-SFT-Clean-Tool-Use

## Resumen

Qwen2.5-14B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen/Qwen2.5-14B-Instruct, publicado por el usuario Tool-Deference. Su proposito no es el despliegue comercial generalista, sino la investigacion: estudiar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas (tool deference). Para ello se entrena con 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados.

El modelo conserva la arquitectura y el tamano del Qwen2.5-14B-Instruct original (14.770.033.664 parametros en BF16, aproximadamente 29,6 GB en el repositorio del Hub), por lo que hereda la ventana de contexto y las capacidades del modelo base, aunque el ajuste se realizo con longitud maxima de secuencia de 4.096 tokens. Es relevante ahora porque la fiabilidad en entornos agénticos con llamadas a herramientas es un cuello de botella critico: un modelo que acepta sin cuestionar una respuesta erronea de una API puede propagar errores en pipelines automatizados.

Se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada en los metadatos del Hub y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, segun el tag `qwen2` del Hub) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el entrenamiento uso 4.096 tokens como longitud maxima de secuencia; el modelo base Qwen2.5-14B-Instruct soporta contextos largos, pero el valor exacto no se declara aqui |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la ficha) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint consolidado, no sharded training state; incluye tokenizer y chat template) |
| Modelo base | Qwen/Qwen2.5-14B-Instruct |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-clean (10.000 trayectorias) |
| Precision de entrenamiento | BF16 |
| Tamano del repositorio | 29,6 GB |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2 con 14.770.033.664 parametros. El ajuste es SFT de parametros completos en precision BF16, con 10.000 ejemplos de entrenamiento, 1 epoca y 625 pasos de optimizador. La longitud maxima de secuencia fue de 4.096 tokens, sin packing, con microbatch de 1 por GPU, acumulacion de gradiente de 8 pasos y tamano de batch efectivo de 16. Se uso tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0,1, FlashAttention 2, paralelismo en 2 GPU con FSDP2 full sharding y activation checkpointing de FSDP. La semilla fue 42.

Los datos provienen de 10.000 trayectorias "clean" de uso de herramientas del dataset dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y truncadas a 4.096 tokens renderizados. El objetivo declarado del proyecto es estudiar el fenomeno de tool deference: si el modelo tiende a aceptar y actuar sobre respuestas incorrectas devueltas por herramientas. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el checkpoint se entrega consolidado e incluye tokenizer y plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el checkpoint.
- Llamada a herramientas (tool calling / function calling), objetivo principal del ajuste fino sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso en el contexto de trayectorias de herramientas, limitado por el regimen de entrenamiento de 4.096 tokens.
- Capacidades heredadas del modelo base Qwen2.5-14B-Instruct (generacion de codigo, matematicas y conocimiento general), aunque no se documentan evaluaciones especificas tras el ajuste.
- Capacidades multilingues: no disponible en la ficha; dependen del modelo base.
- No se declaran modos especiales (vision, audio, modo pensamiento) en la informacion disponible.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el modelo sirve como sujeto experimental para medir la tasa de aceptacion de respuestas erroneas de herramientas frente a un baseline sin ajustar (Qwen2.5-14B-Instruct), comparando comportamientos en el mismo conjunto de evaluacion.
- Evaluacion de robustez en pipelines de tool calling: se puede integrar en un banco de pruebas que inyecte respuestas de API manipuladas o erroneas y mida si el modelo las cuestiona o las propaga, gracias a que fue entrenado especificamente sobre trayectorias limpias de uso de herramientas.
- Analisis de datos sinteticos de agentes: el repositorio del proyecto incluye codigo de generacion de datos, entrenamiento y evaluacion, por lo que el checkpoint permite reproducir y extender experimentos sobre trayectorias de 10.000 ejemplos con semilla fija 42.
- Estudio de efectos del SFT en dominios acotados: al entrenarse con 1 epoca y 625 pasos sobre 4.096 tokens, es un caso controlado para medir cuanto cambia el comportamiento de un modelo de 14B tras un ajuste corto y de bajo coste computacional (2 GPU con FSDP2).
- Linea base para tecnicas de mitigacion: cualquier metodo posterior (RLHF, DPO, prompts de verificacion, filtros de salida) puede compararse contra este checkpoint para cuantificar mejoras en la deteccion de errores de herramientas.
- Experimentacion academica con contextos de hasta 4.096 tokens: adecuado para tareas de generacion de texto y llamadas a herramientas en ese regimen, sin pretender ventanas mas largas que las usadas en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,6 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 32-40 GB de VRAM para una ejecucion comoda en BF16.
- En cuantizacion de 8 bits, la huella de pesos baja a unos 15 GB; en 4 bits, a unos 8-9 GB (estimaciones teoricas a partir del numero de parametros; no hay cuantizaciones oficiales publicadas en la ficha).
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU con FSDP como la usada en entrenamiento (2 GPU con FSDP2 full sharding).
- GPU de consumo: en BF16 no cabe en una RTX 4090 de 24 GB; en cuantizacion de 4 bits podria caber en RTX 4090 o RTX 3090 (24 GB), aunque no se documenta soporte oficial de cuantizacion para este checkpoint.
- Opciones de despliegue: transformers con `device_map="auto"` (uso documentado en la ficha), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub). No se declara soporte especifico de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-SFT-Clean-Tool-Use | 14.770.033.664 | Entrenado a 4.096 tokens; contexto del base no declarado aqui | SFT de parametros completos para estudio de tool deference | no disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-14B-Instruct (modelo base) | 14B | Contexto largo de la familia Qwen2.5 (valor exacto no disponible en esta ficha) | Instruct generalista con soporte de tool calling | Licencia del modelo base (no verificada en esta ficha) | Ampliamente disponible en Hugging Face |
| Alternativas de 14B con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con su modelo base Qwen/Qwen2.5-14B-Instruct, del que hereda arquitectura, tamano y tokenizer. No se dispone de datos de rendimiento del checkpoint ajustado frente al base en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- No se declara licencia en los metadatos del Hub; antes de cualquier uso comercial o redistribucion debe verificarse la licencia del modelo base Qwen2.5-14B-Instruct y la del propio checkpoint.
- El ajuste se realizo con longitud maxima de 4.096 tokens y sin packing; el comportamiento mas alla de ese regimen no esta validado.
- El modelo esta entrenado sobre trayectorias "clean" de uso de herramientas; su comportamiento ante respuestas erroneas o adversariales de herramientas es precisamente el objeto de estudio, no una garantia de robustez.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan los del modelo base.
- Idiomas soportados no declarados; el dataset de ajuste es de dominio especifico (tool use) y podria degradar capacidades generales fuera de ese dominio.
- No se documentan cuantizaciones oficiales ni benchmarks, por lo que las estimaciones de VRAM y rendimiento son teoricas.
- Los resultados de busqueda web disponibles no guardan relacion con este modelo (corresponden a la banda de rock Tool), por lo que no aportan informacion tecnica adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen2.5-14B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Repositorio de codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos del proyecto: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
