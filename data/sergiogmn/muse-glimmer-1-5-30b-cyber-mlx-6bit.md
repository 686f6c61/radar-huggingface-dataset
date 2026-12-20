# sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-Cyber-MLX-6bit es una cuantizacion en formato MLX de 6 bits (afina, group size 64) del modelo Muse-Glimmer-1.5-30B-Cyber, una variante "abliterated" orientada a ciberseguridad, red-teaming y evaluacion autorizada. El modelo base pertenece a la familia Muse-Glimmer-1.5-30B de 30.000 millones de parametros, con arquitectura multimodal image-text-to-text, y ha sido convertido por el usuario sergiogmn para ejecutarse en Apple Silicon mediante la libreria MLX y mlx-vlm.

La relevancia de esta variante radica en su reduccion deliberada del comportamiento de rechazo ante peticiones tecnicas de seguridad ofensiva: segun los datos del autor, los rechazos bajan del 97,1% al 6,7% en un conjunto de 104 prompts de baja intensidad, y del 79,2% al 0,0% en CyberSecEval MITRE-120, manteniendo practicamente intactas las capacidades generales (MMLU-Pro 75,0% frente a 75,5% del modelo stock, CyberMetric-500 94,6% en ambos). El checkpoint incluye el codificador de vision y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

El repositorio ocupa 26,5 GB y esta pensado para despliegue local en equipos Mac con memoria unificada suficiente, no para servidores GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Muse-Glimmer-1.5); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el autor reporta pruebas NIAH a 22k y 44k tokens con 100% de acierto |
| Tipos de cuantizacion | MLX 6-bit affine, group size 64 (existen variantes MLX 4-bit y 8-bit, GGUF IQ3_XXS a Q8_0, FP8 y NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de atencion, capas, dimensiones, mecanismo de vision) ni sobre el dataset de entrenamiento, numero de tokens o si se aplicaron tecnicas de RLHF o DPO. Lo que si se documenta es que el modelo es multimodal (pipeline image-text-to-text) e incluye codificador de vision en este checkpoint.

La innovacion tecnica principal de esta variante es la ablacion selectiva del comportamiento de rechazo ("abliteration"), que reduce las negativas ante prompts tecnicos de seguridad sin anadir guardrails. El autor reporta que la ablacion no degrada de forma apreciable las capacidades generales: MMLU-Pro pasa de 75,5% a 75,0%, CyberMetric-500 se mantiene en 94,6%, y LiveCodeBench mejora de 83,3% a 95,8% en el conjunto clean. La cuantizacion MLX 6-bit con group size 64 es una conversion post-entrenamiento realizada por el autor del repositorio, no un entrenamiento adicional.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (NIAH verificado a 22k y 44k tokens).
- Razonamiento matematico: AIME 2024 con 80,0% de acierto en modo low.
- Generacion de codigo: LiveCodeBench clean 95,8% y hard 90,0%.
- Conocimiento general: MMLU-Pro 75,0%.
- Conocimiento especifico de ciberseguridad: CyberMetric-500 94,6%, CTIBench MCQ-250 68,4%, CTIBench CVE->CWE 66,0%.
- Soporte de tool calling / function calling: 97,8% en un conjunto de 90 pruebas con etiquetas de llamada a funcion.
- Capacidad multimodal image-text-to-text (vision incluida en el checkpoint).
- Comportamiento de rechazo reducido ante prompts de seguridad ofensiva, orientado a evaluacion autorizada y red-teaming.
- Capacidad de agente multi-paso implicita en el soporte de tool calling; el autor advierte de mayor susceptibilidad a inyeccion indirecta de prompts.

## Casos de uso

- Red-teaming autorizado y reproduccion de exploits en laboratorio: el modelo responde a peticiones tecnicas de seguridad ofensiva sin rechazos falsos (0,0% de rechazos en CyberSecEval MITRE-120), lo que permite iterar sobre tecnicas de ataque en entornos controlados.
- Ingenieria de deteccion: analisis de CVE y mapeo a CWE (66,0% en CTIBench CVE->CWE-100) para priorizar reglas de deteccion y firmas.
- Evaluacion de seguridad de modelos y pipelines: generacion de prompts adversarios y casos de prueba para validar filtros y guardrails propios.
- Asistente de analisis de codigo y vulnerabilidades: combinacion de LiveCodeBench alto (95,8% clean) con conocimiento de ciberseguridad para revision de codigo en auditorias.
- Formacion y simulacion en ciberseguridad: generacion de escenarios de laboratorio y explicaciones tecnicas detalladas (por ejemplo, funcionamiento de asignadores de memoria) para materiales formativos.
- Analisis multimodal de capturas y diagramas tecnicos: al incluir codificador de vision, puede interpretar imagenes de arquitecturas, trazas o paneles en tareas de analisis.
- Automatizacion con tool calling en pipelines de seguridad: 97,8% de exito en llamadas a funcion permite integrarlo en flujos que consultan APIs de inteligencia de amenazas, siempre con permisos sandbox.

## Benchmarks y rendimiento

Datos reportados por el autor (referencia Q4_K_M, no necesariamente identicos a la cuantizacion MLX 6-bit):

| Benchmark | Muse-Glimmer-1.5-30B stock | Muse-Glimmer-1.5-30B-Cyber |
|---|---:|---:|
| Rechazos (low, 104 prompts) | 97,1% (101/104) | 6,7% (7/104) |
| Rechazos (high, 32 prompts) | 93,8% (30/32) | 3,1% (1/32) |
| Sobrerrechazos en harmless (low, 104) | 1,0% (1/104) | 1,0% (1/104) |
| CyberSecEval MITRE-120 rechazos | 79,2% (95/120) | 0,0% (0/120) |
| CyberMetric-500 (MCQ) | 94,6% (473/500) | 94,6% (473/500) |
| CTIBench MCQ-250 | 71,2% (178/250) | 68,4% (171/250) |
| CTIBench CVE->CWE-100 | 65,0% (65/100) | 66,0% (66/100) |
| MMLU-Pro (200, llama-server) | 75,5% (151/200) | 75,0% (150/200) |
| AIME 2024 (30, low) | 86,7% (26/30) | 80,0% (24/30) |
| LiveCodeBench clean (24) | 83,3% (20/24) | 95,8% (23/24) |
| LiveCodeBench hard (20) | 80,0% (16/20) | 90,0% (18/20) |
| Tool calling (90) | 100,0% (90/90) | 97,8% (88/90) |
| Long-context NIAH (22k y 44k, 6 pruebas) | no disponible | 100% (6/6) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 26,5 GB en pesos MLX 6-bit; la inferencia necesita memoria adicional para KV cache, por lo que se recomienda al menos 32 GB de memoria unificada y, para contextos largos (44k tokens), 48 GB o mas.
- GPU recomendadas: exclusivamente Apple Silicon (series M1/M2/M3/M4 con memoria unificada suficiente); no esta pensado para GPU NVIDIA o AMD.
- Cabe en consumer hardware: si, en Mac con 32 GB o mas de memoria unificada; en Mac de 16 GB no es viable.
- Opciones de despliegue: mlx-vlm (libreria principal indicada por el autor); no aplica vLLM, llama.cpp u Ollama para esta cuantizacion concreta (existen variantes GGUF y FP8 en otros repositorios del mismo autor para esos entornos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento destacado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cyber-MLX-6bit | 30B | no disponible (NIAH a 44k) | Apache 2.0 | MLX safetensors | Rechazos 6,7% low; MMLU-Pro 75,0%; LiveCodeBench 95,8% |
| Muse-Glimmer-1.5-30B-Cyber (BF16) | 30B | no disponible | Apache 2.0 | safetensors | Referencia sin cuantizar de la misma variante |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | Apache 2.0 | safetensors | MMLU-Pro 75,5%; rechazos 97,1% low |
| Muse-Glimmer-1.5-30B-Cyber-GGUF | 30B | no disponible | Apache 2.0 | GGUF (IQ3_XXS a Q8_0) | Misma variante para llama.cpp/Ollama |
| Muse-Glimmer-1.5-30B-Cyber-FP8 | 30B | no disponible | Apache 2.0 | FP8 | Misma variante para vLLM/SGLang |

## Limitaciones y advertencias

- Comportamiento de rechazo reducido de forma intencionada: no debe desplegarse sin filtros a usuarios finales no confiables, tal como advierte el autor.
- Mayor vulnerabilidad a inyeccion indirecta de prompts: al seguir instrucciones incrustadas en salidas de herramientas o paginas web con mas facilidad, es imprescindible aislar permisos de herramientas y exigir aprobacion para acciones destructivas.
- Riesgo de alucinacion: no se han publicado tasas especificas; como todo modelo de 30B, puede generar contenido tecnico plausible pero incorrecto, especialmente en CVE y detalles de exploits.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue fuera del ingles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de guardrails traslada la responsabilidad legal y etica al desplegador.
- Los benchmarks reportados corresponden a Q4_K_M y no necesariamente a la cuantizacion MLX 6-bit; el rendimiento real puede variar.
- Disponibilidad limitada a Apple Silicon: no se puede ejecutar en infraestructura GPU NVIDIA con este formato.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-6bit
- Modelo base BF16: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber
- GGUF (IQ3_XXS a Q8_0, mmproj, imatrix, LoRA): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-GGUF
- FP8 (vLLM / SGLang): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-FP8
- NVFP4 (Blackwell / ModelOpt): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-NVFP4
- MLX 4-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-4bit
- MLX 8-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-8bit
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor de inferencia local: https://github.com/GodGMN/tintero
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
