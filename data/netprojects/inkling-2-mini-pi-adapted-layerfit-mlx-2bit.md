# netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit

## Resumen

Inkling 2 Mini pi-adapted LayerFit MLX 2-bit es una compilación cuantizada y lista para ejecutar del modelo multimodal Inkling 2 Mini, publicada por NetProjects. Parte de un adaptador LoRA de Harness Hub (entrenado con aprendizaje por refuerzo mediante AsyncGRPO de TRL) que especializa al modelo base `thinkingmachines/Inkling-2-Mini` para operar como agente de programación a través del agente pi de Earendil Works. En esta versión el adaptador viene fusionado en los pesos y el conjunto se ha convertido a MLX para su ejecución nativa en Apple Silicon.

La compilación emplea la técnica LayerFit de NetProjects, que mide cada parte de cada capa por separado y busca la receta de cuantización mixta que minimiza la divergencia respecto al modelo original a un tamaño fijo, asignando bits donde más importan. El resultado ocupa 9,5 GB más un borrador de decodificación especulativa DSpark de 0,64 GB, y está pensado para Macs con 24 GB de memoria unificada o más. Conserva el codificador de visión del modelo base y el módulo de decodificación especulativa.

El modelo es relevante porque permite ejecutar localmente en un Mac un agente de programación de 26.400 millones de parámetros con capacidades de visión, tool calling y razonamiento extendido, con una fidelidad del 97,0 % en el siguiente token respecto a la compilación de referencia de 4/8 bits y una divergencia KL de 0,0298 sobre los 64 tokens más probables. Según Harness Hub, el adaptador mejora el rendimiento en tareas agénticas de programación y reduce el consumo de tokens de salida en torno al 40 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con bucle `inkling2_loop`, codificador de visión y borrador de decodificación especulativa DSpark (MTP) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits con precisión mixta LayerFit (atención re-cuantizada a los bits elegidos por LayerFit); existen compilaciones 2,5, 3, 4 y 4/8 bits del mismo autor |
| Idiomas soportados | no disponible (la evaluación de fidelidad incluye textos en inglés, griego y alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `mtp.safetensors` para el borrador DSpark |
| Tamano en disco | 9,5 GB + 0,64 GB de borrador |
| Libreria | mlx, mlx-vlm |
| Hardware objetivo | Apple Silicon, 24 GB de memoria unificada o más |
| Modelo base | harness-hub/Inkling-2-Mini-pi-adapted (revision `14b5b5a`), a su vez adaptador LoRA sobre thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con un bucle de razonamiento propio (`inkling2_loop`), un codificador de visión que lo habilita como modelo image-text-to-text y un módulo de decodificación especulativa DSpark basado en predicción multi-token (MTP). El adaptador pi-adapted se entrenó con aprendizaje por refuerzo usando AsyncGRPO de TRL para conducir el agente de programación pi con esfuerzo de razonamiento `high`, y según Harness Hub resuelve más tareas agénticas de programación con aproximadamente un 40 % menos de tokens de salida y un tercio menos de llamadas a herramientas.

Esta compilación concreta fusiona el adaptador en los pesos del modelo base y los convierte a MLX. Aplica LayerFit: cada tensor es idéntico byte a byte a la compilación `Inkling-2-Mini-LayerFit-MLX-2bit` salvo las 96 proyecciones de atención que modifica el adaptador, que se re-cuantizaron desde los pesos bf16 fusionados exactos con los mismos bits que LayerFit eligió para ellas. La fidelidad se midió sobre 12 textos (código, sesiones de shell, llamadas a herramientas y prosa en inglés, griego y alemán; 256 tokens cada uno), con teacher forcing y KL sobre los 64 tokens más probables del modelo de referencia.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y esfuerzo de razonamiento `high` por defecto.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador de visión conservado.
- Programación agéntica: resolución de tareas de terminal y de ingeniería de software reales mediante el agente pi.
- Tool calling y function calling con parser de llamadas compatible con la API OpenAI (`tool_calls`).
- Razonamiento multi-paso orientado a agentes, con reducción de llamadas a herramientas frente al modelo base.
- Decodificación especulativa mediante el borrador DSpark (`mtp.safetensors`) para acelerar la generación.
- Capacidades multilingües: la evaluación de fidelidad incluye inglés, griego y alemán; el conjunto completo de idiomas no está documentado.

## Casos de uso

- Agente de programación local en Mac: arrancar `mlx_vlm.server` y apuntar el agente pi a `http://localhost:8000/v1` con la API `openai-completions`; el adaptador está entrenado y evaluado específicamente para este flujo con esfuerzo `high`.
- Automatización de tareas de terminal: el modelo resuelve tareas de Terminal-Bench 2.1 con un 56,9 % de media y un 70,8 % en pass@3, por lo que encaja en scripts que ejecutan comandos de shell de forma autónoma.
- Resolución de incidencias de software: con un 70,6 % en SWE-bench Pro (subconjunto hard de 51 tareas), es adecuado para asistentes que localizan y parchean fallos en repositorios.
- Integración en LM Studio y MLX-VLM: al ser una compilación MLX estándar, se carga en MLX-VLM de serie y puede servirse como endpoint compatible con OpenAI para herramientas internas.
- Prototipado de agentes con restricciones de coste: la reducción de aproximadamente el 40 % en tokens de salida y del 33 % en llamadas a herramientas abarata las ejecuciones largas frente al modelo base.
- Tareas que combinan imagen y texto: al conservar el codificador de visión, puede interpretar capturas de pantalla de terminal o diagramas junto a instrucciones textuales.
- Desarrollo asistido en portátiles Apple: con 9,5 GB más 0,64 GB de borrador cabe en Macs de 24 GB, lo que permite trabajar sin GPU dedicada ni servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados por Harness Hub con el modelo bf16 y el adaptador servido por vLLM (pi 1.7.0, razonamiento `high`, comparación emparejada):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2 % | 56,9 % | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2 % | 70,8 % | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7 % | 70,6 % | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15,8k | 9,8k | −38 % |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39,2k | 23,6k | −40 % |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33 % |

Fidelidad de la cuantización frente a la compilación de referencia de 4/8 bits (12 textos, teacher forcing, KL sobre los 64 tokens más probables):

| Comparación | Mismo siguiente token | KL |
|---|---|---|
| Inkling-2-Mini-LayerFit-MLX-2bit vs compilación 4/8 bits original | 96,7 % | 0,0289 |
| Esta compilación vs compilación pi-adapted 4/8 bits | 97,0 % | 0,0298 |

Harness Hub advierte que los intervalos de confianza son amplios con estos tamaños de muestra y que las ganancias de eficiencia son la parte más consistente. No se han publicado resultados de benchmarks para esta compilación cuantizada concreta más allá de las métricas de fidelidad anteriores.

## Requisitos de hardware

- Memoria: 9,5 GB de pesos más 0,64 GB de borrador DSpark; el autor recomienda un Mac con 24 GB de memoria unificada o más para esta compilación de 2 bits.
- GPU: exclusivamente Apple Silicon (MLX); no está pensada para GPU NVIDIA ni CUDA.
- Consumer GPU: no aplica en el sentido x86; en el ecosistema Apple cabe en Macs de 24 GB, y las compilaciones mayores del mismo autor requieren 32 GB (3 y 4 bits) o 64 GB (4/8 bits).
- Despliegue: MLX-VLM desde `main`; para llamadas a herramientas en formato OpenAI, el paquete `inkling2-mlx` v0.2.8 (`pip install "git+https://github.com/internet-projects/inkling2-mlx@v0.2.8" torch torchvision`); servidor con `mlx_vlm.server --model ... --port 8000`; también cargable en LM Studio.
- Decodificación especulativa: se activa añadiendo `--draft-model` con el borrador correspondiente a la compilación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta compilacion (pi-adapted LayerFit 2-bit) | 26,4B | no disponible | 2 bits mixta MLX | Apache 2.0 | Hugging Face, 106 descargas |
| Inkling-2-Mini-pi-adapted LayerFit 4-bit (mismo autor) | 26,4B | no disponible | 4 bits mixta MLX | Apache 2.0 | Hugging Face, 16,5 GB + 0,64 GB |
| Inkling-2-Mini-pi-adapted MLX 4/8-bit (referencia) | 26,4B | no disponible | 4/8 bits MLX | Apache 2.0 | Hugging Face, 19,5 GB + 0,64 GB |
| thinkingmachines/Inkling-2-Mini (base, sin adaptador) | no disponible | no disponible | bf16 | no disponible | Hugging Face |

La comparación con modelos de otras familias no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce divergencia: solo el 97,0 % de los siguientes tokens coinciden con la compilación de referencia de 4/8 bits y la KL es de 0,0298, superior a la de las compilaciones de 3 y 4 bits.
- El adaptador se entrenó con esfuerzo de razonamiento `high`; no fue entrenado para `none`, por lo que reducir el esfuerzo puede degradar el comportamiento.
- El adaptador se entrenó y evaluó con la API `openai-completions`, no con la Responses API; usarlo con esta última puede dar resultados distintos.
- Los intervalos de confianza de los benchmarks son amplios (por ejemplo, ±14,5 en SWE-bench Pro) por el reducido número de tareas.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Idiomas soportados: no documentado; la evaluación de fidelidad solo cubre inglés, griego y alemán.
- Longitud de contexto: no disponible.
- Licencia Apache 2.0, que permite uso comercial, pero las condiciones del modelo base y del adaptador original deben verificarse por separado.
- Dependencia del ecosistema Apple Silicon: no ejecutable en CUDA sin reconversión; requiere MLX-VLM desde `main` y, para tool calls, `inkling2-mlx`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Modelo base (adaptador): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Compilación LayerFit 2-bit sin adaptador: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Compilación 4/8 bits pi-adapted: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Compilación LayerFit 4-bit pi-adapted: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Compilación LayerFit 3-bit pi-adapted: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Compilación LayerFit 2.5-bit pi-adapted: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Agente pi: https://github.com/earendil-works/pi
- Paquete inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
