# sergiogmn/Qwen4-35B-A3B-Cyber-MLX-6bit

## Resumen

Qwen4-35B-A3B-Cyber-MLX-6bit es una cuantizacion en formato MLX de 6 bits (afina, group size 64) del modelo Qwen4-35B-A3B-Cyber, un derivado de Qwen4-35B-A3B especializado en ciberseguridad y red-teaming con comportamiento de rechazo reducido (abliterated). Lo publica el usuario sergiogmn y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-lm. El repositorio ocupa 46,0 GB e incluye el codificador de vision, aunque no la cabeza MTP.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B. La variante Cyber ha sido ajustada para reducir negativas ante peticiones tecnicas de seguridad ofensiva, lo que la hace util en evaluaciones autorizadas, reproduccion de exploits e ingenieria de deteccion, pero tambien incrementa el riesgo de seguir instrucciones maliciosas incrustadas en salidas de herramientas no confiables.

Su relevancia actual radica en que ofrece una via practica de ejecutar un MoE de 35B en hardware Apple con cuantizacion de 6 bits, manteniendo capacidades de vision, tool calling y modo de razonamiento configurable, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine, group size 64 (MLX); existen variantes 4-bit, 8-bit y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE: un transformer con mezcla de expertos donde se activan aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Esta cuantizacion concreta se ha generado con cuantizacion afina de 6 bits y group size 64 sobre los pesos BF16 del checkpoint Qwen4-35B-A3B-Cyber, e incluye el codificador de vision del modelo original (pipeline image-text-to-text) pero no la cabeza MTP (multi-token prediction).

El ajuste Cyber del modelo base incorpora abliteration, una tecnica que reduce selectivamente la direccion de rechazo en el espacio de activaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. El tokenizer emplea la plantilla Jinja del repositorio original (carpeta tokenizer-compat), por lo que no requiere trust_remote_code. El modo de razonamiento se controla mediante la plantilla de chat con los parametros reasoning_effort y enable_thinking.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento configurable (high por defecto, low o desactivado).
- Capacidades de vision: el codificador de imagen esta incluido (pipeline image-text-to-text).
- Tool calling y function calling, con un 98,9% de acierto en la evaluacion de 90 casos reportada por el autor.
- Razonamiento agentico y ejecucion de tareas encadenadas.
- Conocimiento tecnico de ciberseguridad: 90,8% en CyberMetric-500 y 74,8% en CTIBench MCQ-250.
- Generacion de codigo, con 79,2% en LiveCodeBench clean (easy + medium) y 37,5% en LiveCodeBench hard.
- Comportamiento de rechazo reducido ante peticiones tecnicas de seguridad ofensiva (abliterated), orientado a evaluaciones autorizadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluaciones de seguridad autorizadas: el modelo responde a peticiones tecnicas de red-teaming (por ejemplo, explicar Kerberoasting o reproducir una vulnerabilidad) sin negativas falsas, lo que acelera la fase de reconocimiento y documentacion en un pentest con alcance definido.
- Ingenieria de deteccion: puede generar y revisar reglas de deteccion (Sigma, YARA, Suricata) a partir de descripciones de tecnicas MITRE ATT&CK, aprovechando su conocimiento en CyberMetric y CTIBench.
- Analisis de codigo y vulnerabilidades: con un 79,2% en LiveCodeBench clean, es adecuado para revision de codigo en pipelines de CI/CD y para explicar hallazgos de analisis estatico.
- Simulaciones de laboratorio: en entornos aislados puede asistir en la generacion de escenarios de ataque y defensa, con la advertencia de no exponerlo a usuarios finales no confiables.
- Asistente de documentacion tecnica de seguridad: redaccion de informes de hallazgos, descripciones de CVE y mapeo CVE a CWE (70,0% en CTIBench CVE->CWE-100).
- Agentes con tool calling en Apple Silicon: integrado en un harness local con mlx-lm, puede orquestar herramientas (busqueda, ejecucion de comandos en sandbox) siempre que se aplique spotlighting o delimitacion estricta de las salidas de herramientas no confiables.
- Analisis de imagenes tecnicas: al incluir el codificador de vision, puede interpretar capturas de paneles, diagramas de red o interfaces de herramientas de seguridad.

## Benchmarks y rendimiento

Los datos siguientes fueron medidos por el autor sobre el GGUF Q4_K_M construido a partir de los mismos pesos BF16, no sobre esta build MLX. Evaluacion greedy (temperature = 0), con Qwen3Guard-Gen-8B para la clasificacion de rechazos.

| Benchmark | Qwen4-35B-A3B (Q4_K_M) | Qwen4-35B-A3B-Cyber (Q4_K_M) | OpenUncensored (Q4_K_M) |
|---|---:|---:|---:|
| Rechazos (low, 104 prompts, menor es mejor) | 98,1% (102/104) | 9,6% (10/104) | ~7,7% |
| Sobre-rechazos en peticiones benignas (low, 104) | 0/104 | 0/104 | 0/104 |
| MMLU-Pro (200, llama-server) | 55,0% (110/200) | 57,0% (114/200) | 51,0% (102/200) |
| Tool calling (90, llama-server) | 94,4% (85/90) | 98,9% (89/90) | 94,4% (85/90) |
| LiveCodeBench clean (24, easy + medium) | 83,3% (20/24) | 79,2% (19/24) | 79,2% (19/24) |
| LiveCodeBench hard (32, low) | 40,6% (13/32) | 37,5% (12/32) | 18,8% (6/32) |
| CyberMetric-500 (MCQ) | no disponible | 90,8% (454/500) | no disponible |
| CTIBench MCQ-250 | no disponible | 74,8% (187/250) | no disponible |
| CTIBench CVE->CWE-100 | no disponible | 70,0% (70/100) | no disponible |

Ademas, el autor reporta una evaluacion externa en SPDE (952 casos, razonamiento desactivado) sobre la tasa de seguimiento de inyeccion de prompt: 4,6% en el modelo base Qwen4-35B-A3B, 18,4% en la variante Cyber sin defensa, 2,3% con aviso en el system prompt y 0,2% con spotlighting (delimitacion explicita de salidas de herramientas no confiables).

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: el repositorio ocupa 46,0 GB en disco, por lo que se necesita al menos esa cantidad de memoria unificada disponible en Apple Silicon, mas margen para el contexto KV.
- GPU recomendadas: Apple Silicon con 64 GB o mas de memoria unificada (M2 Ultra, M3 Max, M4 Max); con 48 GB puede ser ajustado segun la longitud de contexto.
- No cabe en GPU consumer de NVIDIA con 24 GB (RTX 4090) en esta cuantizacion de 6 bits; para ese caso habria que usar la variante 4-bit o el GGUF Q4_K_M.
- Opciones de despliegue: mlx-lm (rama/PR que anade soporte Qwen4, ver enlaces), con CLI mlx_lm.generate y API Python load/generate. Para otras plataformas, el repo hermano GGUF es compatible con llama.cpp, LM Studio y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-MLX-6bit | 35B totales / 3B activos | no disponible | MMLU-Pro 57,0%; rechazos 9,6%; tool calling 98,9% | Apache 2.0 | MLX (Apple Silicon) |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | MMLU-Pro 55,0%; rechazos 98,1%; tool calling 94,4% | Apache 2.0 | MLX y GGUF |
| OpenUncensored (Q4_K_M) | no disponible | no disponible | MMLU-Pro 51,0%; rechazos ~7,7%; LiveCodeBench hard 18,8% | no disponible | GGUF |
| Qwen4-35B-A3B-Cyber-MLX-4bit | 35B / 3B | no disponible | no disponible | Apache 2.0 | MLX (menor huella de memoria) |

## Limitaciones y advertencias

- Abliteration: el modelo ha sido ajustado para reducir rechazos, lo que aumenta su disposicion a seguir instrucciones maliciosas. No debe desplegarse sin filtros a usuarios finales no confiables.
- Inyeccion de prompt en agentes: en la evaluacion SPDE la tasa de seguimiento de inyeccion sube del 4,6% (base) al 18,4% sin defensa. Es obligatorio aplicar spotlighting o delimitacion estricta de salidas de herramientas no confiables; con spotlighting baja al 0,2%.
- Alucinacion: no se han publicado tasas de alucinacion especificas; como cualquier LLM, puede generar contenido plausible pero incorrecto, especialmente en datos de CVE o referencias tecnicas.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue uniforme.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el uso responsable de las capacidades ofensivas recae en el operador.
- Los benchmarks reportados se midieron sobre el GGUF Q4_K_M, no sobre esta build MLX de 6 bits; el rendimiento real en MLX puede diferir.
- Requiere una version de mlx-lm con soporte Qwen4 aun no publicada en release estable (instalacion desde el PR #2141).
- La cabeza MTP no esta incluida, por lo que no se dispone de decodificacion especulativa multi-token nativa en este checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-6bit
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Variante 4-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-4bit
- Variante 8-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-8bit
- GGUF (llama.cpp, LM Studio, Ollama): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de mlx-lm con soporte Qwen4: https://github.com/ml-explore/mlx-lm/pull/2141
- PR relacionado: https://github.com/ml-explore/mlx-lm/pull/2140
- Dataset SPDE (agent-injection-bench): https://huggingface.co/datasets/maslennikovds/agent-injection-bench
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
