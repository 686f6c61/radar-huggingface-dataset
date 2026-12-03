# ukisai/Swift-Inkling-2-Mini

## Resumen

Swift-Inkling-2-Mini es un ajuste fino (finetune) del modelo multimodal Inkling-2-Mini de Thinking Machines, publicado por el desarrollador ukisai bajo licencia Apache 2.0. Su objetivo es reducir el coste de razonamiento: según la model card, emplea un 58,6 % menos de tokens de "thinking" manteniendo una pérdida de rendimiento inferior al 1 %, lo que se traduce en una aceleración de hasta 2,4x en varias tareas. Es, por tanto, una variante orientada a eficiencia computacional más que a maximizar la puntuación bruta en benchmarks.

El modelo es de tipo MoE (mixture of experts) con 26.388.646.440 parámetros totales según los pesos en safetensors, y pipeline image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto). La arquitectura interna se etiqueta como `inkling2_loop` en los tags de Hugging Face, pero no se detalla su funcionamiento en la información disponible.

Su relevancia actual radica en el problema del "overthinking": modelos de razonamiento que generan trazas excesivamente largas, con bucles sin salida y coste elevado en producción. Swift-Inkling-2-Mini ataca ese problema mediante post-entrenamiento selectivo sobre los tokens patológicos, sin penalizar directamente la longitud del razonamiento, y se distribuye también en formatos GGUF y GSQ-RCO-GGUF para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); tag `inkling2_loop`; transformer multimodal image-text-to-text |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt) en el repo principal; GGUF y GSQ-RCO-GGUF en repos derivados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo derivado) |

## Arquitectura y entrenamiento

El modelo parte de Thinking Machines/Inkling-2-Mini, un modelo MoE multimodal con pipeline image-text-to-text. Sobre esa base, ukisai aplica un post-entrenamiento cuyo eje central es identificar los tokens asociados a "overthinking" patológico y penalizarlos, sin recompensar directamente una longitud de razonamiento menor. El resultado es un modelo profesor que después se usa para destilación on-policy contextual, lo que produce trazas de razonamiento comprimidas manteniendo la precisión.

La model card indica que este enfoque reduce no solo la longitud de las trazas, sino también los errores por bucles de razonamiento sin salida. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO explícitos más allá de la destilación descrita. El repo principal se distribuye en 8 bits mediante modelopt y el tamaño total del repositorio es de 20,2 GB.

## Capacidades

- Generación de texto y razonamiento multi-paso con trazas de pensamiento comprimidas.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento eficiente en tokens: reducción declarada del 58,6 % en tokens de thinking con menos del 1 % de pérdida de rendimiento.
- Menor incidencia de bucles de razonamiento sin salida ("overthinking errors") según las pruebas del autor.
- Capacidades agénticas y de terminal, según los tags `agentic` y `terminal-bench` de la model card.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Razonamiento en producción con coste controlado: al reducir el número de tokens de pensamiento, baja el coste por consulta en APIs de pago por token y el tiempo de respuesta en tareas como GPQA-Diamond, donde el autor reporta una reducción del 42,9 % en tokens medios.
- Agentes autónomos de terminal: los tags `agentic` y `terminal-bench` apuntan a uso en entornos de línea de comandos donde cada paso consume tokens; trazas más cortas reducen latencia y coste por tarea completada.
- Análisis de imágenes con razonamiento: al ser image-text-to-text, puede recibir una imagen y generar un razonamiento textual sobre ella, útil en inspección visual o extracción de información documental.
- Pipelines de evaluación y benchmarking internos: su comportamiento cercano al modelo base con menos tokens lo hace adecuado como sustituto económico en pruebas de regresión de razonamiento.
- Despliegue local en cuantización: los repos GGUF y GSQ-RCO-GGUF permiten ejecutarlo en entornos con recursos limitados frente al modelo base en precisión completa.
- Sistemas conversacionales con razonamiento acotado: útil cuando se necesita explicabilidad del proceso de pensamiento pero con límites estrictos de longitud de respuesta.
- Investigación sobre eficiencia de razonamiento: sirve como referencia para estudiar destilación on-policy y penalización selectiva de tokens.

## Benchmarks y rendimiento

Datos publicados por el autor (medias sobre cinco semillas, 0-4, comparando Inkling 2 Mini base con Swift Inkling 2 Mini):

| Benchmark | Score base | Score Swift | Tokens medios base | Tokens medios Swift | Reduccion tokens medios | Reduccion tokens mediana |
|---|---|---|---|---|---|---|
| GPQA-Diamond | 86,67 % | 85,45 % | 16.571 | 9.455 | 42,9 % | 56,6 % |

La model card menciona además MMLU y otras categorías, pero la información proporcionada se corta en ese punto, por lo que no se dispone del resto de resultados. El autor declara una reducción global del 58,6 % en tokens de thinking y una aceleración de 2,4x en varias tareas.

## Requisitos de hardware

- VRAM estimada: con 26.388.646.440 parámetros totales, en BF16 serían necesarios aproximadamente 53 GB solo para pesos; el repo en 8 bits (modelopt) reduce el requisito a unos 27 GB de pesos, más overhead de activaciones y KV cache.
- Al ser MoE, la VRAM efectiva depende del número de expertos activos, dato no disponible; la memoria requerida para pesos sigue siendo la del total.
- GPU recomendadas: A100 80 GB o H100 para el repo principal en 8 bits con contexto amplio; para cuantizaciones GGUF más agresivas, GPUs consumer de 24 GB (RTX 4090) podrían ser viables, aunque no se confirma en la información disponible.
- Opciones de despliegue: transformers (librería declarada), llama.cpp u Ollama mediante los repos GGUF, y GSQ-RCO-GGUF para ese formato específico. vLLM y TGI no se mencionan.
- Latencia y throughput: el autor declara una aceleración de 2,4x en varias tareas frente al base, atribuida a la reducción de tokens generados; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini | 26.388.646.440 | no disponible | GPQA-Diamond 85,45 % con 9.455 tokens medios | Apache 2.0 | Hugging Face (safetensors 8-bit, GGUF, GSQ-RCO-GGUF) |
| Inkling-2-Mini (base) | no disponible en la informacion | no disponible | GPQA-Diamond 86,67 % con 16.571 tokens medios | no disponible en la informacion | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Otros modelos de razonamiento eficiente de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos concretos es frente a su modelo base, que rinde ligeramente mejor en precisión pero consume sustancialmente más tokens.

## Limitaciones y advertencias

- La pérdida de rendimiento, aunque declarada inferior al 1 %, existe: en GPQA-Diamond cae 1,22 puntos porcentuales frente al base.
- Los benchmarks publicados son del propio autor y con protocolos propios (repositorio Benchmark_configs); no hay validación independiente en la información disponible.
- El modelo tiene solo 11 descargas y 15 likes en el momento de la consulta, lo que indica escasa adopción y validación comunitaria.
- No se documentan idiomas soportados, longitud de contexto ni parámetros activos, lo que dificulta planificar el despliegue.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de razonamiento, mantiene el riesgo inherente de trazas plausibles pero incorrectas.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Inkling-2-Mini, cuya licencia no se detalla en la información proporcionada.
- El repo principal está en 8 bits, lo que puede afectar ligeramente a la calidad frente a precisión completa; no se especifica si existe versión BF16.
- La fecha de creación del repo (2026-11-27) y su model card extensa con HTML y vídeo no sustituyen a una evaluación técnica independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repo GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Repo GSQ-RCO-GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Web del autor: https://ukisai.com
- Página de producto: https://ukisai.com/products/swift
- Configuraciones de evaluación: https://github.com/UkisAI/Benchmark_configs
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/blob/main/LICENSE
- Demo en vídeo: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/resolve/main/swift-inkling-2-demo.mp4
