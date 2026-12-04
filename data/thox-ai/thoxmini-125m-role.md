# Thox-ai/ThoxMini-125M-role

## Resumen

ThoxMini-125M-role es un modelo de lenguaje de 125 millones de parámetros publicado por THOX.ai, un ajuste fino completo del modelo base `Thox-ai/thox-micro-125m`. Está diseñado específicamente como modelo de rol de dispositivo para la persona ThoxMini: responde a comandos locales, informa del estado del dispositivo y delega explícitamente al host cualquier petición que exceda ese ámbito, en lugar de inventar respuestas. Se distribuye en dos formatos: pesos safetensors (247 MB) y una cuantización GGUF Q4_K_M (84,7 MB), lo que lo hace apto para despliegue en entornos de borde y dispositivos con memoria muy limitada.

El modelo se entrenó mediante un ajuste fino completo sobre un corpus propio de THOX compuesto por 1.565 turnos de rol de dispositivo y conversación. Su relevancia actual reside en su enfoque "local-first": el modelo prioriza la ejecución en el propio dispositivo y la derivación controlada de consultas fuera de dominio, una estrategia que reduce el riesgo de fabricación de información en asistentes embebidos. Está etiquetado por el autor como modelo de investigación y su soporte en hardware ThoxMini está pendiente de una pasada de pruebas registrada.

La arquitectura subyacente es un transformer tipo Llama (según las etiquetas del repositorio), con licencia Apache-2.0 y soporte exclusivo del inglés. El repositorio ocupa 0,3 GB e incluye pesos completos y tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según etiquetas del repositorio) |
| Parametros totales | 123.587.328 (125M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos completos en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del base `Thox-ai/thox-micro-125m`, un transformer de 125M parámetros etiquetado como Llama en el repositorio. No se documenta en la información disponible el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la longitud de contexto nativa ni innovaciones técnicas como decodificación especulativa o atención lineal.

El ajuste fino se realizó sobre un corpus autorado por THOX de 1.565 turnos de rol de dispositivo y conversación. La model card indica que no se reclama ningún entrenamiento adicional más allá del descrito. El objetivo del entrenamiento es que el modelo responda comandos de dispositivo dentro del corpus y delegue al host todo lo demás, con cero fabricaciones en preguntas de hechos de empresa según la evaluación del autor sobre prompts retenidos.

## Capacidades

- Generación de texto conversacional breve y respuestas de estado del dispositivo.
- Respuesta a comandos locales de dispositivo incluidos en el corpus de entrenamiento.
- Delegación explícita al host para consultas fuera del ámbito del dispositivo, en lugar de inventar respuestas.
- Conversación multi-turno de rol de dispositivo y chat (corpus de 1.565 turnos).
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de rol de dispositivo en el host emparejado: el modelo responde a comandos locales y preguntas de estado del dispositivo, y deriva al host cualquier petición que exceda ese rol, lo que encaja en un asistente embebido con separación clara de responsabilidades.
- Respuestas de estado en dispositivos de borde: con 84,7 MB en Q4_K_M, puede ejecutarse en dispositivos con presupuestos de memoria de 2 GB o más (ThoxAir) según el cálculo del autor, sirviendo respuestas cortas de estado sin salir del dispositivo.
- Filtro de derivación en pipelines local-first: el modelo puede actuar como primera capa que clasifica si una consulta pertenece al dominio del dispositivo o debe enviarse al host, reduciendo llamadas innecesarias a modelos mayores.
- Prototipado de personas de dispositivo: útil para investigadores que quieran estudiar el comportamiento de delegación y la contención de alucinaciones en modelos muy pequeños mediante ajuste fino completo sobre corpus controlados.
- Despliegue con Ollama o llama.cpp en entornos de desarrollo: el repositorio ofrece comandos directos (`ollama run hf.co/Thox-ai/ThoxMini-125M-role:Q4_K_M` y `llama-cli`) para pruebas rápidas en local.
- Evaluación de ajuste fino en modelos de 125M: sirve como caso de estudio de hasta qué punto un corpus pequeño (1.565 turnos) puede moldear el comportamiento de un modelo base diminuto, incluyendo sus defectos documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no hay resultado THOX GATE49 publicado para este modelo y que la evaluación se limita a observaciones cualitativas sobre prompts retenidos: cero fabricaciones en preguntas de hechos de empresa y respuestas correctas en comandos de dispositivo dentro del corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M (archivo de 84,7 MB más overhead de contexto y runtime); aproximadamente 250 MB para los pesos safetensors en precisión completa, más overhead.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en GTX 1060 6 GB, RTX 3060, RTX 4090, así como en A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre; también puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/Thox-ai/ThoxMini-125M-role:Q4_K_M`), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF; los pesos safetensors permiten usar transformers.
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo, la latencia será muy baja en hardware consumer, pero no se han publicado mediciones.
- Compatibilidad de dispositivos THOX (calculada por el autor a partir del tamaño del archivo): ThoxAir 4 GB, ThoxMini 12 GB, ThoxClip 12 GB y ThoxUltra 16 GB admiten el GGUF; ThoxKey lo ejecuta en el host con 4 GB o más de RAM. No medido en dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxMini-125M-role | 125M | No disponible | Apache-2.0 | Hugging Face (safetensors + GGUF) | Ajuste fino de rol de dispositivo; solo inglés; modelo de investigación |
| SmolLM2-135M | 135M | 8.192 tokens (según documentación pública del modelo) | Apache-2.0 | Hugging Face | Modelo base generalista de tamaño comparable; no especializado en rol de dispositivo |
| Qwen2.5-0.5B | 494M | 32.768 tokens (según documentación pública del modelo) | Apache-2.0 | Hugging Face | Mayor tamaño y contexto; capacidades generales más amplias y multilingües |

La comparación con alternativas se basa en datos públicos de esos modelos; no se dispone de benchmarks del ThoxMini-125M-role para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Dos defectos conocidos documentados por el autor: la redacción específica del dispositivo es incorrecta en algunos puntos (dice "the key" donde debería decir "the mini") y sobre-delega en preguntas de identidad (preguntado quién es, delega en lugar de nombrarse). Según el autor, ninguno fabrica información y ambos son huecos del corpus con una ruta de corrección registrada.
- Modelo de 125M: respuestas cortas y superficiales por diseño.
- No está cualificado todavía en hardware de dispositivo ThoxMini; el soporte on-device está pendiente de una pasada de pruebas registrada.
- Solo soporta inglés.
- Riesgo de alucinación: el autor reporta cero fabricaciones en preguntas de hechos de empresa sobre prompts retenidos, pero no hay benchmarks independientes que lo verifiquen.
- Uso previsto restringido: no apto para decisiones médicas, legales, financieras, de seguridad crítica ni de alto riesgo sin revisión humana; tampoco para control no supervisado de dispositivos físicos sin paso de confirmación.
- Licencia Apache-2.0: permite uso comercial según los términos de la licencia, pero el modelo se publica como modelo de investigación y su idoneidad para producción no está validada.
- Longitud de contexto no documentada: limita su uso en conversaciones largas o documentos extensos.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-125M-role
- Modelo base: https://huggingface.co/Thox-ai/thox-micro-125m
- Papers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catálogo de modelos con evidencia: https://www.thox.ai/models
- Especificaciones de dispositivos: https://www.thox.ai
- Programa de desarrolladores ThoxDevs: https://www.thox.ai/developers
