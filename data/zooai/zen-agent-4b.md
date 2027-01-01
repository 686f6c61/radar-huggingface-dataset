# zooai/zen-agent-4b

## Resumen

zen-agent-4b es un modelo de lenguaje open-weight de 4.022.468.096 parámetros orientado a generación de texto con capacidades agénticas, publicado por Zoo Labs Foundation en su edición "Zoo Edition" a partir del modelo canónico `zenlm/zen-agent-4b`, co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation (501(c)(3)). Se presenta como una versión derivada para investigación colectiva y evolución federada en zoo.network.

El modelo está etiquetado para `text-generation`, tool use, function calling y uso conversacional, y se distribuye bajo licencia Apache-2.0 con pesos en safetensors y GGUF. Su propósito declarado es servir como modelo compacto de 4B para flujos agénticos y llamadas a herramientas.

La información pública disponible es escasa: la model card no detalla arquitectura interna, longitud de contexto, datos de entrenamiento ni benchmarks. Los metadatos del Hub muestran la etiqueta `qwen3`, lo que sugiere una base de la familia Qwen3, pero este dato no se confirma en el texto de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta Hub `qwen3`; familia sugerida no confirmada en la model card) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se distribuyen ficheros GGUF; no se enumeran niveles concretos) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Los metadatos del repositorio incluyen la etiqueta `qwen3` y el campo `base_model: zenlm/zen-agent-4b` con relación `finetune`, lo que indica que `zooai/zen-agent-4b` es un fine-tune derivado del modelo canónico `zenlm/zen-agent-4b`. No se especifica si la base es un transformer denso o MoE.

Tampoco se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La etiqueta `imatrix` sugiere que las cuantizaciones GGUF se generaron empleando matrices de importancia, pero no se detalla el procedimiento. El modelo se describe genéricamente como un modello compacto para tool calling y flujos agénticos dentro de la suite Zen LM.

## Capacidades

- Generación de texto en inglés.
- Soporte de tool calling y function calling (etiquetas `agent`, `function-calling` y `tool-use`).
- Orientado a flujos agénticos y uso conversacional.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`).
- No se documentan capacidades de visión, audio, razonamiento extendido, modo "thinking" ni decodificación especulativa.
- Compatibilidad con Transformers y text-generation-inference; el repositorio incluye el tag `endpoints_compatible`.

## Casos de uso

- Orquestación de herramientas en agentes: el modelo está etiquetado explícitamente para tool use y function calling, por lo que puede actuar como planificador de llamadas a APIs en pipelines agénticos de 4B parámetros, adecuado cuando se busca bajo coste de inferencia.
- Atención al cliente automatizada en inglés: con un modelo compacto de 4B y formato GGUF puede desplegarse en entornos con recursos limitados para gestionar conversaciones multi-turno; la longitud de contexto no está documentada, así que habría que validarla antes de producción.
- Automatización de tareas internas con function calling: integración en scripts o backends que requieran decidir qué función invocar y con qué argumentos, aprovechando la licencia Apache-2.0 para uso comercial.
- Investigación federada y DeAI/DeSci: la edición Zoo está pensada para investigación colectiva y evolución federada en zoo.network, por lo que encaja en experimentos de fine-tuning colaborativo o evaluación comparativa de modelos derivados.
- Prototipado rápido en local: la disponibilidad de pesos GGUF permite probar el modelo con llama.cpp u Ollama en estaciones de trabajo sin GPU de datacenter.
- Base para fine-tunes de dominio: al ser un fine-tune de `zenlm/zen-agent-4b` con licencia Apache-2.0, puede servir de punto de partida para adaptaciones específicas en inglés con requisitos de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 8-9 GB solo para pesos (4.022.468.096 parámetros × 2 bytes), más overhead de contexto y KV cache; no disponible la cifra oficial.
- En cuantización GGUF de 8 bits: aproximadamente 4-5 GB de VRAM; en 4 bits, aproximadamente 2,5-3 GB, según el nivel elegido (los niveles concretos publicados no se detallan).
- GPU recomendadas: no se especifican; por tamaño, el modelo cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090 (en fp16) y en GPUs de datacenter como A10, L4, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en cualquier tarjeta con 8 GB o más en cuantización de 4-8 bits, aunque estos valores son estimaciones basadas en el número de parámetros y no en documentación del autor.
- Opciones de despliegue: Transformers (código de ejemplo en la model card), text-generation-inference (tag `endpoints_compatible`), llama.cpp/Ollama mediante los ficheros GGUF publicados; vLLM no se menciona explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de contexto del modelo, por lo que la comparación se limita a parámetros, licencia e idioma.

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| zooai/zen-agent-4b | 4,02B | no disponible | Apache-2.0 | en | Fine-tune de zenlm/zen-agent-4b; GGUF y safetensors |
| zenlm/zen-agent-4b | no disponible en la información | no disponible | no disponible en la información | no disponible | Modelo canónico del que deriva |
| Alternativas de 4B (p. ej. familia Qwen3 4B) | 4B (referencia) | no disponible en esta ficha | no disponible en esta ficha | no disponible | La etiqueta `qwen3` sugiere relación, pero no se confirma |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al estar entrenado solo en inglés, el rendimiento en otros idiomas no está garantizado.
- No hay datos de benchmarks ni de evaluación de alucinaciones; en producción debe validarse contra casos reales antes de confiar en sus llamadas a herramientas.
- La longitud de contexto no está indicada, lo que impide planificar aplicaciones con ventanas largas sin medirla.
- El modelo es una edición derivada ("Zoo Edition") de `zenlm/zen-agent-4b`; conviene revisar el repositorio canónico y el fichero `NOTICE` para conocer el alcance exacto de la licencia Apache-2.0 y de las atribuciones.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE.
- Al no documentarse la arquitectura ni los datos de entrenamiento, las garantías sobre robustez frente a prompt injection en escenarios de tool calling son desconocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se publicó el 1 de enero de 2027, lo que implica una validación comunitaria muy limitada.

## Enlaces

- Página en Hugging Face: https://huggingface.co/zooai/zen-agent-4b
- Modelo canónico: https://huggingface.co/zenlm/zen-agent-4b
- Colección Zen Agent: https://huggingface.co/collections/zenlm/zen-agent-tool-use-at-4b
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
