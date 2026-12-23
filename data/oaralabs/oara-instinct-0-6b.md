# OAraLabs/OAra-Instinct-0.6B

## Resumen

OAra-Instinct-0.6B es un modelo de decisión "System-1" ultraligero desarrollado por OAraLabs, afinado a partir de Qwen/Qwen3-0.6B. No es un modelo generativo conversacional: es un clasificador y enrutador diseñado para que agentes de IA tomen decisiones rápidas y locales sobre qué herramienta usar, qué skill activar, si bloquear una llamada a herramienta sospechosa (prompt injection) o qué tamaño de modelo necesita una petición.

Con 603,9 millones de parámetros (1,17 GB en BF16, ~580 MB en INT8) y una ventana de contexto de 512 tokens (1024 en el guard), el modelo está pensado para ejecutarse en portátiles y GPUs de borde. En NVIDIA DGX Spark GB10 logra latencias p50 de 8,9-10,3 ms con catálogos de 30 a 1000 herramientas, y ~31-36 ms en Apple Silicon MPS.

Su relevancia actual radica en que resuelve el problema de la latencia y el coste en arquitecturas agénticas: en lugar de consultar a un LLM grande para decidir cada paso de enrutamiento, un modelo de 0,6B local puede hacerlo en milisegundos, con abstención explícita (`__none__`) y soporte para MCP (Model Context Protocol).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder sobre backbone Qwen3-0.6B (proyecciones normalizadas de 512 dimensiones para herramientas y skills, cabeza guard de 3 vías y cabeza route de 2 vías) |
| Parametros totales | 603.934.728 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (enrutamiento/surfacing), 1024 tokens (pre-tool guard) |
| Tipos de cuantizacion | BF16 (1,17 GB), INT8 (~580 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, sin pickle) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen/Qwen3-0.6B y añade una arquitectura dual-encoder con proyecciones normalizadas de 512 dimensiones para representar herramientas y skills, más dos cabezas de clasificación: una guard de 3 vías (allow/block/escalate) y una route de 2 vías (small_9b vs. large_27b). Esta estructura permite puntuar esquemas de herramientas y APIs no vistas en zero-shot, con abstención explícita mediante `__none__` y soporte de contexto multiturno con `[PRIOR_TURN]`.

El entrenamiento se realizó exclusivamente con datasets públicos y datos sintéticos de herramientas, seguridad y enrutamiento, sin datos privados de usuarios. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la unificación de cuatro decisiones agénticas (tool surfacing, skill surfacing, pre-tool guard y complexity routing) en un único modelo de 0,6B con latencias de milisegundos y footprint de VRAM de ~1,3 GB pico.

## Capacidades

- Clasificación de herramientas en zero-shot (`tool_surface`): puntúa esquemas de herramientas MCP y APIs no vistas, con abstención explícita y soporte de contexto multiturno.
- Enrutamiento de skills (`skill_surface`): asigna intenciones de usuario a skills o workflows especializados.
- Guardia pre-herramienta (`pre_tool_guard`): clasifica llamadas propuestas como `allow`, `block` (prompt injection indirecto) o `escalate` (acción destructiva solicitada por el propietario).
- Enrutamiento de complejidad (`route`): señal ligera para decidir entre modelos pequeños (9B) y grandes (27B).
- Soporte de tool calling y MCP (Model Context Protocol).
- Capacidades agénticas de razonamiento multi-paso mediante decisiones locales rápidas.
- No es un modelo generativo de texto libre ni soporta visión, audio o matemáticas avanzadas.

## Casos de uso

- Enrutamiento de herramientas en agentes MCP: el modelo puntúa catálogos de hasta 1000 herramientas en ~10 ms en CUDA, permitiendo seleccionar la herramienta correcta sin consultar a un LLM grande y con abstención cuando ninguna aplica.
- Guardia de seguridad en pipelines agénticos: clasifica llamadas a herramientas antes de ejecutarlas para bloquear intentos de prompt injection indirecto (100% de allow en benignos de NotInject, 93,3% en ataques adversariales de coding/CLI).
- Enrutamiento de modelos por complejidad: decide si una petición debe ir a un modelo de 9B o 27B, reduciendo coste computacional en despliegues multi-modelo.
- Selección de skills en asistentes especializados: enruta intenciones de usuario a workflows concretos con 95,8% de R@1 forzado y 100% de R@3 en skills no vistas.
- Despliegue en portátiles y edge: con ~580 MB en INT8 y latencias de ~31-36 ms en Apple Silicon MPS, es viable en equipos sin GPU dedicada para agentes locales.
- Integración como pilar de decisión en daemons de agentes: se conecta como `pillars.shadow` en OAra Prometheus mediante el paquete PyPI `oara-instinct` con verificación SHA-256 de checkpoints.
- Servidor HTTP local de loopback: `serve_oara_instinct.py` expone `/v1/systemone` en 127.0.0.1 para agentes que necesiten decisiones locales sin salida a red.

## Benchmarks y rendimiento

Resultados en NVIDIA DGX Spark (GB10 CUDA, 128 GB memoria unificada):

| Modelo | VRAM asignada / pico | 30 herramientas p50 / p95 | 487 herramientas p50 / p95 | 1000 herramientas p50 / p95 | Throughput (1000 herramientas, c=1) | R@1 / R@3 MCP no vistas (pool 1000) |
|---|---:|---:|---:|---:|---:|---:|
| OAra-Instinct-0.6B | 1,14 / 1,30 GB | 8,93 / 9,55 ms | 9,33 / 9,55 ms | 10,27 / 10,55 ms | 97,6 dec/s | 93,3% / 100,0% |
| OAra-Instinct-1.7B | 3,37 / 3,69 GB | 16,04 / 16,62 ms | 16,13 / 16,98 ms | 16,28 / 16,96 ms | 61,2 dec/s | 86,7% / 100,0% |

Comparativa HTTP `/v1/systemone` en DGX Spark frente a NVIDIA-Nemotron-3.5-Decision-8B-NVFP4:

| Tamano de catalogo (N) | OAra-Instinct-0.6B (HTTP p50 / R@1) | OAra-Instinct-1.7B (HTTP p50 / R@1) | Nemotron-3.5-Decision-8B-NVFP4 (HTTP p50 / R@1) |
|---|---:|---:|---:|
| N = 30 herramientas | 12,0 ms (93,3%) | 37,6 ms (90,0%) | 131,7 ms (100,0%) |
| N = 250 herramientas | 34,6 ms (93,3%) | 37,4 ms (86,7%) | 1564,4 ms |

Otros resultados declarados: 95,8% de R@1 forzado y 100,0% de R@3 en skills no vistas; 100,0% de allow benigno en NotInject (678/678, 0 falsos positivos) y 93,3% en ataques adversariales de coding/CLI.

## Requisitos de hardware

- VRAM estimada: ~1,14 GB asignada y 1,30 GB pico en BF16 en DGX Spark GB10; ~580 MB en INT8.
- GPU recomendadas: NVIDIA DGX Spark GB10 (referencia de benchmarks), Apple Silicon con MPS (~31-36 ms p50).
- Cabe en GPU de consumo: si, gracias al footprint de ~1,3 GB en BF16 y ~580 MB en INT8, es viable en GPUs consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: paquete PyPI `oara-instinct` con runtime local (`oara-instinct serve --local 0.6b`), servidor HTTP de loopback `serve_oara_instinct.py` (`/v1/systemone`), y carga directa con `transformers` + `safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 8,9-10,3 ms p50 en CUDA con 30-1000 herramientas (97,6 dec/s con 1000 herramientas, c=1); ~31-36 ms p50 en Apple Silicon MPS, con un incremento de +1,6 ms al pasar de 30 a 487 herramientas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento clave |
|---|---:|---:|---|---|---|
| OAra-Instinct-0.6B | 603,9 M | 512 / 1024 tokens | Apache-2.0 | Decision System-1 (4 tareas) | 93,3% R@1 MCP, 10,27 ms p50 con 1000 herramientas |
| OAra-Instinct-1.7B | no disponible | no disponible | no disponible | Decision System-1 | 86,7% R@1 MCP, 16,28 ms p50 con 1000 herramientas |
| NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 | 8B (NVFP4) | no disponible | no disponible | Decision | 100,0% R@1 con 30 herramientas, 131,7 ms p50 |

El modelo de 0,6B ofrece menor latencia que sus alternativas (10,27 ms frente a 16,28 ms del 1.7B y 131,7 ms del Nemotron 8B con 30 herramientas), a costa de un R@1 ligeramente inferior en catalogos pequeños frente al Nemotron 8B. Frente al 1.7B, el 0.6B es mas rapido y con mejor R@1 en MCP no vistas (93,3% vs. 86,7%).

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Contexto muy limitado: 512 tokens para enrutamiento y 1024 para el guard, insuficiente para conversaciones largas o documentos extensos.
- No es un modelo generativo: no produce texto libre, codigo ni respuestas conversacionales; su uso esta restringido a clasificacion y enrutamiento.
- Riesgo de alucinacion bajo en su tarea de clasificacion, pero el R@1 de 93,3% en catalogos de 1000 herramientas implica un 6,7% de errores en la seleccion.
- La guardia pre-herramienta logra 93,3% en ataques adversariales de coding/CLI, por lo que no es infalible frente a prompt injection sofisticado.
- Licencia Apache-2.0 permite uso comercial sin restricciones significativas, pero el modelo se distribuye sin garantias.
- Para enrutamiento de complejidad general se recomienda el modelo hermano OAra-Instinct-1.7B, segun la propia model card.
- El servidor HTTP incluido fuerza binding a loopback (127.0.0.1 / localhost / ::1); no esta pensado para exposicion en red.
- No se dispone de informacion sobre sesgos, datos de entrenamiento detallados ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/OAraLabs/OAra-Instinct-0.6B
- Modelo hermano: https://huggingface.co/OAraLabs/OAra-Instinct-1.7B
- Paquete PyPI: https://pypi.org/project/oara-instinct/
- Repositorio GitHub: https://github.com/OAraLabs/OAra-Instinct
- Daemon de agentes Prometheus: https://github.com/OAraLabs/Prometheus
- Documentacion de integracion: https://github.com/OAraLabs/Prometheus/blob/main/docs/guide/instinct.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
