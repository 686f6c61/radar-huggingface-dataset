# yusuf1789/gemma-4-E4B-tr-agent-rl-v3-GGUF

## Resumen

Gemma 4 E4B TR-Agent-RL v3 GGUF es la version cuantizada en formato GGUF del modelo `yusuf1789/gemma-4-E4B-tr-agent-rl-v3`, un ajuste fino orientado a agentes, tool calling y generacion de codigo sobre el modelo base `google/gemma-4-E4B-it` de Google. Lo desarrolla el usuario yusuf1789 y se distribuye bajo licencia Gemma. El objetivo declarado es mejorar el comportamiento agentico y el soporte de turco en un modelo de 4B activos, empleando un pipeline de refuerzo sin SFT supervisado (Zero-SFT) con tecnicas DAPO/GRPO y multiples recompensas (RLVR).

El modelo destaca por resultados reportados por el autor en tareas de instrucciones, function calling y codigo, con cifras como 84,67 % en BFCL v3, 87,2 % en HumanEval y 10/10 en una suite de tool calling en turco. El repositorio GGUF incluye cuatro cuantizaciones (Q8_0, Q6_K, Q5_K_M y Q4_K_M) pensadas para ejecutarse con llama.cpp en GPUs de consumo desde 8 GB de VRAM.

Es relevante ahora porque demuestra un enfoque de RL puro sobre un modelo base compacto que compite con alternativas como Qwen3.5-4B en agentes y codigo, manteniendo un coste de despliegue bajo en hardware de consumo y con soporte conversacional y de herramientas en turco e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E4B, formato GGUF) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K en el ejemplo de llama.cpp; el autor menciona configuraciones de 16K–64K y 64K–128K segun cuantizacion |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma (gemma) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y aplica un ajuste fino de refuerzo sin SFT supervisado (Zero-SFT) con un esquema de cinco recompensas basado en DAPO/GRPO y RLVR (reinforcement learning with verifiable rewards). El autor indica tambien tags de DPO, GRPO y DAPO, lo que sugiere una mezcla de metodos de optimizacion directa y RL. No se detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo etapas adicionales de alineacion.

El repositorio GGUF se convirtio directamente desde los pesos fusionados en BF16 mediante llama.cpp, segun la model card. El modelo conserva un canal de razonamiento ("thinking") propio de Gemma 4, con recomendaciones explicitas sobre el uso de `--jinja` y la advertencia de no usar `--reasoning-budget 0` para evitar que se filtre texto de razonamiento en el contenido visible.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Tool calling y function calling, con resultados reportados de 84,67 % en BFCL v3 y 10/10 en una suite de herramientas en turco.
- Razonamiento multi-paso para agentes, con canal de razonamiento (etiquetas think) separado del contenido.
- Generacion de codigo: 87,2 % en HumanEval y 84,1 % en HumanEval+ segun el autor.
- Seguimiento de instrucciones evaluado con IFEval (80,78 % prompt strict y 86,09 % inst strict).
- Capacidades multilingues limitadas a turco e ingles.
- Compatible con endpoints conversacionales y con llama.cpp/llama-server.

## Casos de uso

- Asistentes de atencion al cliente en turco: conversations multi-turno aprovechando la ventana de hasta 64K tokens y el soporte nativo de tool calling para consultar sistemas internos.
- Agentes de automatizacion de tareas con herramientas: el modelo puede encadenar llamadas a funciones (BFCL v3 alto) en flujos de reservas, consulta de estado o gestion de tickets.
- Generacion de codigo asistida en entornos con GPU de consumo: HumanEval cercano al 87 % permite autocompletado y generacion de funciones en modelos de 4B activos ejecutables en 8-12 GB de VRAM.
- Despliegue en edge o portatil: las cuantizaciones Q4_K_M (5,30 GB) y Q5_K_M (5,72 GB) permiten inferencia local con llama.cpp en GPUs de 8 GB.
- Procesamiento de instrucciones estructuradas en pipelines de datos: IFEval alto permite generar respuestas con formato estricto (JSON, plantillas, listas numeradas) en produccion.
- Evaluacion rapida de agentes en turco: el modelo actua como referencia para comparar alternativas de misma familia antes de invertir en modelos mayores.
- Integracion en backends llm con --jinja para separar content y reasoning_content en aplicaciones que necesitan mostrar solo la respuesta final.

## Benchmarks y rendimiento

Resultados reportados por el autor (llama-server, Q8_0, temp=0.0):

| Benchmark | TR-Agent-RL v3 | TR-Agent-RL v1 | TR-Tool DPO | Gemma 4 E4B-it | Qwen3.5-4B (no-think) |
|---|---:|---:|---:|---:|---:|
| Global-MMLU (tr, 300) | 73,33 % | 73,33 % | 75,33 % | 72,67 % | 55,33 % |
| IFEval Prompt Strict (541) | 80,78 % | 79,11 % | 78,74 % | 77,63 % | 80,59 % |
| IFEval Inst Strict (834) | 86,09 % | 84,77 % | 84,29 % | 83,57 % | 86,09 % |
| BFCL v3 Avg (300) | 84,67 % | 84,33 % | 84,33 % | 84,33 % | 79,00 % |
| HumanEval / HumanEval+ (164) | 87,2 % / 84,1 % | 84,8 % / 82,9 % | 84,8 % / 80,5 % | 84,1 % / 82,3 % | 87,8 % / 84,1 % |
| Turkish Agentic Tool Suite (10) | 10/10 | 10/10 | 10/10 | 5/10 | — |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU global o GSM8K) en la informacion disponible.

## Requisitos de hardware

- Q8_0 (7,95 GB): 12 GB de VRAM recomendados (por ejemplo RTX 3060 12 GB), calidad maxima.
- Q6_K (6,17 GB): 8–12 GB de VRAM, cuasi sin perdida con contexto mas largo.
- Q5_K_M (5,72 GB): 8 GB de VRAM; hasta 64K–128K de contexto con 12 GB.
- Q4_K_M (5,30 GB): 8 GB de VRAM, despliegue rapido en edge.
- Cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060/4070 o superiores; para 64K de contexto completo se recomienda cuantizacion Q4_K_M o Q5_K_M con cache KV cuantizada (`--cache-type-k q4_0` y `--cache-type-v q4_0`).
- Opciones de despliegue: llama.cpp / llama-server (con `--jinja` y `--ngl 99`), compatible con endpoints conversacionales. No consta soporte especifico en vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave (reportados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B TR-Agent-RL v3 (este) | 7,46 M totales (4B activos? no disponible) | 64K (ejemplo) | BFCL v3 84,67 %, HumanEval 87,2 %, Global-MMLU tr 73,33 % | Gemma | GGUF en Hugging Face |
| Gemma 4 E4B-it (Google) | 4B activos (E4B) | no disponible | BFCL v3 84,33 %, HumanEval 84,1 %, Global-MMLU tr 72,67 % | Gemma | Oficial |
| Qwen3.5-4B (no-think) | 4B | no disponible | BFCL v3 79 %, HumanEval 87,8 %, Global-MMLU tr 55,33 % | Qwen | Disponible |
| Gemma 4 E4B TR-Tool DPO | base E4B | no disponible | Global-MMLU tr 75,33 %, BFCL v3 84,33 %, HumanEval 84,8 % | Gemma | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma 4 hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se reportan evaluaciones especificas de factualidad; los datos de benchmarks no cubren deteccion de alucinaciones.
- Limitacion de idioma: cobertura verificada solo en turco e ingles.
- En llama.cpp, no usar `--reasoning-budget 0`: trunca el canal de razonamiento y filtra texto tipo "Thinking Process:" en el contenido. Usar siempre `--jinja`.
- Licencia Gemma: implica terminos de uso especificos (incluidas restricciones de uso responsable y obligaciones de redistribucion); revisar los terminos antes de uso comercial.
- Despliegue: no consta soporte oficial en otros motores ademas de llama.cpp en la informacion disponible.
- Resultados de benchmarks facilitados por el autor en su propia infraestructura, sujetos a verificacion independiente.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/yusuf1789/gemma-4-E4B-tr-agent-rl-v3-GGUF
- Modelo base original: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-agent-rl-v3
- Modelo base de Google: google/gemma-4-E4B-it (referenciado en la model card; enlace no incluido en la informacion disponible)
- Paper o repositorio adicionales: no disponibles en la informacion proporcionada.
