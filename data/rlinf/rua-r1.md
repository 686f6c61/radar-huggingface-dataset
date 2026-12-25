# RLinf/RUA-R1

## Resumen

RUA-R1 es un modelo vision-lenguaje (VLM) de tipo *Robot-Use Agent* desarrollado por RLinf y post-entrenado sobre el modelo base Qwen/Qwen3.8-27B. Su objetivo es actuar como agente generalista para control de robots manipuladores a partir de percepción RGB-D e instrucciones en lenguaje natural, ejecutando acciones físicas encadenadas (*action chunking*) en entornos reales y simulados.

La singularidad del modelo radica en su método de entrenamiento: ha sido ajustado mediante aprendizaje por refuerzo online puro (algoritmo DAGPO) a escala masiva en 7 simuladores heterogéneos, sin demostraciones de robots ni SFT supervisado. Este enfoque busca resolver un cuello de botella clásico en robótica aprendida: la dependencia de datos de demostración costosos y con sesgo de dominio, sustituyéndola por generalización física a través de diversidad de simuladores.

Con 27.356 millones de parámetros y ventana de contexto de 128k tokens en su configuración por defecto, RUA-R1 reporta un 80,0 % de éxito medio en cuatro suites de manipulación (LIBERO, LIBERO-PRO, RoboLab-120 y RoboTwin 2.0), manteniendo además rendimiento en benchmarks VLM generales (81,96 % de media macro), lo que indica que el RL concreto no degradó su inteligencia multimodal de base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM de tipo transformer (base Qwen3.8-27B), agente con interfaz de acción en 3D (RUA-Harness) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (configuración de despliegue por defecto; hasta 100 turnos) |
| Tipos de cuantizacion | BF16 nativo; no se documentan cuantizaciones pre-empaquetadas en la información disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18 shards en BF16) |

## Arquitectura y entrenamiento

RUA-R1 parte del modelo multimodal Qwen/Qwen3.8-27B y lo post-entrena como agente robótico. La interfaz agente-robot, denominada RUA-Harness, unifica percepción RGB-D calibrada, coordenadas canónicas de base de montaje y *action chunking* no bloqueante por contacto con `K_max = 4` acciones por paso, compatible con configuraciones de un brazo y de dos brazos. Sobre esta interfaz, el entrenamiento emplea DAGPO, un algoritmo de RL asíncrono guiado por currículum que optimiza conjuntamente la percepción 3D activa y el control físico por bloques.

El entrenamiento se realizó exclusivamente mediante RL online asíncrono (200 pasos totales: 65 en etapa 1 y 135 en etapa 2), sin SFT ni demostraciones de robots. La cobertura de entrenamiento abarca 13.890 escenarios interactivos en 7 simuladores (LIBERO, RoboLab-120, ManiSkill 3, Meta-World, RoboPaint, RoboTwin 2.0 y RoboDojo), 5 motores de física y renderizado y 10 morfologías robóticas. La infraestructura RUA-Infra combina motores actor y de rollout en la misma máquina, mientras agrega pools de simuladores aislados con liberación temprana de slots por episodio y balanceo dinámico de batch entre simuladores, gestionando sesgos de duración de episodio de hasta 20×. El modelo soporta *test-time scaling*: ampliar el presupuesto de despliegue de 64k/40 turnos a 128k/100 turnos aporta +14,3 pp en LIBERO-PRO y +20,9 pp en RoboTwin 2.0.

## Capacidades

- Percepción visual 3D calibrada RGB-D y segmentación orientada a objetos del entorno (interfaz `capture`, `segment`, `back_project`).
- Generación de acciones físicas por bloques (*chunking*) para robots de uno y dos brazos, con hasta `K_max = 4` acciones por turno.
- Razonamiento multi-paso tipo agente: planificación de tareas de manipulación con hasta 100 turnos por episodio.
- Razonamiento compacto: resuelve LIBERO-PRO OOD con 442 tokens por turno y 10,1k tokens por episodio (4,7× menos que PEAR-27B según el autor).
- Capacidades generales de VLM preservadas tras el RL (benchmarks multimodales y de razonamiento general en torno al 81,96 % macro).
- Transferencia zero-shot entre simuladores, motores de física y a robots físicos reales (Franka FR3 de uno y dos brazos, ARX X5 bimanual, YAM de un brazo).
- No se documenta soporte de tool calling / function calling en la información disponible.
- No se documenta capacidad de audio ni de visión en vídeo; el foco multimodal está en imagen-texto ligado a robótica.

## Casos de uso

- Manipulación robótica en laboratorio: ejecutar tareas de pick-and-place, apertura de cajones o anidado de vasos sobre plataformas Franka FR3 o ARX X5 realizando despliegue zero-shot desde simulación, dado que el modelo fue entrenado sobre 10 morfologías y transfiere a hardware físico sin ajuste adicional.
- Generación de políticas para bimanualidad: en tareas como RoboTwin 2.0, el modelo planifica y ejecuta acciones coordinadas en dos brazos con `K_max = 4` por paso, permitiendo manipulación que requiere colaboración de ambas extremidades.
- Investigación en RL para robótica: usar el checkpoint como referencia y línea base reproducible (código en RLinf) para comparar algoritmos, currículums o entornos frente a DAGPO y el enfoque *zero-demonstration*.
- Evaluación OOD de agentes físicos: emplear el modelo como sujeto de prueba frente a perturbaciones de física, render y dominios no vistos (RoboUniverse, RoboPaint), donde demuestra degradación contenida (−0,7 pp en LIBERO-PRO).
- Prototipado de agentes de percepción activa: aprovechar la interfaz RGB-D y el razonamiento de tokens compactos (≈442 tokens/turno) para construir sistemas que deciden qué segmentar o medir antes de actuar, con menor presupuesto de cómputo que alternativas PEAR-27B.
- Sistemas embebidos de manipulación con presupuesto de contexto largo: explotar la ventana de 128k tokens para mantener historial de hasta 100 turnos en tareas de manipulación de larga duración, ganando +14,3 pp en LIBERO-PRO respecto a la configuración 64k/40 turnos.
- Benchmarking de VLM generales con capacidades físicas: usar el modelo como evaluación dual, ya que mantiene 81,96 % macro en 7 benchmarks generales VLM, frente al 79,23 % de Lento 1.0 basado en SFT.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor. Las cifras están tal cual se han publicado; no se ha verificado independientemente.

| Modelo | Post-entrenamiento | 4-Suite Avg. (%) | LIBERO-PRO (%) | RoboTwin 2.0 (%) | Precisión |
|---|---|---|---|---|---|
| RLinf/RUA-R1 | Etapa 2 (200 pasos RL) | 80,0 | 88,3 | 75,9 | BF16 |
| RLinf/RUA-R1-Stage1 | Etapa 1 (65 pasos RL) | 70,8 | 78,5 | 54,2 | BF16 |

Otras cifras reportadas por el autor:

| Metric | Valor |
|---|---|
| LIBERO (RUA-R1) | 89,0 % |
| LIBERO-PRO zero-shot | 88,3 % (−0,7 pp de caída OOD global) |
| RoboUniverse (simulador no visto) | 34,0 % (+23,5 pp sobre Base) |
| VLM general (macro 7 benchmarks) | 81,96 % (Base: 81,82 %; Lento 1.0: 79,23 %) |
| Transferencia física: abrir cajón | 80 % |
| Transferencia física: anidar vasos | 100 % |
| Tiempo extremo a extremo (pruebas físicas) | 67,5 s vs 207,3 s (3,1× de mejora) |

La comparación con el modelo base Qwen3.8-27B y con Lento 1.0 también se menciona en la tarjeta: +60,1 pp sobre Base y +9,7 pp sobre el SOTA open-weight previo (Lento 1.0) en el promedio de cuatro suites. El resto de benchmarks (Meta-World, ManiSkill 3, RoboPaint, RoboDojo, RoboLab-120 desglosados) aparece truncado en la información disponible; no se dispone de cifras individuales verificables.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan aproximadamente 27.356 M de parámetros × 2 bytes ≈ 54,7 GB (coherente con los 54,7 GB del repo de 18 shards safetensors), más KV-cache para contexto de hasta 128k tokens, lo que añade varios GB adicionales.
- GPU recomendadas para BF16 completo: H100 80 GB, A100 80 GB u H200; en dos GPU de 40 GB o menos con paralelismo tensor.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; requeriría cuantización (no se documentan pesos pre-cuantizados) o sharding en varias GPUs.
- Opciones de despliegue: la tarjeta apunta a `transformers` con safetensors (compatible con endpoints); no se confirman integraciones oficiales con vLLM, llama.cpp, Ollama o TGI en la documentación disponible.
- Requisitos adicionales de agente: para simulación se necesita RUA-Infra y los simuladores (LIBERO, RoboTwin 2.0, etc.); para robot real, el hardware y drivers del manipulador correspondiente (Franka FR3, ARX X5, YAM).
- Latencia y throughput: no disponible explícitamente; la cifra de 67,5 s por episodio se refiere a la prueba física de extremo a extremo, no a throughput de inferencia puro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 4-Suite Avg. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLinf/RUA-R1 (este) | 27,36 B | 128k (despliegue por defecto) | 80,0 % | Apache-2.0 | Hub (RLinf/RUA-R1) |
| Qwen/Qwen3.8-27B (base) | 27 B (no verificado) | no disponible | inferior en +60,1 pp | Apache-2.0 | Hub |
| RLinf/RUA-R1-Stage1 | 27,36 B | no disponible | 70,8 % | Apache-2.0 | Hub (RLinf/RUA-R1-Stage1) |
| Lento 1.0 | no disponible | no disponible | 79,23 % (VLM macro) / ligeramente inferior en manipulación | no disponible | no disponible |
| PEAR-27B | 27 B | no disponible | no disponible (referencia para tokens por episodio) | no disponible | no disponible |

Nota: la comparativa con Lento 1.0 en manipulación se cita como "+9,7 pp por debajo de RUA-R1" en la tarjeta; su cifra exacta por suite no se detalla en el extracto disponible. El resto de datos de los comparadores no está en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la tarjeta declarada solo incluye inglés; no hay evidencia de soporte multilingüe (castellano, etc.).
- Sesgos: no hay información sobre evaluación de sesgos visuales o protección de datos personales en la model card.
- Alucinación: como VLM en tareas de percepción abierta, puede alucinar objetos o completar acciones sin contacto válido; el entrenamiento en RL amortigua pero no elimina este riesgo, especialmente en entornos muy distintos a los simulados.
- Dependencia del harness: el rendimiento está ligado a la interfaz RUA-Harness y al protocolo de captura/back-project; sin ese stack, la política puede degradarse.
- Limitación de transferencia: la caída en RoboUniverse es notable (34 % frente a 89 % en LIBERO), señal de que el OOD extremo fuera de los simuladores vistos sigue siendo exigente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe cumplir la atribución y conservar la licencia; verificar además las licencias de los simuladores (LIBERO, RoboTwin, etc.) y del base Qwen3.8-27B.
- Sobrecarga de contexto: usar la ventana completa de 128k mejora resultados pero dispara consumo de KV-cache y latencia; el propio autor reconoce la necesidad de presupuesto (64k/40 o 128k/100) según el caso.
- Riesgos de producción: la tarjeta no describe mecanismos de seguridad física (paradas de emergencia, límites de fuerza); cualquier despliegue en robot real debe añadir capas de seguridad independientes.
- Estado del modelo: creado el 24 de diciembre de 2026 y con 0 descargas en el momento de la consulta; disponibilidad de soporte y evolución del proyecto no está garantizada.
- Paper y código: el artículo aún aparece como "Coming Soon" en el repositorio, por lo que no existen resultados revisados por pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RLinf/RUA-R1
- Checkpoint etapa 1: https://huggingface.co/RLinf/RUA-R1-Stage1
- Colección RUA-R1: https://huggingface.co/collections/RLinf/rua-r1-6b2cfa2f56c128bcc099da37
- Página del proyecto: https://rua-r1.github.io
- Código (RLinf, rama reproduce/rua-r1): https://github.com/RLinf/RLinf/tree/reproduce/rua-r1
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: anunciado como "Coming Soon" en el modelo original; enlace placeholder no funcional en la información disponible.
