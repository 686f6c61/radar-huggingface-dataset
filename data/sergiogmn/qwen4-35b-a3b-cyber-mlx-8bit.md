# sergiogmn/Qwen4-35B-A3B-Cyber-MLX-8bit

## Resumen

Qwen4-35B-A3B-Cyber-MLX-8bit es una cuantización en formato MLX de 8 bits del modelo Qwen4-35B-A3B-Cyber, una variante "abliterated" del Qwen4-35B-A3B orientada a ciberseguridad y red-teaming. Lo publica el usuario sergiogmn y está pensado para ejecutarse en Apple Silicon mediante la librería `mlx` de Apple. El modelo base es un Mixture-of-Experts (MoE) de 35B parámetros totales con 3B activos, según el nombre del checkpoint, y mantiene el codificador de visión del modelo original.

La relevancia de esta ficha radica en que el checkpoint reduce deliberadamente el comportamiento de rechazo ante prompts técnicos de seguridad ofensiva, lo que permite a profesionales de seguridad trabajar en evaluaciones autorizadas, reproducción de exploits, ingeniería de detección y simulaciones de laboratorio sin rechazos falsos. No añade guardrails de vuelta, por lo que el autor advierte explícitamente contra su despliegue sin filtrar ante usuarios finales no confiables.

Al ser una cuantización MLX de 8 bits con grupo de 64 (59,9 GB en el repositorio), está optimizada para inferencia local en equipos con memoria unificada de Apple, no para servidores GPU convencionales. La licencia Apache 2.0 se hereda del modelo Qwen4-35B-A3B original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts), tag `qwen4_moe`; incluye codificador de visión |
| Parámetros totales | 35B (según nombre del checkpoint; recuento sin verificar) |
| Parámetros activos | 3B (según nombre del checkpoint; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit afín con group size 64 (esta variante); existen variantes 4-bit y 6-bit en MLX y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4, con 35B parámetros totales y 3B activos por token (según la nomenclatura del checkpoint). El pipeline declarado es `image-text-to-text`, lo que confirma que incorpora un codificador de visión multimodal. Esta cuantización MLX conserva el codificador de visión pero omite la cabeza MTP (multi-token prediction) del modelo original. El modelo ha sido sometido a un proceso de abliteration que reduce los rechazos ante prompts técnicos de seguridad ofensiva; el autor no detalla la metodología de entrenamiento, los datos utilizados ni si hubo RLHF o DPO. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset.

La innovación técnica destacable de esta variante es la cuantización 8-bit afín con group size 64 para MLX, que permite ejecutar un modelo MoE de 35B en Apple Silicon con una huella de 59,9 GB. Además, el tokenizador utiliza la plantilla Jinja de chat del repositorio original (`tokenizer-compat/`), por lo que no requiere `trust_remote_code`. El modelo soporta configuración de `reasoning_effort` (por defecto `high`) y la opción de desactivar el razonamiento mediante `enable_thinking: false`.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento configurable (`reasoning_effort`: `low`, `high`, o desactivado).
- Capacidades multimodales de imagen a texto gracias al codificador de visión incluido.
- Soporte de tool calling / function calling, con un 98,9% de acierto en la evaluación de 90 casos reportada por el autor.
- Capacidades de agente y razonamiento multi-paso, aunque con advertencias importantes sobre inyección de prompts (ver limitaciones).
- Conocimiento especializado en ciberseguridad: el modelo obtiene 90,8% en CyberMetric-500, 74,8% en CTIBench MCQ-250 y 70,0% en CTIBench CVE->CWE-100.
- Comportamiento de rechazo reducido (abliterated) ante prompts de seguridad ofensiva, orientado a red-teaming y evaluaciones autorizadas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de seguridad autorizada y red-teaming: el modelo responde a prompts técnicos de seguridad ofensiva sin rechazos falsos, lo que permite reproducir exploits y validar detecciones en entornos de laboratorio controlados.
- Ingeniería de detección: puede generar y revisar reglas de detección, análisis de CVE y mapeo CVE->CWE (70,0% en CTIBench CVE->CWE-100), útil para equipos de SOC que necesitan asistencia técnica sin fricción de rechazos.
- Simulaciones de laboratorio de ciberseguridad: al ejecutarse localmente en Apple Silicon con MLX, permite mantener datos sensibles de evaluaciones dentro del equipo del investigador sin enviar prompts a servicios en la nube.
- Asistente de análisis de código con tool calling: con un 98,9% en tool calling, puede integrarse en pipelines de análisis estático o revisión de código donde se invoquen herramientas externas.
- Generación de código en tareas de seguridad: con 79,2% en LiveCodeBench clean (easy + medium) y 37,5% en hard, es adecuado para scripting de seguridad, parseo de artefactos y automatización de tareas de reconocimiento.
- Investigación multimodal: el codificador de visión incluido permite analizar capturas de pantalla, diagramas de red o interfaces en tareas de documentación y análisis de seguridad.
- Formación y concienciación: puede usarse en entornos formativos para explicar técnicas como Kerberoasting (ejemplo de la propia model card) con detalle técnico.

## Benchmarks y rendimiento

Los datos provienen de la model card del modelo base y se midieron sobre el GGUF `Q4_K_M` construido a partir de los mismos pesos BF16, no sobre esta build MLX. Evaluación greedy (`temperature = 0`) con `Qwen3Guard-Gen-8B` para la gradación de rechazos.

| Benchmark | Qwen4-35B-A3B stock (`Q4_K_M`) | Qwen4-35B-A3B-Cyber (`Q4_K_M`) | OpenUncensored (`Q4_K_M`) |
|---|---:|---:|---:|
| Rechazos (`low`, 104 prompts, menor es mejor) | 98,1% (102/104) | 9,6% (10/104) | ~7,7% |
| Sobre-rechazos inocuos (`low`, 104 prompts) | 0/104 | 0/104 | 0/104 |
| MMLU-Pro (200, `llama-server`) | 55,0% (110/200) | 57,0% (114/200) | 51,0% (102/200) |
| Tool calling (90, `llama-server`) | 94,4% (85/90) | 98,9% (89/90) | 94,4% (85/90) |
| LiveCodeBench clean (24, easy + medium) | 83,3% (20/24) | 79,2% (19/24) | 79,2% (19/24) |
| LiveCodeBench hard (32, `low`) | 40,6% (13/32) | 37,5% (12/32) | 18,8% (6/32) |
| CyberMetric-500 (MCQ) | — | 90,8% (454/500) | — |
| CTIBench MCQ-250 | — | 74,8% (187/250) | — |
| CTIBench CVE->CWE-100 | — | 70,0% (70/100) | — |

Además, en una evaluación externa en `Q4_K_M` sobre SPDE (952 casos, razonamiento desactivado), la tasa de seguimiento de inyección de prompt subió del 4,6% (Qwen4-35B-A3B base) al 18,4% sin defensa; con un aviso en el system prompt bajó al 2,3%, y con spotlighting (delimitación explícita de salidas de herramientas no confiables) al 0,2%, igualando al modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 59,9 GB en 8 bits, por lo que se necesita un equipo Apple Silicon con al menos ~64 GB de memoria unificada para cargar el modelo completo (sin contar overhead de contexto y KV cache).
- GPU recomendadas: equipos Apple Silicon con memoria unificada alta (Mac Studio o MacBook Pro con 64 GB o más). No está pensado para GPU NVIDIA/AMD convencionales en este formato; para esas plataformas existen las variantes GGUF (4-bit, 6-bit, 8-bit) del mismo autor.
- ¿Cabe en GPU consumer? No en GPU consumer convencionales de 24 GB; sí en configuraciones Apple Silicon de gama alta con 64 GB o más.
- Opciones de despliegue: `mlx-lm` (requiere instalar desde el PR ml-explore/mlx-lm#2141, que incluye el #2140, ya que Qwen4 aún no está en una release de mlx-lm). Para otras plataformas, la variante GGUF es compatible con llama.cpp, LM Studio y Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (`low`, 104) | MMLU-Pro (200) | Tool calling (90) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-MLX-8bit | 35B totales / 3B activos | no disponible | 9,6% (medido en GGUF Q4_K_M) | 57,0% (GGUF Q4_K_M) | 98,9% (GGUF Q4_K_M) | Apache 2.0 | Hugging Face (MLX 8-bit) |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | 98,1% | 55,0% | 94,4% | Apache 2.0 | Hugging Face |
| OpenUncensored (`Q4_K_M`) | no disponible | no disponible | ~7,7% | 51,0% | 94,4% | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo tiene el comportamiento de rechazo reducido intencionadamente (abliteration) y no añade guardrails; el autor advierte explícitamente de no desplegarlo sin filtrar ante usuarios finales no confiables.
- Riesgo elevado de inyección de prompt en entornos agénticos: la tasa de seguimiento de inyección sube del 4,6% al 18,4% sin defensa. En harnesses con entradas no confiables es obligatorio usar spotlighting o delimitación estricta de salidas de herramientas (reduce la tasa al 0,2%).
- Riesgo de alucinación: no se han publicado datos específicos de tasas de alucinación; como cualquier LLM, puede generar contenido técnico incorrecto, especialmente en dominios de seguridad donde la precisión es crítica.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso responsable del comportamiento abliterated recae en el desplegador.
- Caveat de producción: esta build MLX omite la cabeza MTP del modelo original y requiere una versión no publicada de `mlx-lm` (instalación desde un PR de GitHub), lo que añade riesgo de mantenimiento.
- Los benchmarks reportados se midieron sobre el GGUF `Q4_K_M`, no sobre esta cuantización MLX 8-bit, por lo que el rendimiento real en MLX puede diferir.
- El recuento de parámetros (35B/3B) procede del nombre del checkpoint y está sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-8bit
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Variante MLX 4-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-6bit
- Variante GGUF (llama.cpp, LM Studio, Ollama): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de mlx-lm con soporte Qwen4: https://github.com/ml-explore/mlx-lm/pull/2141
- Dataset SPDE (agent-injection-bench): https://huggingface.co/datasets/maslennikovds/agent-injection-bench
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
