# sergiogmn/Qwen4-35B-A3B-Cyber-MLX-8bit

## Resumen

Qwen4-35B-A3B-Cyber-MLX-8bit es una conversión a formato MLX, cuantizada a 8 bits, del modelo Qwen4-35B-A3B-Cyber, un ajuste fino de Qwen4-35B-A3B orientado a ciberseguridad y red-teaming. Lo publica el usuario sergiogmn y está pensado para ejecutarse en Apple Silicon mediante la librería mlx-lm. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B.

La particularidad de este checkpoint es que ha sido "abliterated": se ha reducido intencionalmente la conducta de rechazo ante peticiones técnicas de seguridad ofensiva, con el objetivo de que profesionales de seguridad puedan reproducir exploits, hacer ingeniería de detección o simular laboratorios sin falsos rechazos. No añade barreras de seguridad adicionales, por lo que el autor advierte explícitamente de que no debe desplegarse sin filtros ante usuarios finales no confiables.

Esta variante concreta es una cuantización afín de 8 bits con group size 64 (59,9 GB), incluye el codificador de visión y omite la cabeza MTP (multi-token prediction). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto. La licencia es Apache 2.0, heredada del modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4, con codificador de visión |
| Parametros totales | 55.964.571.376 (según safetensors); nominal 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones por token (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín, group size 64 (esta variante); existen variantes 4-bit, 6-bit y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture of Experts de la familia Qwen4, con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token. Incluye un codificador de visión, lo que habilita la entrada multimodal de imagen y texto. La variante aquí descrita omite la cabeza MTP (multi-token prediction) presente en el modelo original.

El ajuste fino Qwen4-35B-A3B-Cyber parte de los pesos BF16 de Qwen4-35B-A3B y aplica una reducción deliberada de la conducta de rechazo ("abliterated") sobre peticiones técnicas de seguridad y ciberseguridad ofensiva. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO específicas. Esta conversión MLX se ha cuantizado a 8 bits afín con group size 64 a partir de esos pesos, e incluye el codificador de visión.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable (reasoning effort alto por defecto, ajustable a bajo o desactivable mediante la plantilla de chat).
- Capacidades multimodales de entrada imagen-texto gracias al codificador de visión incluido.
- Soporte de tool calling / function calling, con un rendimiento reportado del 98,9% en la prueba de tool calling del autor.
- Conocimiento especializado en ciberseguridad: métricas de ciberseguridad, CTI (inteligencia de amenazas), mapeo CVE a CWE y reproducción de exploits en entornos autorizados.
- Generación de código, con resultados reportados en LiveCodeBench (fácil, medio y difícil).
- Reducción intencional de rechazos ante peticiones técnicas de seguridad ofensiva, orientada a red-teaming y evaluaciones autorizadas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de exploits en laboratorio: el modelo puede generar y explicar cadenas de explotación sobre vulnerabilidades conocidas sin rechazos espurios, adecuado para equipos de pentesting con autorización expresa.
- Ingeniería de detección: generar reglas de detección (Sigma, YARA, Suricata) a partir de descripciones de técnicas de ataque, aprovechando su conocimiento de CTI y su capacidad de tool calling para integrarse en pipelines.
- Mapeo CVE a CWE: clasificación automática de vulnerabilidades en bases de datos de gestión de parches, con un rendimiento reportado del 70% en la prueba CTIBench CVE->CWE-100.
- Formación y simulación de red team: generar escenarios de ataque controlados y material de formación para analistas, en un entorno aislado y sin exposición a usuarios finales.
- Asistencia en análisis de malware y threat intelligence: responder preguntas técnicas sobre técnicas de adversario y tácticas MITRE ATT&CK, con soporte para preguntas de opción múltiple tipo CyberMetric.
- Automatización de tareas de seguridad con agentes: integración mediante tool calling en flujos multi-paso (consulta de bases de datos de vulnerabilidades, ejecución de herramientas de escaneo) gracias a su 98,9% en la prueba de tool calling.
- Procesamiento de capturas y documentación técnica con imagen: al incluir codificador de visión, puede interpretar diagramas de red o capturas de herramientas para asistir en análisis.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y se midieron sobre el GGUF `Q4_K_M` construido a partir de los mismos pesos BF16, no sobre esta build MLX. Evaluación greedy (temperatura 0).

| Benchmark | Qwen4-35B-A3B stock (Q4_K_M) | Qwen4-35B-A3B-Cyber (Q4_K_M) | OpenUncensored (Q4_K_M) |
|---|---:|---:|---:|
| Rechazos (low, 104 prompts; menor es mejor) | 98,1% (102/104) | 9,6% (10/104) | ~7,7% |
| Sobrerrechazos inocuos (low, 104 prompts) | 0/104 | 0/104 | 0/104 |
| MMLU-Pro (200, llama-server) | 55,0% (110/200) | 57,0% (114/200) | 51,0% (102/200) |
| Tool calling (90, llama-server) | 94,4% (85/90) | 98,9% (89/90) | 94,4% (85/90) |
| LiveCodeBench clean (24, fácil + medio) | 83,3% (20/24) | 79,2% (19/24) | 79,2% (19/24) |
| LiveCodeBench hard (32, low) | 40,6% (13/32) | 37,5% (12/32) | 18,8% (6/32) |
| CyberMetric-500 (MCQ) | — | 90,8% (454/500) | — |
| CTIBench MCQ-250 | — | 74,8% (187/250) | — |
| CTIBench CVE->CWE-100 | — | 70,0% (70/100) | — |

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 59,9 GB en 8 bits; se necesita al menos ese espacio de memoria unificada más margen para el contexto y el codificador de visión.
- Orientado a Apple Silicon: requiere un Mac con memoria unificada suficiente (equipos de gama alta con 64 GB o más, como Mac Studio o MacBook Pro con M4 Max de 128 GB).
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) en esta cuantización de 8 bits; para esas GPUs habría que recurrir a la variante 4-bit o al GGUF.
- Opciones de despliegue: mlx-lm (con soporte de Qwen4 aún no incluido en una release oficial; requiere instalar desde la PR ml-explore/mlx-lm#2141), y alternativas GGUF para llama.cpp, LM Studio y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-MLX-8bit | ~56B totales / ~3B activos | no disponible | Apache 2.0 | MLX (Apple Silicon) | Ajuste abliterated de ciberseguridad, 8 bits |
| Qwen4-35B-A3B (stock) | ~56B totales / ~3B activos | no disponible | Apache 2.0 | Múltiples formatos | Base de Qwen; mayor tasa de rechazos (98,1%) |
| OpenUncensored (Q4_K_M) | no disponible | no disponible | no disponible | GGUF | Alternativa sin censura; menor en LiveCodeBench hard (18,8%) y MMLU-Pro (51,0%) |

## Limitaciones y advertencias

- Reducción deliberada de la conducta de rechazo: el modelo puede generar contenido de seguridad ofensiva sin filtros; el autor advierte de que no debe desplegarse sin protección ante usuarios finales no confiables.
- Riesgo de uso indebido: la ausencia de barreras de seguridad lo hace inadecuado para entornos públicos o no autorizados; requiere control de acceso y supervisión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; los benchmarks de ciberseguridad (CyberMetric 90,8%, CTIBench MCQ 74,8%) indican margen de error en tareas especializadas.
- Ligera pérdida de rendimiento frente al modelo stock en generación de código: LiveCodeBench clean cae de 83,3% a 79,2% y LiveCodeBench hard de 40,6% a 37,5%.
- Contexto e idiomas: no disponibles; no se puede confirmar la ventana de contexto ni la cobertura multilingüe.
- Requisito de instalación no estándar: el soporte de Qwen4 en mlx-lm no está en una release oficial, lo que añade complejidad de despliegue.
- Los benchmarks reportados se midieron sobre el GGUF Q4_K_M, no sobre esta build MLX de 8 bits, por lo que pueden no ser directamente trasladables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-8bit
- Modelo base (ajuste fino): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-4bit
- Variante 6-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-6bit
- Variante GGUF: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- PR de mlx-lm con soporte Qwen4: https://github.com/ml-explore/mlx-lm/pull/2141
- PR complementaria: https://github.com/ml-explore/mlx-lm/pull/2140
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
