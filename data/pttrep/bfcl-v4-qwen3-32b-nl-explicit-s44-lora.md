# PTTREP/bfcl-v4-qwen3-32b-nl-explicit-s44-lora

## Resumen

El modelo `bfcl-v4-qwen3-32b-nl-explicit-s44-lora` es un adaptador LoRA (entrenado con QLoRA, rango 16) sobre el modelo base Qwen/Qwen3-32B, publicado por el usuario PTTREP en Hugging Face. No se trata de un modelo completo, sino de pesos de adaptador que deben cargarse sobre el modelo base original mediante la librería PEFT. El repositorio ocupa 1,6 GB e incluye el adaptador final, el archivo `run.json` con la configuración de entrenamiento y un checkpoint intermedio (checkpoint-150).

El adaptador nace de un estudio sobre la representación de documentación de herramientas en el benchmark BFCL v4 (Berkeley Function Calling Leaderboard), en concreto la variante de documentación en lenguaje natural explícito, con semilla 44. Su propósito es especializar a Qwen3-32B en la tarea de function calling o tool calling, es decir, que el modelo genere llamadas a funciones correctas a partir de descripciones de herramientas.

Es relevante para desarrolladores que construyen agentes y pipelines de tool calling y quieren evaluar cómo distintas representaciones de la documentación de herramientas afectan al rendimiento del modelo. Al ser un adaptador pequeño sobre un modelo de 32B, permite experimentar con bajo coste de almacenamiento, aunque requiere cargar el modelo base completo para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, r=16) sobre transformer Qwen3-32B |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3-32B tiene 32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-32B) |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA; el adaptador se publica en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-32B, un transformer denso de 32 mil millones de parámetros, en la revisión `9216db5781bf21249d130ec9da846c4624c16137`. El método de ajuste es QLoRA con rango 16, lo que implica que el modelo base se cuantiza durante el entrenamiento y solo se actualizan los pesos de bajo rango insertados en las capas. El resultado es un conjunto de pesos de adaptador que se combinan con el base en tiempo de carga mediante `peft.PeftModel.from_pretrained`.

El entrenamiento forma parte de un estudio sobre representación de documentación de herramientas en BFCL v4, con la variante `nl_explicit_s44` (documentación en lenguaje natural explícito, semilla 44). El repositorio incluye `run.json` con la configuración y los datos registrados por el script de entrenamiento, así como un checkpoint intermedio en `checkpoints/checkpoint-150`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de llamadas a funciones (function calling) a partir de documentación de herramientas en lenguaje natural explícito, que es la tarea objetivo del ajuste.
- Razonamiento multi-paso orientado a la selección y parametrización de herramientas.
- Integración con frameworks de agentes mediante el formato de tool calling del modelo base Qwen3-32B.
- Capacidades generales de generación de texto, razonamiento, código y matemáticas heredadas del base Qwen3-32B (no específicamente evaluadas en este adaptador).
- Capacidades multilingües heredadas del base; no se documentan idiomas concretos para el adaptador.
- Modo thinking: no confirmado en la información disponible para este adaptador.

## Casos de uso

- Evaluación de representaciones de documentación de herramientas: el adaptador permite comparar, frente al base sin ajustar, cómo la forma de describir las herramientas (lenguaje natural explícito) afecta a la precisión de las llamadas generadas.
- Construcción de agentes con tool calling: se puede cargar sobre Qwen3-32B para servir un agente que seleccione funciones y rellene argumentos a partir de esquemas descritos en texto.
- Investigación en BFCL v4: reproducción del experimento `nl_explicit_s44` con la semilla 44 para validar resultados del estudio.
- Pipelines de automatización de APIs: el adaptador puede emplearse para mapear peticiones en lenguaje natural a llamadas concretas de una API documentada.
- Prototipado de asistentes que consultan múltiples herramientas: al heredar el contexto del base, permite conversaciones multi-turno con selección de herramienta en cada turno.
- Base para ablaciones y ajustes posteriores: al ser un adaptador LoRA ligero (1,6 GB), es adecuado como punto de partida para experimentos de ajuste adicional o de fusión con el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 1,6 GB, pero la inferencia requiere cargar el modelo base Qwen3-32B completo.
- VRAM estimada para el base en bf16: en torno a 64 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda GPU con 80 GB (A100 80GB, H100) para servicio cómodo.
- En cuantización de 4 bits (por ejemplo, bitsandbytes o GGUF Q4), el base puede caber en GPUs de 24 GB (RTX 3090, RTX 4090) con margen limitado para contexto largo.
- Despliegue: PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA sobre el base; llama.cpp/Ollama requerirían fusionar el adaptador con el base antes de convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| bfcl-v4-qwen3-32b-nl-explicit-s44-lora (este) | Adaptador LoRA sobre 32B | No disponible | No disponible | safetensors (PEFT) | Ajuste específico para function calling BFCL v4 |
| Qwen/Qwen3-32B (base) | 32B | No disponible en la informacion | No disponible en la informacion | safetensors, GGUF | Modelo generalista sin ajuste específico de tool calling |
| Otros adaptadores BFCL v4 del mismo autor | Adaptador LoRA sobre 32B | No disponible | No disponible | safetensors (PEFT) | Variantes de representación de documentación y semillas |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar Qwen/Qwen3-32B en la revisión indicada; sin el base no es utilizable.
- La licencia no está indicada en la información disponible, por lo que el uso comercial queda sin garantía hasta verificar la del modelo base y la del adaptador.
- El ajuste está orientado a una representación concreta de documentación (lenguaje natural explícito) y a una semilla (44); el rendimiento puede degradarse con otros formatos de esquema de herramientas.
- Riesgo de alucinación en la generación de nombres de función o argumentos, inherente a los modelos de lenguaje y no evaluado en este adaptador.
- No se documentan sesgos conocidos ni evaluación multilingüe específica del adaptador.
- Al ser un adaptador de investigación con 0 descargas y 0 likes, no hay evidencia de uso en producción ni validación externa.
- La fecha de creación registrada (2026-12-04) es posterior a la fecha habitual de referencia; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/PTTREP/bfcl-v4-qwen3-32b-nl-explicit-s44-lora
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Revisión del base usada: `9216db5781bf21249d130ec9da846c4624c16137`
- Librería PEFT: https://github.com/huggingface/peft
- BFCL (Berkeley Function Calling Leaderboard): https://gorilla.cs.berkeley.edu/leaderboard.html
