# ngounou-tp/nema-agro-gguf

## Resumen

NEMA-Agro es un ajuste fino (finetune) del modelo base Qwen3-4B-Base, desarrollado por el usuario ngounou-tp y orientado a tareas del sector agrícola en Camerún. Se distribuye como pesos GGUF ya fusionados con el LoRA original (ngounou-tp/nema-agro-lora), de modo que puede ejecutarse en CPU sin conexión a internet mediante llama.cpp u Ollama. El objetivo declarado es llevar asistencia técnica agrícola a cooperativas, agentes de extensión y dispositivos de gama media en entornos con conectividad limitada.

El modelo conserva la arquitectura transformer de Qwen3-4B-Base, con aproximadamente 4.022 millones de parámetros (4B) y licencia Apache 2.0. Se ofrece en dos cuantizaciones: Q4_K_M (2,5 GB) pensada para equipos con 8 GB de RAM y Q8_0 (4,3 GB) para equipos con 16 GB de RAM. Los idiomas declarados son francés e inglés.

Su relevancia actual radica en el enfoque de despliegue: un modelo de 4B cuantizado que cabe en un portátil o un teléfono reciente, sin dependencia de la nube, y con un formato de prompt específico (bloques `Task:` y `Context:`) que debe respetarse para obtener resultados alineados con el entrenamiento. No obstante, el repositorio no incluye datos de benchmarks propios en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | fr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer denso de 4B parámetros, sobre el que se aplicó un ajuste fino mediante LoRA (ngounou-tp/nema-agro-lora) y posteriormente se fusionaron los pesos y se convirtieron a GGUF. La conversión se realizó automáticamente mediante el flujo de publicación del proyecto con llama.cpp v1.1.1.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card indica que las peticiones deben comenzar con `Task: <task_name>.` seguido de la instrucción exacta usada en entrenamiento y un bloque `Context:` con los datos de referencia, lo que sugiere un entrenamiento orientado a tareas concretas con formato fijo. Los detalles de evaluación, limitaciones y la scorecard de seguridad se remiten a la model card principal del LoRA.

## Capacidades

- Generación de texto en francés e inglés orientada a dominio agrícola.
- Ejecución de tareas específicas mediante el formato `Task:` + `Context:` definido en prompts.md.
- Funcionamiento totalmente offline en CPU, sin necesidad de GPU ni conexión.
- Despliegue compatible con llama.cpp y Ollama (etiqueta `endpoints_compatible`).
- Conversación multi-turno (etiqueta `conversational`), aunque el formato de prompt está pensado para tareas concretas.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistencia a cooperativas agrícolas: un portátil en la sede de una cooperativa puede ejecutar el modelo Q4_K_M para responder consultas sobre cultivos y prácticas agrícolas sin conexión, usando el bloque `Context:` con datos locales de referencia.
- Agentes de extensión en campo: un técnico con un equipo de 8 GB de RAM puede consultar recomendaciones en francés o inglés directamente desde su PC, sin depender de la red.
- Despliegue en teléfonos recientes: la cuantización Q4_K_M (2,5 GB) permite ejecutar el modelo en dispositivos móviles con 8 GB de RAM mediante llama.cpp, útil en zonas rurales sin cobertura.
- Formación y consulta documental: con el formato `Task:` se pueden definir tareas de extracción o resumen sobre textos agrícolas incluidos en el bloque `Context:`, aprovechando el ajuste fino sobre el dominio.
- Prototipado de asistentes sectoriales: desarrolladores que necesiten un modelo pequeño y ligero para un vertical agrícola pueden partir de este GGUF y evaluar su comportamiento antes de escalar.
- Evaluación comparativa de cuantizaciones: el par Q4_K_M / Q8_0 permite medir la degradación de calidad frente al modelo evaluado, usando Q8_0 como referencia más fiel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite los resultados, limitaciones y la scorecard de seguridad a la model card principal del LoRA (ngounou-tp/nema-agro-lora), y advierte de que la cuantización puede reducir ligeramente las puntuaciones, siendo Q8_0 el archivo más cercano al modelo evaluado.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere unos 2,5 GB de pesos y está pensado para equipos con 8 GB de RAM; Q8_0 ocupa 4,3 GB y se recomienda para 16 GB de RAM.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecución en CPU. Cualquier GPU con suficiente memoria podría usarse vía llama.cpp, pero no hay datos de rendimiento.
- ¿Cabe en GPU de consumo? No hay datos oficiales; por tamaño, las cuantizaciones cabrían en GPUs de consumo con 8 GB o más de VRAM, pero no está verificado en la información disponible.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ngounou-tp/nema-agro-gguf:Q4_K_M`) y Ollama (`ollama run hf.co/ngounou-tp/nema-agro-gguf:Q4_K_M`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| NEMA-Agro (este) | 4B | no disponible | Apache 2.0 | GGUF | Agrícola, offline, fr/en |
| Qwen3-4B-Base | 4B | no disponible | Apache 2.0 | safetensors | Base generalista |
| Qwen3-4B (instruct) | 4B | no disponible | Apache 2.0 | safetensors/GGUF | Instrucciones generales |

La comparación directa con alternativas de la misma categoría (modelos pequeños especializados en agricultura y offline) no está disponible en la información proporcionada. Frente a su base Qwen3-4B-Base, NEMA-Agro añade especialización de dominio y formato de prompt, a costa de menor generalidad.

## Limitaciones y advertencias

- El modelo exige un formato de prompt estricto (`Task:` + `Context:`); usarlo fuera de ese esquema puede degradar la calidad de las respuestas.
- Solo se declaran francés e inglés; no hay soporte documentado de otros idiomas.
- La cuantización puede reducir ligeramente las puntuaciones respecto al modelo evaluado; Q8_0 es la opción más fiel.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible; la model card remite a la scorecard de seguridad del LoRA.
- La longitud de contexto no está especificada, lo que limita la planificación de cargas con documentos largos.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar la model card del LoRA para condiciones adicionales y resultados de evaluación.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngounou-tp/nema-agro-gguf
- LoRA base y model card principal: https://huggingface.co/ngounou-tp/nema-agro-lora
- Prompts de entrenamiento: https://huggingface.co/ngounou-tp/nema-agro-lora/blob/main/prompts.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
