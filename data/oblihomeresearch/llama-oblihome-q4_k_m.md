# ObliHomeResearch/Llama-ObliHome-Q4_K_M

## Resumen

Llama-ObliHome-Q4_K_M es una cuantización GGUF de un ajuste fino de Llama 3.1 8B Instruct orientado a domótica (smart-home) y privacidad. Lo desarrolla ObliHomeResearch y resuelve dos tareas concretas: identificar dispositivos y acciones solicitadas en comandos de domótica en inglés, y reescribir esos comandos para reducir la divulgación de datos personales. El modelo parte de la arquitectura transformer decoder-only de Llama 3.1 8B Instruct, con 8.030.261.312 parámetros, y se distribuye cuantizado a Q4_K_M para inferencia local con llama.cpp.

El ajuste se realizó con QLoRA sobre el split de entrenamiento del dataset ObliHome y el adaptador se fusionó en el modelo base antes de cuantizar. El resultado es un único fichero GGUF de 4,9 GB que incluye pesos y tokenizador, por lo que no requiere descargar el modelo base ni un adaptador separado. Está pensado para ejecutarse en hardware de consumo y para escenarios donde los comandos de voz o texto hacia el hogar contienen información sensible que conviene minimizar antes de enviarla a un servicio externo.

La relevancia actual del modelo es acotada pero específica: cubre un nicho de privacidad en asistentes de hogar con un formato de tarea fijo (mensajes de sistema que empiezan por `Identify` o `Rewrite`). No es un modelo de propósito general mejorado, sino una especialización de bajo perfil (0 descargas, 0 likes en el momento de la consulta) sobre una base conocida, lo que facilita su evaluación y despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino con QLoRA |
| Parámetros totales | 8.030.261.312 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Llama 3.1 8B Instruct) |
| Tipos de cuantización | Q4_K_M (única publicada en este repo) |
| Idiomas soportados | inglés (en) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (`ObliHome_Q4_K_M.gguf`, 4,9 GB) |

## Arquitectura y entrenamiento

El modelo es un Llama 3.1 8B Instruct denso, es decir, un transformer decoder-only con atención multi-cabeza estándar de la familia Llama 3.1. Sobre esa base se aplicó un ajuste fino con QLoRA (cuantización de bajo rango) usando el split de entrenamiento del dataset ObliHomeResearch/ObliHome-Datasets. El adaptador resultante se fusionó en el modelo base y el conjunto se cuantizó a Q4_K_M para inferencia local con llama.cpp.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO adicionales. La innovación técnica destacable no está en la arquitectura sino en el formato de tarea: el modelo espera un mensaje de sistema que empieza por `Identify` o `Rewrite` (copiado de un registro de entrenamiento) y el comando del usuario como mensaje de usuario, lo que convierte el modelo en un clasificador/reescritor de comandos con instrucciones fijas. La model card advierte de que la línea `map:` de la salida puede contener los datos personales originales y debe mantenerse local.

## Capacidades

- Identificación de dispositivos y acciones solicitadas en comandos de domótica en inglés (tarea `Identify`).
- Reescritura de comandos para reducir la divulgación de detalles personales (tarea `Rewrite`).
- Generación de texto conversacional heredada de Llama 3.1 8B Instruct.
- Ejecución local mediante llama.cpp con un único fichero GGUF que incluye tokenizador.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible de forma específica en la información proporcionada (la base Llama 3.1 lo soporta, pero el ajuste no lo documenta).
- Capacidades de agente multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Filtrado previo de comandos de voz en un asistente doméstico: el modelo recibe el texto transcrito y devuelve la acción y el dispositivo identificados, de modo que el enrutador local decide qué servicio invocar sin enviar el comando en bruto a la nube.
- Anonimización de comandos antes de enviarlos a un LLM externo: la tarea `Rewrite` genera una versión del comando con menos detalles personales, y la línea `map:` se conserva localmente para poder reconstruir la referencia si es necesario.
- Enrutamiento local en un hub de domótica: con 8B parámetros en Q4_K_M cabe en una GPU de consumo y permite clasificar comandos en tiempo real sin depender de conectividad.
- Auditoría de privacidad de registros de voz: procesar por lotes transcripciones históricas para detectar qué comandos contienen datos personales y generar versiones redactadas para análisis o compartición.
- Prototipado de asistentes de hogar con requisitos de residencia de datos: al ejecutarse con llama.cpp en hardware propio, los comandos no salen del dispositivo, lo que simplifica el cumplimiento de políticas internas de privacidad.
- Investigación sobre minimización de datos en interfaces conversacionales: el par de tareas `Identify`/`Rewrite` sirve como banco de pruebas para medir cuánta información personal se filtra en comandos reescritos frente a los originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB para el fichero Q4_K_M de 4,9 GB más overhead de contexto y caché KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en datacenter, A100 o H100 si se necesita mayor throughput o contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM para contexto moderado; con contexto largo conviene 8-12 GB.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama si se importa el GGUF, y servidores compatibles con GGUF; vLLM y TGI no están documentados para este fichero.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-ObliHome-Q4_K_M | 8,03B | no disponible | Domótica y privacidad (Identify/Rewrite), solo inglés | llama3.1 | GGUF, 4,9 GB |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | no disponible en esta ficha | Propósito general, multilingüe | llama3.1 | Pesos originales y múltiples cuantizaciones |
| Otros ajustes QLoRA de Llama 3.1 8B | 8,03B | no disponible | Variable según dataset | llama3.1 | GGUF o adaptadores |

La comparación directa con alternativas especializadas en domótica o privacidad no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está documentado para inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- El formato de tarea es rígido: requiere copiar un mensaje de sistema que empiece por `Identify` o `Rewrite` de un registro de entrenamiento; un uso fuera de ese formato puede degradar la salida.
- La línea `map:` de la salida puede contener los datos personales originales; la model card recomienda mantenerla local y revisar la salida antes de usarla.
- Riesgo de alucinación inherente a un modelo de 8B ajustado con QLoRA sobre un dataset específico; no hay benchmarks publicados que cuantifiquen su precisión.
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos de Llama 3.1 8B Instruct.
- Licencia llama3.1: el uso comercial está sujeto a los términos de la licencia de Llama 3.1, que incluyen restricciones y obligaciones de atribución ("Built with Llama").
- Perfil de adopción muy bajo (0 descargas, 0 likes en la consulta), sin validación externa conocida; conviene evaluarlo en el caso de uso concreto antes de producción.
- No se documentan capacidades de tool calling, agentes multi-paso ni contexto largo específicas para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ObliHomeResearch/Llama-ObliHome-Q4_K_M
- Dataset de entrenamiento: https://huggingface.co/datasets/ObliHomeResearch/ObliHome-Datasets
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
