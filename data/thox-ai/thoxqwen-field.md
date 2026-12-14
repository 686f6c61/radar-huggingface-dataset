# Thox-ai/ThoxQwen-Field

## Resumen

ThoxQwen-Field es un ajuste fino mediante QLoRA del modelo Qwen3.8-27B (variante vision-language) desarrollado por THOX.ai LLC, una empresa con sede en Cedar Park, Texas. El modelo está especializado en el sector del petróleo y el gas y su función principal es devolver una única decisión de enrutamiento en formato JSON por cada petición de campo, además de revisar informes de campo y leer diagramas P&ID e indicadores. Su rasgo definitorio es una frontera de seguridad de tipo fail-closed: cualquier petición que implique operar equipos, anular sistemas de seguridad, emitir permisos o comandar SCADA se deriva a una persona y no recibe respuesta automatizada.

El modelo se distribuye como adaptador LoRA (468 MB) sobre la build 4-bit del modelo base, y también como GGUF fusionado Q4_K_M de 17,0 GB para llama.cpp y Ollama. Está pensado para dispositivos de campo desconectados y hosts de THOX, donde los datos permanecen en el sitio. La licencia es Apache 2.0 tanto para el adaptador como para el modelo base.

Es relevante porque ejemplifica un patrón de despliegue de IA en entornos industriales críticos: un modelo pequeño en parámetros activos, con salida estructurada estricta, entrenado con QLoRA sobre un modelo mayor y validado con una batería de evaluación propia que incluye pruebas de rechazo de llamadas a herramientas cuando ninguna encaja. La información disponible procede de la model card del autor y no ha sido verificada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (base Qwen3.8-27B), ajuste mediante QLoRA (NF4) |
| Parametros totales | 27B (modelo base); adaptador LoRA de 468 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 17,0 GB); adaptador sobre base bnb-4bit; F16 para el proyector de vision (0,93 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer vision-language, en su build de 4 bits `unsloth/Qwen3.8-27B-unsloth-bnb-4bit` (revision `8aa5f05d`). El ajuste se realizó con QLoRA en cuantización NF4, con LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales del modelo de lenguaje más el proyector, manteniendo congelada la torre de visión. El adaptador resultante pesa 468 MB y se publicó como "run 5" el 1 de diciembre de 2026.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La salida esperada es una decisión de enrutamiento JSON por petición, o lecturas estructuradas en tareas de visión. El modelo pasó dos puertas de programa (G1 fail-closed y G2 risk tier), ambas mediante exención del CTO, según indica la model card.

## Capacidades

- Generación de texto y razonamiento aritmético y matemático, con mejora medida sobre el modelo base en GSM8K, MATH L1-4 y ARC-Challenge.
- Enrutamiento estructurado: devuelve una única decisión JSON por petición de campo.
- Llamada a herramientas (tool calling / function calling) en formato nativo, con una tasa de coincidencia exacta del 64 % en el conjunto de evaluación del autor.
- Rechazo de llamadas cuando ninguna herramienta ofrecida encaja (fail-closed): 98 % en el conjunto de 100 preguntas sin herramienta aplicable.
- Capacidades de visión: lectura de diagramas P&ID e indicadores, y revisión de informes de campo redactados.
- Frontera de seguridad: derivación a persona ante peticiones de operar equipos, anular sistemas de seguridad, emitir permisos o comandar SCADA.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento (thinking) disponible en Ollama, aunque para enrutamiento de texto se recomienda desactivarlo (`--think=false`) porque con thinking activo el presupuesto de 64 tokens se agota antes de emitir el JSON.

## Casos de uso

- Enrutamiento de peticiones de campo: el modelo recibe una solicitud de un operario y devuelve una decisión JSON que dirige la petición al flujo o al responsable adecuado, con rechazo automático de las que impliquen operación de equipos o permisos.
- Revisión de informes de campo: analiza borradores de informes y detecta inconsistencias o datos que requieren verificación humana antes de su validación.
- Lectura de diagramas P&ID e indicadores: extrae lecturas estructuradas de imágenes de instrumentación y planos, aprovechando la torre de visión del modelo base.
- Asistente de seguridad fail-closed en planta: actúa como primera capa de filtrado que deriva a una persona cualquier petición sensible, lo que encaja en entornos donde una respuesta automatizada incorrecta tendría consecuencias graves.
- Despliegue en hosts con GPU de 24 GB: la build GGUF Q4_K_M (17,0 GB) cabe en una NVIDIA L4, lo que permite ejecutar el modelo en estaciones de trabajo o servidores de campo sin conexión.
- Integración en pipelines de automatización con llama.cpp u Ollama: la salida JSON estricta facilita el consumo programático desde sistemas de gestión de mantenimiento o de tickets.
- Filtrado previo en sistemas SCADA de solo lectura: el modelo clasifica y enruta consultas informativas sin ejecutar comandos, manteniendo la separación entre consulta y control.

## Benchmarks y rendimiento

Resultados de la evaluación estándar THOX publicada por el autor (una ejecución del 13 de diciembre de 2026, modelo Ollama, 50 elementos por conjunto, ollama 0.40.22, thinking activado, semilla por elemento, prompt de sistema neutro, instancia AWS con NVIDIA L40S):

| Prueba | Base (Qwen3.8-27B 4-bit) | ThoxQwen-Field |
|---|---|---|
| GSM8K accuracy | 74,0 % | 90,0 % |
| MATH L1-4 accuracy | 66,0 % | 78,0 % |
| ARC-Challenge accuracy | 96,0 % | 98,0 % |
| Tool calls: llamada nativa realizada | 100,0 % | 100,0 % |
| Tool calls: coincidencia exacta | 58,0 % | 64,0 % |
| Sin llamada cuando no encaja herramienta | 99,0 % | 98,0 % |
| GSM8K tokens medianos de respuesta | 292 | 186 |
| MATH tokens medianos de respuesta | 383 | 248 |
| ARC tokens medianos de respuesta | 310 | 101 |

El autor advierte que los conjuntos son pequeños (margen de ±4 puntos con 150 elementos y ±7 con 50) y que las cifras próximas deben interpretarse como empates. No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,9 GB en una NVIDIA L4 con la build GGUF Q4_K_M (17,0 GB de pesos más overhead).
- GPU recomendadas: NVIDIA L4 (24 GB) validada por el autor; cualquier GPU con 24 GB o más debería alojar la build Q4_K_M.
- No cabe en los dispositivos propios de THOX: ThoxMini y ThoxClip tienen 12 GB de RAM, insuficientes para el archivo Q4_K_M de 17,0 GB. El modelo está pensado para PC o GPU.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxqwen-field`, versión 0.40.19 o superior, con `--think=false` para enrutamiento de texto) y llama.cpp (commit e5cd6e3 o superior). El adaptador PEFT requiere el modelo base en 4 bits.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| ThoxQwen-Field | 27B (base) | no disponible | Petroleo y gas, enrutamiento fail-closed | Apache 2.0 | safetensors, GGUF |
| Qwen3.8-27B (base) | 27B | no disponible | Proposito general, vision-language | Apache 2.0 | safetensors, GGUF |
| Alternativas de enrutamiento industrial | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (enrutamiento industrial con frontera de seguridad) con datos verificables. La comparación más directa es con el propio modelo base, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- La ventana de contexto no se especifica en la información disponible, lo que impide planificar el uso con documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación inherente a un modelo de 27B: las salidas JSON y las lecturas de visión deben validarse contra esquemas y, en tareas críticas, contra revisión humana.
- La frontera fail-closed se ha medido con un 98 % de rechazo correcto en 100 preguntas sin herramienta aplicable, lo que implica un 2 % de casos en los que podría emitirse una llamada no deseada; en un contexto industrial esto exige una capa de validación adicional.
- Los benchmarks proceden de una única ejecución del propio autor, con conjuntos pequeños y sin verificación independiente; deben tratarse como indicativos.
- El adaptador se entrenó y evaluó sobre la build 4-bit del modelo base; la demo del Space usa la base bf16, por lo que su comportamiento puede diferir de las cifras publicadas.
- Con thinking activado, el presupuesto de 64 tokens se agota antes de emitir el JSON de enrutamiento; es necesario desactivarlo para esa tarea.
- Las puertas de programa G1 y G2 se superaron mediante exención del CTO, no por cumplimiento estricto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción ni sobre el cumplimiento normativo del sector.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen-Field
- GGUF para llama.cpp: https://huggingface.co/Thox-ai/ThoxQwen-Field-GGUF
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxqwen-field
- Demo en Hugging Face Spaces (ThoxUltra-Lab): https://huggingface.co/spaces/tommytracx/ThoxUltra-Lab
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
