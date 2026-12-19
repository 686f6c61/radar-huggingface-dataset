# pearsonkyle/gemma4-e4b-coder

## Resumen

`gemma4-e4b-coder` es un ajuste fino (fine-tune) de Google Gemma 4 E4B instruido (`google/gemma-4-E4B-it`), publicado por el usuario pearsonkyle en Hugging Face. Su objetivo es especializar al modelo base en agentes que invocan herramientas a traves del Model Context Protocol (MCP), con enfasis en sesiones de programacion y en reducir el numero de llamadas repetidas a herramientas durante bucles de agente.

El modelo se entreno sobre tres aplicaciones reales con herramientas: Deck Doctor (construccion de mazos de Magic: The Gathering), Club WoW (guia de mazmorras y botin de World of Warcraft) y Exoplanet Science Lab (ajuste de datos de telescopio), ademas de sesiones de codigo. Segun la model card, con el modo de razonamiento desactivado ("thinking off") supera al modelo original en todas las pruebas de aplicacion, mientras que con razonamiento activado el original sigue por delante en algunas.

El repo principal contiene pesos en precision completa (bf16, 14,9 GiB), e incluye un drafter para decodificacion especulativa. Existen variantes cuantizadas W4A16 para vLLM y GGUF para llama.cpp. Por su tamano (~8.000 millones de parametros) y su enfoque en tool calling, es relevante para quien necesite agentes ligeros desplegables en GPU de consumo o una sola GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B), con soporte de decodificacion especulativa y MTP |
| Parametros totales | 7.996.156.490 (~8.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (precision completa), W4A16 (GPTQ), GGUF (4-bit y otras variantes) |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | safetensors (repo principal), GGUF (repo alternativo) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y conserva su arquitectura transformer. La model card menciona soporte de decodificacion especulativa y MTP (multi-token prediction), e incluye un drafter en el repo para acelerar la inferencia. No se detallan en la informacion disponible el numero de capas, dimensiones ocultas, mecanismo de atencion ni la longitud de contexto nativa.

El ajuste fino se realizo sobre datos de tres aplicaciones reales con herramientas MCP (Deck Doctor, Club WoW y Exoplanet Science Lab) y sesiones de programacion. No se indican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Una innovacion destacable es la plantilla de chat propia (`chat_template.jinja`), que informa al modelo del tipo de cada argumento de herramienta; la plantilla original de Google no lo hace, lo que segun el autor afecta al rendimiento en tool calling.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling, con enfasis en herramientas expuestas via Model Context Protocol (MCP).
- Razonamiento multi-paso y ejecucion de bucles de agente, con menor tendencia a repetir llamadas a herramientas que el modelo base.
- Programacion y asistencia en sesiones de codigo (entrenado con sesiones de coding).
- Modo de razonamiento ("thinking") activable o desactivable; los resultados destacados de la model card corresponden a thinking off.
- Capacidad de procesamiento de imagen y texto declarada en los tags del Hub (`image-text-to-text`), aunque la model card no detalla su uso.
- Soporte de decodificacion especulativa mediante el drafter incluido.
- Compatible con endpoints y con vLLM.

## Casos de uso

- Agentes MCP en produccion: el modelo puede gestionar conversaciones con herramientas externas (por ejemplo, APIs de juegos, laboratorios cientificos o sistemas internos) reduciendo llamadas repetidas, lo que abarata el coste por tarea en bucles de agente.
- Asistente de programacion integrado en IDE o CLI: con tool calling y entrenamiento en sesiones de codigo, puede invocar herramientas de edicion, ejecucion de tests y control de versiones en flujos de desarrollo.
- Automatizacion de tareas de analisis cientifico: el entrenamiento con Exoplanet Science Lab lo hace adecuado para pipelines donde el agente ajusta datos de telescopio mediante herramientas especializadas.
- Atencion al cliente con acceso a sistemas: su soporte de function calling permite conectar el modelo a bases de datos o CRMs para resolver consultas multi-turno con acciones concretas.
- Orquestacion de agentes en entornos con recursos limitados: al caber en una GPU de consumo con cuantizacion GGUF o W4A16, sirve para prototipos y despliegues en edge o estaciones de trabajo.
- Generacion de guias y recomendaciones estructuradas: el entrenamiento en Deck Doctor y Club WoW lo orienta a producir respuestas con pasos y datos concretos a partir de herramientas de consulta.
- Evaluacion de agentes y harnesses de codigo: util como modelo de referencia para medir bucles de agente y tasa de exito en tareas de tool use.

## Benchmarks y rendimiento

Los datos publicados en la model card (con thinking off) son:

| Prueba | gemma4-e4b-coder | Gemma 4 E4B original |
|---|---|---|
| Deck Doctor MCP, llamada unica | 0,939 | 0,663 |
| Exoplanet Science Lab MCP | 0,700 | 0,490 |
| Agent Loop Index, bucles (de 84 intentos) | 0 a 2 | 7 |
| Agent Loop Index, tareas resueltas | 45-52 % | 65 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~14,9 GiB en bf16 (precision completa); ~9,6 GiB con W4A16 para vLLM; entre 3,55 y 5,79 GiB con GGUF para llama.cpp.
- GPU recomendadas: A100, H100 o L40S para bf16 con margen; RTX 4090 (24 GB) para bf16 o W4A16; GPUs de 8-12 GB para GGUF.
- Cabe en GPU de consumo: si, en RTX 4090 con bf16; en GPUs de 8-12 GB con GGUF (el 4-bit GGUF es mas debil en tool use MCP, segun el autor).
- Opciones de despliegue: transformers, vLLM (repo principal o W4A16), llama.cpp (GGUF), endpoints compatibles.
- Latencia y throughput: no disponible; se menciona soporte de decodificacion especulativa con drafter incluido para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-e4b-coder | ~8.000 M | no disponible | Agentes MCP y coding | Gemma | Hugging Face (bf16, W4A16, GGUF) |
| google/gemma-4-E4B-it | ~8.000 M | no disponible | Modelo base instruido | Gemma | Hugging Face |
| Gemma 4 E4B QAT | ~8.000 M | no disponible | Base cuantizada oficial | Gemma | Hugging Face |

Frente al modelo base, el fine-tune mejora en las pruebas de aplicacion con thinking off, pero el original resuelve mas tareas en el Agent Loop Index (65 % frente a 45-52 %). No hay datos disponibles de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Entrenado y evaluado principalmente en ingles; no hay evidencia de rendimiento multilingue.
- Riesgo de alucinacion en tool calling y en respuestas factuales, especialmente con cuantizacion 4-bit GGUF, que el autor senala como mas debil en MCP.
- El modo thinking activado puede reducir la ventaja frente al modelo base en algunas pruebas.
- La licencia Gemma impone condiciones de uso comercial que deben revisarse antes de produccion.
- El rendimiento en bucles de agente se midio en un conjunto limitado (84 intentos) y en tres aplicaciones concretas; la generalizacion a otros dominios no esta documentada.
- La plantilla de chat propia es necesaria para el comportamiento esperado en tool calling; usar la plantilla original de Google puede degradar resultados.
- No se dispone de datos sobre longitud de contexto, sesgos conocidos ni latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pearsonkyle/gemma4-e4b-coder
- Variante W4A16: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gptq-w4a16
- Variante GGUF: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Demo Deck Doctor: https://deck.doctor
- Demo Club WoW: https://clubwow.gg/agent
- Demo Exoplanet Science Lab: https://exoplanet.science
