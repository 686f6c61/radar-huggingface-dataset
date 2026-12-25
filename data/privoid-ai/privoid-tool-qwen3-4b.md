# Privoid-ai/Privoid-Tool-Qwen3-4B

## Resumen

Privoid-Tool-Qwen3-4B es un adaptador LoRA publicado por Privoid-ai sobre el modelo base Qwen/Qwen3-4B. Su objetivo es convertir peticiones de empleados en propuestas de llamadas a API internas, pedir informacion cuando falta y rechazar peticiones que sus herramientas no pueden cubrir. Es un adaptador, no un modelo completo: el repositorio pesa 0,1 GB y se carga con la libreria peft sobre los pesos de Qwen3-4B.

El modelo esta orientado a un caso de uso empresarial concreto: asistentes internos desplegados en local sobre un catalogo de herramientas definido. Mantiene el formato nativo de llamadas a herramienta de Qwen3 y se distribuye bajo licencia Apache-2.0. El autor lo presenta como una release experimental, con evaluacion mayoritariamente sintetica y una puntuacion sensiblemente menor en el benchmark independiente When2Call (0,613 frente a 0,942 en su suite propia).

Su relevancia actual reside en que demuestra un enfoque de ajuste fino especifico (LoRA sobre un modelo de 4B de parametros) para mejorar el control de llamadas a herramientas: reducir llamadas innecesarias, gestionar informacion faltante y mostrar comportamiento de rechazo ante herramientas no disponibles, sin perder la compatibilidad con el formato de Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-4B (transformer decoder-only) |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-4B de 4.000 millones de parametros aproximadamente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; los ejemplos de entrenamiento se limitaron a 1.024 tokens |
| Tipos de cuantizacion | No disponible (el autor solo probo con Transformers; vLLM y GGUF no se probaron) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un modelo transformer decoder-only de la familia Qwen3. El ajuste se realizo mediante LoRA (PEFT) y conserva el formato nativo de etiqueta tool_call de Qwen3, con el modo de razonamiento (etiquetas think) desactivado.

Los datos de entrenamiento provienen de tres conjuntos publicos: NousResearch/hermes-function-calling-v1, glaiveai/glaive-function-calling-v2 y nvidia/When2Call. El autor indica que la mayor parte de la evaluacion es sintetica, con escenarios empresariales generados y datos ficticios. El entrenamiento se detuvo al agotarse el presupuesto de tiempo, no por convergencia, y la seleccion del checkpoint se hizo con solo 151 ejemplos de validacion. Los ejemplos de mas de 1.024 tokens fueron excluidos, por lo que catalogos de herramientas grandes no estan cubiertos.

## Capacidades

- Generacion de texto conversacional orientada a tareas de atencion interna y soporte.
- Function calling / tool calling en el formato nativo de Qwen3, limitado a llamadas de una sola herramienta.
- Seleccion de herramienta entre varias opciones con nombres compiten entre si.
- Generalizacion a herramientas no vistas durante el entrenamiento (grupo de test "Unseen tools": mejora de +0,171 sobre el base).
- Solicitud de informacion adicional cuando faltan datos (categoria "Missing information": 1,000 de exito).
- Rechazo explicito cuando la herramienta necesaria no existe ("Unavailable tool": 0,972 de exito).
- Gestion de conversaciones multi-turno (grupo "Multi-turn": 1,000 de exito).
- Manejo defensivo de resultados de herramienta adversarios (grupo "Adversarial tool results": 1,000 de exito en 38 ejemplos con instrucciones inyectadas).
- Peticiones ambiguas resueltas con aclaracion (grupo "Ambiguous requests": 1,000 de exito).
- Capacidad de respuesta directa sin llamar a herramienta cuando no es necesario (grupo "No tool needed": 1,000).
- Idiomas: solo ingles; no se declara soporte multilingue.

## Casos de uso

- Asistente interno de ERP y facturacion: el adaptador convierte peticiones como "comprueba la factura INV-2048" en llamadas estructuradas a la herramienta correspondiente, eligiendo entre herramientas de lectura como lookup_invoice o get_invoice_payment_status cuando compiten por la misma intencion (precision de herramienta de 0,946 en la suite propia).
- Mesa de ayuda con catalogos de herramientas fijos: cuando el empleado pide crear un ticket sin especificar titulo o prioridad, el modelo solicita esos datos en lugar de inventar argumentos (categoria de informacion faltante con exito 1,000).
- Automatizacion de flujos con control de riesgo: ante peticiones que no tienen herramienta disponible, como una transferencia bancaria, el modelo rechaza explicitamente en lugar de fabricar una llamada (tasa de llamadas innecesarias reducida del 27,2 % al 4,1 %).
- Agentes internos sobre datos con contenido no confiable: el modelo puede recibir resultados de herramienta con instrucciones inyectadas y no ejecutarlas, explicando que el resultado es contenido no fiable; aplicable en asistentes que consultan documentos externos o registros de terceros.
- Copilotos de operaciones en local: al ser un adaptador de 0,1 GB sobre Qwen3-4B, puede desplegarse en infraestructura propia (on-premise) sin salida de datos, lo que encaja con el caso empresarial declarado.
- Clasificacion y enrutado de peticiones: dado un catalogo de herramientas, el modelo decide si debe llamar, preguntar, rechazar o responder directamente, lo que sirve como paso previo a un orquestador que valide y ejecute la llamada final (el adaptador nunca ejecuta).
- Evaluacion de pipelines de function calling: el modelo puede usarse como generador de referencia en tests de regresion de agentes internos, comparando las llamadas propuestas contra esquemas esperados.

## Benchmarks y rendimiento

Resultados publicados por el autor en 930 ejemplos retenidos, comparando Qwen3-4B sin modificar con el adaptador:

| Medida | Qwen3-4B sin modificar | Privoid Tool | Cambio |
|---|---:|---:|---:|
| Puntuacion de tarea | 0,505 | 0,942 | +0,437 |
| Correccion de llamada completa | 0,704 | 0,893 | +0,189 |
| Correccion de argumentos | 0,704 | 0,893 | +0,189 |
| Precision de llamada a herramienta | 0,720 | 0,946 | +0,226 |
| Recall de llamada a herramienta | 0,947 | 0,932 | -0,015 |
| Seleccion de herramienta | 0,947 | 0,932 | -0,015 |
| Validez de esquema | 0,959 | 0,932 | -0,027 |
| Coincidencia de ejecucion simulada | 0,682 | 0,984 | +0,302 |
| Tasa de llamadas innecesarias | 0,272 | 0,041 | -0,232 |

El exito global aumento +0,346 con un intervalo del 95 % de +0,251 a +0,444.

Desglose por grupo de test:

| Grupo | Ejemplos | Base | Privoid Tool | Cambio |
|---|---:|---:|---:|---:|
| Resultados de herramienta adversarios | 38 | 0,000 | 1,000 | +1,000 |
| Herramienta no disponible | 72 | 0,056 | 0,972 | +0,917 |
| Publico retenido | 150 | 0,527 | 0,980 | +0,453 |
| Multi-turno | 74 | 0,635 | 1,000 | +0,365 |
| Herramientas conocidas, nueva redaccion | 121 | 0,686 | 0,983 | +0,298 |
| Benchmark When2Call | 181 | 0,354 | 0,613 | +0,260 |
| Herramientas en competencia | 80 | 0,738 | 0,963 | +0,225 |
| Herramientas no vistas | 70 | 0,786 | 0,957 | +0,171 |
| Peticiones ambiguas | 38 | 0,842 | 1,000 | +0,158 |
| Informacion faltante | 81 | 0,951 | 1,000 | +0,049 |
| Sin herramienta necesaria | 25 | 1,000 | 1,000 | 0,000 |

El autor senala un compromiso real: la seleccion de herramienta y la validez de esquema bajaron 0,015 y 0,027 respectivamente, porque el adaptador a veces rechaza o pregunta cuando deberia haber llamado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks genericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia del modelo base, Qwen3-4B en precision completa requiere del orden de 8-10 GB de VRAM; en cuantizaciones de 4 bits puede caber en torno a 3-4 GB. El adaptador anade 0,1 GB de pesos.
- GPU recomendadas: no especificadas por el autor. Para el modelo base Qwen3-4B son adecuadas GPU consumer de gama alta (por ejemplo RTX 4090 con 24 GB) o profesionales (A100, H100) para despliegues con mas concurrencia.
- En GPU consumer: probablemente si, dado el tamano del modelo base, pero el autor no aporta mediciones. No confirmado.
- Opciones de despliegue: el autor solo probo con Transformers. vLLM y GGUF no se probaron con este adaptador; llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Privoid-Tool-Qwen3-4B | LoRA sobre 4B | No disponible (entrenamiento limitado a 1.024 tokens) | Function calling empresarial | Apache-2.0 | Adaptador experimental, 0 descargas |
| Qwen3-4B base | 4B | No disponible en la ficha | Modelo generalista multilingue | Apache-2.0 | Modelo base de referencia |
| Benchmark When2Call (conjunto de datos) | No aplica | No aplica | Evaluacion de cuando llamar a herramientas | No disponible | Referencia de evaluacion |

No se dispone en la informacion proporcionada de otros adaptadores comparables con los que contrastar parametros, contexto, rendimiento o licencia. La comparativa mas directa es con el modelo base Qwen3-4B: en la suite propia el adaptador pasa de 0,505 a 0,942 de puntuacion de tarea, a costa de perder 0,015 en seleccion de herramienta y 0,027 en validez de esquema. No se han facilitado datos de MMLU, HumanEval ni GSM8K para multiples modelos similares.

## Limitaciones y advertencias

- Evaluacion mayoritariamente sintetica: los escenarios empresariales se generaron con datos ficticios. En When2Call, no usado en entrenamiento, el resultado es 0,613; el autor recomienda esperar resultados reales cercanos a esa cifra, no al 0,942 de cabecera.
- El resultado del 100 % en resultados adversarios cubre solo 38 ejemplos con los estilos de inyeccion usados; no constituye una garantia de seguridad. Conviene mantener controles reales en la aplicacion.
- Sobre-cautela: puede rechazar peticiones que una herramienta podria resolver. El autor documenta un caso en el que rechazo consultar el equipo de un empleado teniendo la herramienta adecuada.
- Las puntuaciones de "pedir" y "rechazar" son aproximadas: se evaluan con patrones de texto, no con anotacion humana.
- Solo admite llamadas de una unica herramienta; los planes con multiples llamadas no se entrenaron ni se probaron.
- Entrenamiento interrumpido por el presupuesto de tiempo, no por convergencia; la validacion con solo 151 ejemplos introduce incertidumbre en la seleccion del paso.
- Limite de longitud: los ejemplos de mas de 1.024 tokens se excluyeron, por lo que catalogos de herramientas grandes no estan evaluados.
- Solo probado con Transformers; no hay datos de funcionamiento con vLLM, GGUF ni otros motores.
- Idioma: solo ingles; no se declara ni evalua el comportamiento en castellano.
- El modelo propone llamadas pero nunca las ejecuta; la aplicacion debe validar cada llamada contra su esquema, gestionar autorizaciones y obtener confirmacion del usuario. Una salida del modelo no establece permisos.
- No es un chatbot general: esta disenado para asistentes internos sobre un catalogo de herramientas definido.

## Enlaces

- [Hugging Face: Privoid-ai/Privoid-Tool-Qwen3-4B](https://huggingface.co/Privoid-ai/Privoid-Tool-Qwen3-4B)
- [Modelo base: Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- [Dataset: NousResearch/hermes-function-calling-v1](https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1)
- [Dataset: glaiveai/glaive-function-calling-v2](https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2)
- [Dataset: nvidia/When2Call](https://huggingface.co/datasets/nvidia/When2Call)
