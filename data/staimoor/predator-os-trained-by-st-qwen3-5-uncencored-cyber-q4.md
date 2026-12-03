# Staimoor/predator-os-trained-by-st-qwen3.5-uncencored-cyber-q4

## Resumen

Predator OS trained by ST Qwen3.5 Uncensored Cyber Q4 es un modelo de lenguaje multimodal en formato GGUF publicado por el usuario Staimoor en Hugging Face. Se trata de una adaptación del modelo base Huihui-Qwen3.5-4B-abliterated, sobre el que el autor declara un ajuste especializado con más de 3500 herramientas y comandos manuales del sistema operativo Predator OS, orientado a su uso como agente de automatización de tareas de ciberseguridad y pentesting.

El modelo cuenta con 4.205.751.296 parámetros totales (aproximadamente 4,2 mil millones) y se distribuye en dos ficheros GGUF: una cuantización BF16 con el proyector multimodal mmproj y una cuantización Q4_K_M. El autor indica que puede ejecutarse en equipos con 8 GB de RAM y un procesador Intel Core i3 de sexta generación, lo que sitúa su perfil de despliegue en el rango de hardware de consumo.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso muy específico de ajuste de un modelo Qwen 3.5 de 4B para automatización de herramientas de sistema; por otro, advierte de las limitaciones de trazabilidad, licencia e idoneidad de un modelo de este tipo para entornos de producción. Los metadatos de Hugging Face no incluyen pipeline, licencia ni idiomas soportados, y la model card es muy escueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language model) basada en Qwen3.5; el autor no detalla la arquitectura interna |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (con proyector mmproj) y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de Huihui-Qwen3.5-4B-abliterated, una variante del Qwen3.5 de 4B sometida a un proceso de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones). Sobre esa base, el autor declara un ajuste especializado con más de 3500 herramientas y comandos manuales del sistema operativo Predator OS, con el objetivo de convertirlo en un agente capaz de invocar herramientas de pentesting y administración del sistema.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La conversión a GGUF se realizó con Unsloth, y el repositorio incluye un proyector multimodal (mmproj) que habilita el procesamiento de imágenes junto con el texto. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja`).
- Procesamiento multimodal de imágenes mediante el proyector mmproj y el binario `llama-mtmd-cli`.
- Invocación de herramientas y comandos del sistema operativo Predator OS, según declara el autor (más de 3500 herramientas y manuales).
- Uso como agente para tareas de ciberseguridad y pentesting, según la model card.
- Razonamiento multi-paso orientado a la ejecución de comandos y herramientas.
- Capacidades multilingües: no disponibles en los metadatos.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de reconocimiento en laboratorios de pentesting: el modelo puede encadenar comandos de Predator OS para enumeración de servicios y hosts, siempre que se despliegue en un entorno aislado y con supervisión humana.
- Asistente de línea de comandos para administradores: dado su ajuste sobre manuales de herramientas, puede sugerir sintaxis y parámetros de utilidades del sistema, reduciendo el tiempo de consulta de documentación.
- Ejecución local en hardware modesto: con cuantización Q4_K_M y 8 GB de RAM, es viable en portátiles antiguos o entornos air-gapped donde no se permite enviar datos a la nube.
- Análisis de capturas de pantalla o imágenes de terminal: gracias al proyector multimodal, puede interpretar imágenes de salidas de comandos o interfaces y proponer siguientes pasos.
- Formación y laboratorios de ciberseguridad: útil como banco de pruebas para estudiar el comportamiento de agentes ajustados sobre herramientas ofensivas y sus riesgos.
- Prototipado de agentes con tool calling en llama.cpp: sirve para validar pipelines de invocación de funciones en local antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica que funciona con 8 GB de RAM en cuantización Q4_K_M; la variante BF16 requiere aproximadamente el doble (unos 8,4 GB solo para pesos, más overhead).
- GPU recomendadas: no disponibles en la información. Por tamaño, cabría en GPUs de consumo con 8-12 GB de VRAM (RTX 3060, RTX 4060 Ti, RTX 4070) en Q4_K_M.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más de VRAM en Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y por compatibilidad GGUF, servidores compatibles con llama.cpp como Ollama o llama-cpp-python; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Predator OS ST Qwen3.5 4B Q4 | 4,2 B | No disponible | No disponible | GGUF | Ajuste específico sobre herramientas de Predator OS |
| Qwen3.5 4B (base) | 4 B | No disponible | No disponible | Safetensors/GGUF | Modelo generalista original |
| Huihui-Qwen3.5-4B-abliterated | 4 B | No disponible | No disponible | Safetensors/GGUF | Base abliterated sin ajuste de herramientas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- El modelo está ajustado para tareas ofensivas de ciberseguridad; su uso sin autorización explícita sobre sistemas ajenos puede ser ilegal y contrario a las políticas de uso de Hugging Face.
- La abliteration elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, inseguro o inexacto sin salvaguardas.
- No hay información sobre el dataset de ajuste, por lo que no puede evaluarse la calidad, cobertura ni posibles sesgos del entrenamiento.
- Riesgo elevado de alucinación en la invocación de herramientas: el modelo puede inventar comandos o parámetros inexistentes.
- La model card es escueta y contiene errores; no hay documentación técnica verificable del proceso de ajuste.
- No se especifican idiomas soportados; el rendimiento en castellano es incierto.
- El contexto máximo no está documentado, lo que limita la planificación de aplicaciones con ventanas largas.
- Solo cuenta con 1 like y 2607 descargas en el momento de la consulta: baja validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Staimoor/predator-os-trained-by-st-qwen3.5-uncencored-cyber-q4
- Unsloth (herramienta de conversión a GGUF): https://github.com/unslothai/unsloth
- llama.cpp (runtime): no se proporciona enlace en la información disponible.
