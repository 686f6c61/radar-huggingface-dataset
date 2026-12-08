# nepetai/Ivis-N1.4-1.5B-GGUF

## Resumen

Ivis-N1.4-1.5B es un modelo de lenguaje de 1.500 millones de parámetros desarrollado por Nepetai AI Research (Al-Hasan Al-Mazhani, Yeda, Arabia Saudí) en colaboración con Qissat Najah. Se presenta como un modelo de la familia de agentes Ivis-N1.4, construido sobre una arquitectura híbrida que combina Mamba-2, Transformer con atención GQA y un MoE disperso, y está especializado en diseño web profesional (HTML5, Tailwind CSS, React, Node.js, SQL) y gestión de tiendas de comercio electrónico mediante llamadas a herramientas en JSON.

El modelo se distribuye en formato GGUF con cuantización Q6_K (1,12 GB), lo que lo sitúa en el rango de despliegue en CPU y portátiles convencionales con 4-8 GB de RAM. Declara una ventana de contexto de 128K tokens y soporte para árabe, inglés, francés, español y alemán. La licencia es Apache 2.0, derivada de IBM Granite 4.0-h-1b.

La relevancia actual del modelo radica en su propuesta de ejecución en hardware modesto con contexto largo y capacidades de agente, aunque la información pública disponible es escasa y la model card contiene afirmaciones que no se pueden verificar de forma independiente (arquitectura híbrida, contexto de 128K), por lo que conviene tratarlas con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Transformer (GQA) + MoE disperso (según model card) |
| Parametros totales | 1.461.538.368 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (según model card) |
| Tipos de cuantizacion | GGUF Q6_K (única publicada en el repo) |
| Idiomas soportados | ar, en, fr, es, de |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el recuento de parámetros) |

## Arquitectura y entrenamiento

La model card describe una arquitectura híbrida que combina capas Mamba-2 (modelo de espacio de estados) con capas Transformer de atención con consultas agrupadas (GQA) y un componente de mezcla de expertos (MoE) disperso. No se especifica el número de parámetros activos por token, la distribución de capas ni la configuración del enrutador MoE. El modelo base declarado en la model card es nepetai/Ivis-N1.2-nano-base, mientras que los metadatos de Hugging Face indican ibm-granite/granite-4.0-h-1b como modelo base; esta discrepancia no se resuelve en la información disponible.

No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones de decodificación (especulativa, atención lineal, etc.) más allá de la propia arquitectura híbrida declarada.

## Capacidades

- Generación de texto conversacional en cinco idiomas (árabe, inglés, francés, español y alemán).
- Especialización declarada en diseño web: HTML5, Tailwind CSS, React, Node.js y SQL.
- Gestión de comercio electrónico mediante llamadas a herramientas estructuradas en JSON (etiqueta tool_call).
- Soporte de agentes y razonamiento multi-paso (según los tags agent y conversational).
- Capacidad de ejecución en CPU y portátiles con 4-8 GB de RAM gracias al formato GGUF Q6_K.
- Ventana de contexto declarada de 128K tokens, adecuada para conversaciones largas y documentos extensos.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Asistente de diseño web: el modelo puede generar componentes en HTML5 y Tailwind CSS, así como esbozar estructuras de React y consultas SQL, gracias a su especialización declarada en estas tecnologías.
- Gestión de tienda de comercio electrónico: emite llamadas a herramientas en JSON para consultar inventario, crear pedidos o actualizar catálogos, integrándose en un backend Node.js.
- Agente de atención al cliente multi-turno: la ventana de 128K tokens permite mantener contexto de conversaciones largas con historial de pedidos y catálogo.
- Despliegue en entornos con recursos limitados: al ejecutarse con llama.cpp u Ollama en CPU con 4-8 GB de RAM, sirve para prototipos y demos en portátiles sin GPU.
- Generación de documentación técnica multilingüe: cubre árabe, inglés, francés, español y alemán, útil para equipos internacionales.
- Automatización de tareas de back-office: con tool calling estructurado, puede encadenar pasos para actualizar bases de datos SQL o generar informes a partir de datos de la tienda.
- Chatbot embebido en aplicaciones web: su tamaño reducido y formato GGUF facilitan la integración en servicios ligeros con latencia aceptable en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q6_K ocupa 1,12 GB; con overhead de contexto se recomienda al menos 2-4 GB de RAM para ventanas moderadas y 8 GB para contextos largos.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 4 GB o más (GTX 1650, RTX 3050, RTX 4060) puede alojarlo, aunque el modelo está orientado a CPU.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer actuales; también en CPU y portátiles con 4-8 GB de RAM.
- Opciones de despliegue: Ollama (ollama run hf.co/nepetai/Ivis-N1.4-1.5B-GGUF), llama.cpp (llama-server), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; la model card afirma "alto rendimiento en CPU simples" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ivis-N1.4-1.5B | 1,46B | 128K (declarado) | Apache 2.0 | GGUF | Especializado en web y e-commerce |
| IBM Granite 4.0-h-1b | ~1B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base declarado en metadatos |
| Qwen2.5-1.5B | 1,5B | 32K | Apache 2.0 | safetensors, GGUF | Referencia generalista de tamaño similar |
| Llama 3.2-1B | 1,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Referencia generalista con contexto largo |

Las cifras de rendimiento comparativo no están disponibles para Ivis-N1.4-1.5B, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No se han publicado evaluaciones independientes de sesgos, alucinación ni calidad; las capacidades declaradas en la model card no están verificadas.
- Existe una discrepancia entre el modelo base indicado en la model card (nepetai/Ivis-N1.2-nano-base) y el de los metadatos (ibm-granite/granite-4.0-h-1b), lo que dificulta trazar el linaje del entrenamiento.
- La arquitectura híbrida Mamba-2 + MoE declarada no se puede confirmar a partir del recuento de parámetros ni de la información pública.
- El contexto de 128K es una afirmación del autor; en la práctica, la ventana efectiva con llama.cpp suele limitarse a la configurada en el servidor (-c 8192 en el ejemplo de la model card).
- El modelo está especializado en un dominio estrecho (diseño web y e-commerce); su rendimiento en tareas generales puede ser inferior al de modelos generalistas del mismo tamaño.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de IBM Granite conviene revisar las condiciones del modelo base.
- El repositorio tiene pocas descargas (660) y ningún "like", lo que sugiere una validación comunitaria muy limitada.
- Riesgo de alucinación en la generación de código y en llamadas a herramientas JSON; se recomienda validación estructural en producción.

## Enlaces

- Hugging Face: https://huggingface.co/nepetai/Ivis-N1.4-1.5B-GGUF
- Modelo base (metadatos): https://huggingface.co/ibm-granite/granite-4.0-h-1b
- GitHub del autor: https://github.com/HassanTech1
- LinkedIn del autor: https://www.linkedin.com/in/alhasan-almazhani-9a78b4245/
- Zenodo: https://zenodo.org/records/24629843
