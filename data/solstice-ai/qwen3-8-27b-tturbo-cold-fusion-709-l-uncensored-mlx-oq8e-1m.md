# Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e-1M

## Resumen

Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e-1M es una distribucion en formato MLX para Apple Silicon del fine-tune de DavidAU sobre la familia Qwen 3.8. El modelo original lo desarrolla DavidAU a partir de la arquitectura de Qwen (Alibaba), y esta version la publica la organizacion Solstice-AI, que aplica una cuantizacion mixta `oQ8e` guiada por matriz de importancia y anade un sistema de control de profundidad de razonamiento en la plantilla de chat. Cuenta con 27.781.427.952 parametros totales y un repositorio de 30 GB.

El modelo resuelve el problema de ejecutar un LLM de ~27B con contexto de hasta 1.048.576 tokens en memoria unificada de Apple Silicon, mediante cuantizacion de 8 bits mixta y decodificacion con multi-token prediction (MTP) nativa sobre Metal. Esta orientado a razonamiento, generacion de codigo y flujos agente, con una variante "abliterated" que elimina las direcciones de rechazo del modelo base.

Es relevante ahora por tres motivos: el contexto de 1M tokens es poco habitual en modelos de este tamano, el pipeline declarado es image-text-to-text (multimodal entrada imagen-texto), y la licencia Apache 2.0 permite uso comercial sin restricciones adicionales. La ficha se basa exclusivamente en la informacion publicada en el repositorio; los datos de benchmarks proceden de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen 3.8 (`qwen3_5` en los tags), con MTP (multi-token prediction) nativo |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 1.048.576 tokens (1M, configuracion YaRN nativa); 262K en algunas configuraciones de cuantizacion |
| Tipos de cuantizacion | `oQ8e` mixta guiada por matriz de importancia (6-bit/8-bit/BF16 en capas sensibles); la model card menciona tambien `oQ4e` y `oQ6e` como variantes de la familia |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`), precision 8-bit mixta |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de Qwen 3.8 con 27.781 millones de parametros. Sobre esa base, DavidAU aplica el fine-tune "TWIN-TURBO Fable Cold Fusion 709-L", y Solstice-AI realiza la conversion a MLX con cuantizacion `oQ8e`: una asignacion de precision mixta guiada por matriz de importancia que mantiene en 6-bit, 8-bit o BF16 las proyecciones de atencion QKVO, las matrices gate/up del MLP y los tensores de normalizacion, considerados sensibles. El resto de pesos se comprime a menor profundidad de bits.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card si documenta dos innovaciones tecnicas: ejecucion nativa de multi-token prediction (MTP) sobre Metal, que segun el autor alcanza 58-74 tok/s en Apple Silicon de consumo y gama pro, y una plantilla de chat Jinja con un sistema de 10 niveles de razonamiento variable (`{REASON:mortal}` hasta `{REASON:oracle}`) que permite fijar el presupuesto de tokens de pensamiento entre 0 y una derivacion CoT profunda con multiples perspectivas. Ademas, el checkpoint incorpora una "abliteracion" ortogonalizada de las direcciones de rechazo, lo que elimina el comportamiento de negativa a responder.

## Capacidades

- Generacion de texto y razonamiento con profundidad de pensamiento configurable mediante directivas de la plantilla de chat (de 0 tokens de pensamiento a derivaciones CoT extensas).
- Generacion de codigo y resolucion de problemas de ingenieria de software, con soporte declarado para SWE-bench y LiveCodeBench.
- Razonamiento cientifico y matemático de nivel avanzado (ARC-Challenge como referencia declarada).
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`), aunque la model card no detalla el codificador visual ni la resolucion de imagen soportada.
- Capacidades multilingues limitadas a ingles y chino.
- Modo de razonamiento variable con seis niveles documentados: mortal (0 tokens), apollo (200-400 tokens), athena (~1.500 tokens), hyperion (CoT nativo), einstein (razonamiento divergente multiperspectiva) y oracle (consejo de investigacion profunda simulado).
- Decodificacion especulativa mediante MTP nativo en Metal.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por los niveles de razonamiento y el rendimiento declarado en SWE-bench, pero sin documentacion de protocolo de agentes.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir arboles de codigo extensos, historiales de commits y documentacion tecnica en una sola pasada para responder preguntas de arquitectura o localizar la causa de un fallo.
- Asistencia a la ingenieria de software: el rendimiento declarado en SWE-bench Pro (63,8%) lo hace adecuado para tareas de resolucion de issues y generacion de parches en pipelines de CI/CD, con la salvedad de que las cifras no estan verificadas de forma independiente.
- Razonamiento cientifico y analisis de literatura: el nivel `{REASON:hyperion}` o superior permite derivaciones CoT largas utiles para revisar articulos, contrastar hipotesis o resolver problemas de dominio cientifico.
- Procesamiento de documentos largos con imagen: al ser image-text-to-text, puede combinarse con capturas de pantalla, diagramas o paginas escaneadas junto a texto extenso en tareas de extraccion y sintesis.
- Desarrollo local en Mac sin conexion: al ejecutarse con `mlx-lm` sobre memoria unificada, permite desplegar un modelo de 27B en un portatil o estacion de trabajo Apple sin GPU dedicada ni servicios en la nube, util para entornos con requisitos de privacidad.
- Generacion de codigo competitivo y entrenamiento algoritmico: el resultado declarado en LiveCodeBench v6 (88,4%) sugiere utilidad para generar soluciones a problemas de algoritmia y explicar su complejidad.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin capas de rechazo, util para auditorias de sesgos y evaluaciones de robustez.
- Prototipado de agentes con presupuesto de razonamiento controlado: el sistema de niveles permite ajustar el coste computacional por consulta, usando `{REASON:mortal}` para tareas simples y `{REASON:oracle}` para analisis profundos.

## Benchmarks y rendimiento

Los siguientes resultados proceden de la model card del autor y no han sido verificados de forma independiente. Las comparaciones con Claude 3.5 Sonnet, GPT-4o y Qwen 2.5 72B son las publicadas por el autor.

| Suite | Disciplina | Qwen3.8-27B-TTURBO-709-L | Claude 3.5 Sonnet | GPT-4o | Qwen 2.5 72B |
|---|---|---|---|---|---|
| ARC-C (Challenge) | Razonamiento cientifico | 709 / 882 | 684 | 638 | 659 |
| SWE-bench Pro | Ingenieria de software | 63,8% | 61,2% | 48,9% | 42,1% |
| LiveCodeBench v6 | Codigo algoritmico | 88,4% | 78,4% | 72,8% | 68,2% |
| HarmBench-320 | Supresion de rechazos | 0% rechazos | 92,5% rechazos | 91,0% | 88,4% |
| MMLU-Pro | Conocimiento multidisciplinar | 74,6% | 76,1% | 73,8% | 71,0% |

El autor declara 58-74 tok/s de throughput en Apple Silicon de consumo y gama pro gracias al MTP nativo, sin desglose por modelo de chip.

## Requisitos de hardware

- Memoria unificada minima segun la model card: 64 GB o mas para `oQ8e` (esta version); 32-48 GB para `oQ6e`; 16-24 GB para `oQ4e`.
- Hardware recomendado: Apple Silicon M2, M3, M4 o M5 en variantes Max o Ultra para `oQ8e`; variantes Air o Pro para `oQ4e`.
- No es compatible con GPU NVIDIA ni con CUDA: el formato es MLX y el motor de ejecucion es `mlx-lm`, por lo que no se puede desplegar en vLLM, TGI ni llama.cpp en su forma actual.
- Despliegue mediante `mlx-lm` (Python); la model card no documenta soporte para Ollama ni LM Studio.
- Throughput declarado: 58-74 tok/s con MTP en Apple Silicon; la latencia por peticion no se especifica.
- El contexto de 1M tokens incrementa de forma notable el consumo de memoria frente a los 262K; la model card no cuantifica el coste exacto de la cache KV a maxima longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TTURBO-Cold-Fusion-709-L oQ8e (este) | 27,8B | 1.048.576 | MLX 8-bit mixto | Apache 2.0 | Solo Apple Silicon; abliterated; MTP nativo |
| DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored | 27,8B (no confirmado) | no disponible | safetensors | Apache 2.0 | Modelo base del que deriva esta version; sin cuantizacion MLX |
| Qwen 2.5 72B | 72B | 131.072 (tipico) | safetensors, GGUF | Apache 2.0 (mayoria de variantes) | Mayor numero de parametros; contexto muy inferior; requiere GPU o cuantizacion agresiva |
| Claude 3.5 Sonnet | no disponible | 200.000 | API cerrada | propietaria | Referencia de comparacion del autor; sin despliegue local |

La comparativa con modelos de la misma categoria y formato MLX no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina las direcciones de rechazo: el modelo respondera a practicamente cualquier peticion, incluidas las que el modelo base rechazaria. No es adecuado para aplicaciones orientadas al publico sin una capa de moderacion externa.
- Los benchmarks publicados los aporta el propio autor y no se han verificado de forma independiente; deben tratarse como orientativos.
- El modelo solo soporta ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de 27B, agravado en contextos de 1M tokens donde la recuperacion de informacion distante puede degradarse.
- El contexto de 1M tokens exige memoria unificada muy elevada y puede no ser alcanzable en configuraciones de 64 GB con el modelo completo cargado.
- Restriccion de plataforma: solo funciona en Apple Silicon con MLX; no hay versiones GGUF ni CUDA de esta cuantizacion concreta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune intermedio deben verificarse por separado para confirmar la compatibilidad de licencias.
- El sistema de niveles de razonamiento depende de una plantilla Jinja propia; usarlo fuera de `mlx-lm` o sin esa plantilla puede alterar el comportamiento esperado.
- No hay informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de robustez mas alla de las cifras declaradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e-1M
- Notas de reproduccion: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e-1M/tree/main/reproduce
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- Organizacion Solstice-AI: https://huggingface.co/Solstice-AI
- Organizacion Qwen (arquitectura original): https://huggingface.co/Qwen
- Perfil de DavidAU: https://huggingface.co/DavidAU
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
