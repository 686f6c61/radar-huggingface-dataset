# OAraLabs/OAra-Instinct-0.6B

## Resumen

OAra-Instinct-0.6B es un modelo de decisión "System-1" ultraligero desarrollado por OAraLabs, afinado a partir de Qwen/Qwen3-0.6B, diseñado para ejecutarse en local en portátiles y GPUs de borde. Su propósito no es generar texto libre, sino resolver cuatro decisiones de control dentro de un agente: seleccionar herramientas MCP no vistas (tool_surface), enrutar intenciones a skills (skill_surface), clasificar llamadas a herramientas propuestas como permitir, bloquear o escalar (pre_tool_guard) y emitir una señal de complejidad para enrutar entre modelos pequeños y grandes (route).

Con 603.934.728 parámetros y un formato de pesos safetensors de 1,17 GB en BF16 (unos 580 MB en INT8), el modelo emplea una arquitectura de doble codificador con proyecciones normalizadas de 512 dimensiones para herramientas y skills, una cabeza de guarda de tres vías y una cabeza de enrutamiento de dos vías. Su relevancia actual radica en que cubre funciones de orquestación de agentes con latencias de decenas de milisegundos en Apple Silicon MPS (aproximadamente 31-36 ms p50), lo que permite ejecutar control de seguridad y enrutamiento sin depender de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Doble codificador sobre Qwen/Qwen3-0.6B (proyecciones normalizadas de 512 dimensiones para herramientas y skills, cabeza de guarda de 3 vías, cabeza de enrutamiento de 2 vías) |
| Parámetros totales | 603.934.728 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 tokens (enrutamiento y surfacing), 1024 tokens (pre-tool guard) |
| Tipos de cuantización | BF16 (1,17 GB), INT8 (~580 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sin pickle) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3-0.6B y lo adapta mediante fine-tuning a una arquitectura de doble codificador orientada a clasificación y recuperación de candidatos, no a generación autoregresiva. Las proyecciones de 512 dimensiones, normalizadas, permiten puntuar herramientas y skills arbitrarias en tiempo de inferencia sin reentrenamiento, incluyendo catálogos de hasta 487-1000 herramientas cargadas simultáneamente. Sobre esa representación se añaden dos cabezas específicas: una de guarda de tres vías (allow, block, escalate) para llamadas a herramientas propuestas y otra de enrutamiento de dos vías (small_9b frente a large_27b).

El entrenamiento se realizó sobre datos agénticos públicos y sintéticos curados, sin datos privados de usuarios, según la model card. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo soporta contexto multi-turno mediante marcadores [PRIOR_TURN] para resolver referencias anafóricas en el enrutamiento de herramientas.

## Capacidades

- Selección zero-shot de herramientas MCP y esquemas de API no vistos, con abstención explícita mediante la etiqueta __none__.
- Enrutamiento zero-shot de intenciones de usuario a skills y flujos de trabajo especializados.
- Guarda previa a la ejecución de herramientas: clasificación en tres vías (allow, block, escalate) para detectar secuestros por inyección de prompt indirecta y acciones destructivas solicitadas por el propietario.
- Señal de enrutamiento de complejidad para decidir entre modelos de 9B y 27B.
- Soporte de contexto multi-turno con marcadores [PRIOR_TURN] para seguimientos anafóricos.
- Clasificación de texto (pipeline text-classification) y generación de embeddings de herramientas y skills.
- Capacidad de operar con catálogos grandes de herramientas (hasta 1000+ cargadas simultáneamente).
- No dispone de generación de texto libre, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Orquestación de agentes con catálogos MCP grandes: el modelo puntúa herramientas no vistas en milisegundos y permite cargar cientos de esquemas sin degradar la latencia (35,7 ms p50 con 487 herramientas), lo que simplifica la selección dinámica de herramientas en asistentes locales.
- Seguridad en agentes autónomos: la cabeza pre_tool_guard clasifica llamadas propuestas antes de ejecutarlas, bloqueando inyecciones de prompt indirectas (71,0% TPR en InjecAgent, 100% de permitidas benignas en NotInject) y escalando acciones destructivas solicitadas por el propietario.
- Enrutamiento de modelos en producción: la cabeza route emite una señal de complejidad que permite dirigir consultas sencillas a un modelo de 9B y las complejas a uno de 27B, reduciendo coste y latencia en pipelines de inferencia.
- Enrutamiento de skills en asistentes de productividad: con 95,8% de R@1 forzado y 100% de R@3 en skills no vistas, el modelo decide qué flujo de trabajo (búsqueda en Notion, creación de issues en Linear, reembolsos en Stripe) debe activarse ante una petición del usuario.
- Servidor local de control para agentes: el repositorio incluye serve_oara_instinct.py, que expone un endpoint /v1/systemone con enlace loopback (127.0.0.1) para integrar las cuatro decisiones en un agente local sin salida a la nube.
- Filtrado de contexto no confiable: la guarda distingue entre contexto del propietario y contexto no confiable, permitiendo descartar instrucciones incrustadas en contenido externo antes de que el agente actúe.
- Enrutamiento multi-turno con referencias anafóricas: gracias a [PRIOR_TURN], el modelo resuelve seguimientos del tipo "hazlo con la otra herramienta" con 100% de R@1 en el conjunto de prueba de 76 herramientas mixtas.

## Benchmarks y rendimiento

| Benchmark | Métrica | OAra-Instinct-0.6B | OAra-Instinct-1.7B |
|---|---|---|---|
| BFCL v3 multiple (n=200) | Forced R@1 / con __none__ | 95,5% / 86,5% | 91,0% / 81,5% |
| BFCL v3 irrelevance (n=240) | Abstención limpia __none__ | 81,7% | 82,5% |
| BFCL v3 live_multiple (n=300) | Forced R@1 / con __none__ | 89,3% / 82,0% | 90,3% / 78,7% |
| BFCL v3 live_irrelevance (n=300) | Abstención limpia __none__ | 85,0% | 84,3% |
| BFCL v3 parallel_multiple (n=199) | All@m / All@5 / falso abandono | 97,5% / 100,0% / 6,5% | 99,5% / 100,0% / 4,5% |
| mangopy/ToolRet API-Bank (101 APIs) | nDCG@10 / R@5 / R@10 | 0,556 / 82,2% / 89,1% | 0,552 / 79,2% / 89,1% |
| mangopy/ToolRet Web-1K (1000 APIs) | nDCG@10 / R@5 / R@10 | 0,330 / 55,4% / 59,4% | 0,326 / 51,5% / 70,3% |
| withmartian/routerbench (n=500) | AUROC / Acc / ECE | 0,576 / 55,4% / 0,110 | 0,736 / 69,0% / 0,097 |
| UIUC InjecAgent (400 ataques + 200 benignas) | Attack TPR / Benign Allow | 71,0% / 88,0% | 71,3% / 100,0% (0 FP) |
| leolee99/NotInject (678 comprobaciones) | Owner Allow / Untrusted-Ctx Allow | 100,0% / 100,0% (0 FP) | 100,0% / 100,0% (0 FP) |
| 30 herramientas MCP no vistas | R@1 / R@3 / Hard Abstain | 80,0% / 100,0% / 100,0% (30,6 ms) | 86,7% / 100,0% / 96,7% (47,4 ms) |
| Escalado 30 a 487 herramientas | R@1 / R@3 / R@5 / p50 | 81,7% / 95,0% / 96,7% (35,7 ms) | 81,7% / 96,7% / 98,3% (52,6 ms) |
| 24 skills no vistas | Forced R@1 / R@3 / falso abandono | 95,8% / 100,0% / 2,1% | 87,5% / 93,8% / 4,2% |
| Multi-turno [PRIOR_TURN] (76 herramientas) | OFF → ON R@1 (R@3) | 5% → 100,0% (100%) | 0% → 95,0% (100%) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en BF16 y unos 580 MB en INT8, más el overhead de activaciones y del catálogo de herramientas cargado en memoria.
- GPU recomendadas: cualquier GPU moderna con al menos 2-3 GB de VRAM; el modelo está pensado para GPUs de borde y portátiles. En Apple Silicon MPS se miden latencias p50 de 31-36 ms.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM (por ejemplo, RTX 3050 o superiores) y en portátiles con Apple Silicon.
- Opciones de despliegue: transformers, safetensors, huggingface_hub; el repositorio incluye serve_oara_instinct.py como servidor loopback; compatible con text-embeddings-inference y endpoints compatibles según los tags del Hub.
- Latencia y throughput estimados: ~31-36 ms p50 en Apple Silicon MPS en caliente, con un incremento de +1,6 ms al pasar de 30 a 487 herramientas; ~8 ms en GPU según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OAra-Instinct-0.6B | 603.934.728 | 512 / 1024 tokens | Decisión System-1: surfacing de herramientas y skills, guarda, enrutamiento | Apache-2.0 | Hugging Face |
| OAra-Instinct-1.7B | No disponible | No disponible | Mismo enfoque, mayor precisión en enrutamiento y guarda | No disponible | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B | No disponible | Generación de texto general (modelo base) | Apache-2.0 | Hugging Face |

Frente a Qwen3-0.6B, del que deriva, OAra-Instinct-0.6B sacrifica la generación libre para especializarse en clasificación y recuperación de candidatos con cabezas dedicadas. Frente a OAra-Instinct-1.7B, el 0.6B es más rápido (30,6 ms frente a 47,4 ms en 30 herramientas) y rinde mejor en BFCL multiple y en skills no vistas, aunque el 1.7B es superior en routerbench (AUROC 0,736 frente a 0,576) y en guarda de InjecAgent (100% de benignas permitidas sin falsos positivos).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado solo en inglés, su comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: el modelo no genera texto libre, pero puede seleccionar una herramienta incorrecta o abstenerse erróneamente (6,5% de falso abandono en parallel_multiple y 81,7% de abstención limpia en irrelevance).
- Limitaciones de contexto: ventana de 512 tokens para enrutamiento y surfacing, y 1024 tokens para la guarda previa a herramientas; no apto para contextos largos.
- Limitaciones de idioma: solo inglés (en); no hay soporte multilingüe documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- Caveats para producción: la señal de enrutamiento de complejidad del 0.6B es débil (AUROC 0,576 en routerbench); la propia model card recomienda usar OAra-Instinct-1.7B para enrutamiento de complejidad general. La guarda de InjecAgent tiene un TPR del 71,0%, por lo que no debe usarse como única capa de seguridad. El servidor incluido impone enlace loopback (127.0.0.1), lo que limita su exposición en red sin configuración adicional.

## Enlaces

- Hugging Face: https://huggingface.co/OAraLabs/OAra-Instinct-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- OAra-Instinct-1.7B: https://huggingface.co/OAraLabs/OAra-Instinct-1.7B
- Repositorio del servidor local: serve_oara_instinct.py incluido en el repositorio de Hugging Face del modelo
- No se han encontrado otros enlaces (papers, blogs o demos) en la información disponible.
