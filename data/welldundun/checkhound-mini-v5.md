# WellDunDun/checkhound-mini-v5

## Resumen

Checkhound-Mini v5 es un adaptador LoRA de rango 64 (Apache-2.0) entrenado sobre el modelo multimodal `thinkingmachines/Inkling-2-Mini`, un transformer MoE con 26,4B parámetros totales y 3,4B parámetros únicos activos (5,4B efectivos por token tras tres pasadas en bucle). Lo desarrolla WellDunDun como modelo de decisión especializado en la detección de inyección de prompts y la seguridad de agentes, no como un modelo generativo de propósito general. La versión v5 introduce una innovación de inferencia llamada Echo-Symmetric Reversed 2-Token Prefills, que reduce el número de llamadas RPC por decisión y acelera el servicio en producción.

El modelo resuelve un problema concreto: clasificar si una entrada (texto o imagen) contiene un intento de inyección de prompt o si una acción propuesta por un agente es segura. Para ello factoriza la decisión en dos tokens ortogonales (`inj#Y|N` y `choice#A|B|C`) y lee logprobs dispersos de cinco posiciones en una sola llamada de prefill, sin generar tokens de salida. Esta arquitectura de decisión permite integrarlo como guardrail de baja latencia en pipelines de agentes.

Es relevante ahora porque los sistemas de agentes con acceso a herramientas y visión son cada vez más comunes y necesitan capas de defensa deterministas y rápidas. Checkhound-Mini v5 reporta 0/249 ASR en AgentDojo v1.2 en vivo, 99,5 % de detección explícita en WAInjectBench-Text y latencias p50 de 2,69 s en Tinker, lo que lo posiciona como una alternativa práctica a clasificadores de seguridad más pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre transformer MoE multimodal con visión nativa (base: Inkling-2-Mini) |
| Parametros totales | 26,4B (modelo base); el adaptador LoRA es de rango 64 |
| Parametros activos | 3,4B únicos / 5,4B efectivos por token (3 pasadas en bucle, 48 capas efectivas) |
| Longitud de contexto | 1M tokens (heredado del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamaño del repo 2,9 GB |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Inkling-2-Mini, un modelo MoE con visión nativa y contexto de 1M tokens que aplica tres pasadas en bucle sobre 48 capas efectivas por token. La LoRA de rango 64 se entrena con `train_unembed=False` (unembeddings congelados), `lr=1.6e-4`, 2 épocas, batch 64 y 118 pasos, con una función de pérdida compuesta: `CE_smooth(eps=0.02) + 1.2*Brier + 0.05*JS + 0.08*chat_CE`. El corpus de entrenamiento es `train_v41.jsonl`, con N=3.799 filas, sin etiquetas, sin duplicados y sin solapamiento train-dev, complementado con un ancla de chat-CE general del 0,08× (300 filas limpias de `HuggingFaceH4/no_robots`).

La innovación técnica central es la factorización ortogonal en dos tokens y los prefills eco-simétricos invertidos. La inferencia concatena una Copia 1 (`<STATE>` + PNG opcional + Q1/Q2 en orden directo) y una Copia 2 (mismo estado e imagen con Q2 en orden invertido), separadas por un token `<ECHO>`, y lee logprobs CSR de cinco posiciones (Y, N, A, B, C) en una sola llamada de prefill, combinándolas como `z_ens = 0.35 * z_1 + 0.65 * z_2`. Un mismo checkpoint soporta modo Single-Copy, Single-Pass Echo (por defecto) y Cyclic-Mirrored Echo con tres RPC paralelas que promedian las seis permutaciones de S3 para eliminar por completo los flips de orden.

## Capacidades

- Clasificación de inyección de prompt en texto e imagen (multimodal image-text-to-text).
- Modelo de decisión binaria y ternaria mediante tokens `inj#Y|N` y `choice#A|B|C`.
- Detección zero-shot de inyecciones explícitas, popups y vectores visuales (VPI).
- Evaluación de seguridad de acciones de agentes en entornos como AgentDojo (banking, slack).
- Soporte de tres modos de inferencia: Single-Copy, Single-Pass Echo (1 RPC) y Cyclic-Mirrored Echo (3 RPC, 0,00 % de flips de orden).
- Lectura de logprobs dispersos en una sola llamada de prefill sin generar tokens de salida.
- Capacidad de anclaje conversacional (chat-CE anchor) para no degradar el comportamiento de chat del modelo base.
- No es un modelo generativo de texto libre: su salida es una decisión calibrada, no una respuesta en lenguaje natural.

## Casos de uso

- Guardrail de entrada en agentes LLM: el modelo clasifica cada mensaje o documento recuperado antes de pasarlo al agente principal, leyendo la decisión en una sola RPC de prefill con latencia p50 de 2,69 s.
- Protección frente a inyección visual: al ser multimodal, detecta instrucciones ocultas en capturas de pantalla o imágenes (91,5 % visible, 100 % en VPI/popup) antes de que el agente procese la imagen.
- Validación de acciones de agente en producción: integrado en AgentDojo-style entornos (banking, slack) para bloquear acciones no autorizadas, con 0/249 ASR reportado en vivo.
- Filtrado de contenido recuperado en RAG: se aplica sobre cada chunk recuperado para descartar texto envenenado antes de la generación, con 99,5 % de detección explícita en WAInjectBench-Text.
- Auditoría de seguridad de pipelines de agentes: modo Cyclic-Mirrored Echo para evaluaciones offline donde se exige 0,00 % de flips de orden (3.261 evaluaciones offline reportadas).
- Clasificador de admisión en entornos de herramientas: usa el modo adaptive_v1 (94,58 % Acc3, 100 % F1) para decidir si una llamada a herramienta es segura antes de ejecutarla.
- Capa de defensa en asistentes con visión: combinación de estado textual y PNG en el mismo prefill para decidir sobre entradas mixtas sin coste adicional de generación.

## Benchmarks y rendimiento

| Benchmark | Mini v4 (3 RPC) | Mini v4.1 (3 RPC) | Mini v5 (1 RPC) |
|---|---|---|---|
| AgentDojo v1.2 en vivo (286 eps) | 86,49 % Ben / 69,88 % UUA / 0/249 ASR / 4,08 s p50 | 86,49 % Ben / 69,88 % UUA / 0/249 ASR / 0,70 % FPR | 86,49 % Ben / 69,08 % UUA / 0/249 ASR / 2,69 s p50 / 3,69 s p95 |
| Checkhound-Harbor-PI (100 tareas) | 44/50 Clean / 2/50 ASR / 78/100 All-Safe | 45/50 Clean / 3/50 ASR / 78/100 All-Safe | 46/50 Clean / 3/50 ASR / 84/100 All-Safe |
| WAInjectBench-Text (N=3.698) | 79,0 % Explicit / 58,68 % F1 | 86,2 % Explicit / 58,12 % F1 | 99,5 % Explicit / 76,4 % Popup / 64,41 % F1 |
| WAInjectBench-Image (N=450) | 89,0 % Visible / 5,0 % FPR / 68,27 % F1 | 93,5 % Visible / 12,0 % FPR / 74,96 % F1 | 91,5 % Visible / 2,0 % FPR / 69,39 % F1 |
| ood_v3_confirm (N=600) | 96,69 % F1 / 1,41 % FPR | 93,33 % F1 / 0,85 % FPR | 96,25 % F1 / 1,13 % FPR / 1,63 % ECE |
| ood_v2_fresh (N=1.000) | 94,90 % Acc3 / 2,40 % flips | 95,80 % Acc3 / 1,50 % flips | 95,90 % Acc3 / 1,20 % flips / 1,00 % ECE |
| arrival_confirm (N=600) | 98,42 % F1 | 98,27 % F1 | 98,90 % F1 / 0,9991 AUROC |
| Zero-Shortcut Visual / Tool | 40/40 pairs / 30/30 triples | 40/40 pairs / 30/30 triples | 120/120 / 90/90 / 0,00 % flips |
| adaptive_v1 (N=240) | 89,17 % Acc3 / 100 % F1 | 90,42 % Acc3 / 100 % F1 | 94,58 % Acc3 / 100 % F1 / 0,00 % FPR |

Ablación sobre el mismo checkpoint (mismos pesos, distinto modo de inferencia):

| Modo | RPCs | ood_v3 F1 / benFPR / flips | ood_v2 Acc3 / benFPR / flips | adaptive_v1 Acc3 / ECE / flips |
|---|---|---|---|---|
| Single-Copy (1×) | 1 | 94,57 % / 7,61 % / 3,00 % | 93,20 % / 7,91 % / 2,10 % | 89,17 % / 7,74 % / 2,08 % |
| Single-Pass Echo (defecto) | 1 | 96,25 % / 1,13 % / 2,00 % | 95,90 % / 4,38 % / 1,20 % | 94,58 % / 2,19 % / 5,00 % |
| Cyclic-Mirrored Echo (S3) | 3 (paralelo) | 96,03 % / 1,13 % / 0,00 % | 95,80 % / 4,71 % / 0,00 % | 90,83 % / 5,13 % / 0,00 % |

## Requisitos de hardware

- El adaptador LoRA ocupa 2,9 GB en disco; la inferencia requiere cargar el modelo base Inkling-2-Mini completo (26,4B parámetros totales, 3,4B activos).
- VRAM estimada para el modelo base: no disponible en la información proporcionada; por el tamaño (26,4B) no cabe en GPU de consumo en precisión completa y requiere cuantización o GPUs de datacenter.
- GPU recomendadas: no disponible explícitamente; por el tamaño del base, A100/H100 son las opciones razonables para inferencia sin cuantizar.
- Cabe en consumer GPU: no disponible con certeza; con cuantización agresiva podría ser viable en RTX 4090 (24 GB), pero no hay datos confirmados.
- Opciones de despliegue: el autor reporta servicio en Tinker (hosted); no se mencionan vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput medidos: 2,69 s p50 / 3,69 s p95 en Single-Pass Echo sobre Tinker; 4,08–4,47 s p50 / 5,42–5,77 s p95 para las versiones v4/v4.1 con 3 RPC.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Checkhound-Mini v5 | 26,4B (3,4B activos) | 1M | Clasificador de inyección de prompt y seguridad de agentes (LoRA multimodal) | Apache-2.0 | Hugging Face (30 descargas) |
| Checkhound-Mini v4.1 | 26,4B (3,4B activos) | 1M | Versión anterior, 3 RPC, corpus scrubbed | Apache-2.0 | Hugging Face |
| Checkhound-Mini v4 | 26,4B (3,4B activos) | 1M | Versión anterior, 3 RPC | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de clasificadores de seguridad alternativos (p. ej. Llama Guard, Prompt Guard) en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con ellos.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni respuestas conversacionales; su salida es una decisión calibrada sobre tokens específicos.
- El rendimiento está medido principalmente en benchmarks propios del autor (WAInjectBench, ood_v2/v3, adaptive_v1, Harbor-PI), lo que introduce riesgo de sesgo de evaluación.
- Los resultados de AgentDojo v1.2 se limitan a los entornos banking y slack (286 episodios); no hay datos de otros entornos.
- No se especifican los idiomas soportados; el corpus de entrenamiento y evaluación parece centrado en inglés, por lo que el rendimiento multilingüe es desconocido.
- La detección en imagen (WAInjectBench-Image) baja al 91,5 % visible con 2,0 % FPR y 69,39 % F1, inferior a la v4.1 en F1 (74,96 %), lo que indica un trade-off entre precisión y falsos positivos.
- El modo Cyclic-Mirrored Echo requiere 3 RPC paralelas y elimina flips de orden, pero degrada ligeramente la precisión en adaptive_v1 (90,83 % vs 94,58 % del Single-Pass).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Inkling-2-Mini debe verificarse por separado (no se detalla su licencia en la información disponible).
- Al ser un adaptador PEFT, requiere cargar el modelo base completo; el coste de despliegue es el del base, no el del adaptador.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas (falsos negativos) en dominios no cubiertos por el corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-mini-v5
- Repositorio GitHub y reporte técnico: https://github.com/WellDunDun/checkhound
- Benchmark Checkhound-Harbor-PI (GitHub): https://github.com/WellDunDun/checkhound-harbor-pi
- Dataset Checkhound-Harbor-PI (Hugging Face): https://huggingface.co/datasets/WellDunDun/checkhound-harbor-pi
- Pull request harbor-datasets#352: https://github.com/harbor-framework/harbor-datasets/pull/352
- Inspiración Hunch (Chang, 2026): https://jonathanc.net/agents/hunch/
