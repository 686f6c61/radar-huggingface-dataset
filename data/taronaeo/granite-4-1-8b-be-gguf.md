# taronaeo/Granite-4.1-8B-BE-GGUF

## Resumen

Granite-4.1-8B-BE-GGUF es una redistribución en formato GGUF del modelo instructivo ibm-granite/granite-4.1-8b, publicada por el usuario taronaeo. Su rasgo distintivo es que los pesos están byte-swapped (orden de bytes invertido) para ejecutarse en sistemas IBM Z y LinuxONE (s390x, big-endian), plataformas donde llama.cpp requiere conversión explícita de endianness. No es un modelo nuevo: es una cuantización del Granite-4.1-8B original de IBM, con 8.791.592.960 parámetros y licencia Apache 2.0.

El modelo base, desarrollado por el Granite Team de IBM y publicado el 29 de abril de 2026, es un modelo instructivo de 8B parámetros con contexto largo, afinado desde Granite-4.1-8B-Base mediante instrucciones de código abierto con licencia permisiva y datasets sintéticos internos. Su pipeline de post-entrenamiento combina supervised fine-tuning y alineamiento por refuerzo, con mejoras específicas en tool calling, seguimiento de instrucciones y conversación.

La relevancia de esta variante concreta es de nicho pero clara: permite desplegar un LLM de 8B parámetros en mainframes IBM Z (z15, z16, z17) y LinuxONE mediante llama.cpp, un escenario históricamente sin soporte práctico para modelos generativos. El repositorio ocupa 106,7 GB e incluye 17 cuantizaciones distintas, desde Q2_K (3,2 GB) hasta BF16 (16,4 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Granite-4.1-8B; detalles de capas no disponibles) |
| Parametros totales | 8.791.592.960 (~8,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base se describe como "long-context") |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (byte-swapped para big-endian / s390x) |

## Arquitectura y entrenamiento

El modelo base Granite-4.1-8B es un transformer denso de 8B parámetros afinado desde Granite-4.1-8B-Base. El post-entrenamiento combina supervised fine-tuning sobre datasets de instrucciones de código abierto con licencia permisiva y datasets sintéticos generados internamente, seguido de alineamiento mediante reinforcement learning. Según la model card, este pipeline mejorado produce ganancias en tool calling, instruction following y capacidades de chat respecto a versiones anteriores.

La variante publicada por taronaeo no introduce cambios arquitectónicos: aplica una transformación de byte-swapping sobre los pesos del modelo original para que sean legibles en arquitecturas big-endian. El proceso de cuantización sigue el estándar de llama.cpp, con el conjunto habitual de métodos K-quant e I-quant. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni innovaciones técnicas específicas del modelo base más allá de las mencionadas en la model card.

## Capacidades

- Generación de texto y conversación multi-turno en modo instructivo.
- Razonamiento y seguimiento de instrucciones complejas, reforzado mediante RL.
- Tool calling y function calling, con mejoras explícitas en el pipeline de post-entrenamiento.
- Tareas de código: generación, completado y Fill-In-the-Middle (FIM).
- RAG (Retrieval Augmented Generation) y question-answering.
- Resumen, clasificación y extracción de texto.
- Capacidades multilingües en 12 idiomas (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino), con posibilidad de fine-tuning a otros idiomas.
- Uso como base para agentes LLM con herramientas.
- Ejecución en mainframes IBM Z (z15, z16, z17) y LinuxONE mediante llama.cpp en s390x.

## Casos de uso

- Despliegue de asistentes conversacionales en mainframe: organizaciones con infraestructura IBM Z pueden ejecutar el modelo localmente con llama-server y la cuantización Q4_K_M (5,0 GB), sin sacar datos de la plataforma. Es el caso de uso principal de esta variante big-endian.
- Automatización de atención al cliente en entornos regulados: el modelo base está orientado a asistentes de negocio y su licencia Apache 2.0 permite uso comercial sin restricciones, lo que facilita integrarlo en flujos de soporte con RAG sobre documentación interna.
- Agentes con tool calling: las mejoras de post-entrenamiento en function calling lo hacen adecuado para agentes multi-paso que consultan APIs o bases de datos, aunque el rendimiento concreto en mainframe dependerá del hardware.
- Generación y completado de código en pipelines internos: el soporte de FIM y tareas de código permite integrarlo en asistentes de programación o en herramientas de autocompletado dentro de entornos corporativos.
- Procesamiento de documentos multilingües: con 12 idiomas soportados, sirve para resumen, clasificación y extracción sobre corpus en español, alemán, francés, japonés, etc.
- Prototipado en entornos sin GPU: las cuantizaciones pequeñas (Q3_K_S de 3,7 GB, IQ4_XS de 4,5 GB) permiten ejecutar el modelo en CPU, útil para pruebas y desarrollo en máquinas sin acelerador.
- Evaluación de LLM en arquitecturas no x86: investigadores que trabajen con s390x pueden usar esta variante para medir rendimiento de inferencia en mainframe, un nicho poco cubierto por el ecosistema GGUF habitual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante no incluye métricas propias; tampoco se han proporcionado datos de benchmarks del modelo base Granite-4.1-8B en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: Q2_K ~3,2 GB; Q3_K_S ~3,7 GB; IQ4_XS ~4,5 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,7 GB; BF16 ~16,4 GB. Hay que sumar el overhead de la clave-valor cache, que depende de la longitud de contexto.
- GPU recomendadas: no disponible para esta variante. El modelo está pensado para CPU en IBM Z / LinuxONE (s390x), no para GPU. En el modelo base equivalente, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs consumer de 8-12 GB (RTX 3060, RTX 4070, RTX 4090), pero esa información no está confirmada en la documentación proporcionada.
- Cabe en GPU consumer: para el modelo base, previsiblemente sí en cuantizaciones Q4-Q5 con GPUs de 8 GB o más; no confirmado para esta variante big-endian.
- Opciones de despliegue: llama.cpp en s390x, con el comando documentado `build/bin/llama-server -hf taronaeo/Granite-4.1-8B-BE-GGUF:Q4_K_M`. Guía de compilación en https://github.com/ggml-org/llama.cpp/blob/master/docs/build-s390x.md. Otras opciones (vLLM, Ollama, TGI) no están documentadas para esta variante; el byte-swapping la hace específica de big-endian.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite-4.1-8B-BE-GGUF (este) | 8,8B | No disponible | Apache 2.0 | GGUF big-endian | Variante byte-swapped para s390x |
| ibm-granite/granite-4.1-8b | 8,8B | No disponible | Apache 2.0 | Safetensors (original) | Modelo base, orientado a GPU/CPU little-endian |
| Granite-4.1-8B GGUF estándar (little-endian) | 8,8B | No disponible | Apache 2.0 | GGUF | No ejecutable directamente en s390x sin conversión |

La comparativa con modelos de otras familias (Llama, Qwen, Mistral de ~8B) no está disponible en la información proporcionada. La diferencia clave de esta variante frente a cualquier GGUF estándar es la compatibilidad con big-endian: en s390x, un GGUF convencional requeriría byte-swapping en tiempo de carga, mientras que esta versión ya lo incorpora.

## Limitaciones y advertencias

- Es una cuantización de terceros (taronaeo), no una publicación oficial de IBM. La calidad de las cuantizaciones depende del pipeline empleado y no está verificada por el equipo Granite.
- Las cuantizaciones Q2_K y Q3_K conllevan pérdida de calidad significativa según la propia model card ("significant quality loss", "high quality loss").
- El byte-swapping limita el uso a arquitecturas big-endian; no es un GGUF portable a x86 o ARM sin reconversión.
- Riesgo de alucinación: inherente a los modelos de 8B parámetros; no se han publicado evaluaciones de fidelidad en la información disponible.
- Sesgos conocidos: no disponibles en la documentación proporcionada; el modelo base se entrenó con datasets de código abierto y sintéticos internos, cuya composición no se detalla.
- Longitud de contexto: aunque el modelo base se describe como "long-context", no se especifica el valor exacto, lo que impide planificar despliegues que dependan de ventanas largas.
- El repositorio ocupa 106,7 GB por incluir 17 cuantizaciones; descargar solo el archivo necesario.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero conviene revisar los términos del modelo base y las obligaciones de atribución.
- Rendimiento en s390x: no hay datos publicados de latencia o throughput en mainframe; el rendimiento real dependerá del modelo de z15/z16/z17 y del número de CPUs asignadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taronaeo/Granite-4.1-8B-BE-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Colección Granite 4.1: https://huggingface.co/collections/ibm-granite/granite-41-language-models
- Blog técnico Granite-4.1: https://huggingface.co/blog/ibm-granite/granite-4-1
- Repositorio GitHub: https://github.com/ibm-granite/granite-4.1-language-models
- Documentación Granite: https://www.ibm.com/granite/docs/
- Guía de compilación en s390x (llama.cpp): https://github.com/ggml-org/llama.cpp/blob/master/docs/build-s390x.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Badge de calificación MoF: https://mot.isitopen.ai/model/1160
