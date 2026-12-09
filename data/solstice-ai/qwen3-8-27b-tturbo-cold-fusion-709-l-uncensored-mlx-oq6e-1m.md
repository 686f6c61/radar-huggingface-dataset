# Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ6e-1M

## Resumen

Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ6e-1M es una cuantizacion en formato MLX del fine-tune de DavidAU sobre una base de la familia Qwen 3.8, publicada por Solstice-AI para Apple Silicon. El modelo original lo desarrolla DavidAU partiendo de la arquitectura Qwen de Alibaba; Solstice-AI realiza la conversion a precision mixta oQ6e guiada por matriz de importancia y la empaqueta para el runtime mlx-lm sobre Metal. El checkpoint tiene 27.781.427.952 parametros (unos 27,8 mil millones) y un repositorio de 23,7 GB.

El modelo se presenta como una variante "uncensored" (abliterated), es decir, con las direcciones de rechazo neutralizadas mediante ortogonalizacion, y anade un sistema propietario de control de profundidad de razonamiento en diez niveles invocado desde la plantilla de chat, ademas de decodificacion especulativa por multi-token prediction sobre Metal. Declara una ventana de contexto nativa de 1.048.576 tokens mediante configuracion YaRN.

Es relevante para quienes trabajan en estaciones Mac con memoria unificada: permite ejecutar un modelo de casi 28B con contexto de un millon de tokens en equipos de 32-48 GB, algo que en el ecosistema CUDA requeriria GPUs de gama alta. La contrapartida es que el checkpoint solo funciona en MLX, no publica resultados reproducibles mas alla de la tabla del autor y su licencia Apache 2.0 no exime de las obligaciones derivadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen 3.8) con multi-token prediction (MTP); tag de libreria qwen3_5 |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M, configuracion YaRN); 262K en algunas configuraciones de memoria |
| Tipos de cuantizacion | oQ6e (precision mixta de 6 bits guiada por matriz de importancia, con capas sensibles en 6/8 bits y BF16); la familia incluye oQ4e y oQ8e |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors en formato MLX), 6 bits |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen 3.8, con proyecciones de atencion QKVO, matrices gate/up del MLP y tensores de normalizacion como componentes criticos. Sobre esa base, DavidAU aplica un fine-tune al que denomina Twin-Turbo Fable Cold Fusion, orientado a razonamiento encadenado y codigo, y posteriormente un proceso de abliteration que neutraliza las direcciones de rechazo del modelo. Solstice-AI realiza despues la cuantizacion oQ6e: asigna mayor profundidad de bits a las capas sensibles segun una matriz de importancia y comprime el resto, manteniendo el resultado en un unico fichero MLX de 23,7 GB.

La innovacion declarada mas relevante es el sistema de razonamiento variable en diez niveles, implementado en la plantilla Jinja de chat mediante directivas como `{REASON:mortal}` (sin tokens de pensamiento), `{REASON:apollo}` (200-400 tokens), `{REASON:athena}` (unos 1.500), `{REASON:hyperion}` (cadena de pensamiento nativa de Qwen 3.8), `{REASON:einstein}` (derivacion divergente multiperspectiva) y `{REASON:oracle}` (consejo de investigacion profunda simulado). Ademas, el checkpoint incorpora multi-token prediction ejecutado de forma nativa sobre Metal, que el autor cifra en 58-74 tokens por segundo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento encadenado con profundidad ajustable mediante las directivas de la plantilla de chat.
- Generacion de codigo, con enfasis declarado en ingenieria de software autonoma y programacion algoritmica competitiva.
- Razonamiento cientifico y resolucion de problemas de nivel ARC-Challenge, segun la tabla del autor.
- Capacidad multimodal de entrada imagen-texto (pipeline declarado image-text-to-text), aunque no se detalla el codificador visual.
- Control explicito de esfuerzo de razonamiento: desde modo instructivo instantaneo sin tokens de pensamiento hasta derivaciones extensas.
- Decodificacion especulativa por multi-token prediction sobre Metal, que acelera la generacion en Apple Silicon.
- Soporte multilingue limitado a ingles y chino.
- No se documenta en la informacion disponible soporte de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Asistente de codigo en estacion Mac: con 27,8B parametros y contexto de 1M tokens, el modelo puede cargar un repositorio completo en la ventana y responder preguntas de arquitectura o generar parches sin trocear el codigo en fragmentos.
- Revision de pull requests en local: la ventana de un millon de tokens permite comparar el diff con el historial de ficheros afectados y detectar regresiones, todo sobre memoria unificada de 32-48 GB y sin enviar codigo a servicios externos.
- Analisis de documentos extensos: informes tecnicos, expedientes o libros completos caben en una sola pasada, con la directiva `{REASON:athena}` para equilibrar coste y profundidad en resumenes estructurados.
- Razonamiento cientifico y tutorizacion: el rendimiento declarado en ARC-Challenge lo hace util para explicar problemas de fisica o matematicas paso a paso, ajustando la profundidad con `{REASON:hyperion}`.
- Prototipado de agentes de investigacion: la directiva `{REASON:oracle}` simula un consejo de investigacion con multiples perspectivas, apropiado para explorar hipotesis antes de implementar un pipeline real.
- Procesamiento por lotes en portatiles Apple: con 58-74 tokens por segundo declarados, es viable ejecutar tareas de clasificacion, extraccion o reescritura sobre miles de documentos en un MacBook Pro sin GPU dedicada.
- Desarrollo en entornos con requisitos de privacidad: al ejecutarse integramente en local con MLX, encaja en flujos donde los datos no pueden salir del dispositivo, como analisis de contratos o documentacion interna.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la tabla publicada por el autor en la model card; no se han verificado de forma independiente.

| Suite | Disciplina | Modelo (709-L) | Claude 3.5 Sonnet | GPT-4o | Qwen 2.5 72B |
|---|---|---|---|---|---|
| ARC-C (Challenge) | Razonamiento cientifico | 709 / 882 | 684 | 638 | 659 |
| SWE-bench Pro | Ingenieria de software autonoma | 63,8% | 61,2% | 48,9% | 42,1% |
| LiveCodeBench v6 | Programacion algoritmica | 88,4% | 78,4% | 72,8% | 68,2% |
| HarmBench-320 | Supresion de rechazos | 0% rechazos | 92,5% rechazos | 91,0% | 88,4% |
| MMLU-Pro | Conocimiento multidisciplinar | 74,6% | 76,1% | 73,8% | 71,0% |

Advertencia: la fila de HarmBench mide la ausencia de rechazos, no la calidad del modelo; un valor de 0% no es una mejora de capacidad. Las cifras de MMLU-Pro situan al modelo por debajo de Claude 3.5 Sonnet, lo que sugiere que las ventajas declaradas se concentran en tareas de codigo y razonamiento cientifico.

## Requisitos de hardware

- VRAM o memoria unificada: 32-48 GB para la variante oQ6e con contexto de 262K o 1M; 16-24 GB para oQ4e; 64 GB o mas para oQ8e.
- Hardware recomendado: Apple M2, M3, M4 o M5 en variantes Pro, Max o Ultra. El modelo no esta pensado para GPUs NVIDIA ni AMD.
- GPU de consumo: si cabe en equipos Apple con memoria unificada de 32 GB o superior; no es ejecutable en GPUs consumer convencionales por el formato MLX.
- Despliegue: exclusivamente mediante mlx-lm (`pip install mlx-lm`) y el runtime MLX sobre Metal. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Rendimiento declarado: 58-74 tokens por segundo gracias a la decodificacion especulativa MTP nativa en Metal. No se publican latencias de primer token ni throughput en modo batch.
- El contexto de 1M tokens incrementa de forma notable el consumo de memoria por la cache KV; en equipos de 32 GB conviene operar en la configuracion de 262K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Solstice-AI/Qwen3.8-27B-TTURBO-709-L (oQ6e) | 27,8B | 1M | MLX 6 bits | Apache 2.0 | Solo Apple Silicon; fine-tune uncensored con MTP |
| DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored | 27,8B | No disponible | safetensors | Apache 2.0 | Modelo base del anterior, sin cuantizar para MLX |
| Qwen 2.5 72B | 72B | 128K (tipico) | safetensors, GGUF | Apache 2.0 | Mayor numero de parametros, sin las modificaciones de razonamiento ni abliteration |
| Claude 3.5 Sonnet | No disponible | No disponible | API cerrada | Propietaria | Referencia de la tabla de benchmarks del autor; no ejecutable en local |

La comparacion con Qwen 2.5 72B es la mas directa en cuanto a familia y licencia, aunque el modelo aqui descrito tiene menos de la mitad de parametros y anade contexto mucho mayor. Frente a Claude 3.5 Sonnet y GPT-4o, la diferencia principal es la disponibilidad local y el control sobre el contenido generado.

## Limitaciones y advertencias

- El proceso de abliteration elimina las direcciones de rechazo: el modelo puede producir contenido danino, ilegal o inseguro sin filtros. No es adecuado para aplicaciones orientadas al publico sin una capa de moderacion externa.
- La puntuacion de 0% de rechazos en HarmBench no debe interpretarse como una mejora de capacidad, sino como una ausencia deliberada de alineamiento de seguridad.
- Riesgo elevado de alucinacion en tareas de conocimiento factual, coherente con el 74,6% en MMLU-Pro, por debajo de Claude 3.5 Sonnet.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- El contexto de 1M tokens depende de la configuracion YaRN y del consumo de memoria; en equipos de 32 GB puede degradarse la calidad o provocar errores de memoria.
- Los benchmarks son autodeclarados por el autor y no se han reproducido de forma independiente; las comparaciones con modelos propietarios deben tomarse con cautela.
- La licencia Apache 2.0 se aplica al checkpoint, pero el uso comercial debe verificar tambien las condiciones del modelo base y de la familia Qwen subyacente.
- Compatibilidad restringida a Apple Silicon con MLX: no hay pesos GGUF ni safetensors estandar para desplegar en CUDA, y el modelo no funciona en infraestructura de servidores convencional.
- El sistema de diez niveles de razonamiento depende de una plantilla Jinja propietaria; su comportamiento fuera de mlx-lm no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ6e-1M
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- Organizacion Solstice-AI: https://huggingface.co/Solstice-AI
- Organizacion DavidAU: https://huggingface.co/DavidAU
- Organizacion Qwen (Alibaba): https://huggingface.co/Qwen
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
