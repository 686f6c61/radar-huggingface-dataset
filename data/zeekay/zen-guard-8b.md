# zeekay/zen-guard-8b

## Resumen

Zen Guard (Safety Classifier) es un clasificador de seguridad de contenido y guardarraíl de políticas para moderación previa y posterior a la generación. Lo desarrollan Hanzo AI, Inc. y Zoo Labs Foundation como parte de la suite especializada Zen LM, y esta ficha corresponde a la edición de investigación personal de Zach Kelling (zeekay), un fork derivado del maestro canónico `zenlm/zen-guard-8b`.

El modelo se distribuye con 5.779.996.672 parámetros en pesos y un tamaño de repositorio de 11,6 GB, lo que lo sitúa en la categoría de 6B de facto. Aunque la etiqueta de pipeline del Hub es `text-generation`, las etiquetas del autor lo declaran como `text-classification` orientado a moderación, lo que implica una doble naturaleza: se carga como modelo de lenguaje causal, pero su uso previsto es la clasificación de contenido conforme a políticas.

Su relevancia radica en que ofrece un guardarraíl de pesos abiertos bajo licencia Apache-2.0, utilizable tanto en puntos de control de entrada de prompt como en la verificación de salidas generadas por otros modelos, sin depender de API externas de moderación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe la arquitectura interna; se infiere transformer causal por el uso de `AutoModelForCausalLM`) |
| Parámetros totales | 5.779.996.672 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repositorio publica pesos en safetensors; la model card no enumera cuantizaciones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`; tamaño de repositorio 11,6 GB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, el número de capas, los mecanismos de atención ni la innovación técnica del modelo. Los metadatos del Hub indican que se carga con `AutoModelForCausalLM` de `transformers`, lo que confirma una interfaz de modelo de lenguaje causal con stack de Hugging Face y pesos en safetensors. El código de inicio rápido carga el modelo con `torch_dtype="auto"` y `device_map="auto"`.

Tampoco se detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de alineamiento como RLHF, DPO o RL. Se especifica únicamente que es un fine-tune: la relación `base_model_relation: finetune` y el campo `base_model: zenlm/zen-guard-8b` indican que esta edición de investigación se deriva del maestro canónico mediante ajuste fino. Los campos `vision` y `cross-human` del checkpoint, junto por el avatar de Palestina en la model card, sugieren un dataset y un intento de alineamiento con sesgos ideológicos o políticos, aunque no hay datos públicos que lo cuantifiquen.

## Capacidades

- Clasificación de contenido y moderación de políticas, en uso previo y posterior a la generación.
- Detección de contenido no seguro o contrario a políticas, según las etiquetas `safety`, `moderation` y `content-classification`.
- Generación de texto causal mediante `AutoModelForCausalLM` / `AutoTokenizer`, con utilidades de stack `transformers`.
- Uso en conversaciones y clasificación de contexto conversacional (`conversational` en las etiquetas).
- Idiomas: únicamente inglés.
- Soporte de tool calling, agentes, multi-step reasoning, visión, audio o modo de razonamiento: no disponible (no se menciona en la model card).

## Casos de uso

- Moderación de prompts en producción: el modelo se usa como puerta de entrada antes de enviar una petición a un LLM generativo, clasificando el texto y bloqueando peticiones no conformes a la política. Es adecuado porque el modelo está entrenado específicamente para tareas de seguridad y moderación.
- Verificación de salidas generadas: tras la respuesta de otro modelo, Zen Guard evalúa el texto resultante y actúa como filtro de salida para evitar la publicación de contenido dañino. Su diseño de guardarraíl previo y posterior cubre ambos extremos del pipeline.
- Sistemas de atención al cliente automatizada: se integra en el flujo de mensajes de usuario para clasificar solicitudes sensibles antes de que un bot responda, reduciendo el riesgo de respuestas inapropiadas en conversaciones multi-turno (la longitud de contexto no está documentada, por lo que conviene validar el límite en pruebas).
- Moderación de contenido generado por usuarios en plataformas: clasificación por lotes de comentarios, publicaciones o mensajes para priorizar revisiones humanas, con despliegue local en `transformers` sin depender de servicios de terceros.
- Filtrado en pipelines de datos de entrenamiento: el modelo sirve para etiquetar y descartar muestras de datasets propios antes de entrenar o ajustar otros modelos, gracias a su licencia Apache-2.0 y a la disponibilidad de pesos safetensors.
- Investigación sobre alineamiento y seguridad: al ser una edición de investigación fork del maestro canónico, permite comparar comportamientos de clasificación entre derivados y analizar sesgos introducidos por ajustes finos.
- Guardarraíl en aplicaciones con inferencia local: se puede desplegar en servidores propios junto a otros modelos de la suite Zen para construir un sistema de moderación sin exposición de datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Como referencia de orden de magnitud, con 5.779.996.672 parámetros, en fp16 se necesitan del orden de 11-12 GB de VRAM solo para los pesos, más overhead de activaciones y caché KV; en cuantizaciones de 8 bits o 4 bits el requisito baja aproximadamente a la mitad y a una cuarta parte, respectivamente (estimación basada en el conteo de parámetros, no en datos publicados).
- GPU recomendadas: no disponible. Por tamaño, cabría en GPU con 16 GB o más en fp16; no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente sí en GPU consumer de 16 GB o más en fp16 (por ejemplo, RTX 4080/4090) y en tarjetas de 8 GB con cuantización de 4 bits; no está confirmado por el autor.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"` (método documentado). vLLM, llama.cpp, Ollama y TGI no se mencionan en la información proporcionada; no hay formato GGUF publicado en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zeekay/zen-guard-8b | 5.779.996.672 | no disponible | Apache-2.0 | Hugging Face (safetensors, `transformers`) | Fork de investigación de zenlm/zen-guard-8b |
| zenlm/zen-guard-8b | no disponible en esta ficha | no disponible | Apache-2.0 (según la model card) | Hugging Face | Maestro canónico del que deriva este modelo |
| zenlm/zen-guard | no disponible en esta ficha | no disponible | no disponible | Hugging Face | Variante más pequeña de la suite Zen Guard |
| zenlm/zen-guard-gen-8b | no disponible en esta ficha | no disponible | no disponible | Hugging Face | Variante de generación de la familia |
| zenlm/zen-guard-stream | no disponible en esta ficha | no disponible | no disponible | Hugging Face | Variante orientada a streaming |

No se dispone de datos de benchmarks ni de especificaciones completas de las alternativas de la misma familia, por lo que la comparación se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- El modelo solo soporta inglés; cualquier contenido en otros idiomas queda fuera de su ámbito declarado.
- No se documentan sesgos, pero el contexto del autor (edición personal de investigación y avatar de Palestina en la model card) sugiere posibles sesgos políticos o ideológicos no cuantificados; conviene auditar su comportamiento antes de uso en producción.
- Riesgo de alucinación y de falsos positivos/negativos en clasificación: no hay métricas publicadas de precisión, recall ni tasas de error.
- No se especifica la longitud de contexto; en sistemas conversacionales de varios turnos puede truncar información o degradar la clasificación.
- Aunque la licencia es Apache-2.0, la model card remite a `LICENSE` y `NOTICE` del repositorio; conviene revisar ambos ficheros antes de uso comercial.
- Al ser un fork de un maestro canónico, puede divergir del mismo en comportamiento y no recibir actualizaciones; para producción se recomienda evaluar el maestro `zenlm/zen-guard-8b`.
- El pipeline declarado en el Hub (`text-generation`) no coincide con la tarea declarada por el autor (`text-classification`); hay que adaptar la integración (por ejemplo, usar la salida como logits de clasificación) y validar el formato esperado.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ) en la información disponible, lo que limita el despliegue en entornos con poca VRAM sin trabajo adicional de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen-guard-8b
- Modelo base: https://huggingface.co/zenlm/zen-guard-8b
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog de Zen LM: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Colección Zen Guard Classifier: https://huggingface.co/collections/zenlm/zen-3-guard-safety-classification
- Colección Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Zen Guard: https://huggingface.co/zenlm/zen-guard
- Zen Guard Gen 8B: https://huggingface.co/zenlm/zen-guard-gen-8b
- Zen Guard Stream: https://huggingface.co/zenlm/zen-guard-stream
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil del autor: https://zeekay.io y https://blog.zeekay.io
