# nhuyhoan2004/day21-qwen35-finetuning-lora

## Resumen

El modelo `nhuyhoan2004/day21-qwen35-finetuning-lora` es un adaptador LoRA (PEFT) entrenado mediante SFT con la librería TRL sobre el modelo base `unsloth/Qwen3.5-4B`, un re-upload de `Qwen/Qwen3.5-4B`. Lo publica el usuario nhuyhoan2004 como experimento formativo (el identificador "day21" sugiere un programa de aprendizaje estructurado) y el propio autor lo etiqueta explicitamente como una version de prueba no evaluada, no apta para produccion.

El interes tecnico del artefacto no reside en el adaptador en si (cuyos datos de entrenamiento, hiperparametros y dataset no se han publicado), sino en que documenta el flujo de trabajo con la familia Qwen3.5: el modelo base es multimodal (incluye vision encoder), soporta modo de razonamiento con etiquetas think y requiere versiones recientes de `transformers` para cargarse. El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no los del modelo base.

Se trata, por tanto, de una ficha de referencia para quien quiera reproducir el pipeline de fine-tuning LoRA sobre Qwen3.5-4B o evaluar si este adaptador concreto aporta algo sobre el base. Cualquier uso en produccion exige una evaluacion manual previa, dado que no existe ningun benchmark publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only multimodal Qwen3.5-4B |
| Parametros totales | no disponible (el adaptador ocupa 0,1 GB; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el repo solo contiene el adaptador en safetensors) |
| Idiomas soportados | no disponible (el autor no los declara; el ejemplo de uso esta en vietnamita) |
| Licencia | Apache-2.0 (heredada del base Qwen3.5-4B) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en su repo original |
| Libreria | peft (PEFT 0.20.0 durante el entrenamiento) |
| Metodo de entrenamiento | SFT con TRL |
| Modelo base | unsloth/Qwen3.5-4B (re-upload de Qwen/Qwen3.5-4B) |
| Tamano del repo | 0,1 GB |
| Descargas / likes | 28 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros con capacidad multimodal (vision encoder integrado en el modelo base). El autor aclara que el adaptador esta registrado para text-generation y no se ha probado con entradas de imagen, por lo que la via multimodal del base queda, en la practica, sin validar en esta version.

El entrenamiento consistio en un SFT con TRL sobre el base de Unsloth, con PEFT 0.20.0. No se han publicado el dataset, su procedencia, numero de muestras, idioma, ni los hiperparametros (rank LoRA, alpha, learning rate, batch size, epocas). Tampoco hay informacion sobre si se congelaron capas, que modulos se adaptaron (q_proj, v_proj, etc.) ni si se uso RLHF o DPO posterior. Esta ausencia de trazabilidad es la limitacion principal del artefacto: sin conocer los datos no se puede caracterizar el sesgo ni el dominio de especializacion del adaptador.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno, heredadas del base Qwen3.5-4B.
- Modo de razonamiento con etiquetas think, activado por defecto en Qwen3.5; se desactiva con `enable_thinking=False` en `apply_chat_template`. Qwen3.5 no soporta los conmutadores `/think` y `/nothink` de Qwen3.
- Capacidad multimodal teorica (vision) heredada del base, pero no verificada con este adaptador segun el autor.
- Soporte de plantilla de chat mediante `apply_chat_template` con `add_generation_prompt=True`.
- Tool calling y function calling: no confirmado en la informacion disponible para este adaptador.
- Razonamiento multi-paso y uso como agente: no evaluado.
- Capacidades multilingues: no declaradas; el unico ejemplo de la model card esta en vietnamita.
- Generacion de codigo y matematicas: no evaluado.

## Casos de uso

- Reproduccion de pipelines de fine-tuning LoRA: sirve como referencia practica para montar un SFT con TRL y PEFT sobre Qwen3.5-4B, incluyendo el manejo de la plantilla de chat y del modo thinking.
- Prototipado de asistentes conversacionales en vietnamita: el ejemplo de la model card sugiere un uso en ese idioma; valido para demos internas, no para atencion al cliente en produccion sin evaluacion previa.
- Experimentacion academica con adaptadores de bajo rango: util para comparar el comportamiento del base con y sin adaptador en tareas acotadas y medir deriva del modo de razonamiento.
- Base para un segundo ciclo de fine-tuning: al ser un adaptador PEFT ligero (0,1 GB), se puede combinar o continuar entrenando con recursos modestos antes de decidir si merece la pena.
- Evaluacion de la interaccion entre SFT y modo thinking: el autor advierte que el adaptador puede alterar el comportamiento de razonamiento del base, lo que lo convierte en un caso de estudio para medir ese efecto con y sin `enable_thinking`.
- Docencia y formacion en IA open source: el identificador "day21" y la estructura del repo lo hacen adecuado como material de un curso o reto de fine-tuning, no como componente de un sistema real.
- Pruebas de integracion con `transformers` y PEFT: util para verificar que el entorno tiene versiones compatibles con la arquitectura Qwen3.5 antes de abordar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no se ha ejecutado en ningun benchmark y que no hay comparacion cuantitativa con el modelo base.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB; el coste real de inferencia lo determina el base Qwen3.5-4B.
- VRAM estimada para el base en bfloat16: en torno a 8-9 GB para pesos, mas overhead de activaciones y cache KV; con cuantizacion de 4 bits cabria en GPUs de 6-8 GB, aunque no se han publicado cuantizaciones de este adaptador.
- GPU recomendadas: A100 o H100 para despliegue concurrente; RTX 4090 (24 GB) para desarrollo e inferencia en bf16 con margen; RTX 3090/4080 (16-24 GB) viables.
- Cabe en GPU de consumo: si, en el rango de 8 GB en adelante con cuantizacion, y en 16-24 GB en bf16.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama si se generan pesos fusionados en GGUF (no publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| nhuyhoan2004/day21-qwen35-finetuning-lora | adaptador sobre 4B | no disponible | safetensors (LoRA) | Apache-2.0 | experimental, sin benchmarks |
| unsloth/Qwen3.5-4B (base) | 4B | no disponible en la informacion | safetensors | Apache-2.0 | base oficial re-subido, multimodal |
| Qwen/Qwen3.5-4B (original) | 4B | no disponible en la informacion | safetensors | Apache-2.0 | modelo oficial de referencia |
| Adaptadores LoRA genericos sobre modelos de 3-4B | adaptador | depende del base | safetensors (LoRA) | variable | habitualmente sin evaluacion publicada |

La comparacion relevante es contra el propio base: el adaptador no aporta mejoras documentadas y su unico valor diferencial demostrable es el ajuste SFT, cuyos datos se desconocen. Frente a otros adaptadores LoRA de la comunidad, comparte el mismo problema de trazabilidad.

## Limitaciones y advertencias

- Modelo no evaluado: el autor lo declara explicitamente como version de prueba y desaconseja su uso en produccion.
- Dataset de SFT no publicado: no se puede evaluar cobertura, sesgos ni dominio de especializacion.
- Hiperparametros no publicados: imposibilita la reproducibilidad del entrenamiento.
- Riesgo de alucinacion: un modelo de 4B puede generar informacion falsa con fluidez; el autor lo advierte de forma explicita.
- Deriva del modo thinking: el adaptador puede alterar el comportamiento de razonamiento del base; se recomienda probar con `enable_thinking=True` y `False`.
- Vision no validada: aunque el base es multimodal, el adaptador no se ha probado con imagenes.
- Idiomas no declarados: el unico ejemplo esta en vietnamita; el rendimiento en castellano es desconocido.
- Licencia Apache-2.0: permite uso comercial, pero se heredan las condiciones y limitaciones del base Qwen3.5-4B.
- No apto para asesoramiento medico, legal o financiero sin supervision de un experto.
- Hereda todos los sesgos y limitaciones del base Qwen3.5-4B, que no se detallan en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nhuyhoan2004/day21-qwen35-finetuning-lora
- Modelo base (re-upload): https://huggingface.co/unsloth/Qwen3.5-4B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Documentacion de Transformers: https://huggingface.co/docs/transformers
