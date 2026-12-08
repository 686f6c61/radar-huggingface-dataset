# Thelivu/Thelivu-750M-Friendly

## Resumen

Thelivu-750M-Friendly es un adaptador LoRA de rango 16 sobre el modelo base Thelivu-750M, desarrollado por Thelivu (autor: Saravanan Arjuna Ravi). Su única función es reescribir texto en inglés con un tono cálido, cercano e informal: sustituye fórmulas rígidas por expresiones cotidianas, introduce contracciones, convierte órdenes en peticiones y, en ocasiones, añade un emoji. No es un modelo conversacional ni responde preguntas: se limita a reformular el texto que recibe.

El adaptador pesa 73 MB y contiene 18,29 millones de parámetros entrenables (2,43 % del modelo base). El modelo base es un transformer encoder-decoder de 750 millones de parámetros, lo que permite que el sistema lea la entrada completa antes de generar y copie literalmente nombres, URL y direcciones de correo en la salida. El adaptador se distribuye en formato propio (`adapter.safetensors` + `adapter_config.json`), no en formato PEFT, y requiere el código del repositorio de GitHub del autor para cargarse; además verifica una huella de los pesos base y rechaza cargarse sobre cualquier otro modelo.

Su relevancia actual radica en el nicho: reescritura de tono ligera, ejecutable en CPU o en navegador mediante ONNX Runtime Web, pensada para que el texto no abandone la máquina del usuario. Es una pieza acotada dentro de un ecosistema mayor (modelo base compartido con otros adaptadores), útil para aplicaciones de mensajería, atención al cliente o correo cotidiano donde el estilo importa pero el contenido no puede alterarse sin control humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer encoder-decoder Thelivu-750M |
| Parametros totales | 18,29 M entrenables en el adaptador (2,43 % del base); base de 750 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (salida limitada a 384 tokens nuevos por defecto) |
| Tipos de cuantizacion | int8 disponible en la version ONNX; el adaptador se distribuye en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Thelivu License, Version 1.0 (license: other) |
| Formato de pesos | `adapter.safetensors` + `adapter_config.json` (formato propio Thelivu, no PEFT); variante ONNX para navegador |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre Thelivu-750M, un modelo base encoder-decoder. La elección de encoder-decoder es deliberada: al procesar la entrada completa antes de decodificar, el modelo puede copiar cadenas exactas (nombres propios, URL, correos, números de teléfono) directamente a la salida, algo crítico en una tarea de reescritura donde el contenido debe preservarse. El adaptador se entrena específicamente para la tarea de reescritura de tono, con un frame de entrada fijo que el código añade automáticamente: ` <text_to_rewrite> … </text_to_rewrite> </s>`.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que aproximadamente el 23 % de las reescrituras usadas en entrenamiento contienen un emoji, lo que explica que el adaptador los introduzca de forma ocasional. El adaptador se distribuye como archivo independiente que requiere el modelo base congelado para funcionar; no incluye pesos del base. Existe una variante ONNX en int8 para ejecución en navegador mediante ONNX Runtime Web.

## Capacidades

- Reescritura de texto en inglés con tono cálido, casual y cercano.
- Sustitución de vocabulario formal por expresiones cotidianas (por ejemplo, "assistance" por "help").
- Uso de contracciones y conversión de órdenes en peticiones corteses.
- Inserción ocasional de emojis (11 % de las salidas en las pruebas manuales del autor; 6 de 18 en frases cortas, educadas y formales).
- Preservación de cadenas exactas: nombres, URL, direcciones de correo y números de teléfono se copian literalmente.
- Control de longitud: las salidas son de media un 3 % más largas que la entrada, y aproximadamente 1 de cada 3 es más corta.
- Ejecución en CPU o GPU con PyTorch, y en navegador mediante ONNX Runtime Web.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No es un modelo de chat: no responde preguntas ni sigue instrucciones contenidas en el texto.
- No genera texto desde cero ni traduce a otros idiomas.

## Casos de uso

- Atención al cliente en vivo: el adaptador reformula respuestas de soporte antes de enviarlas, suavizando fórmulas rígidas ("Thank you for your assistance" pasa a "Thanks for your help") sin alterar datos de contacto ni identificadores, que se copian literalmente.
- Redacción de correo cotidiano: un usuario escribe un borrador formal y el adaptador lo convierte en un mensaje más cercano antes del envío; al ejecutarse en local o en navegador, el contenido no sale de la máquina.
- Mensajes de onboarding y bienvenida: plantillas corporativas rígidas se reescriben con tono amable para nuevos empleados o miembros de una comunidad, manteniendo fechas y nombres intactos.
- Extension de navegador para reescritura: la variante ONNX int8 permite integrar el adaptador en una extensión que reformula texto dentro de cualquier campo de entrada web, sin enviar datos a un servidor.
- Moderacion de comunidades: los moderadores reescriben avisos y advertencias con un tono menos punitivo ("Failure to comply" pasa a "Not following the policy might lead to...") antes de publicarlos.
- Investigacion sobre adaptadores pequeños: sirve como punto de partida para estudiar el comportamiento de LoRA de bajo rango sobre un modelo base compartido, comparando con otros adaptadores del mismo ecosistema Thelivu.
- Normalizacion de tono en pipelines de contenido: un paso de post-procesado que armoniza el registro de textos generados o redactados por distintos equipos antes de su publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta métricas cualitativas de las comprobaciones manuales del autor sobre 260 entradas: 28 salidas (11 %) contuvieron un emoji, y 6 de 18 en frases cortas, educadas y formales. No se aportan cifras de MMLU, HumanEval, GSM8K ni de evaluaciones automáticas de similitud semántica o preservación de contenido.

## Requisitos de hardware

- El adaptador en sí ocupa 73 MB; el modelo base de 750 M de parámetros debe descargarse por separado.
- Inferencia en CPU viable: el modelo base en fp32 ocupa aproximadamente 3 GB en memoria; en int8, alrededor de 750 MB a 1 GB.
- GPU consumer suficientes: cualquier GPU con 4 GB o más de VRAM puede ejecutar el modelo base en fp16 o int8 (GTX 1650, RTX 3050, RTX 4060, etc.).
- GPU de datacenter (A100, H100) no necesarias para este tamaño; sobredimensionadas para la tarea.
- Despliegue con PyTorch (torch + safetensors + sentencepiece + pyyaml + huggingface_hub) siguiendo el repositorio de GitHub del autor.
- Despliegue en navegador mediante ONNX Runtime Web con la variante int8.
- No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato de adaptador es propio y requiere el código del repositorio Thelivu.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thelivu-750M-Friendly | LoRA sobre encoder-decoder | 18,29 M adaptador / 750 M base | no disponible | Thelivu License 1.0 | Hugging Face + GitHub |
| Thelivu-750M (base) | Encoder-decoder completo | 750 M | no disponible | Thelivu License 1.0 | Hugging Face |
| Adaptadores de tono comerciales (p. ej. APIs de reescritura) | Servicio propietario | no disponible | no disponible | Propietaria | API de pago |
| Modelos de reescritura open source de propósito general | LLM decoder-only | 1-8 B tipicamente | 4K-32K tipicamente | Variable (Apache 2.0, Llama, etc.) | Hugging Face |

La comparación directa con LLM de reescritura de propósito general no es del todo equivalente: el adaptador Thelivu resuelve una sola tarea con un modelo base de 750 M, lo que reduce requisitos de hardware y permite ejecución en navegador, a costa de no ofrecer conversación, instrucciones ni multilingüismo. No se dispone de datos de benchmarks que permitan comparar calidad de reescritura frente a alternativas.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, ni siquiera castellano.
- No es un modelo de chat ni sigue instrucciones: únicamente reescribe el texto recibido.
- Riesgo de alteración de contenido: aunque copia cadenas exactas, no está garantizado que todo carácter sobreviva; la model card excluye explícitamente su uso en cláusulas legales, código, configuración y cifras financieras sin revisión humana.
- Tono inadecuado en mensajes sensibles: noticias negativas, quejas, salud, seguridad o comunicaciones serias pueden recibir un tono alegre o un emoji inapropiado.
- Sesgos: no se documentan evaluaciones de sesgo; al reescribir con un registro coloquial puede introducir matices no deseados.
- Alucinación: aunque la tarea es de reescritura, el modelo podría añadir contenido no presente en la entrada; la model card no reporta métricas de fidelidad.
- Licencia Thelivu License 1.0: es una licencia propia (no Apache 2.0 ni MIT); deben revisarse los términos antes de uso comercial.
- Formato de adaptador no estándar: no es compatible con PEFT ni con las herramientas habituales de carga de adaptadores; requiere el código del repositorio Thelivu y rechaza cargarse sobre bases distintas a Thelivu-750M.
- Longitud de salida limitada a 384 tokens nuevos con la configuración por defecto.
- Sin datos de benchmarks ni de evaluación automática de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thelivu/Thelivu-750M-Friendly
- Modelo base: https://huggingface.co/Thelivu/Thelivu-750M
- Informe técnico: https://saravanan-a-r.github.io/Thelivu/
- Repositorio GitHub: https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M-Friendly/blob/main/LICENSE
- Perfil del autor: https://www.linkedin.com/in/saravanan-a-r/
