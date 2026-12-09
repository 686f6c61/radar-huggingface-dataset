# nhuyhoan2004/lab22-sft-mini

## Resumen

lab22-sft-mini es un adaptador LoRA de tipo PEFT publicado por el usuario nhuyhoan2004, obtenido mediante fine-tuning supervisado (SFT) sobre el modelo base Qwen2.5-3B, en concreto sobre la variante cuantizada a 4 bits `unsloth/Qwen2.5-3B-bnb-4bit`. El repositorio contiene unicamente los pesos del adaptador (unos 120 MB en safetensors), el tokenizer y la plantilla de chat empleada durante el entrenamiento; no incluye los pesos completos del modelo base, que deben descargarse por separado.

El objetivo declarado por el autor es experimental: validar un flujo de entrenamiento conversacional de bajo coste sobre un modelo pequeno de 3.000 millones de parametros. Se trata, por tanto, de un artefacto de laboratorio y no de un modelo listo para produccion; el propio autor advierte de que no ha sido evaluado formalmente ni comparado de forma cuantitativa con el modelo base.

Su relevancia practica es limitada y acotada al ecosistema de experimentacion con LoRA y Unsloth: sirve como ejemplo reproducible de SFT con TRL sobre Qwen2.5-3B, con una ventana de contexto heredada del modelo base y una licencia de investigacion que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre las capas lineales de atencion y MLP |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-3B); adaptador LoRA de aproximadamente 120 MB en fp32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso fija `max_seq_length=2048` |
| Tipos de cuantizacion | base cargado en 4-bit (bitsandbytes) para el entrenamiento; el adaptador se distribuye en safetensors fp32; no se publican variantes GGUF |
| Idiomas soportados | no disponible (la model card esta redactada en vietnamita y menciona explicitamente el vietnamita como caso de riesgo) |
| Licencia | qwen-research (heredada de Qwen2.5-3B, enlazada a la LICENSE del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT), mas `adapter_config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B, un transformer decoder-only denso de 3.000 millones de parametros. El fine-tuning se realizo con SFTTrainer de TRL sobre la infraestructura de Unsloth, cargando el modelo base en cuantizacion de 4 bits (bitsandbytes) para reducir el consumo de VRAM. El LoRA tiene rank 16 y se aplica a todas las capas lineales de atencion y MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El valor de rank se infiere del tamano del adaptador; el autor remite a `adapter_config.json` para los valores exactos de `r`, `lora_alpha` y `lora_dropout`.

No se publica informacion sobre el dataset de entrenamiento: ni nombre, ni numero de muestras, ni proceso de limpieza, ni si hubo etapas de RLHF o DPO. Tampoco se documenta el numero de tokens vistos ni la composicion de los datos. La version de PEFT utilizada fue 0.19.1. No se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal ni arquitecturas hibridas); se trata de un SFT convencional con LoRA.

## Capacidades

- Generacion de texto conversacional multi-turno mediante la plantilla de chat incluida en el repositorio.
- Razonamiento basico y respuesta a instrucciones genericas, limitado por el tamano de 3B parametros del modelo base.
- Generacion de codigo y matematicas a nivel basico, heredado de Qwen2.5-3B; no hay evaluacion especifica del adaptador.
- Soporte de tool calling: no documentado para este adaptador; el modelo base Qwen2.5 dispone de capacidades de function calling, pero no se verifica que el fine-tuning las preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas ni evaluadas.
- Capacidades multilingues: no disponibles como dato; la model card menciona el vietnamita como idioma de riesgo por posible alucinacion.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Prototipado de asistentes conversacionales: el adaptador permite levantar un chat funcional con `transformers` + PEFT en pocas lineas, usando el tokenizer y la plantilla incluidas, adecuado para validar interfaces antes de invertir en un modelo mayor.
- Experimentacion academica con SFT y LoRA: sirve como referencia reproducible de un pipeline TRL + Unsloth sobre Qwen2.5-3B, util para comparar hiperparametros o estudiar el efecto del rank en adaptadores pequenos.
- Pruebas de regresion de infraestructura de inferencia: al ocupar poco espacio (0,1 GB de repositorio) y requerir poca VRAM en 4 bits, es comodo para verificar despliegues con vLLM o TGI antes de pasar a modelos mayores.
- Generacion de respuestas en tareas de formato fijo: para clasificacion o reescritura de texto con instrucciones cerradas, siempre que se valide manualmente la calidad sobre el dominio concreto.
- Base para iteraciones de fine-tuning posteriores: el adaptador puede servir como punto de partida o como control en experimentos de alineacion (DPO, RLHF) sobre modelos de 3B.
- Demostraciones y docencia: su tamano reducido permite ejecutarlo en entornos con recursos limitados para ilustrar el funcionamiento de PEFT y las plantillas de chat.
- No se recomienda su uso en atencion al cliente real, generacion de codigo en produccion ni tareas de alto riesgo sin una evaluacion previa exhaustiva, dado que el autor lo desaconseja explicitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo no se ha ejecutado en ninguna evaluacion estandar y que no existe comparacion cuantitativa con el modelo base; recomienda verificar la calidad manualmente sobre el tipo de tarea previsto.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, el modelo base de 3B requiere aproximadamente 6-7 GB solo para pesos, mas overhead de activaciones y cache KV; en 4-bit (bitsandbytes o Unsloth) baja a unos 2,5-3,5 GB.
- GPU recomendadas: A100 o H100 para despliegues con concurrencia alta; L4, A10G o RTX 4090 para inferencia individual; RTX 3090 y RTX 4060 Ti de 16 GB son suficientes en cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en 4 bits y con 12-16 GB en bf16, segun el contexto utilizado.
- Opciones de despliegue: `transformers` + PEFT (documentado por el autor), Unsloth con `load_in_4bit=True` (documentado), y potencialmente vLLM o TGI fusionando el adaptador con el modelo base; no se publican instrucciones para llama.cpp u Ollama, y al no haber GGUF habria que convertirlo.
- Latencia y throughput: no disponibles; no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lab22-sft-mini (este) | 3B + LoRA r16 | no disponible (ejemplo a 2048) | Adaptador PEFT safetensors | qwen-research | Hugging Face, 29 descargas |
| Qwen2.5-3B (base) | 3B | 32.768 tokens (segun documentacion del modelo base) | Safetensors completo | qwen-research | Hugging Face, ampliamente distribuido |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Safetensors completo | qwen-research | Hugging Face, con evaluacion publicada |
| Llama 3.2 3B Instruct | 3B | 128.000 tokens | Safetensors, GGUF | Llama 3.2 Community License | Hugging Face, ecosistema amplio |

La comparacion con Qwen2.5-3B-Instruct es la mas directa: aquel es un modelo alineado oficialmente y con evaluaciones publicadas, mientras que este adaptador es un experimento sin metricas. Frente a Llama 3.2 3B, la diferencia principal es la licencia (qwen-research es mas restrictiva para uso comercial) y la ausencia de variantes GGUF en este repositorio.

## Limitaciones y advertencias

- Modelo de 3B parametros: propenso a errores factuales y a alucinaciones, en especial con conocimiento especializado y en vietnamita, segun el propio autor.
- Dataset de SFT no publicado y de tamano reducido: riesgo de sobreajuste al estilo de los datos y de comportamiento inestable ante preguntas fuera de dominio.
- Sin evaluacion formal: no hay benchmarks ni comparacion con el modelo base, por lo que la calidad real del fine-tuning es desconocida.
- Licencia qwen-research heredada del modelo base: restringe el uso comercial; es necesario revisar la LICENSE de Qwen2.5-3B antes de cualquier despliegue productivo.
- El repositorio no contiene los pesos completos: es imprescindible descargar el modelo base y aplicar el adaptador, lo que anade complejidad operativa.
- El adaptador se entreno sobre una version cuantizada a 4 bits del base; fusionarlo con el base en bf16 puede introducir diferencias de comportamiento no documentadas.
- No apto para asesoramiento medico, legal o financiero sin supervision de un experto.
- Hereda todos los sesgos y limitaciones de Qwen2.5-3B, no mitigados de forma especifica.
- El autor desaconseja explicitamente su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhuyhoan2004/lab22-sft-mini
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Base cuantizada usada en entrenamiento: https://huggingface.co/unsloth/Qwen2.5-3B-bnb-4bit
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Informe tecnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Repositorio de TRL: https://github.com/huggingface/trl
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de PEFT: https://github.com/huggingface/peft
