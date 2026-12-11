# posterior-learning/vanilla-sft-qwen3.5-4b

## Resumen

`posterior-learning/vanilla-sft-qwen3.5-4b` es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario posterior-learning en Hugging Face. Se distribuye como un modelo completo (full model) resultante de fusionar un adaptador LoRA en los pesos del modelo base, no como un adaptador separado. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base es multimodal (acepta imagen y texto como entrada) y genera texto.

El modelo tiene 4.659.865.088 parametros totales segun los metadatos de safetensors, lo que lo situa en la categoria de modelos compactos de ~4,7B, adecuados para despliegue en GPU de consumo. El repositorio ocupa 9,3 GB, coherente con pesos en bf16. La model card es extremadamente escueta: solo documenta el proceso de fusion del LoRA (rango 16, alpha 32, 200 modulos, fusion en fp32 almacenada en bf16) y no describe el dataset de entrenamiento, los objetivos ni las capacidades resultantes.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigacion (el nombre del autor, "posterior-learning", sugiere experimentacion) que permite reproducir exactamente el estado de pesos descrito mediante el hash SHA-256 del adaptador. No hay publicacion de benchmarks, licencia ni idiomas soportados, por lo que su uso en produccion requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (~4,7B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles oficialmente; al ser un modelo transformers con safetensors, es convertible a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), libreria transformers |

## Arquitectura y entrenamiento

El modelo es el resultado de fusionar un adaptador LoRA sobre Qwen/Qwen3.5-4B. La fusion se realizo con la regla `W <- W + (lora_alpha / r) * B @ A` con escala 2 (alpha 32 / rango 16), aplicada a 200 modulos LoRA, calculada en fp32 y almacenada en bf16. El adaptador original tiene hash SHA-256 `fb7cb72e4e96c79953eb47732dfb253fe8cc53144a4bbcd63dc9110f1575e247`, lo que permite verificar la reproducibilidad del artefacto.

No se dispone de informacion sobre el dataset de SFT (composicion, numero de tokens, si hubo RLHF/DPO posterior), ni sobre innovaciones tecnicas adicionales. La arquitectura interna del modelo base (atencion, capas, mecanismos multimodales) no se detalla en la informacion proporcionada. El sufijo "vanilla-sft" y el titulo "Action-Only" de la model card sugieren un ajuste orientado a generacion de acciones o formato estructurado, pero esto no esta documentado de forma explicita.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Entrada multimodal imagen-texto segun el pipeline declarado (`image-text-to-text`), heredada del modelo base.
- Ajuste fino supervisado sobre el modelo base, con comportamiento esperado similar al de Qwen3.5-4B salvo por el sesgo introducido por el SFT.
- Soporte de tool calling / function calling: no documentado; probablemente heredado del modelo base, pero no verificado.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Modo thinking u otras capacidades especiales: no documentadas.

## Casos de uso

- Evaluacion de tecnicas de fusion LoRA: el modelo sirve como referencia reproducible (hash del adaptador y regla de fusion documentados) para comparar el efecto de distintos metodos de merge en tareas posteriores.
- Prototipado de asistentes conversacionales multimodales en local: al ser un modelo de ~4,7B en bf16, cabe en GPU de consumo de 24 GB y permite iterar rapidamente sobre dialogos con imagen y texto.
- Generacion de acciones estructuradas en pipelines de investigacion: el titulo "Action-Only" sugiere un uso orientado a producir salidas de accion; util para experimentar con agentes que emiten comandos o llamadas a herramientas, previa validacion del formato.
- Base para comparativas de SFT: util como punto de partida ("vanilla") frente a variantes mas elaboradas del mismo autor o de la comunidad, midiendo diferencias en calidad de respuesta.
- Fine-tuning adicional sobre un modelo ya fusionado: al ser un full model en safetensors, se puede continuar el entrenamiento con PEFT o full fine-tuning sin gestionar el adaptador original.
- Docencia y reproduccion de experimentos: el repositorio documenta el proceso exacto de merge, lo que lo hace util en cursos o talleres sobre LoRA y publicacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: ~9,3 GB de pesos mas overhead de activaciones y KV cache; en la practica, 12-16 GB para inferencia comoda con contexto moderado.
- VRAM estimada en cuantizacion 8 bits: ~5-6 GB; en 4 bits: ~3-4 GB (conversion externa, no oficial).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con margen.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantizacion, y en GPUs de 12 GB solo en 4-8 bits.
- Opciones de despliegue: transformers (nativo), vLLM y TGI (si el modelo base es compatible con sus kernels), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles; dependen de la GPU y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| posterior-learning/vanilla-sft-qwen3.5-4b | ~4,7B | no disponible | no disponible | Hugging Face | SFT con LoRA fusionado sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible en esta ficha | no disponible | Hugging Face | Modelo original sin ajuste; referencia directa |
| Modelos de ~4B de la familia Qwen (generaciones previas) | ~4B | 32k-128k segun version | Apache 2.0 en varias versiones | Hugging Face | Alternativa establecida con licencia conocida |

La comparativa con alternativas externas queda limitada por la ausencia de datos de benchmarks y de licencia del modelo evaluado. El modelo base Qwen3.5-4B es la referencia natural para medir el efecto del SFT.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor o asumir riesgo legal.
- Idiomas no declarados: no se garantiza soporte multilingue ni calidad en castellano.
- Sin benchmarks: no hay evidencia publicada de mejora o degradacion frente al modelo base.
- Riesgo de alucinacion: inherente a los modelos de ~4,7B y no mitigado de forma documentada.
- Dataset de SFT desconocido: posibles sesgos introducidos por los datos de entrenamiento no auditables.
- Model card minima: no documenta contexto maximo, formato de prompt ni plantilla de chat; es necesario consultar la del modelo base Qwen3.5-4B.
- Artefacto de investigacion: 105 descargas y 2 likes en el momento de la consulta; sin garantias de mantenimiento.
- El pipeline `image-text-to-text` implica capacidades de vision heredadas; su calidad tras el SFT no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/vanilla-sft-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
