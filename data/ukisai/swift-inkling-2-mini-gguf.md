# ukisai/Swift-Inkling-2-Mini-GGUF

## Resumen
Swift Inkling 2 Mini GGUF es la distribucion cuantizada en formato GGUF de Swift Inkling 2 Mini, un modelo derivado por UkisAI a partir de Inkling 2 Mini (Thinking Machines) con el objetivo de reducir el "razonamiento excesivo". Segun la model card, emplea un 58,6 % menos de tokens de pensamiento manteniendo un rendimiento casi identico (perdida inferior al 1 %) y logrando hasta 2,4 veces mas velocidad en varias tareas.

El modelo tiene 26.070.385.152 parametros totales (segun metadatos del Hub), arquitectura MoE segun las etiquetas del repositorio, y pipeline image-text-to-text, por lo que admite entrada de imagen y texto. La cuantizacion se ha generado con llama.cpp y esta pensada para ejecutarse con runtimes compatibles como llama-server.

Su relevancia actual radica en la eficiencia de tokens en tareas de razonamiento y agenticas (etiquetas agentic y terminal-bench): reducir la traza de pensamiento sin degradar la precision abarata la inferencia y disminuye bucles de sobrepensamiento sin salida. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun etiquetas del repositorio); detalles de capas y atencion no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | multiples niveles GGUF generados con llama.cpp (tamanos concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors: ukisai/Swift-Inkling-2-Mini) |

## Arquitectura y entrenamiento
La model card indica que Swift Inkling 2 Mini es un derivado de Inkling 2 Mini (Thinking Machines) con arquitectura MoE y capacidad multimodal de entrada (image-text-to-text). El repositorio no detalla numero de capas, dimensiones, mecanismo de atencion ni parametros activos por token.

El enfoque de entrenamiento descrito consiste en identificar los tokens asociados a "sobrepensamiento patologico" y penalizarlos sin recompensar directamente trazas mas cortas; posteriormente se uso ese modelo como profesor para destilacion on-policy contextual, lo que produce trazas de razonamiento comprimidas manteniendo la precision. La model card reporta menos errores de sobrepensamiento (bucles de razonamiento sin salida). No se especifican volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Las cuantizaciones GGUF se derivan directamente del modelo base con llama.cpp.

## Capacidades
- Generacion de texto y razonamiento con trazas de pensamiento comprimidas (etiquetas think), orientado a eficiencia de tokens.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Razonamiento agentico y uso en entornos de terminal (etiquetas agentic y terminal-bench).
- Generacion de codigo y resolucion de problemas de programacion (la demo de la model card usa un prompt de LiveCodeBench v6).
- Conversacion multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte multilingue: no disponible.
- Tool calling / function calling: no documentado en la informacion disponible.

## Casos de uso
- Agentes de terminal y automatizacion de shell: el modelo esta etiquetado para terminal-bench y tareas agenticas, de modo que puede encadenar comandos y razonar sobre salidas de terminal con trazas mas cortas, reduciendo coste por tarea.
- Asistentes de programacion en produccion: su capacidad de codigo y su menor consumo de tokens de pensamiento lo hacen adecuado para pipelines de revision o generacion de parches donde la latencia y el coste por llamada son criticos.
- Razonamiento sobre capturas o diagramas: al aceptar entrada de imagen y texto, puede analizar pantallas de error, diagramas de arquitectura o capturas de interfaz junto a una pregunta textual.
- Evaluacion y depuracion de modelos de razonamiento: sirve como referencia para estudiar la relacion entre longitud de traza y precision, gracias a su reduccion declarada del 58,6 % en tokens de pensamiento.
- Despliegue local con llama.cpp: las cuantizaciones GGUF permiten ejecutar el modelo en estaciones de trabajo con llama-server, sin depender de APIs externas, en escenarios de prototipado o entornos con requisitos de privacidad.
- Chat conversacional de proposito general: la etiqueta conversational y la compatibilidad con endpoints permiten integrarlo como backend de un asistente multi-turno.
- Tareas de investigacion reproducibles: la model card enlaza protocolos de evaluacion publicos con medias sobre cinco semillas, lo que facilita replicar comparativas frente al modelo base.

## Benchmarks y rendimiento
La model card incluye una tabla comparativa entre Inkling 2 Mini y Swift Inkling 2 Mini (resultados BF16, medias de cinco semillas 0-4, con protocolos de evaluacion publicados en el repositorio UkisAI/Benchmark_configs). Sin embargo, los valores numericos de esa tabla no estan disponibles en la informacion proporcionada; solo se declara el resumen agregado: 58,6 % menos tokens de pensamiento, perdida inferior al 1 % y hasta 2,4 veces mas velocidad en varias tareas. No se han publicado en la informacion disponible resultados numericos por benchmark (MMLU, HumanEval, GSM8K, etc.) ni resultados de las cuantizaciones GGUF.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Con 26.070.385.152 parametros, una cuantizacion de 4 bits rondaria aproximadamente 13-15 GB de pesos mas overhead de contexto y KV cache; una de 8 bits, en torno a 26-28 GB. Son estimaciones derivadas del numero de parametros, no datos publicados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPU de 24 GB (por ejemplo RTX 4090) con cuantizaciones de 4 bits, y en A100/H100 con cuantizaciones mayores.
- GPU de consumo: previsiblemente si en tarjetas de 24 GB con cuantizacion de 4 bits; no confirmado por el autor.
- Despliegue: llama.cpp (llama-server) es el runtime indicado; otras opciones compatibles con GGUF no se mencionan.
- Latencia y throughput: no disponibles; la model card declara hasta 2,4 veces mas velocidad que el modelo base en varias tareas, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift Inkling 2 Mini (GGUF) | 26,07 mil millones | no disponible | MoE multimodal, razonamiento eficiente en tokens | Apache 2.0 | GGUF en Hugging Face |
| Inkling 2 Mini (base) | no disponible | no disponible | MoE multimodal, razonamiento estandar | no disponible | safetensors en Hugging Face |
| Swift Inkling 2 (GSQ-RCO) | no disponible | no disponible | Variante GSQ-RCO del mismo linaje | no disponible | GGUF en Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros autores (parametros, contexto y rendimiento de los modelos citados no estan en la informacion proporcionada).

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; la reduccion de trazas de razonamiento puede afectar a tareas que requieren verificacion extensa, aunque el autor declara una perdida inferior al 1 %.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue concreto.
- Contexto: longitud no disponible, lo que impide planificar cargas con ventanas largas.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; no se han identificado restricciones adicionales en la informacion disponible.
- Caveats de produccion: el repositorio ocupa 930,2 GB por incluir multiples niveles de cuantizacion; conviene descargar solo el archivo del nivel elegido. Los resultados de benchmarks publicados corresponden a BF16 y no a las cuantizaciones GGUF, cuyo impacto en precision no se detalla. Los parametros activos del MoE no se han publicado, por lo que el coste real por token es incierto.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Modelo base en safetensors: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Variante GSQ-RCO: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Protocolos de evaluacion: https://github.com/UkisAI/Benchmark_configs
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF/blob/main/LICENSE
- Demo en video: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/resolve/main/swift-inkling-2-demo.mp4
