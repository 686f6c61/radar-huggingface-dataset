# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ8e-1M

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ8e-1M es una distribucion cuantizada en formato Apple MLX (oQ8e de 8 bits con calibracion por importance matrix) del modelo base DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU. El modelo original es un merge de pesos de la familia Qwen 3.8 de 27B parametros, empaquetado por Solstice-AI para ejecucion nativa en Apple Silicon (Metal) mediante las librerias MLX y el runtime Anvil. El checkpoint incorpora escalado YaRN para extender la ventana de contexto hasta 1.048.576 tokens (1M) a partir de una longitud original de 262.144 tokens, con factor 4.0.

La propuesta del autor es un modelo orientado a razonamiento, generacion de codigo y flujos agenticos de largo horizonte, con la particularidad de haber sido sometido a un proceso de abliteration (Project Heretic) que elimina los vectores de rechazo corporativo, es decir, se presenta como un modelo sin censura. El pipeline declarado es image-text-to-text y los idiomas soportados son ingles y chino. La licencia es Apache 2.0.

La relevancia de esta ficha es doble: por un lado, ilustra el ecosistema de merges y cuantizaciones comunitarias que proliferan sobre modelos Qwen; por otro, las afirmaciones de rendimiento de la model card (barrido 9 de 9 frente a Claude Opus 4.6 Max, 735 en ARC-C) no van acompanadas de artefactos de evaluacion reproducibles, por lo que deben tratarse con cautela extrema. El dato verificable es el recuento real de parametros en safetensors: 27.781.427.952.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 75% de capas con linear attention (Gated Delta Recurrent Network, GDN) y 25% con Grouped-Query Attention (GQA), segun la model card |
| Parametros totales | 27.781.427.952 (dato real de safetensors) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) mediante YaRN, factor 4.0 sobre 262.144 tokens originales |
| Tipos de cuantizacion | MLX oQ8e de 8 bits con calibracion por importance matrix (unica variante publicada en este repo) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); no se publican GGUF ni otros formatos en este repo |

## Arquitectura y entrenamiento

La model card describe una arquitectura hibrida en la que el 75% de las capas emplean linear attention del tipo Gated Delta Recurrent Network con complejidad de memoria O(1), combinadas con un 25% de capas de Grouped-Query Attention global. Sobre esa base, el autor del modelo original (DavidAU) aplica un merge de pesos denominado GAIN (Guided Activation Interleaved Normalization), que segun la documentacion combina pesos de modelos con buen rendimiento en razonamiento sin degradacion aparente. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

La innovacion tecnica mas destacada que declara la model card es una cabeza de Multi-Token Prediction (MTP) de doble flujo para decodificacion especulativa, que generaria dos tokens por pasada forward con una aceleracion declarada de 1,72x a 2,20x en Apple Silicon. Tambien se menciona un proceso de abliteration (Project Heretic) para eliminar los comportamientos de rechazo. La cuantizacion oQ8e se calibra con un informe de importance matrix (oq_imatrix_report.json) que asigna profundidad de bits por capa; el autor afirma preservar el 99,8% de la fidelidad FP16, afirmacion no verificable con los datos aportados. No se detalla la composicion del dataset de entrenamiento ni el proceso de alineacion mas alla de la abliteration.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de cadena de pensamiento (etiquetas think) segun los tags de la model card.
- Generacion y depuracion de codigo, con enfasis declarado en tareas de ingenieria de software agentica (SWE-bench, SWE-bench Pro).
- Razonamiento cientifico y abstraccion de nivel avanzado, segun los resultados declarados en ARC-C y ARC-E.
- Capacidades de control de sistemas operativos y automatizacion de escritorio (OSWorld, AndroidWorld), segun la model card.
- Seguimiento de restricciones complejas en instrucciones (IFBench) y flujos de trabajo multi-archivo de largo horizonte (CoWorkBench).
- Procesamiento image-text-to-text segun el pipeline declarado, aunque la model card no detalla el componente de vision.
- Soporte multilingue limitado a ingles y chino.
- Sin censura declarada: ausencia de vectores de rechazo por diseno (Project Heretic).
- Contexto extremo de 1M tokens para tareas de recuperacion y razonamiento sobre documentos muy largos.

## Casos de uso

- Refactorizacion de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un arbol de codigo extenso y proponer cambios coherentes entre modulos, aprovechando las capacidades declaradas en QwenSWEBench y CoWorkBench.
- Agente de ingenieria de software en CI/CD: integrado mediante tool calling en pipelines que abren pull requests, ejecutan tests y corrigen fallos de forma iterativa, apoyandose en la decodificacion especulativa MTP para reducir latencia en Mac.
- Asistente de investigacion sobre corpus largos: analisis de documentacion tecnica, expedientes o papers acumulados que superan los 200.000 tokens, donde el escalado YaRN evita truncamientos.
- Automatizacion de escritorio y RPA: control de interfaces de sistema operativo (OSWorld, AndroidWorld) para tareas repetitivas de QA o gestion de aplicaciones, segun las capacidades declaradas.
- Desarrollo de herramientas de seguridad ofensiva y analisis de sistemas: el caracter sin censura del checkpoint lo hace apto para entornos donde los rechazos del modelo base interrumpen tareas legitimas de auditoria, siempre con supervision humana.
- Prototipado local en Mac Studio o MacBook Pro: despliegue en hardware Apple Silicon sin GPU dedicada, usando MLX-LM o Anvil, para equipos que necesitan inferencia privada sin conexion a la nube.
- Generacion de codigo en produccion con restricciones estrictas: uso de IFBench como referencia para pipelines que exigen cumplimiento exacto de esquemas y formatos de salida.

## Benchmarks y rendimiento

La model card presenta una tabla de resultados declarados por el autor, evaluados bajo el "Claude Code evaluation harness" con temperature=1.0 y top_p=0.95. No se aportan scripts, logs ni artefactos reproducibles, y las cifras de ARC-C y ARC-E se expresan como puntuaciones absolutas sin aclarar la metrica (posiblemente numero de aciertos sobre un conjunto no especificado). Se reproducen a continuacion como datos declarados, no verificados.

| Suite | Enfoque | Modelo (declarado) | Claude Opus 4.6 Max (declarado) | Margen declarado |
|---|---|---|---|---|
| SWE-bench Pro | Ingenieria de software agentica | 61,7% | 53,4% | +8,3% |
| LiveCodeBench v6 | Resolucion de problemas en tiempo real | 90,3% | 88,8% | +1,5% |
| QwenSWEBench | Depuracion de repositorios completos | 79,0% | 63,8% | +15,2% |
| OSWorld-Verified | Control de sistema operativo | 84,3% | 72,7% | +11,6% |
| AndroidWorld | Autonomia en SO movil | 81,9% | 62,0% | +19,9% |
| IFBench | Seguimiento de restricciones complejas | 79,5% | 62,5% | +17,0% |
| CoWorkBench | Flujos multi-archivo de largo horizonte | 70,7% | 68,2% | +2,5% |
| ARC-C | Abstraccion cientifica | 735 (8 bits) / 719 (4 bits) | ~710-720 | No concluyente |
| ARC-E | Razonamiento de sentido comun | 882 | ~870 | No concluyente |

No se han publicado resultados independientes de benchmarks en la informacion disponible. Las cifras de Opus 4.6 Max aparecen sin fuente ni fecha de evaluacion.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 30,0 GB, por lo que se necesita al menos 32 GB de memoria unificada para cargar el checkpoint oQ8e de 8 bits; con overhead de contexto largo (1M tokens) el consumo crece de forma significativa y conviene disponer de 64-128 GB.
- GPU recomendadas: Apple Silicon exclusivamente para este formato (series M1/M2/M3/M4, con preferencia por M3 Max, M3 Ultra y M4 Max por ancho de banda de memoria). No es compatible con CUDA sin conversion previa a otro formato.
- Cabe en GPU consumer: si, en Mac con memoria unificada de 32 GB o superior; no en GPUs NVIDIA de consumo sin reconvertir los pesos.
- Opciones de despliegue: MLX-LM y el runtime Anvil (Metal) mencionados en la model card; para otros entornos habria que convertir los pesos a GGUF o safetensors estandar, conversion no publicada en este repo.
- Latencia y throughput: la model card declara una aceleracion de 1,72x a 2,20x por Multi-Token Prediction en Apple Silicon, sin cifras absolutas de tokens por segundo. No disponible mas detalle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Solstice-AI, MLX oQ8e) | 27,8B | 1M (YaRN) | Apache 2.0 | Hugging Face, formato MLX | Solo Apple Silicon; sin benchmarks independientes |
| Modelo base DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | 27,8B (estimado) | 262.144 (original) | Apache 2.0 | Hugging Face | Pesos sin cuantizar; origen del merge |
| Qwen3-32B (referencia de la familia) | 32,8B | 32.768-131.072 segun variante | Apache 2.0 | Hugging Face, vLLM, llama.cpp | Datos de benchmark publicos y reproducibles; sin abliteration |
| Claude Opus 4.6 Max (referencia cerrada) | no disponible | no disponible | Propietaria | API | Usado como comparador en la model card; cifras no verificadas |

La comparativa con la familia Qwen3 oficial es la mas informativa para un evaluador: ofrece pesos en safetensors y GGUF, soporte amplio en vLLM, llama.cpp y TGI, y evaluaciones publicadas. Este checkpoint, en cambio, esta atado al ecosistema MLX y a las afirmaciones del autor.

## Limitaciones y advertencias

- Las afirmaciones de rendimiento (barrido 9 de 9 frente a Claude Opus 4.6 Max, ARC-C de 735) no incluyen scripts, logs ni conjuntos de evaluacion; deben considerarse marketing hasta verificacion independiente. El propio formato de ARC-C como puntuacion absoluta es atipico.
- El proceso de abliteration elimina los rechazos del modelo, lo que aumenta el riesgo de generar contenido danino, codigo malicioso o material ilegal sin friccion. Requiere politicas de uso y supervision en produccion.
- Riesgo elevado de alucinacion en tareas de codigo y reasoning, agravado por la ausencia de evaluaciones independientes y por el contexto extremo de 1M tokens, donde la atencion puede degradarse.
- Soporte idiomatico limitado a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La ventana de 1M tokens mediante YaRN factor 4.0 suele implicar perdida de calidad en el extremo de la ventana; no se aportan mediciones de recuperacion (needle-in-a-haystack) ni de perplejidad a 1M.
- Formato MLX exclusivo: no hay GGUF ni safetensors estandar publicados, lo que limita el despliegue a Apple Silicon y complica la integracion en infraestructura CUDA.
- El modelo base es un merge comunitario (GAIN) sobre Qwen 3.8; los merges de pesos pueden acumular degradaciones no documentadas respecto al modelo original.
- Aunque la licencia es Apache 2.0, la procedencia de los pesos del merge y la cadena de modelos base conviene verificarla antes de un uso comercial critico.
- La model card mezcla afirmaciones tecnicas con lenguaje promocional ("Verified Dominance", "premier release"); tratar con escepticismo los datos no reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ8e-1M
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Notas de reproduccion del repo: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ8e-1M/tree/main/reproduce
- Runtime Anvil: https://github.com/Solstice-Labs/anvil
- Perfil del autor del merge original: https://huggingface.co/DavidAU
- Perfil del empaquetador: https://huggingface.co/Solstice-AI
