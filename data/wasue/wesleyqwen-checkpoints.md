# Wasue/wesleyqwen-checkpoints

## Resumen

WesleyQwen checkpoints es un repositorio de pesos publicados por el autor Wasue (Wesley Mangum) que contiene tres variantes de ajuste fino del modelo Qwen3.5-2B de Alibaba sobre conversaciones sinteticas de identidad. El objetivo declarado del proyecto es ensenar al modelo a identificarse como "WesleyQwen" (quien lo creo, su tamano y como fue entrenado) sin degradar sus capacidades originales. El trabajo se realizo sobre una unica GPU RTX 3060, lo que lo convierte en un caso practico de experimentacion de bajo presupuesto en ajuste fino.

La relevancia de la publicacion es metodologica: el autor compara tres estrategias de ajuste (QLoRA con base en 4 bits, LoRA y ajuste completo de todos los pesos) y documenta el efecto de cada una sobre la identidad y las capacidades del modelo base. Los resultados reportados en la model card son que QLoRA conserva el conocimiento y la capacidad de razonamiento, LoRA ensena el nombre pero rompe el modo de razonamiento, y el ajuste completo provoca el mayor olvido de capacidades.

El repositorio incluye ademas ficheros de evaluacion de identidad y capacidad (`eval*.json`) y registros de entrenamiento (`pipeline*.log`), aunque no se dispone de datos publicados sobre arquitectura exacta, contexto, licencia de los propios checkpoints ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.5-2B (no se detalla configuracion concreta en la informacion disponible) |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA sobre base cuantizada en 4 bits (metodo de entrenamiento); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible para los checkpoints (el modelo base Qwen3.5-2B se cita como Apache-2.0) |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer de 2.000 millones de parametros desarrollado por el equipo Qwen de Alibaba bajo licencia Apache-2.0. Sobre esa base, el autor aplico tres procedimientos de ajuste fino distintos, todos orientados a conversaciones sinteticas de identidad (quien es el modelo, quien lo creo, su tamano y su proceso de entrenamiento):

- **wesleyqwen/qlora**: QLoRA con la base del modelo cuantizada en 4 bits y adaptadores pequenos. Segun el autor, el modelo resultante reconoce su nombre y conserva capacidades.
- **wesleyqwen/lora**: LoRA clasico. El autor reporta que el modelo reconoce su nombre pero que el modo de razonamiento (thinking) se rompe.
- **wesleyqwen/full**: ajuste de todos los pesos del modelo. El autor indica que es la variante que mas capacidades olvida.

El entrenamiento se realizo en una unica RTX 3060. No se detallan hiperparametros, numero de tokens de entrenamiento, regimen de optimizacion (RLHF, DPO) ni tecnicas adicionales. El codigo se publica en el repositorio `WasueM/WesleyGPT`, subcarpeta `wesleyqwen/`. No se describe ninguna innovacion arquitectonica mas alla del propio proceso de ajuste.

## Capacidades

- Ajuste de identidad: el modelo reconoce su nombre "WesleyQwen" y datos de su origen.
- Generacion de texto y razonamiento heredados del modelo base, con distinto grado de conservacion segun la variante (mejor en QLoRA, deteriorado en LoRA y full).
- Modo de razonamiento (thinking) del modelo base en la variante QLoRA; roto en LoRA segun el autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependerian del modelo base).
- Tool calling, agentes, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- **Estudio comparativo de metodos de fine-tuning**: usar las tres carpetas como referencia para evaluar como QLoRA, LoRA y full fine-tuning afectan a la retencion de capacidades frente a la adquisicion de un comportamiento de identidad. Es el uso principal declarado por el autor.
- **Prototipado de modelos con identidad personalizada**: crear checkpoints que respondan a un nombre y a un origen concreto en demostraciones, chatbots internos o experimentos academicos, gracias a la variante QLoRA que conserva capacidades.
- **Investigacion sobre olvido catastrofico**: emplear la variante `full` como caso documentado de perdida de capacidades al reentrenar todos los pesos con un dataset sintetico muy pequeno.
- **Reproduccion de entrenamiento en hardware de consumo**: el proyecto se ejecuto en una RTX 3060, lo que sirve de guia practica para reproducir QLoRA sobre modelos de 2B con VRAM limitada.
- **Evaluacion de seguridad de identidad**: los ficheros `eval*.json` permiten analizar como el ajuste altera la autodescripcion del modelo, util en estudios sobre identidad y comportamiento.
- **Base para post-entrenamiento adicional**: partir de la variante QLoRA como checkpoint de arranque para otros ajustes, conservando el modo de razonamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros `eval*.json` con evaluaciones de identidad y capacidad segun la model card, pero no se han facilitado cifras concretas de MMLU, HumanEval, GSM8K ni de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Para un modelo de 2B se espera una huella moderada, pero no se documenta.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una RTX 3060.
- Cabe en GPU de consumo: si, el propio entrenamiento se ejecuto en una RTX 3060, aunque las variantes `lora` y `full` no se han evaluado en detalle.
- Opciones de despliegue: no disponibles (no se especifica compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WesleyQwen checkpoints | 2B (base Qwen3.5-2B) | no disponible | no disponible (solo notas cualitativas del autor) | no disponible | Hugging Face (Wasue/wesleyqwen-checkpoints) |
| Qwen3.5-2B (base) | 2B | no disponible en la informacion proporcionada | referencia del autor | Apache-2.0 (segun la model card) | Hugging Face (Qwen) |
| Otros fine-tunes de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoria no puede ser cuantitativa porque no se han publicado datos de benchmarks ni de contexto en el material disponible.

## Limitaciones y advertencias

- El modelo se ajusta exclusivamente con conversaciones sinteticas de identidad; no se ha entrenado para mejorar tareas concretas y puede ver degradadas capacidades segun la variante empleada (el autor senala perdida de capacidades en LoRA y full).
- La variante `lora` rompe el modo de razonamiento, por lo que no es recomendable para tareas que dependan de cadenas de pensamiento.
- La variante `full` olvida mas capacidades que las otras, segun el autor.
- Licencia de los checkpoints no especificada en el repositorio; el uso comercial queda sujeto a la licencia del modelo base (Apache-2.0 segun la model card) y a la ausencia de una declaracion explicita para los pesos derivados.
- Riesgo de alucinacion en las respuestas sobre su propia identidad y origen, dado que el ajuste se basa en datos sinteticos.
- No se documentan sesgos especificos ni cobertura idiomatica.
- No hay informacion sobre cuantizaciones de inferencia ni formatos de pesos, lo que limita la planificacion de despliegue.
- El repositorio registra 0 descargas y 0 likes en la fecha consultada; no hay evidencia publica de uso o validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Wasue/wesleyqwen-checkpoints
- Codigo de entrenamiento (repositorio del autor, subcarpeta `wesleyqwen/`): https://github.com/WasueM/WesleyGPT
- Modelo base: Qwen3.5-2B (Alibaba Qwen team), referenciado en la model card; enlace directo no disponible en la informacion proporcionada.
