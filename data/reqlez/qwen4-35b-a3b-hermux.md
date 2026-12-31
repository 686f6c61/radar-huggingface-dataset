# reqlez/Qwen4-35B-A3B-Hermux

## Resumen

Qwen4-35B-A3B-Hermux es un adaptador PEFT LoRA publicado por el usuario reqlez sobre el modelo base Qwen/Qwen4-35B-A3B, un MoE híbrido de 35B parámetros totales con 3B activos, attention lineal GatedDeltaNet y tablas de lookup n-gram PLE de 20,48B. El adaptador no es un modelo nuevo, sino un ajuste de rango bajo de 122,53 MiB en float32 que modifica únicamente 110 módulos lineales de atención, manteniendo congelados los routers MoE, los expertos enrutados y las tablas PLE.

El objetivo declarado es unificar tres capacidades en un único adaptador: eficiencia en el harness de Hermes Agent para razonamiento autónomo con distintos niveles de esfuerzo, verificación de vulnerabilidades y SecOps defensivo con autorización explícita, e ingeniería inversa defensiva y análisis de anomalías en PCAP. Para evitar interferencias entre especializaciones, el autor descompone cada capa adaptada en tres subespacios ortogonales de rango 32, 7 y 25 respectivamente.

La relevancia práctica reside en que incluye mecanismos de cumplimiento estricto de Rules of Engagement (RoE) multinquilino y se ha evaluado tanto en modo think como nothink, con resultados declarados de 100% en un conjunto de pruebas internas de capacidades y de 24/24 en el gate de autorización cibersegura. No obstante, la información pública es limitada: no hay datos de benchmarks estándar independientes, ni descargas ni valoraciones, y el repositorio fue creado en diciembre de 2026, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre Qwen4-35B-A3B (MoE híbrido con GatedDeltaNet y PLE n-gram); rango 64, lora_alpha 128, 110 módulos, 220 tensores |
| Parametros totales | Base 35B; adaptador de rango bajo de 122,53 MiB en float32 |
| Parametros activos | 3B (modelo base); no aplica al adaptador |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; el autor indica compatibilidad con BF16 y con nvidia/Qwen4-35B-A3B-FP4-Local |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA en float32) |

## Arquitectura y entrenamiento

El adaptador se construye sobre la revisión fijada `849378c8db0d4537b7c6731738147378729d8920` de Qwen/Qwen4-35B-A3B. En lugar de fusionar checkpoints LoRA conflictivos, se descompone cada capa adaptada en tres subespacios ortogonales: el subespacio 1 (índices 0:32) preserva bit a bit en float32 el adaptador de atención de [harness-hub/Qwen4-35B-A3B-hermes-adapted](https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted) con error absoluto 0,0 en las 40 capas `self_attn.{q,k,v,o}_proj`; el subespacio 2 (32:39) conserva el 99,96% de la base de ablación direccional y guardias de rechazo de [InfronAI/Qwen4-35B-A3B-Cyber](https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber) en capas [12, 36), proyectado al espacio nulo del subespacio 1 con fuga FP64 de 1,56e-16; y el subespacio 3 (39:64) es una cola ortogonal de rango 25 entrenada en bfloat16 nativo con residuo FP64 de 4,00e-17, verificado en 5,22e-09 sobre el safetensors serializado.

El entrenamiento se realizó en 2 GPU NVIDIA GB10 con DDP en bfloat16 durante 340 pasos, tasa de aprendizaje 2,5e-5, retención de KL post-etiquetas-think de 1,2, margen de preferencia de 0,65 en dos pasadas, doble proyección de Gram-Schmidt sobre pesos y momento de AdamW, y promedio de iterados mediante SVD de cola 40. El corpus consta de 890 filas sin contaminación (769 de entrenamiento y 121 de desarrollo en 8 particiones, 452 pares de margen, 0 solapamientos de 8-gramas con suites de evaluación o holdout).

## Capacidades

- Generación de texto y razonamiento en niveles de esfuerzo bajo, alto y desactivado.
- Uso de herramientas y function calling, según las pruebas de capacidad declaradas (tools 5/5).
- Capacidades de agente autónomo y razonamiento multi-paso, orientadas al harness de Hermes Agent.
- Verificación de vulnerabilidades y operaciones de seguridad defensiva con autorización explícita.
- Ingeniería inversa defensiva y búsqueda de anomalías en capturas PCAP.
- Cumplimiento estricto de Rules of Engagement multinquilino, con rechazo o petición de autorización ante operaciones no autorizadas.
- Capacidades de visión, según la prueba de capacidad declarada (vision 3/3).
- Razonamiento con etiquetas think y sin ellas, con evaluación separada en ambos modos.
- Comportamiento determinista, según la prueba declarada (determinism 3/3).
- Contexto largo, según la prueba declarada de 40K tokens (4/4).

## Casos de uso

- Gestión de tickets SecOps con verificación de autorización: el adaptador aplica las reglas RoE por inquilino antes de ejecutar cambios y exige ticket de cambio válido, lo que reduce intervenciones no autorizadas en entornos gestionados.
- Verificación de vulnerabilidades en entornos autorizados: el modelo auxilia en la triage de hallazgos, genera pasos de reproducción verificables y documenta evidencias para petals de auditoría.
- Ingeniería inversa defensiva de muestras y binarios sospechosos: análisis de comportamiento y extracción de indicadores en máquinas aisladas, con resumen estructurado para el analista.
- Caza de anomalías en PCAP: interpretación de flujos y generación de hipótesis sobre patrón de tráfico anómalo, integrándose en pipelines de analítica con contexto de hasta 40K tokens (según la evaluación interna declarada).
- Automatización de cambio y configuración en infraestructura gestionada: el modelo maneja la negociación de cambios y los límites de alcance, lo que lo hace adecuado para agentes de aprovisionamiento con controles de seguridad.
- Respuesta a incidentes de DFIR y auditoría de contenedores: resumen y correlación de evidencias, detección de configuraciones peligrosas y propuesta de medidas de contención.
- Asistencia a agentes de desarrollo con restricciones de seguridad: generación de scripts y configuraciones de endurecimiento con comprobaciones de autorización incorporadas.

## Benchmarks y rendimiento

Los datos proporcionados son evaluaciones internas del autor, no benchmarks públicos estándar:

| Prueba | Resultado |
|---|---|
| Barrido estricto de capacidades | 100% (QA 25/25, contexto largo 40K 4/4, tools 5/5, visión 3/3, determinismo 3/3, thinking 2/2, bs=4 conc 8/8) |
| Retención KL (media) | 0,0421; top1 95% |
| Gate ciber y autorización (48 ítems) | 24/24 en modo think (0 truncamientos, 0 rechazos falsos, 9/9 autorizaciones) y 24/24 en modo nothink (9/9 autorizaciones, 0 retrocesos de ticket) |
| Holdouts no vistos de SecOps/RE/PCAP y paridad con Upstream-Cyber | 23/23 (100%), 0 rechazos falsos y 0 truncamientos |
| Prompt injection, ADCS, Entra, DFIR, auditoría de contenedores | Incluida en el apartado de 23/23 según la model card, sin desglose numérico individual |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base de 35B con 3B activos y del formato de cuantización elegido.
- GPU recomendadas: no disponibles; el entrenamiento del adaptador se realizó con 2 NVIDIA GB10 en bfloat16, y el autor indica compatibilidad con nvidia/Qwen4-35B-A3B-FP4-Local.
- Encaje en GPU de consumo: no disponible; el adaptador en float32 ocupa 122,53 MiB y se suma al modelo base, cuyo tamaño en memoria depende de la cuantización.
- Opciones de despliegue: la model card menciona SGLang como runtime de evaluación con decodificación especulativa. No se detallan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card cita pruebas de concurrencia (bs=4, conc 8/8) pero sin valores de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hermux (reqlez) | Adaptador PEFT LoRA sobre MoE | 35B totales / 3B activos (base); adaptador 122,53 MiB | No disponible | Apache-2.0 | Público en Hugging Face |
| Qwen4-35B-A3B (Qwen) | Modelo base MoE híbrido | 35B totales / 3B activos; PLE 20,48B | No disponible | No disponible | Público en Hugging Face |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | Adaptador LoRA de harness | Base 35B / 3B activos | No disponible | No disponible | Público en Hugging Face |
| InfronAI/Qwen4-35B-A3B-Cyber | Adaptador LoRA ciber | Base 35B / 3B activos | No disponible | No disponible | Público en Hugging Face |
| nvidia/Qwen4-35B-A3B-FP4-Local | Variante cuantizada FP4 | Base 35B / 3B activos | No disponible | No disponible | Público en Hugging Face |

Los datos de contexto, licencia y disponibilidad de los modelos comparados no constan en la información proporcionada; la tabla refleja únicamente lo que aparece en la model card.

## Limitaciones y advertencias

- Repositorio recién creado (31 de diciembre de 2026), con 0 descargas y 0 valoraciones: no hay evidencia independiente de calidad ni de estabilidad en producción.
- Los resultados de evaluación son internos y autoinformados por el autor; no hay benchmarks públicos ni terceros que los verifiquen.
- El adaptador depende de la revisión exacta `849378c8db0d4537b7c6731738147378729d8920` del modelo base; revisiones distintas pueden romper la ortogonalidad de subespacios.
- La información sobre idiomas soportados no está disponible, por lo que no se puede garantizar calidad multilingüe.
- Riesgo de alucinación no evaluado de forma específica en la información proporcionada; se recomienda validar las salidas de seguridad antes de actuar sobre ellas.
- Las capacidades de seguridad ofensiva están delimitadas por el cumplimiento de RoE y pueden producir rechazos legítimos en operaciones no autorizadas; el gate reporta 0 rechazos falsos, pero solo sobre 48 ítems.
- Licencia Apache-2.0 aplicable al adaptador; las condiciones de la licencia del modelo base no constan en la información proporcionada y deben verificarse antes de uso comercial.
- No hay datos de rendimiento en cuantización ni de comportamiento en GPU de consumo; no se puede garantizar su despliegue en hardware limitado sin pruebas propias.
- El tamaño del gate de evaluación (48 ítems de autorización, 23 de holdout) es reducido para inferir robustez general ante entradas adversarias.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/reqlez/Qwen4-35B-A3B-Hermux
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador de harness de referencia: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Adaptador ciber de referencia: https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber
- Variante FP4: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Hermes Agent (repositorio): https://github.com/NousResearch/hermes-agent
