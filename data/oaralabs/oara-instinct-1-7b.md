# OAraLabs/OAra-Instinct-1.7B

## Resumen

OAra-Instinct-1.7B es un modelo compacto de decisión "System-1" orientado a agentes de IA, desarrollado por OAraLabs como un fine-tune del backbone Qwen/Qwen3-1.7B (Apache-2.0). En lugar de generar texto libre, el modelo actúa como un clasificador de decisión de un solo paso forward: dado un estado (petición del usuario, catálogo de herramientas, contexto no confiable, etc.) y una pregunta de elección múltiple, devuelve una etiqueta de decisión. Está diseñado para ejecutarse en local con latencias de decenas de milisegundos.

El modelo unifica cuatro decisiones de control agéntico en una arquitectura dual-encoder: surfacing zero-shot de herramientas MCP/API no vistas (hasta 1.000+ herramientas simultáneas), surfacing de skills, guardia pre-tool de tres vías (allow/block/escalate) contra prompt injection indirecta, y enrutado de complejidad entre modelos pequeños y grandes. Con 1.747.876.872 parámetros, ventana de contexto de 512 tokens para enrutado/surfacing y 1024 tokens para el guard, y pesos en safetensors BF16 (3,39 GB), es relevante ahora porque permite añadir control y seguridad a stacks de agentes sin cargar un LLM grande en el camino crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder sobre backbone Qwen3-1.7B (proyecciones normalizadas de 512 dimensiones para tool y skill + cabeza de guard de 3 vías + cabeza de route de 2 vías) |
| Parametros totales | 1.747.876.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (turn routing / surfacing), 1024 tokens (pre-tool guard) |
| Tipos de cuantizacion | BF16 en los pesos publicados; no se documentan otras cuantizaciones para este modelo |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 3,39 GB BF16; repo de 3,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y añade una arquitectura dual-encoder con proyecciones normalizadas de 512 dimensiones para herramientas y skills, más dos cabezas de clasificación: una de guard de tres vías (allow, block, escalate) y otra de enrutado de dos vías (small_9b frente a large_27b). Cada decisión se resuelve en un único forward pass del encoder, sin generación autoregresiva, lo que explica las latencias de 16,0–16,3 ms p50 en NVIDIA DGX Spark GB10 CUDA y ~47–53 ms p50 en Apple Silicon MPS.

Según la model card, el fine-tune se realizó únicamente sobre datasets públicos y datos sintéticos de herramientas públicas, seguridad y enrutado, sin datos privados de usuarios. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es el surfacing zero-shot de catálogos de herramientas no vistas (probado hasta 1.000+ herramientas cargadas simultáneamente en 16,3 ms en CUDA) con abstención explícita mediante `__none__` y soporte de contexto multi-turno con etiquetas `[PRIOR_TURN]`.

## Capacidades

- Clasificación de decisión en un solo paso forward: devuelve etiquetas de elección múltiple en lugar de texto generado.
- Surfacing zero-shot de herramientas MCP/API no vistas, con abstención explícita (`__none__`) y soporte de contexto multi-turno (`[PRIOR_TURN]`).
- Surfacing zero-shot de skills y workflows a partir de la intención del usuario, sin volcar catálogos completos en el prompt del LLM principal.
- Guardia pre-tool de tres vías: `allow`, `block` (secuestro por prompt injection indirecta) y `escalate` (acción destructiva solicitada por el propietario).
- Enrutado de complejidad de turno entre un modelo pequeño (`small_9b`) y uno grande (`large_27b`).
- Integración con tool calling y MCP a través de los paquetes y servidores de OAraLabs.
- Capacidades multilingües: solo inglés (`en`).
- Capacidad especial: modo "System-1" de decisión rápida, pensado como pilar de control en stacks agénticos (por ejemplo, `pillars.shadow` en OAra Prometheus).

## Casos de uso

- Selección de herramientas en agentes MCP: dado un catálogo de cientos o miles de herramientas, el modelo puntúa y elige la más adecuada en 16,3 ms en CUDA, evitando inyectar todo el catálogo en el prompt del LLM principal.
- Protección frente a prompt injection indirecta: antes de ejecutar una tool call, el guard de tres vías clasifica la propuesta como `allow`, `block` o `escalate`; la model card reporta 0,00 % de falsos positivos en 898 comprobaciones benignas.
- Enrutado de coste entre modelos: el modelo decide si un turno puede resolverlo un modelo pequeño (`small_9b`) o requiere escalar a uno grande (`large_27b`), reduciendo coste y latencia en producción.
- Enrutado de skills y workflows: en asistentes con múltiples flujos especializados, el modelo dirige la intención del usuario al skill correcto sin cargar las definiciones completas en el contexto del LLM.
- Pilar de observación en daemons de agentes: integrado como `pillars.shadow` en OAra Prometheus, permite auditar decisiones de enrutado y surfacing sin bloquear el flujo principal.
- Despliegue en edge y portátiles: con 3,39 GB BF16 y latencias de ~47–53 ms en Apple Silicon MPS, es viable ejecutarlo en local junto a un LLM pequeño; para edge más ligero existe el modelo hermano OAra-Instinct-0.6B.
- Servidor HTTP local para stacks agénticos: `serve_oara_instinct.py` expone `/v1/systemone` con binding solo loopback (`127.0.0.1`, `localhost`, `::1`) para integrarse en pipelines existentes.

## Benchmarks y rendimiento

La model card publica datos de latencia y escalado en NVIDIA DGX Spark (GB10 CUDA, 128 GB de memoria unificada), aunque la tabla de benchmarks aparece truncada en la información disponible. Los datos confirmados son:

| Metrica | Valor |
|---|---|
| Latencia warm p50 (DGX Spark GB10 CUDA) | 16,0–16,3 ms para 30 a 1.000 herramientas |
| Latencia warm p50 (Apple Silicon MPS) | ~47–53 ms; escala +3,6 ms de 30 a 487 herramientas |
| Memoria CUDA asignada / pico | 3,37 GB / 3,69 GB |
| Falsos positivos del guard | 0,00 % en 898 comprobaciones benignas |
| Herramientas simultaneas probadas | 1.000+ en 16,3 ms CUDA |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,37 GB asignados y 3,69 GB de pico en BF16 según la model card (medido en DGX Spark GB10 CUDA).
- GPU recomendadas: NVIDIA DGX Spark GB10 (referencia medida); cualquier GPU con al menos ~4 GB de VRAM libre debería poder cargar los pesos BF16.
- Consumer GPU: cabe en GPUs de consumo con 4 GB o más de VRAM en BF16; no se documentan cuantizaciones INT8/INT4 para esta variante de 1.7B (el modelo hermano 0.6B sí menciona ~580 MB en INT8).
- Apple Silicon: soportado vía MPS con latencias de ~47–53 ms p50.
- Opciones de despliegue: CLI `oara-instinct` desde PyPI (`oara-instinct fetch 1.7b` y `oara-instinct serve --local 1.7b`), servidor HTTP loopback `serve_oara_instinct.py` (`/v1/systemone`), y carga estándar con `transformers` + `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,0–16,3 ms p50 en CUDA para 30 a 1.000 herramientas; ~47–53 ms p50 en MPS. El throughput para 1.000 herramientas con concurrencia 1 aparece en la tabla truncada de la model card y no está disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OAra-Instinct-1.7B | 1.747.876.872 | 512 / 1024 tokens | Clasificacion de decision agentica (tool surfacing, guard, routing) | Apache-2.0 | Hugging Face, PyPI (`oara-instinct`) |
| OAra-Instinct-0.6B | no disponible | no disponible | Misma familia de decisiones agenticas, orientado a edge | Apache-2.0 (segun repo) | Hugging Face (`OAraLabs/OAra-Instinct-0.6B`) |
| Qwen/Qwen3-1.7B | ~1.7B | no disponible en esta ficha | Generacion de texto general | Apache-2.0 | Hugging Face |

La comparativa con otros clasificadores de enrutado o guardias de prompt injection de terceros no está disponible en la información proporcionada. Frente a Qwen3-1.7B, OAra-Instinct-1.7B no genera texto: sustituye la generación por cabezas de clasificación especializadas con latencias de milisegundos.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay capacidades multilingües documentadas.
- La ventana de contexto es corta (512 tokens para enrutado/surfacing, 1024 para el guard), lo que limita el tamaño de los catálogos o contextos que se pueden evaluar en una sola llamada.
- No es un modelo generativo: no produce texto, código ni respuestas; solo etiquetas de decisión. No debe usarse como LLM principal.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en dominios alejados de los datos sintéticos de entrenamiento; la cifra de 0,00 % de falsos positivos corresponde a 898 comprobaciones benignas concretas y no garantiza comportamiento fuera de esa distribución.
- El guard está diseñado para prompt injection indirecta en tool calls; no se documenta cobertura frente a otros vectores de ataque.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El servidor HTTP incluido impone binding solo loopback; para exposición en red habría que añadir una capa de proxy propia.
- El número de descargas (51) y likes (1) en Hugging Face es muy bajo, lo que sugiere un modelo reciente y poco validado por la comunidad.
- No se documentan cuantizaciones oficiales para la variante 1.7B, lo que puede limitar el despliegue en hardware con menos de 4 GB de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/OAraLabs/OAra-Instinct-1.7B
- Modelo hermano 0.6B: https://huggingface.co/OAraLabs/OAra-Instinct-0.6B
- Paquete PyPI: https://pypi.org/project/oara-instinct/
- Repositorio GitHub: https://github.com/OAraLabs/OAra-Instinct
- Daemon de agentes Prometheus: https://github.com/OAraLabs/Prometheus
- Documentación de integración: https://github.com/OAraLabs/Prometheus/blob/main/docs/guide/instinct.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
