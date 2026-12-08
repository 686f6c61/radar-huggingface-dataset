# Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-GDPO

## Resumen

Qwen3.5-9B-TikZ-Q4mix-GDPO es un modelo denso de 9.653 millones de parametros especializado en la generacion de codigo TikZ a partir de descripciones en lenguaje natural. Lo desarrolla Praha-Labs como parte de una linea de investigacion centrada en la sintesis automatica de figuras cientificas y diagramas LaTeX. El modelo parte de Qwen/Qwen3.5-9B y se afina en dos fases: un SFT supervisado sobre 440.000 ejemplos y un posterior ajuste con GDPO (Group reward-Decoupled Policy Optimization) de 200 pasos, orientado a mejorar la compilabilidad, la fidelidad semantica y la calidad del layout.

El problema que aborda es concreto: la generacion de TikZ fiable es dificil para los LLM generalistas porque el codigo debe compilar con pdflatex, respetar la semantica de la figura y evitar solapamientos de texto y lineas. El modelo incorpora recompensas que penalizan explicitamente los bucles de repeticion, el texto superpuesto y las etiquetas ocultas. Segun la model card, alcanza una puntuacion de 0,810 en la metrica 3-Family (media de tres jueces VLM), superando a su modelo profesor Qwen4-35B-A3B y al campeon MoE de 35B del propio proyecto.

La relevancia actual radica en que demuestra que un modelo denso de 9B, con un pipeline de RL bien disenado y recompensas verificables por compilacion, puede superar a modelos mucho mayores en una tarea de generacion de codigo estructurado. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; la model card no detalla variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (la model card no especifica; las instrucciones de entrenamiento son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B construido sobre Qwen/Qwen3.5-9B. El entrenamiento se realizo en dos etapas. La primera, SFT (Q4-mix), empleo LoRA con rango 64, learning rate 1e-4 y una epoca sobre 440.000 ejemplos: las instrucciones DaTikZ-V4 con codigo TikZ regenerado por Qwen4-35B-A3B mediante un bucle de compilacion y reparacion (dataset `Praha-Labs/tikz-qwen4-datikz-422k`), mas 100.000 prompts sinteticos generales (`Praha-Labs/tikz-qwen4-synth-100k`). Esta etapa se publico como `Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-SFT`.

La segunda etapa aplica GDPO durante 200 pasos con LoRA rango 32, learning rate 1.5e-5, beta 0.02, 8 rollouts por prompt y 12 prompts por paso, usando TRL con `multi_objective_aggregation="normalize_then_sum"`. Los prompts de RL son disjuntos del benchmark (70% del pool de reserva DaTikZ, 30% sintetico). Se combinan tres recompensas normalizadas por grupo y ponderadas (1.0, 2.0 y 1.5): compilacion con pdflatex mas una puerta anti-trampas determinista que penaliza bucles de repeticion; fidelidad evaluada por un juez Gemma-4-26B con checklist sobre la figura renderizada; y layout medido con un detector de solapamientos en PDF (texto sobre texto, lineas que cruzan texto, etc.), multiplicado por la fidelidad para evitar que eliminar etiquetas resulte ventajoso.

## Capacidades

- Generacion de codigo TikZ completo y compilable a partir de descripciones en lenguaje natural.
- Produccion de documentos LaTeX standalone listos para compilar con pdflatex.
- Generacion de figuras cientificas y diagramas tecnicos (geometria, grafos, esquemas).
- Razonamiento sobre layout: evita solapamientos de texto, lineas que cruzan etiquetas y elementos ocultos.
- Modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat.
- Soporte de conversacion multi-turno mediante plantilla de chat.
- Capacidad multilingue: no disponible (no especificada en la informacion).
- Tool calling / function calling: no disponible (no documentado en la model card).

## Casos de uso

- Generacion automatica de figuras para articulos cientificos: el modelo recibe la descripcion de un diagrama y devuelve un documento LaTeX compilable, lo que permite integrar la generacion de figuras en flujos de escritura academica y reducir el trabajo manual de TikZ.
- Documentacion tecnica y manuales: generar diagramas de arquitectura, esquemas de red o diagramas de flujo directamente desde texto descriptivo, con la garantia de que el codigo compila.
- Pipelines de publicacion con CI/CD: al producir codigo compilable de forma consistente (96,4% de compilacion en el benchmark interno), el modelo puede encadenarse con un paso de compilacion y validacion automatica antes de publicar.
- Asistentes para docentes y creadores de material didactico: generar figuras geometricas, ejes de coordenadas o diagramas de fuerzas a partir de una explicacion en lenguaje natural.
- Herramientas de edicion LaTeX con generacion asistida: integrar el modelo como backend de un editor que sugiera el codigo TikZ para una figura descrita por el usuario.
- Generacion de diagramas en entornos de investigacion: crear grafos, arboles y esquemas de datos con layout limpio, aprovechando la recompensa de layout del entrenamiento para evitar solapamientos.
- Prototipado rapido de visualizaciones cientificas: obtener un primer borrador compilable de una figura compleja que el usuario refina manualmente, reduciendo el coste inicial de escribir TikZ desde cero.

## Benchmarks y rendimiento

Resultados sobre 150 prompts reservados (100 estilo DaTikZ + 50 generales) por 3 semillas = 450 respuestas por modelo, temperatura 0.7, top_p 0.8, top_k 20. Cada respuesta se compila con pdflatex y pasa una puerta anti-trampas determinista; tres jueces VLM de familias distintas puntuan de 0 a 1. La columna 3-Family es la media de los tres jueces.

| Modelo | Compila | Pasa puerta | Bucles | Solapamiento | Gemma-4-26B | Qwen3.8-27B (held out) | Inkling-2-Mini (held out) | 3-Family |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 35B MoE champion (Qwen3.6-35B-A3B GDPO v3) | 93,3% | 91,3% | 0,9% | 35,3% | 0,698 | 0,779 | 0,749 | 0,742 |
| Qwen4-35B-A3B + bucle de reparacion (generador de datos) | 93,8% | 93,1% | 0,7% | 41,1% | 0,757 | 0,807 | 0,794 | 0,786 |
| Qwen3.5-9B SFT sobre codigo DaTikZ original | 81,1% | 75,8% | 8,4% | 42,6% | 0,468 | 0,538 | 0,549 | 0,518 |
| Qwen3.5-9B SFT sobre datos Qwen4 (Q4-mix SFT) | 94,7% | 94,4% | 1,6% | 42,1% | 0,761 | 0,815 | 0,793 | 0,789 |
| Qwen3.5-9B Q4-mix SFT + GDPO (200 pasos) | 96,4% | 96,4% | 0,2% | 36,4% | 0,777 | 0,840 | 0,815 | 0,810 |

Respecto al SFT del que parte, GDPO mejora a los tres jueces, reduce los bucles del 1,6% al 0,2% y el solapamiento del 42,1% al 36,4%, y eleva el subconjunto estilo DaTikZ de 0,733 a 0,775. El subconjunto de prompts generales baja ligeramente (0,903 a 0,881).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16 (repo de 19,3 GB) se necesitan aproximadamente 20 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV; en torno a 24 GB en total para contexto moderado.
- Cuantizacion: el repo no publica variantes GGUF ni AWQ; para cuantizar habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto ajustado; RTX 3090/A6000 como alternativas de 24/48 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB requeriria cuantizacion a 8 bits o inferior.
- Opciones de despliegue: vLLM (`vllm serve Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-GDPO`), transformers con `AutoModelForImageTextToText` y `device_map="auto"`. La model card no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | 3-Family | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-TikZ-Q4mix-GDPO | 9,65B | Denso | no disponible | 0,810 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-TikZ-Q4mix-SFT (modelo base) | 9,65B | Denso | no disponible | 0,789 | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B GDPO v3 (campeon MoE) | 35B (MoE) | MoE | no disponible | 0,742 | no disponible | no disponible |
| Qwen4-35B-A3B + bucle de reparacion | 35B (MoE) | MoE | no disponible | 0,786 | no disponible | no disponible |

La comparativa se limita a los modelos evaluados en la propia model card; no se dispone de datos de benchmarks frente a otros generadores de TikZ de la literatura.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta afinado para text-to-TikZ; su rendimiento en tareas generales de texto puede degradarse respecto al Qwen3.5-9B original.
- El subconjunto de prompts generales baja ligeramente tras GDPO (0,903 a 0,881), lo que sugiere un cierto olvido catastrofico en dominios fuera de TikZ.
- Tasa de compilacion del 96,4%: aproximadamente 3,6 de cada 100 generaciones no compilan y requieren reparacion o reintento.
- Solapamiento residual del 36,4%: mas de un tercio de las figuras que pasan la puerta presentan algun tipo de solapamiento detectado por el analizador de PDF.
- Riesgo de alucinacion en la semantica de la figura: el modelo puede omitir elementos descritos o anadir elementos no solicitados; la recompensa de fidelidad mitiga pero no elimina este riesgo.
- Idiomas soportados no documentados; el entrenamiento y los prompts de referencia son en ingles, por lo que el rendimiento en castellano no esta verificado.
- Longitud de contexto no disponible: se desconoce el maximo de tokens de entrada y salida soportado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que conviene revisar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.
- La evaluacion se basa en jueces VLM automaticos, no en revision humana; los resultados pueden estar sesgados hacia el estilo de los jueces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-GDPO
- Modelo base SFT: https://huggingface.co/Praha-Labs/Qwen3.5-9B-TikZ-Q4mix-SFT
- Dataset DaTikZ regenerado: https://huggingface.co/datasets/Praha-Labs/tikz-qwen4-datikz-422k
- Dataset sintetico general: https://huggingface.co/datasets/Praha-Labs/tikz-qwen4-synth-100k
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
