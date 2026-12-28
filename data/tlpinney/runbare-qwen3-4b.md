# tlpinney/runbare-qwen3-4b

## Resumen

runbare-qwen3-4b es un paquete de inferencia local que distribuye el modelo Qwen3-4B-Instruct-2507 (4.022.468.096 parámetros) cuantizado a 4 bits y optimizado para ejecutarse en Macs con Apple Silicon mediante Metal. Lo publica el desarrollador tlpinney dentro del proyecto runbare, un servidor de modelos open source para Macs y GPUs NVIDIA que carga el modelo bajo demanda y libera la memoria al terminar, con compatibilidad con clientes OpenAI, Ollama y Anthropic.

El paquete no es un modelo nuevo, sino un empaquetado específico: incluye los pesos del modelo base en formato GGUF, un modelo borrador EAGLE-3 para decodificación especulativa y un kernel de aproximadamente 7 KB que ejecuta el modelo dentro de una máquina virtual mínima sin sistema operativo, delegando el cálculo pesado en la GPU del Mac. La longitud de contexto declarada es de 32K tokens.

Su relevancia radica en ofrecer una alternativa de despliegue local en Apple Silicon con integración inmediata en herramientas estándar (API local en http://127.0.0.1:8080), manteniendo la licencia Apache 2.0 tanto del modelo base como del borrador. El repo ocupa 9,7 GB y acumula 508 descargas desde su creación el 1 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Instruct-2507); no se detallan capas ni configuración interna |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 4 bits (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado para runbare); incluye modelo borrador EAGLE-3 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B-Instruct-2507, un transformer de 4.022.468.096 parámetros publicado por el equipo Qwen, con ajuste instructivo para conversación. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el ajuste del modelo base.

La innovación del paquete reside en la capa de inferencia: un modelo borrador EAGLE-3 (taobao-mnn/Qwen3-4B-Instruct-2507-Eagle3) que actúa como draft model para decodificación especulativa, reduciendo el número de pasos secuenciales; una cuantización imatrix a 4 bits; y un kernel de unos 7 KB que ejecuta el modelo en una pequeña máquina virtual sin sistema operativo interno, usando la GPU del Mac (Metal) para el cálculo. El motor es open source y se encuentra en engines/qwen3_hvf del repositorio de runbare. En Linux con GPU NVIDIA, el autor indica que los ficheros incluidos en este repo requieren un motor no incluido en la versión pública, y recomienda usar un GGUF con el motor CUDA de runbare.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (heredadas de Qwen3-4B-Instruct-2507; el listado de idiomas no está disponible en el repo).
- Razonamiento y resolución de tareas instructivas propias de un modelo ajustado para instrucciones.
- Generación y asistencia con código, según las capacidades del modelo base Qwen3.
- Compatibilidad con clientes OpenAI, Ollama y Anthropic a través del servidor local de runbare.
- Carga y descarga automática de memoria por invocación (model loading on demand).
- Decodificación especulativa mediante el borrador EAGLE-3 incluido para acelerar la generación.
- Ejecución local en Apple Silicon con aceleración Metal.
- Capacidades de tool calling, agentes y reasoning de múltiples pasos: no especificadas en la información proporcionada para este paquete.

## Casos de uso

- Asistente de chat local en Mac: se instala runbare, se descarga el modelo (unos 2,8 GB) con "bare pull qwen3-4b" y se conversa con "bare chat"; encaja en desarrolladores que quieren un LLM privado offline sin depender de la nube.
- Prototipado de aplicaciones con API compatible OpenAI: cualquier app puede apuntar a http://127.0.0.1:8080 usando el cliente de OpenAI sin cambios de código, útil para probar prompts y flujos antes de migrar a producción.
- Sustitución local de Ollama o Anthropic en flujos existentes: runbare acepta clientes de ambos ecosistemas, lo que permite reutilizar integraciones ya escritas en herramientas de desarrollo.
- Generación de texto y redacción técnica tras procesos de empresa: con 32K tokens de contexto se pueden procesar documentos medianos (especificaciones, informes) y resumirlos o reformularlos en local.
- Evaluación rápida de cuantizaciones en Apple Silicon: el paquete permite comparar la calidad y velocidad de un Qwen3-4B a 4 bits con decodificación especulativa frente a otras cuantizaciones sin infraestructura adicional.
- Experimentación docente e investigación: el kernel y el motor son open source (engines/qwen3_hvf) y el peso total es pequeño, lo que facilita estudiar cómo se ejecuta un LLM sobre Metal y cómo un borrador EAGLE-3 acelera la decodificación.
- Herramientas internas de documentación: aplicaciones de escritorio para Mac que necesitan completar texto o generar resúmenes sin salida a Internet, aprovechando la carga y descarga automática de memoria del servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño de descarga del paquete: aproximadamente 2,8 GB (cuantización a 4 bits); tamaño del repo en el Hub: 9,7 GB.
- VRAM/unified memory estimada: no disponible de forma explícita; con 4 bits y 4.022.468.096 parámetros el peso ocupa en torno a 2 GB, más el borrador EAGLE-3 y el contexto de 32K, por lo que se recomienda al menos 8-16 GB de memoria unificada en Apple Silicon (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: Apple Silicon con Metal (objetivo principal); en Linux con GPU NVIDIA el paquete no está pensado para ese entorno y el autor recomienda el motor CUDA de runbare con un GGUF.
- Compatibilidad con GPU de consumo: orientado a Macs con chips de la serie M; no se detalla una lista de modelos concretos.
- Opciones de despliegue: servidor runbare (instalación mediante script de curl o Homebrew: brew install tlpinney/tap/runbare); API local en http://127.0.0.1:8080; clientes OpenAI, Ollama y Anthropic compatibles. vLLM, llama.cpp, Ollama nativo o TGI no se mencionan como rutas de despliegue de este paquete.
- Latencia y throughput: no disponibles en la información proporcionada; el uso de EAGLE-3 sugiere mejora en velocidad de generación, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| runbare-qwen3-4b (tlpinney) | 4.022.468.096 | 32K | 4 bits GGUF + borrador EAGLE-3 | Apache 2.0 | Despliegue local en Apple Silicon |
| Qwen/Qwen3-4B-Instruct-2507 | 4B (según nombre) | no disponible en la información | safetensors/GGUF según distribución del autor | Apache 2.0 | Modelo base instructivo |
| taobao-mnn/Qwen3-4B-Instruct-2507-Eagle3 | no disponible | no disponible | borrador EAGLE-3 | Apache 2.0 | Modelo borrador para decodificación especulativa |

Otras alternativas de la misma categoría (modelos de 4B cuantizados para local) no están descritas en la información disponible.

## Limitaciones y advertencias

- El paquete está pensado para Macs con Apple Silicon; los ficheros de Linux requieren un motor que no forma parte de la versión pública de runbare.
- La cuantización a 4 bits introduce pérdida de calidad respecto al modelo base, aunque no se cuantifica en la información disponible.
- La lista de idiomas soportados no está declarada en el repo; no debe asumirse el multilingüismo completo sin verificarlo contra el modelo base.
- Riesgo de alucinación inherente a modelos de 4B y a la generación de texto libre; no hay evaluaciones publicadas en este paquete.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar también las condiciones del modelo base y del borrador EAGLE-3, ambos Apache 2.0 según el autor.
- El servidor runbare carga y libera memoria bajo demanda; en uso concurrente o en aplicaciones de larga duración el comportamiento de memoria y latencia de arranque no está documentado en la información disponible.
- El repositorio tiene 0 likes y 508 descargas, por lo que la validación comunitaria es baja.
- Las etiquetas think del modelo base Qwen3 pueden aparecer en las salidas; el paquete no indica si se eliminan.

## Enlaces

- Hugging Face: https://huggingface.co/tlpinney/runbare-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Borrador EAGLE-3: https://huggingface.co/taobao-mnn/Qwen3-4B-Instruct-2507-Eagle3
- Proyecto runbare: https://runbare.dev
- Repositorio del motor: https://github.com/tlpinney/runbare
- Motor qwen3_hvf: https://github.com/tlpinney/runbare/tree/main/engines/qwen3_hvf
- Instrucciones CUDA: https://github.com/tlpinney/runbare#quickstart
