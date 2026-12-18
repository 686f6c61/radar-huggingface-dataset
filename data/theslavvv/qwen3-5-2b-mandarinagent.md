# TheSlavvv/Qwen3.5-2B-MandarinAgent

## Resumen

Qwen3.5-2B-MandarinAgent es un fine-tune mediante LoRA del modelo Qwen3.5-2B en su variante abliterada (Huihui-Qwen3.5-2B-abliterated), desarrollado por el usuario TheSlavvv. El modelo esta orientado a tareas de programacion y uso agentico: generacion y revision de codigo en Java, Rust y Luau, formateo de llamadas a herramientas en JSON, planificacion multi-paso y automatizacion de Windows 10/11 mediante PowerShell, servicios, registro y winget.

El proyecto parte de una base multimodal Qwen3.5-2B (decoder-only transformer con soporte de imagen-texto) a la que se aplico un adaptador LoRA entrenado sobre 2.750 ejemplos sinteticos y posteriormente fusionado. El checkpoint resultante conserva la licencia Apache 2.0 y se distribuye en safetensors y en un GGUF cuantizado Q4_K_M de solo texto.

Es relevante porque ejemplifica el patron de especializacion de modelos pequenos (2B) para agentes y tool calling en entornos de escritorio, sacrificando precision general en coding a cambio de una tasa mucho mayor de invocaciones de herramienta con esquema valido. Conviene senalar que el nombre "MandarinAgent" es el nombre del proyecto y no implica capacidad en chino: el modelo es anglocentrico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 decoder-only transformer (base multimodal) |
| Parametros totales | 2B (segun model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Segun el modelo base (no se especifica cifra concreta) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido en el repo; safetensors en precision original |
| Idiomas soportados | Ingles (en); no entrenado ni evaluado en chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 decoder-only transformer de 2B parametros con capacidad multimodal (pipeline image-text-to-text). Sobre la variante abliterada de huihui-ai se entreno un adaptador LoRA en todas las capas lineales con rango r=16, alpha=32, dropout 0.05, entrenamiento solo sobre tokens del asistente, longitud maxima 768, batch efectivo 8, 1 epoca y tasa de aprendizaje 5e-5, ejecutado en una unica GPU de consumo. El adaptador se fusiono posteriormente en el checkpoint abliterado.

El conjunto de entrenamiento consta de 2.750 ejemplos sinteticos generados por plantillas: 600 de Java, 600 de Rust, 450 de Luau, 800 agenticos (400 de ellos centrados en Windows) y 300 generales. Los datos pasaron controles de esquema y de privacidad y no contienen credenciales, rutas privadas ni dominios privados. El dataset y el codigo de entrenamiento no se han publicado. La cabeza MTP (multi-token prediction) se excluye explicitamente (`mtp_num_hidden_layers=0`), por lo que la generacion es estandar y no usa decodificacion especulativa MTP. El GGUF Q4_K_M incluido es solo texto y carece de tensores de vision.

## Capacidades

- Generacion de codigo en Java (streams, genericos, concurrencia, records, comportamiento de JVM), Rust (ownership, lifetimes, manejo de errores, iteradores, smart pointers) y Luau (metatables, anotaciones de tipo, APIs de Roblox, rendimiento).
- Formateo de llamadas a herramientas en JSON con esquemas de funcion y recuperacion de errores de herramienta.
- Planificacion multi-paso y razonamiento agentico.
- Automatizacion de Windows 10/11: PowerShell, servicios, lectura de registro, firewall, winget y tareas programadas.
- Revision de codigo, analisis de algoritmos y complejidad, y explicacion de arquitectura de software.
- Capacidad multimodal (imagen-texto) heredada del modelo base, disponible solo en el checkpoint safetensors.
- Estilo de respuesta sin rechazos anadidos ni moralizacion, heredado de la base abliterada.
- Soporte de etiquetas think del modelo base (modo de razonamiento), no documentado especificamente para este fine-tune.

## Casos de uso

- Asistente de automatizacion de Windows: el modelo genera scripts de PowerShell, comandos de winget y consultas al registro para tareas administrativas repetitivas; es adecuado porque el entrenamiento incluye 400 ejemplos especificos de Windows 10/11. Ejecutar siempre en modo dry-run antes de aplicar cambios.
- Agente de tool calling en pipelines internos: con 15/20 llamadas con esquema valido en las pruebas locales, sirve como capa de formateo de invocaciones JSON en flujos donde el modelo principal delega la estructura de la llamada.
- Generacion de codigo Luau para Roblox: el modelo conoce metatables, anotaciones de tipo y APIs de Roblox, lo que lo hace util para prototipado rapido en ese ecosistema concreto, aunque el codigo debe revisarse.
- Revision y explicacion de fragmentos de Java o Rust: puede analizar complejidad, sugerir refactorizaciones y explicar comportamiento de JVM u ownership, siempre con supervision humana por la tasa de error factual de un modelo de 2B.
- Planificacion multi-paso para agentes de escritorio: descompone tareas en subtareas y produce planes estructurados que otro componente puede ejecutar, aprovechando el entrenamiento agentico del adaptador.
- Servidor local compatible con OpenAI: el GGUF Q4_K_M se puede servir con `llama-server` en loopback para integrarlo en herramientas de desarrollo locales sin depender de la nube.
- Prototipado de asistentes conversacionales en ingles: con contexto largo heredado del base y respuestas sin moralizacion, es util en entornos de investigacion donde se quiere un modelo pequeno y permisivo, asumiendo los riesgos de seguridad de la base abliterada.

## Benchmarks y rendimiento

Resultados locales publicados por el autor, ejecutados con el mismo runtime llama.cpp y cuantizacion Q4_K_M:

| Benchmark | Qwen3.5-2B | Huihui abliterated | MandarinAgent |
|---|---:|---:|---:|
| HumanEval pass@1 (40 tareas) | 25/40 | 25/40 | 19/40 |
| Tool-call valido / correcto (20) | 0/20 / 0/20 | 0/20 / 0/20 | 15/20 / 5/20 |
| Java compile pass (20) | 6/20 | 6/20 | 0/20 |
| Rust compile pass (20) | 4/20 | 2/20 | 1/20 |

HumanEval se evaluo sobre un subconjunto de 40 tareas con ejecucion de tests unitarios. Tool-call exige esquema valido e invocacion coincidente. Java y Rust solo miden compilacion, no correccion funcional. Son comprobaciones de cordura, no resultados de leaderboard. El propio autor senala que el fine-tune empeora HumanEval y las tasas de compilacion de Java/Rust respecto a las bases, a cambio de una mejora sustancial en formateo de tool calls.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,5-2 GB en Q4_K_M (GGUF de solo texto); 4-5 GB en safetensors en fp16, mas memoria adicional si se procesan imagenes.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no aportan ventaja practica para un modelo de 2B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien funciona en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), transformers con `AutoModelForImageTextToText` (usar `use_kernels=False` en Windows), y cualquier runtime compatible con GGUF. No se documenta soporte especifico de vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (40) | Tool-call valido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B (base) | 2B | Segun base | 25/40 | 0/20 | Apache 2.0 | Hugging Face |
| Huihui-Qwen3.5-2B-abliterated | 2B | Segun base | 25/40 | 0/20 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-MandarinAgent | 2B | Segun base | 19/40 | 15/20 | Apache 2.0 | Hugging Face |

Frente a las dos alternativas, MandarinAgent sacrifica precision en HumanEval (19/40 frente a 25/40) y compilacion de Java/Rust, pero mejora de forma marcada la validez de las llamadas a herramienta (15/20 frente a 0/20). Para tareas de coding general conviene usar la base o un adaptador especifico de codigo; para formateo agentico y tool calling, MandarinAgent es la opcion adecuada dentro de esta familia.

## Limitaciones y advertencias

- Tamano de 2B: comete errores factuales en explicacion de codigo y planificacion multi-paso; revisar siempre el codigo generado.
- La base abliterada puede producir contenido inseguro o incorrecto; ejecutar PowerShell en dry-run antes de aplicar cambios.
- No se ejecuto ningun benchmark estandarizado; la perdida en held-out es en distribucion y las comprobaciones locales son de cordura.
- No sustituye a un modelo de 4B o superior en razonamiento dificil.
- Regresion documentada en HumanEval y en tasas de compilacion de Java y Rust respecto a las bases.
- Cabeza MTP excluida (`mtp_num_hidden_layers=0`): sin decodificacion especulativa MTP.
- El GGUF Q4_K_M es solo texto; para entradas de imagen hay que usar el checkpoint safetensors.
- Idioma: solo ingles; no entrenado ni evaluado en chino pese al nombre del proyecto.
- Dataset y codigo de entrenamiento no publicados; los artefactos locales de entrenamiento no deben redistribuirse con el modelo.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento permisivo de la base abliterada traslada la responsabilidad de filtrado y moderacion al desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheSlavvv/Qwen3.5-2B-MandarinAgent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo intermedio (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Autor: https://huggingface.co/TheSlavvv
