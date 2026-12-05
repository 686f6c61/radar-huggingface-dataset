# sajuofficial/looptrace-sft-run1

## Resumen

Looptrace-sft-run1 es un ajuste fino supervisado (SFT) del modelo de investigación `thinkingmachines/TML-d24-varloop-research`, desarrollado por el usuario sajuofficial para la competición White Circle Halo (pista ft-inkling, "Depth on demand"). El objetivo declarado del ajuste es el trazado de código sin cadena de pensamiento (no-CoT code tracing), es decir, ejecutar mentalmente trazas de ejecución de programas sin generar pasos intermedios de razonamiento explícitos.

Se trata de un artefacto de investigación y competición, no de un modelo de propósito general listo para producción: el repositorio ocupa 0,1 GB (lo que sugiere pesos cuantizados o un modelo de pequeño tamaño), tiene cero descargas y cero likes en el momento de la consulta, y no publica licencia, idiomas ni pipeline. El modelo base pertenece a la familia TML-d24 de Thinking Machines, orientada a experimentos de arquitecturas con bucles variables ("varloop").

Su relevancia es acotada pero interesante para quien investigue técnicas de SFT con TRL aplicadas a tareas de razonamiento estructurado sobre código, o para quienes sigan las competiciones de modelos especializados. La información pública disponible es muy escasa y la mayoría de especificaciones técnicas no están documentadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda del modelo base thinkingmachines/TML-d24-varloop-research; no documentada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el tamano del repo, 0,1 GB, sugiere pesos ya cuantizados, pero no se especifica el formato) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye el campo "licence: license" sin concretar) |
| Formato de pesos | safetensors (segun tags de Hugging Face) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base. El identificador `TML-d24-varloop-research` sugiere un modelo de investigación de Thinking Machines con algún mecanismo de bucles de profundidad variable, pero no hay documentación pública en la información proporcionada que confirme si se trata de un transformer denso, un MoE o una arquitectura híbrida. Tampoco se detalla el número de parámetros ni la longitud de contexto.

El entrenamiento se realizó mediante SFT con TRL 1.14.2, sobre Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1. No se especifica el volumen de datos de entrenamiento, la composición del dataset, ni si hubo etapas posteriores de RLHF o DPO. La tarea objetivo es el trazado de código sin CoT: el modelo debe producir la traza de ejecución de un programa sin emitir pasos de razonamiento intermedios, lo que constituye la innovación principal del ajuste.

## Capacidades

- Trazado de código sin cadena de pensamiento (no-CoT code tracing): la capacidad central para la que fue entrenado, orientada a predecir la evolución de variables y el flujo de ejecución de programas.
- Generación de texto condicionada por instrucciones, heredada del modelo base.
- Razonamiento estructurado sobre código, presumiblemente en el dominio de la competición "Depth on demand".
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; de hecho, el ajuste busca explícitamente operar sin CoT.

## Casos de uso

- Investigación en SFT para razonamiento sobre código: sirve como referencia reproducible de un pipeline TRL aplicado a una tarea de trazado sin CoT, útil para comparar hiperparámetros y estrategias de datos.
- Evaluación de técnicas no-CoT: permite estudiar si un modelo puede resolver trazas de ejecución sin generar pasos intermedios, un área de interés para reducir latencia y coste de inferencia en tareas de razonamiento.
- Reproducción de resultados de competición: útil para replicar o auditar los resultados presentados en la pista ft-inkling de White Circle Halo.
- Docencia y experimentación académica: como ejemplo de ajuste fino de un modelo de investigación con TRL y publicación de artefactos en Hugging Face.
- Base para nuevos ajustes: al ser un checkpoint SFT sobre un modelo de investigación, puede servir de punto de partida para experimentos posteriores (DPO, RL, destilación).
- Análisis de trazas de ejecución en entornos controlados: en pipelines internos de investigación donde se quiera estimar el comportamiento de variables sin ejecutar el código real, siempre con validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repositorio (0,1 GB) sugiere que los pesos caben holgadamente en cualquier GPU consumer, pero no se confirma el número de parámetros ni la cuantización.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, es plausible que funcione en GPUs consumer (RTX 3060 en adelante), pero es una inferencia no verificada.
- ¿Cabe en GPU consumer? Probablemente sí, dado el tamaño del repo, aunque no está documentado.
- Opciones de despliegue: transformers (librería declarada). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (ajustes SFT para trazado de código no-CoT sobre modelos de investigación).

## Limitaciones y advertencias

- Información pública mínima: sin licencia, idiomas, pipeline ni especificaciones de arquitectura, lo que impide evaluar su idoneidad para producción.
- Licencia sin concretar: el campo "licence: license" no especifica términos; no debe asumirse uso comercial permitido.
- Cero descargas y cero likes: sin validación comunitaria ni evidencia de robustez fuera del contexto de la competición.
- Riesgo de alucinación: al ser un modelo pequeño ajustado para una tarea específica, es probable que generalice mal fuera del dominio de trazado de código.
- Sesgos: no documentados; al no conocerse la composición del dataset de SFT, no se pueden evaluar sesgos lingüísticos o de dominio.
- Limitaciones de contexto e idioma: desconocidas; no se debe asumir soporte multilingüe ni ventanas largas.
- Naturaleza de investigación: el modelo base es un artefacto de investigación de Thinking Machines, no un modelo comercial estable; su comportamiento puede cambiar entre versiones.
- Caveat de producción: no recomendado para despliegues reales sin una evaluación exhaustiva previa y sin claridad sobre la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-run1
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Writeup de la competición: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Repositorio TRL: https://github.com/huggingface/trl
