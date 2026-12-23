# syding9/MySky-9B-v1

## Resumen

MySky-9B-v1 es un modelo vision-lenguaje de 9.409.813.744 parámetros publicado por el usuario syding9, derivado del modelo chino inclusionAI/UI-Venus-2-9B de Ant Group. Se trata de la versión v1 de la serie MySky, orientada al control de escritorio en modo full-duplex: el modelo observa la pantalla (capturas de imagen) y emite acciones atómicas de ratón y teclado para operar interfaces gráficas, además de gestionar cuándo debe responder o permanecer en silencio mediante etiquetas de control de turno.

La relevancia de esta versión concreta es que es una conversión de formato y protocolo, no un modelo optimizado para rendimiento: se ha adaptado el backbone Qwen3_5ForConditionalGeneration de UI-Venus-2-9B mediante LoRA (r=16, lora_alpha=32, incluyendo embed_tokens y lm_head, con el codificador visual congelado) para que emita el formato de acción atómica Skydive-17 en una sola línea con coordenadas normalizadas en el rango [0, 1000], junto con las etiquetas de gating full-duplex silent y respond. El repositorio distribuye los pesos ya fusionados (4 shards safetensors, unos 18,8 GB), por lo que no hace falta descargar el modelo base ni fusionar el LoRA manualmente.

El modelo está pensado como base limpia para fine-tuning sobre datos propios de escritorio o de dominio vertical, y como punto de partida para tareas sencillas de automatización de escritorio. Para ejecución compleja de largo horizonte el propio autor remite a la versión v2 de la serie. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3_5ForConditionalGeneration (clase transformers qwen3_5), con codificador visual congelado durante la adaptación |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors de precisión completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (la model card incluye texto en inglés y chino, pero no declara lista de idiomas) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (4 shards, aproximadamente 18,8 GB); repositorio total de 37,7 GB |
| Modelo base | inclusionAI/UI-Venus-2-9B |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repo | 37,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de UI-Venus-2-9B, un vision-lenguaje construido sobre la clase Qwen3_5ForConditionalGeneration de transformers. La adaptación realizada para producir MySky-9B-v1 es un ajuste LoRA con rango 16 y alpha 32 aplicado sobre el backbone de lenguaje, incluyendo las capas embed_tokens y lm_head, mientras el codificador visual permanece congelado. El objetivo del ajuste es exclusivamente de formato y protocolo: alinear la salida al formato Skydive-17 de acciones atómicas en una línea y añadir el gating full-duplex nativo con etiquetas silent y respond.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El autor indica explícitamente que v1 no incorpora optimización de rendimiento, de modo que su capacidad subyacente permanece alineada con el modelo base de Ant Group.

El formato de salida Skydive-17 es compacto y de una sola línea, con coordenadas normalizadas sobre el rango [0, 1000]. Ejemplos de acciones documentados son `move 482,310`, `click`, `text Jay Chou`, `scroll -3`, `hotkey cmd+l` y `stop`. Este formato sustituye a los envoltorios JSON verbosos de tool calling, reduciendo el número de tokens por acción.

## Capacidades

- Generación de acciones de control de escritorio en formato atómico Skydive-17: movimiento de cursor, clic, escritura de texto, scroll, combinaciones de teclado y parada.
- Comprensión de imágenes de pantalla (pipeline image-text-to-text), necesaria para localizar elementos de interfaz y decidir la siguiente acción.
- Gating full-duplex nativo mediante etiquetas silent y respond, que permite al modelo decidir cuándo intervenir y cuándo permanecer callado en una conversación continua.
- Soporte de agentes de múltiples pasos: el formato de acción atómica está diseñado para encadenar acciones cortas de forma secuencial.
- Uso como agente de interfaz gráfica (gui-agent) y agente de escritorio (desktop-agent).
- Capacidad multilingüe: no declarada formalmente; la model card contiene texto en inglés y chino y el ejemplo de acción incluye texto en caracteres chinos, pero no se especifica lista de idiomas.
- Tool calling genérico y razonamiento matemático o de código: no documentados en la información disponible.

## Casos de uso

- Automatización de tareas repetitivas de escritorio: el modelo recibe capturas de pantalla y emite secuencias de acciones atómicas (`move`, `click`, `text`, `hotkey`) para rellenar formularios, renombrar archivos o navegar por menús, con el formato compacto de una línea por acción que reduce el coste de tokens en bucles largos.
- Agente de escritorio en modo full-duplex: gracias al gating silent/respond, puede permanecer a la escucha mientras el usuario trabaja y activarse solo cuando detecta una situación que requiere intervención, lo que encaja en asistentes de escritorio continuos.
- Base para fine-tuning de dominio: al ser una conversión de formato sin optimización de rendimiento, es el punto de partida recomendado por el autor para entrenar sobre datasets propios de escritorio, flujos internos o aplicaciones verticales, evitando el sesgo de tareas introducido en v2.
- Sandbox de pruebas de agentes GUI: el cliente de escritorio de MySky admite el modo virtual (MYSKY_VIRTUAL=1), de modo que el modelo puede evaluarse contra una interfaz simulada antes de conectarlo a un escritorio real.
- Integración en pipelines de automatización de QA de interfaces: el modelo puede recorrerse una aplicación paso a paso y registrar las acciones emitidas para detectar regresiones de usabilidad o de flujo.
- Control remoto asistido: desplegado detrás del gateway de MySky con WebSocket en tiempo real (vLLM-Omni), puede servir como motor de un asistente que opera un escritorio remoto bajo supervisión humana.
- Investigación en formatos de acción compactos: el formato Skydive-17 con coordenadas normalizadas [0, 1000] sirve como referencia para estudiar la eficiencia de representaciones de acción de una línea frente a JSON estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas específicas de agentes GUI para esta versión v1. El único dato numérico de rendimiento mencionado corresponde a la versión v2 (93,94 % de precisión en tareas de más de 7 turnos de largo horizonte), que no es aplicable a v1.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parámetros, en precisión completa (bf16/fp16) se requieren aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits rondaría 9-10 GB y en 4 bits unos 5-6 GB, aunque el repositorio no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para servicio en producción con vLLM-Omni y WebSocket en tiempo real; una RTX 4090 de 24 GB permite cargar los pesos en bf16 con margen limitado para contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) en bf16 con contexto moderado, y en tarjetas de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: el autor documenta vLLM-Omni con WebSocket en tiempo real habilitado, conectado al gateway de MySky (variables MYSKY_MODEL_PROVIDER=duplex, MYSKY_DUPLEX_WS_URL y MYSKY_DUPLEX_MODEL). Al ser un modelo de transformers con safetensors, también es desplegable con TGI o transformers directamente; no se documentan recetas para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MySky-9B-v1 | 9,41 B | No disponible | Control de escritorio full-duplex, formato Skydive-17 | No disponible | Hugging Face (syding9/MySky-9B-v1) |
| MySky-9B-v2 | No disponible | No disponible | Control de escritorio optimizado para rendimiento (93,94 % en 7+ turnos) | No disponible | Hugging Face (syding9/MySky-9B-v2) |
| inclusionAI/UI-Venus-2-9B | 9 B (aproximado, según nombre) | No disponible | Agente GUI de Ant Group, base de MySky | No disponible | Hugging Face (inclusionAI/UI-Venus-2-9B) |

La comparación directa con otros modelos de agentes GUI de tamaño similar no está disponible en la información proporcionada. La diferencia clave entre v1 y v2 es que v1 solo adapta formato y protocolo, mientras v2 incorpora entrenamiento orientado a rendimiento; frente a UI-Venus-2-9B, v1 añade el formato Skydive-17 y el gating full-duplex pero conserva la capacidad del backbone.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al derivar de un modelo base de Ant Group con datos no descritos, los sesgos del backbone se heredan sin evaluación publicada.
- Riesgo de alucinación: no evaluado para esta versión; en tareas de control de escritorio, una acción mal localizada sobre coordenadas normalizadas puede provocar clics erróneos, por lo que se recomienda el modo virtual (MYSKY_VIRTUAL=1) en pruebas.
- Limitaciones de contexto e idioma: la longitud de contexto no está declarada y la lista de idiomas no está disponible; la model card solo muestra ejemplos en inglés y chino.
- Restricciones de licencia: la licencia no está disponible en el repositorio, por lo que no puede confirmarse el uso comercial sin consultar al autor y al modelo base inclusionAI/UI-Venus-2-9B.
- Capacidad no optimizada: el autor advierte explícitamente de que v1 no incorpora optimización de rendimiento, de modo que su desempeño en tareas complejas de escritorio es inferior al de v2.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes, el informe técnico está anunciado como "Coming Soon" y la fecha de creación es reciente, por lo que no existe validación independiente publicada.
- Dependencia de infraestructura específica: el flujo documentado asume vLLM-Omni con WebSocket en tiempo real y el gateway y cliente de escritorio de MySky; no se documentan alternativas de despliegue estándar.
- Formato de salida propietario: el formato Skydive-17 y las etiquetas de gating silent/respond requieren un parser específico; no es compatible directamente con APIs de tool calling estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syding9/MySky-9B-v1
- Repositorio GitHub del proyecto: https://github.com/EricKing22/MySky
- Colección MySky en Hugging Face: https://huggingface.co/collections/syding9/mysky-6b2a9ead38ca2fa26bff670f
- Versión v2: https://huggingface.co/syding9/MySky-9B-v2
- Página del proyecto: https://ericking22.github.io/MySky/
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-2-9B
