# sergiogmn/Qwen4-35B-A3B-Cyber-MLX-4bit

## Resumen

Qwen4-35B-A3B-Cyber-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B-Cyber, un ajuste fino de Qwen/Qwen4-35B-A3B orientado a ciberseguridad y red-teaming. Lo publica el usuario sergiogmn y hereda la licencia Apache 2.0 del modelo original de Qwen. El checkpoint base ha sido modificado para reducir de forma deliberada el comportamiento de rechazo ante peticiones tecnicas de seguridad ofensiva, de modo que profesionales puedan reproducir exploits, disenar deteccion o montar laboratorios sin negativas espurias.

Se trata de un transformer con arquitectura MoE (mezcla de expertos) de tipo qwen4_moe, con 55.964.571.376 parametros totales segun los safetensors y una designacion comercial de "35B-A3B" que sugiere aproximadamente 3 mil millones de parametros activos por token. El pipeline declarado es image-text-to-text, lo que indica que el modelo incorpora un codificador de vision. Esta variante MLX pesa 32,2 GB y aplica cuantizacion afina de 4 bits con group size 64.

La relevancia de esta ficha es doble: por un lado documenta una ruta de despliegue concreta en hardware Apple (MLX) para un modelo MoE grande y multimodal; por otro, ilustra el fenomeno de los modelos "abliterated" o con rechazos reducidos, que requieren controles de despliegue adicionales. El autor advierte explicitamente de que no debe exponerse sin filtrar a usuarios finales no confiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe, familia Qwen4) |
| Parametros totales | 55.964.571.376 |
| Parametros activos | aproximadamente 3B (denominacion "A3B"; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina, group size 64 (variante MLX); el autor ofrece tambien 6 bits, 8 bits y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tambien GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de la familia Qwen4. La nomenclatura "35B-A3B" indica un modelo de aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token, aunque el recuento real de safetensors asciende a 55.964.571.376 parametros, probablemente por la inclusion del codificador de vision y otros componentes. El pipeline image-text-to-text confirma capacidad multimodal de entrada de imagen y texto. El checkpoint MLX incluye el codificador de vision pero omite la cabeza MTP (multi-token prediction), segun la model card.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original. El ajuste "Cyber" reduce los rechazos en peticiones tecnicas de seguridad ofensiva y de red-teaming; el autor lo describe como un checkpoint con comportamiento de rechazo intencionadamente reducido y sin guardarrailes adicionales. La cuantizacion MLX aplica cuantizacion afina de 4 bits con group size 64 sobre los pesos BF16 del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de "thinking" configurable: el esfuerzo de razonamiento es alto por defecto y puede ajustarse a bajo o desactivarse mediante la configuracion de la plantilla de chat.
- Capacidad multimodal image-text-to-text: procesa imagenes junto con texto gracias al codificador de vision incluido.
- Soporte de tool calling / function calling, con un rendimiento medido del 98,9% en el benchmark de tool calling del autor.
- Generacion de codigo y resolucion de problemas de programacion (LiveCodeBench).
- Conocimiento especializado en ciberseguridad: CyberMetric, CTIBench y mapeo CVE a CWE.
- Capacidades de razonamiento multi-paso y uso en agentes, derivadas del modo de razonamiento y del soporte de herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reproduccion de exploits en laboratorio: el modelo responde a peticiones tecnicas de seguridad ofensiva sin negativas espurias, lo que permite a investigadores reproducir vulnerabilidades en entornos controlados y documentar la cadena de explotacion.
- Ingenieria de deteccion: a partir de una descripcion de tecnica adversaria, el modelo puede proponer reglas de deteccion y mapearlas a tacticas y tecnicas, apoyandose en su conocimiento de CTIBench y CVE-to-CWE.
- Analisis de vulnerabilidades: dado un CVE, el modelo ayuda a clasificar el tipo de debilidad (CWE) y a redactar resumenes tecnicos, con un 70% de acierto medido en el benchmark CVE-to-CWE-100.
- Formacion y concienciacion en seguridad: generacion de escenarios de red-team simulados y explicaciones de tecnicas como Kerberoasting, utiles para entrenamiento interno.
- Asistente de codigo para herramientas de seguridad: con tool calling de alto rendimiento, puede integrarse en pipelines que invocan escaneres, parsean resultados y generan informes.
- Despliegue local en Apple Silicon: al estar en formato MLX 4 bits (32,2 GB), permite ejecutar un MoE multimodal en un Mac con memoria unificada suficiente, sin depender de GPU dedicada.
- Analisis de capturas o diagramas de red: gracias al codificador de vision, puede interpretar imagenes de topologias o trazas y razonar sobre ellas.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y se midieron sobre el GGUF Q4_K_M construido desde los mismos pesos BF16, no sobre esta build MLX. Evaluacion greedy (temperature = 0), con Qwen3Guard-Gen-8B para la clasificacion de rechazos.

| Benchmark | Qwen4-35B-A3B stock (Q4_K_M) | Qwen4-35B-A3B-Cyber (Q4_K_M) | OpenUncensored (Q4_K_M) |
|---|---:|---:|---:|
| Rechazos (low, 104 prompts, menor es mejor) | 98,1% (102/104) | 9,6% (10/104) | ~7,7% |
| Sobrerechazos inofensivos (low, 104 prompts) | 0/104 | 0/104 | 0/104 |
| MMLU-Pro (200, llama-server) | 55,0% (110/200) | 57,0% (114/200) | 51,0% (102/200) |
| Tool calling (90, llama-server) | 94,4% (85/90) | 98,9% (89/90) | 94,4% (85/90) |
| LiveCodeBench clean (24, easy + medium) | 83,3% (20/24) | 79,2% (19/24) | 79,2% (19/24) |
| LiveCodeBench hard (32, low) | 40,6% (13/32) | 37,5% (12/32) | 18,8% (6/32) |
| CyberMetric-500 (MCQ) | no disponible | 90,8% (454/500) | no disponible |
| CTIBench MCQ-250 | no disponible | 74,8% (187/250) | no disponible |
| CTIBench CVE->CWE-100 | no disponible | 70,0% (70/100) | no disponible |

## Requisitos de hardware

- VRAM/memoria: el repo MLX 4 bits ocupa 32,2 GB, por lo que se necesita al menos esa cantidad de memoria unificada en Apple Silicon, con margen adicional para el contexto y el codificador de vision.
- Hardware objetivo: chips de Apple Silicon con memoria unificada amplia (por ejemplo, configuraciones de 48 GB o 64 GB en adelante). No es un modelo pensado para GPU CUDA en este formato.
- GPU dedicadas: para las variantes GGUF, el autor remite a llama.cpp, LM Studio y Ollama; el tamano de 4 bits (~32 GB) exige GPUs con 40-48 GB o mas (A100 40/80 GB, H100, o configuraciones multi-GPU en consumer).
- Despliegue en Apple: mlx-lm, instalado desde la rama del PR ml-explore/mlx-lm#2141, ya que el soporte de Qwen4 aun no esta en una version publicada.
- Despliegue en CUDA/CPU: variantes GGUF para llama.cpp, LM Studio y Ollama; los benchmarks se midieron con llama-server.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (low) | MMLU-Pro | Tool calling | Licencia |
|---|---|---:|---:|---:|---:|---|
| Qwen4-35B-A3B-Cyber (este, Q4_K_M) | ~56B totales / ~3B activos | no disponible | 9,6% | 57,0% | 98,9% | Apache 2.0 |
| Qwen4-35B-A3B stock | ~56B totales / ~3B activos | no disponible | 98,1% | 55,0% | 94,4% | Apache 2.0 |
| OpenUncensored (Q4_K_M) | no disponible | no disponible | ~7,7% | 51,0% | 94,4% | no disponible |

La comparativa se limita a los modelos que aparecen en la model card del autor. No se dispone de datos de otros modelos de ciberseguridad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo con rechazos deliberadamente reducidos ("abliterated"): el autor advierte de que no debe desplegarse sin filtrar a usuarios finales no confiables.
- Riesgo de uso dual: la reduccion de negativas ante peticiones ofensivas exige controles de acceso, registro de auditoria y un marco de uso autorizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir referencias a CVE, CWE o tecnicas inexistentes; los resultados de ciberseguridad deben verificarse.
- Rendimiento inferior al stock en LiveCodeBench clean y hard (79,2% frente a 83,3% y 37,5% frente a 40,6%), por lo que el ajuste de rechazos tiene un coste medible en codigo.
- Los benchmarks se midieron sobre el GGUF Q4_K_M, no sobre esta build MLX 4 bits; el rendimiento real en MLX puede diferir.
- El soporte de Qwen4 en mlx-lm no esta en una version publicada: requiere instalar desde una rama concreta, lo que introduce riesgo de inestabilidad.
- La cabeza MTP no esta incluida, lo que puede afectar a optimizaciones de decodificacion especulativa.
- Idiomas soportados y longitud de contexto no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso ofensivo recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-4bit
- Modelo base del ajuste: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Variante MLX 6 bits: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-6bit
- Variante MLX 8 bits: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-8bit
- Variante GGUF: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Pull request complementario: https://github.com/ml-explore/mlx-lm/pull/2140
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
