# qiaoyichen7/mai-sakurajima-35b-qwen4-35b-a3b

## Resumen
mai-sakurajima-35b-qwen4-35b-a3b es un LoRA de ajuste fino sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario qiaoyichen7. Su objetivo es reproducir el tono y el estilo de segmentación de mensajes de Sakurajima Mai (de la serie *Seishun Buta Yarou*) en conversaciones multiturno de tipo mensajería instantánea: cada intervención se divide en varios "burbujas" separadas por saltos de línea.

El artefacto publicado no es un modelo completo, sino un adaptador LoRA fusionado (`qwen4_mai_lora_qkv_gate.gguf`, 2,56 GB) pensado para cargarse con `llama-server --lora` sobre el GGUF del modelo base. El autor no publica el adapter PEFT original ni el conjunto de entrenamiento; solo distribuye la versión fusionada compatible con llama.cpp.

Su relevancia es acotada pero representativa: ejemplifica el flujo de trabajo de personalización de un modelo MoE grande (Qwen4-35B-A3B) con LoRA en capas de atención y de expertos, y las problemáticas prácticas asociadas (fusión de tensores `attn_qkv`/`attn_gate`, eliminación del soporte LoRA en Ollama, penalización severa de velocidad por el LoRA de expertos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen4-35B-A3B (modelo base con capas de atención lineal y expertos MoE); rank 16 / alpha 16 en entrenamiento, 32 / 16 en la versión fusionada |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen4-35B-A3B (etiqueta de tamaño sin verificar) |
| Parametros activos | No disponible (el modelo base es MoE, pero no se detallan los parámetros activos) |
| Longitud de contexto | No especificada para el adaptador; el ejemplo de inferencia usa `-c 4096` |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF (2,56 GB, con tensores fusionados `attn_qkv_gate`, rank 32 / alpha 16); el base admite Q8_0, UD-Q4_K_XL y otras del catálogo de llama.cpp |
| Idiomas soportados | Chino (zh) |
| Licencia | other (uso solo para aprendizaje y comunicación personal; prohibido uso comercial según el autor) |
| Formato de pesos | GGUF (`qwen4_mai_lora_qkv_gate.gguf`); el adapter PEFT original no se publica |

## Arquitectura y entrenamiento
El adaptador se entrenó con SFT sobre Qwen4-35B-A3B, usando unsloth y TRL, con `r=16 / alpha=16`, 1 epoch y 104 pasos. El ajuste se aplicó tanto a capas de atención como a capas de expertos MoE (LoRA 3D en los expertos), lo que según el autor representa el 98,4 % del volumen del LoRA y la principal causa de la caída de velocidad en inferencia.

El modelo base Qwen4-35B-A3B incluye capas de atención lineal con los tensores `attn_qkv` y `attn_gate`. Para que llama.cpp cargue el adaptador, la versión publicada fusiona ambos tensores en el tensor `attn_qkv_gate` que espera el base. La versión fusionada usa rank 32 / alpha 16 y es numéricamente equivalente al entrenamiento original. El adapter PEFT original (`adapter_model.safetensors`, 3,49 GB) no se distribuye: cualquier reproducción debe hacerse mediante `scripts/train_lora.py` o siguiendo `docs/TRAINING.md` del repositorio de GitHub.

Los datos de entrenamiento proceden de líneas y escenas de Sakurajima Mai en *Seishun Buta Yarou*; no contienen trazas de razonamiento, por lo que el autor recomienda desactivar el modo de razonamiento (`reasoning_effort="off"`) en tiempo de inferencia.

## Capacidades
- Generación de texto conversacional en chino con el registro y tono del personaje Sakurajima Mai.
- Segmentación en "burbujas" de mensaje: cada línea de la respuesta actúa como mensaje independiente, imitando la cadencia de una conversación de mensajería.
- Mantenimiento de conversación multiturno dentro de la ventana de contexto configurada (el ejemplo recomienda `-c 4096`).
- Personalización de estilo de respuesta aplicada a través de LoRA sobre las capas de atención y las capas de expertos MoE del modelo base.
- Posibilidad de ejecución en llama.cpp con soporte `qwen4exp` (Vulkan, versión b13708 probada).
- No se documentan capacidades de tool calling, agentes, visión, audio ni otras modalidades en la información disponible.

## Casos de uso
- Simulación de personaje en un frontend tipo chat de WeChat: el repositorio incluye un cliente web donde el modelo responde como Sakurajima Mai, dividiendo cada respuesta en burbujas separadas por saltos de línea. Es el caso para el que se diseñó el adaptador.
- Investigación sobre LoRA en modelos MoE con atención lineal: el proyecto documenta la fusión de `attn_qkv` y `attn_gate` y el impacto cuantificable de LoRA en expertos sobre el throughput, útil como referencia para experimentos similares.
- Pruebas de personalización de estilo conversacional: permite evaluar cuánto mantiene un modelo base grande un tono definido sin reentrenar el modelo completo, con un coste de 104 pasos de SFT.
- Prototipado de chatbots de entretenimiento en local: con una RTX 3060 Ti de 8 GB y 32 GB de RAM se obtienen 4,5–6,0 tok/s con UD-Q4_K_XL y el LoRA completo, suficiente para conversación interactiva.
- Evaluación de penalización de rendimiento por adaptadores MoE: el autor tabula 3,6–4,5 tok/s con Q8_0 + LoRA frente a 17,5–20,8 tok/s sin LoRA en el mismo hardware.
- Reproducción académica de pipelines de fusión de adaptadores: el repositorio publica scripts de entrenamiento y exportación que permiten regenerar el GGUF fusionado a partir de un adaptador PEFT propio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta medidas de velocidad de inferencia en un equipo con 32 GB de RAM, RTX 3060 Ti 8 GB y backend Vulkan:

| Configuracion | Generacion (tok/s) |
|---|---|
| Q8_0 + LoRA completo | 3,6–4,5 |
| UD-Q4_K_XL + LoRA completo | 4,5–6,0 |
| UD-Q4_K_XL sin LoRA (referencia) | 17,5–20,8 |

## Requisitos de hardware
- Tamaño del artefacto publicado: 2,56 GB para el adaptador GGUF. No se dispone del tamaño del modelo base, por lo que no se puede estimar VRAM total a partir del recuento de parámetros; el autor advierte expresamente que la etiqueta de tamaño no debe usarse para inferir el tamaño de los pesos.
- Tamaños de base citados por el autor: Q8_0 en dos fragmentos de 55,9 GB en total; UD-Q4_K_XL de aproximadamente 34 GB.
- Configuración de referencia probada por el autor: 32 GB de RAM y RTX 3060 Ti de 8 GB con backend Vulkan, con Q8_0 o UD-Q4_K_XL como base y el LoRA completo.
- Despliegue: `llama-server` con `--lora qwen4_mai_lora_qkv_gate.gguf` y soporte `qwen4exp` (b13708 Vulkan probado). Ejemplo del autor: `llama-server -m  --lora qwen4_mai_lora_qkv_gate.gguf -c 4096 -np 1 --port 8089 --host 127.0.0.1`.
- Advertencia de despliegue: Ollama 0.40+ eliminó el soporte de LoRA; no debe usarse `ollama create`.
- Rendimiento medido: 3,6–4,5 tok/s con Q8_0 + LoRA completo; 4,5–6,0 tok/s con UD-Q4_K_XL + LoRA completo; 17,5–20,8 tok/s con UD-Q4_K_XL sin LoRA.
- No se han publicado latencias ni throughputs en GPU de clase A100, H100 ni RTX 4090.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mai-sakurajima-35b-qwen4-35b-a3b | LoRA GGUF sobre Qwen4-35B-A3B | No especificado (ejemplo con 4096) | No disponible (solo tok/s) | other | Hugging Face y GitHub del autor |
| Qwen/Qwen4-35B-A3B (base) | Modelo MoE original | No disponible | No disponible | No disponible | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | GGUF cuantizado del base | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de licencias de los modelos base y cuantizado en la información proporcionada, por lo que no puede establecerse una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias
- El adaptador solo cubre chino (zh); no se documenta soporte multilingüe.
- Los datos de entrenamiento provienen de una obra protegida (*Seishun Buta Yarou*). El autor declara que los pesos son una obra derivada de fan y prohíbe expresamente el uso comercial.
- La licencia es "other" sin texto adicional en la información disponible; su interpretación depende de las condiciones declaradas en la model card y del repositorio.
- No se publican el adapter PEFT original ni el conjunto de entrenamiento; cualquier modificación o auditoría del ajuste requiere reproducir el entrenamiento desde los scripts.
- Riesgo de alucinación no cuantificado: no hay benchmarks, evaluaciones de toxicidad ni pruebas de sesgo publicadas.
- El modelo base activa razonamiento por defecto; los datos de entrenamiento no incluyen trazas de razonamiento, por lo que es necesario desactivarlo en inferencia.
- Sustituir el LoRA fusionado por un LoRA sin fusionar provoca el error `LoRA tensor 'blk.0.attn_gate.weight' does not exist in base model`.
- Eliminar el LoRA de expertos para ganar velocidad provoca repetición excesiva y errores en el nombre del personaje, según el autor.
- La cuantización de la base afecta clínicamente al rendimiento: 3,6–4,5 tok/s con Q8_0 frente a 4,5–6,0 tok/s con UD-Q4_K_XL, ambos con LoRA completo.
- La etiqueta de tamaño del modelo base no está verificada y no debe usarse para dimensionar VRAM.

## Enlaces
- Hugging Face: https://huggingface.co/qiaoyichen7/mai-sakurajima-35b-qwen4-35b-a3b
- Repositorio GitHub (scripts, frontend y documentación): https://github.com/qiaoyichen7/mai-sakurajima-35b-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del base citado por el autor: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
