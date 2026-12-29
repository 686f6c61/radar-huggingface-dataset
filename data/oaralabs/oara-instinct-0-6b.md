# OAraLabs/OAra-Instinct-0.6B

## Resumen
OAra-Instinct-0.6B es un modelo ligero de decision para agentes de IA desarrollado por OAraLabs, afinado a partir de Qwen/Qwen3-0.6B. No es un generador de texto general: es un clasificador y enrutador de "system-1" (decisiones rapidas y acotadas) diseñado para resolver cuatro tareas de control agentico: seleccionar herramientas (tool surfacing) sobre esquemas MCP no vistos, seleccionar habilidades o workflows (skill surfacing), aplicar una guarda previa a la ejecucion de herramientas (pre-tool guard) con tres salidas (permitir, bloquear, escalar) y emitir una senal de complejidad para enrutar entre modelos pequenos y grandes.

El modelo pesa 603.934.728 parametros, con 1,17 GB en BF16 y aproximadamente 580 MB en INT8. Su ventana de contexto es corta (512 tokens para enrutamiento y surfacing, 1024 para la guarda previa), algo suficiente para decisiones sobre esquemas de herramientas pero no para razonamiento multi-turno extenso.

Es relevante ahora porque el ecosistema de agentes requiere puntos de control ligeros y locales que decidan que herramienta invocar y si una llamada propuesta es segura, sin depender de un LLM grande. El autor indica que esta version es un archivo historico sustituido por la generacion OAra-Instinct 2 (0.8B, 2B, 4B y 9B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder (proyecciones normalizadas de 512 dimensiones para herramientas y habilidades, cabeza de guarda de 3 vias y cabeza de ruta de 2 vias), afinado sobre Qwen/Qwen3-0.6B |
| Parametros totales | 603.934.728 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (enrutamiento/surfacing), 1024 tokens (pre-tool guard) |
| Tipos de cuantizacion | No disponible como publicacion oficial; el autor reporta BF16 (1,17 GB) e INT8 (~580 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, sin pickle) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-0.6B y lo reconfigura como un codificador dual para tareas de clasificacion y enrutamiento. Las entradas de herramientas, habilidades y estados se proyectan a vectores normalizados de 512 dimensiones, sobre los que operan dos cabezas adicionales: una de guarda de 3 vias (allow, block, escalate) y una de ruta de 2 vias (small_9b, large_27b). El pipeline en el Hub es text-classification, aunque los tags incluyen text-generation y tool-calling.

El autor indica que el ajuste se realizo exclusivamente sobre conjuntos de datos publicos y datos sinteticos de herramientas, seguridad y enrutamiento, sin datos privados de usuarios. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se uso RLHF o DPO. Tampoco se detalla si la proyeccion de 512 dimensiones implica cambios estructurales sobre el backbone de Qwen3-0.6B o una cabeza adicional sobre representaciones existentes.

## Capacidades
- Zero-shot tool surfacing: puntua esquemas de herramientas MCP no vistas, con abstencion explicita mediante la salida `__none__` y soporte de contexto multi-turno via `[PRIOR_TURN]`.
- Zero-shot skill surfacing: enruta la intencion del usuario a habilidades o workflows especializados.
- Pre-tool guard de 3 vias: clasifica llamadas propuestas como `allow`, `block` (posible secuestro por inyeccion indirecta de prompt) o `escalate` (accion destructiva o de alto riesgo solicitada por el propietario).
- Enrutamiento de complejidad: senal ligera para decidir entre un modelo pequeno (`small_9b`) y uno grande (`large_27b`). El autor recomienda OAra-Instinct-1.7B para un enrutamiento de complejidad general mas solido.
- Procesamiento de hasta 1000+ herramientas cargadas simultaneamente.
- No dispone de generacion de texto libre, razonamiento abierto, capacidad matematica, vision, audio ni codificacion general; su alcance es la clasificacion y el enrutamiento.
- Interfaz de despliegue: CLI `oara-instinct` desde PyPI con servidor NDJSON en stdio, y servidor HTTP local en `/v1/systemone` con enlace restringido a loopback.

## Casos de uso
- Seleccion de herramientas en agentes MCP: dado un estado de usuario y un catalogo de esquemas MCP, el modelo emite la herramienta mas probable en 8,9-10,3 ms sobre NVIDIA DGX Spark GB10 CUDA, con 93,3% R@1 y 100,0% R@3 sobre un pool de 1000 herramientas no vistas.
- Guarda de seguridad previa a la ejecucion: intercepta llamadas propuestas y clasifica como `block` los intentos de secuestro por inyeccion indirecta de prompt; el autor reporta 100,0% de allow en `NotInject` (678/678, 0 falsos positivos) y 93,3% en ataques adversariales de codigo y CLI.
- Enrutamiento de modelos en produccion: emite una senal de complejidad para enviar consultas sencillas a un modelo de ~9B y las complejas a uno de ~27B, reduciendo coste y latencia mediante un componente de ~1,17 GB BF16.
- Enrutamiento de flujos de trabajo: clasifica la intencion del usuario hacia habilidades especializadas, con 95,8% R@1 forzado y 100,0% R@3 sobre habilidades no vistas.
- Integracion con el daemon de agentes Prometheus: OAraLabs lo conecta como pilar de decision en modo observacion (`pillars.shadow`), de modo que se puede evaluar la calidad de sus decisiones sin bloquear trafico real.
- Despliegue local en portatiles y GPU de borde: el modelo cabe en 1,30 GB de VRAM pico y opera en ~31-36 ms p50 sobre Apple Silicon MPS, adecuado para asistentes de escritorio que no pueden depender de la nube.
- Filtro de escalado en herramientas de alto riesgo: antes de ejecutar acciones destructivas (pagos, borrados, cambios de infraestructura), la salida `escalate` activa una confirmacion humana.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre NVIDIA DGX Spark (GB10 CUDA, 128 GB de memoria unificada):

| Modelo | VRAM asignada/pico | 30 herramientas p50/p95 | 487 herramientas p50/p95 | 1000 herramientas p50/p95 | Throughput (1000 herramientas, c=1) | R@1 / R@3 MCP no vistas (pool 1000) |
|---|---:|---:|---:|---:|---:|---:|
| OAra-Instinct-0.6B | 1,14 / 1,30 GB | 8,93 / 9,55 ms | 9,33 / 9,55 ms | 10,27 / 10,55 ms | 97,6 dec/s | 93,3% / 100,0% |
| OAra-Instinct-1.7B | 3,37 / 3,69 GB | 16,04 / 16,62 ms | 16,13 / 16,98 ms | 16,28 / 16,96 ms | 61,2 dec/s | 86,7% / 100,0% |

Otras cifras reportadas en la model card:
- Skill surfacing: 95,8% R@1 forzado y 100,0% R@3 sobre habilidades no vistas.
- Pre-tool guard: 100,0% de allow benigno en `NotInject` (678/678, 0 falsos positivos) y 93,3% en ataques adversariales de codigo y CLI.
- Latencia caliente en Apple Silicon MPS: ~31-36 ms p50; el coste crece +1,6 ms al pasar de 30 a 487 herramientas.
- No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de proposito general, coerente con el alcance restringido del modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: 1,30 GB pico en BF16 segun la medicion en GB10 CUDA (1,14 GB asignada); ~580 MB en INT8 segun el autor.
- GPU recomendadas: NVIDIA DGX Spark GB10 CUDA, donde se obtienen los 8,9-10,3 ms p50; Apple Silicon con MPS obtiene ~31-36 ms p50.
- Cabe en GPU de consumo y en portatiles: con ~1,3 GB de VRAM pico es viable en GPU integradas y en Apple Silicon. No se publican mediciones concretas en RTX 4090, A100 o H100.
- Opciones de despliegue: Transformers y safetensors (libreria declarada en el Hub); paquete PyPI `oara-instinct` con servidor NDJSON stdio; servidor HTTP local en `/v1/systemone` con enlace restringido a loopback; el Hub marca compatibilidad con text-embeddings-inference y endpoints. No se menciona soporte verificado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,27 ms p50 y 10,55 ms p95 con 1000 herramientas y concurrencia c=1 en GB10 CUDA; 97,6 dec/s. Escala de 30 a 1000 herramientas con un incremento de ~1,3 ms en p50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OAra-Instinct-0.6B | 603,9 M | 512 (enrutamiento) / 1024 (guarda) | 93,3% R@1 y 100,0% R@3 con 1000 herramientas; 100,0% allow en NotInject; 93,3% en adversariales | Apache-2.0 | Hugging Face y PyPI |
| OAra-Instinct-1.7B | No disponible en la informacion | No disponible | 86,7% R@1 y 100,0% R@3 con 1000 herramientas; recomendado para enrutamiento de complejidad general | No disponible | Hugging Face |
| OAra-Instinct 2 (0.8B, 2B, 4B, 9B) | No disponible | No disponible | No disponible | No disponible | Hugging Face (sustituye a esta version) |
| Qwen/Qwen3-0.6B (modelo base) | No disponible | No disponible | No disponible para estas tareas concretas | Apache-2.0 | Hugging Face |

El unico comparable con datos en la informacion disponible es OAra-Instinct-1.7B, que ocupa 3,37/3,69 GB, triplica la latencia (16,04-16,28 ms p50) y rinde peor en recuperacion de herramientas con el pool de 1000 (86,7% R@1 frente a 93,3%), a cambio de que el autor lo recomienda para enrutamiento de complejidad general.

## Limitaciones y advertencias
- El autor marca esta version como archivo historico: la generacion OAra-Instinct 2 la sustituye. Se desaconseja nuevo desarrollo sobre la 0.6B.
- Solo ingles: no se reporta soporte multilingue, lo que limita su uso en entornos en castellano sin traduccion previa.
- Ventana de contexto muy corta (512 y 1024 tokens): no sirve para conversaciones largas ni para razonamiento profundo; los esquemas de herramientas y las peticiones deben resumirse.
- No es un generador de texto: no debe usarse como chat ni para redaccion, codigo o matematicas, pese a los tags text-generation y tool-calling.
- La guarda previa es una heuristica ligera: 93,3% en ataques adversariales de codigo y CLI implica que ~1 de cada 15 ataques no se bloquea; exige defensa en profundidad y no debe ser el unico control de seguridad.
- Sesgos y alucinacion: no se documentan evaluaciones de sesgo ni tasas de alucinacion. Al emitir salidas de clasificacion, el riesgo principal es una seleccion de herramienta incorrecta o una abstencion `__none__` errónea, no texto inventado.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion, sin obligacion de publicar modificaciones; se requiere conservar avisos y patentes aplicables.
- Interfaz HTTP sujeta a loopback: el servidor `/v1/systemone` solo escucha en 127.0.0.1/localhost/::1, de modo que no es directamente accesible desde red sin un proxy adicional.
- Datos de renders: las cifras de latencia se han medido en DGX Spark GB10 y Apple Silicon MPS; no hay mediciones publicadas en GPU de datacenter ni en otras arquitecturas.
- Descargas reportadas en el Hub: 80, con 0 likes, lo que indica una adopcion muy limitada y poco contraste de terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OAraLabs/OAra-Instinct-0.6B
- Generacion sustituta OAra-Instinct 2 (0.8B): https://huggingface.co/OAraLabs/OAra-Instinct-2-0.8B
- Generacion sustituta OAra-Instinct 2 (2B): https://huggingface.co/OAraLabs/OAra-Instinct-2-2B
- Generacion sustituta OAra-Instinct 2 (4B): https://huggingface.co/OAraLabs/OAra-Instinct-2-4B
- Generacion sustituta OAra-Instinct 2 (9B): https://huggingface.co/OAraLabs/OAra-Instinct-2-9B
- Modelo recomendado para enrutamiento de complejidad: https://huggingface.co/OAraLabs/OAra-Instinct-1.7B
- Paquete PyPI `oara-instinct`: https://pypi.org/project/oara-instinct/
- Repositorio GitHub de OAra-Instinct: https://github.com/OAraLabs/OAra-Instinct
- Daemon de agentes Prometheus: https://github.com/OAraLabs/Prometheus
- Documentacion de integracion en Prometheus: https://github.com/OAraLabs/Prometheus/blob/main/docs/guide/instinct.md
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
