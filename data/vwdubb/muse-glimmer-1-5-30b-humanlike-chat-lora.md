# vwdubb/Muse-Glimmer-1.5-30B-Humanlike-Chat-LoRA

## Resumen

Muse-Glimmer-1.5-30B-Humanlike-Chat-LoRA es un adaptador LoRA de rango 64 publicado por el usuario vwdubb que reproduce el fine-tune «Humanlike Chat» de mmprotest sobre el modelo base Meta Muse-Glimmer-1.5-30B. La fuente es a su vez una fine-tune sobre la release sin censura de OpenUncensored, de modo que el adaptador incorpora tanto la edición «uncensored» como la especialización conversacional. El objetivo es obtener respuestas más breves e informales en conversación cotidiana sin modificar el checkpoint base.

El adaptador se ha construido mediante la SVD de rango 64 de la delta de pesos en BF16 frente al checkpoint de Meta, capturando el 97,1 % de la varianza de dicha delta. Afecta a 260 proyecciones de atención y MLP en las capas 0-51 y omite 104 módulos idénticos byte a byte al base. Se distribuye en dos formatos: safetensors para PEFT/transformers (787 MB en float32) y GGUF F16 para llama.cpp (393,3 MB).

Su relevancia práctica es acotada: es un artefacto recién publicado (0 descargas, 0 likes) pensado para quien quiera aplicar el efecto de la fine-tune sobre el base sin descargar un checkpoint completo, o para研究和 auditar la delta de pesos de una fine-tune concreta. No hay ID de pipeline, idiomas ni licencia del adaptador declarados en la ficha, aunque el autor atribuye Apache 2.0 al modelo base y a la fine-tune fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de 52 capas con proyecciones de atención y MLP |
| Parametros totales | No disponible para el adaptador; el base se denomina 30B pero el recuento no está verificado |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en float32 (safetensors) y float16 (GGUF F16) |
| Idiomas soportados | No disponibles |
| Licencia | No declarada en la ficha; el autor indica que el modelo base y la fine-tune fuente son Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF (Muse-Glimmer-1.5-30B-Humanlike-Chat-LoRA-F16.gguf) |
| Rango LoRA / alpha | 64 por tensor editado; lora_alpha = 64 (scaling 1) |
| Modulos editados | 260 proyecciones q/k/v/o_proj y gate/up/down_proj en capas 0-51 |
| Modelo base | mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat (relación: adapter) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo sino un adaptador LoRA de rango 64 por tensor editado, con `lora_alpha = 64` y factor de escalado 1. Según la model card, se computó como la SVD de rango 64 de la delta de pesos en BF16 entre el checkpoint de Meta Muse-Glimmer-1.5-30B y la fine-tune de mmprotest, reteniendo el 97,1 % de la varianza de la delta. Las ediciones se concentran en 260 proyecciones de atención (`self_attn.q/k/v/o_proj`) y MLP (`mlp.gate/up/down_proj`) repartidas en las capas 0 a 51; 104 módulos resultaron idénticos byte a byte al base y se omitieron.

La información disponible no detalla la composición del dataset de la fine-tune original, el número de tokens empleados, ni si hubo etapas de RLHF o DPO. Sí se sabe que la fine-tune fuente parte de la release sin censura de OpenUncensored y que el adaptador reproduce tanto esa edición como la especialización de chat; por tanto, el efecto combinado sobre el base de Meta debe tratarse como un único desplazamiento en el espacio de pesos.

## Capacidades

- Generación de texto conversacional en estilo breve e informal, según la descripción del autor.
- Reproducción fiel del efecto de la fine-tune Humanlike Chat de mmprotest sobre el checkpoint de Meta.
- Aplicación composable: al ser un adaptador PEFT, puede cargarse sobre el base sin duplicar pesos completos.
- Carga en llama.cpp mediante `--lora` junto a un GGUF del modelo base.
- Capacidades heredadas del base (razonamiento, código, tool calling, contexto) no están documentadas en la información disponible.
- Compatibilidad con imágenes: el autor indica explícitamente que no ha probado con imágenes.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado rápido de un tono conversacional concreto: cargar el adaptador sobre Meta Muse-Glimmer-1.5-30B en transformers permite evaluar el estilo en minutos sin reentrenar ni descargar un checkpoint fine-tuneado completo.
- Despliegue en llama.cpp con memoria limitada: el GGUF LoRA de 393,3 MB se añade con `--lora` a un GGUF cuantizado del base, útil en equipos donde un checkpoint de 30B en FP16 no cabe pero una cuantización sí.
- Auditoría de deltas de fine-tune: el método de SVD de rango 64 con retención del 97,1 % de la varianza sirve como caso de estudio para analizar cómo se distribuye el cambio en capas 0-51.
- Experimentos de estilización de chatbots: el autor describe respuestas más cortas e informales, adecuado para comparar sistemáticamente longitud de respuesta y registro frente al base.
- Investigación sobre fine-tunes sin censura: el adaptador incorpora la edición de OpenUncensored, útil para estudiar el comportamiento de modelos con restricciones relajadas en entornos controlados de laboratorio.
- Integración en pipelines de evaluación de adaptadores: como se distribuye en ambos formatos (safetensors y GGUF), puede servir para verificar equivalencia numérica entre backends PEFT y llama.cpp.
- Ajuste de chat en agentes conversacionales: el estilo breve reduce tokens de salida, lo que puede interesar en aplicaciones con presupuesto de latencia estricto, siempre que se validen las capacidades base no documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM del adaptador: 787 MB en float32 (PEFT) y 393,3 MB en float16 (GGUF); hay que sumar la memoria del modelo base.
- El modelo base se denomina 30B, pero la información proporcionada advierte que el recuento de parámetros no está verificado, por lo que no se ofrece una estimación de VRAM del base.
- Para llama.cpp: se requiere un GGUF del base (el autor enlaza uno de bartowski) y cargar el adaptador con `--lora`.
- GPU recomendadas: no disponibles; dependen del tamaño real del base y de la cuantización elegida.
- Opciones de despliegue: PEFT con transformers (adaptador safetensors) y llama.cpp (adaptador GGUF F16). El autor indica que no se ha probado con vLLM ni con el `--adapter` de Basalt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vwdubb/Muse-Glimmer-1.5-30B-Humanlike-Chat-LoRA | LoRA rango 64 sobre 260 proyecciones de base 30B (no verificado) | No disponible | No declarada; base y fuente Apache 2.0 según el autor | 0 descargas, 0 likes | Adaptador, no checkpoint completo |
| mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat | 30B nominal (no verificado) | No disponible | Apache 2.0 según el autor | Checkpoint de referencia | Fine-tune fuente con estilo conversacional |
| Meta Muse-Glimmer-1.5-30B | 30B nominal (no verificado) | No disponible | No disponible en la información | Checkpoint base | Base original sin la edición conversacional |

No se dispone de alternativas equivalentes de la misma categoría con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes y creado el mismo día de la consulta: no hay evidencia de validación comunitaria ni de pruebas de calidad por terceros.
- La licencia del propio adaptador no está declarada en la ficha; la mención a Apache 2.0 corresponde al base y a la fine-tune fuente según el autor, no es una afirmación verificada.
- El modelo base y la fine-tune fuente proceden de una release «sin censura»: implica menor alineación de seguridad frente a rechazos en contenido sensible, con los riesgos asociados para uso en producción.
- Riesgo de alucinación y sesgos del base no evaluables con la información disponible; no hay benchmarks ni estudios de seguridad publicados.
- No probado con imágenes, por lo que las capacidades multimodales, si existen en el base, no están garantizadas.
- No probado con vLLM ni con el `--adapter` de Basalt; el soporte en servidores de inferencia de alto rendimiento queda por verificar.
- El recuento de 30B no está verificado; cualquier planificación de VRAM debe validarse antes de desplegar.
- Idiomas y longitud de contexto no declarados: evítese asumir coberturas multilingües o ventanas largas sin comprobación empírica.
- La delta se reconstruye con el 97,1 % de la varianza, por lo que la reproducción no es exacta respecto a la fine-tune original.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Humanlike-Chat-LoRA
- Modelo base (fine-tune fuente): https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Chat
- Checkpoint base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del base: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- adapter_model.safetensors: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Humanlike-Chat-LoRA/resolve/main/adapter_model.safetensors?download=true
- adapter_config.json: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Humanlike-Chat-LoRA/resolve/main/adapter_config.json?download=true
- GGUF F16 del adaptador: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Humanlike-Chat-LoRA/resolve/main/Muse-Glimmer-1.5-30B-Humanlike-Chat-LoRA-F16.gguf?download=true
