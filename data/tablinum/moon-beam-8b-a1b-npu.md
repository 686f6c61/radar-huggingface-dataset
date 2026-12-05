# tablinum/Moon-Beam-8B-A1B-NPU

## Resumen

Moon-Beam-8B-A1B-NPU es una distribucion cuantizada en formato GGUF del modelo Moon-Beam-8B-A1B, publicada por el usuario tablinum, orientada especificamente a la ejecucion sobre la NPU Qualcomm Hexagon presente en los SoC Snapdragon X. El modelo base es una mezcla de expertos (MoE) de 8B parametros totales y aproximadamente 1B activos por token, construida a partir de Ling-3.0-tiny de inclusionAI y complementada con una biblioteca de conocimiento recuperable denominada "engram". El ajuste del modelo base se realizo con QLoRA sobre pasajes recuperados, problemas matematicos, llamadas a herramientas y conversaciones multi-turno.

Esta variante concreta no aporta pesos nuevos: es una conversion limpia de Q8_0 a Q4_0 (con tensores de salida y embeddings en Q8_0) del GGUF Q8_0 original, empaquetada como un unico fichero de 4,71 GB. Su interes radica en que el kernel nativo `q4_0_tiled` de Hexagon HTP (v73+) permite ejecutar directamente un MoE con atencion lineal y MLA sobre la NPU del portatil, sin necesidad de modo TESTSIGNING en Windows, mediante los binarios firmados que distribuye Qualcomm GenieX.

El modelo declara una ventana de contexto de 131.072 tokens, capacidades de razonamiento con modo thinking, tool calling y un enfoque marcadamente orientado a eficiencia energetica en dispositivos. La licencia es MIT y el idioma declarado es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo `bailingmoe3`, con atencion lineal y MLA (multi-head latent attention) |
| Parametros totales | 7.893.392.800 (~8B) |
| Parametros activos | ~1B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_0 (fichero publicado, 4,71 GB); Q8_0 disponible en el repo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero `Moon-Beam-8B-A1B-Q4_0.gguf`, 4.705.469.280 bytes) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos derivada de Ling-3.0-tiny, con aproximadamente 8B parametros totales y alrededor de 1B activos por token. La model card menciona explicitamente los componentes `MUL_MAT_ID` para el enrutado MoE, atencion lineal y MLA, lo que reduce el coste computacional por token y hace viable la inferencia en hardware de bajo consumo. El entrenamiento del modelo base se realizo mediante QLoRA (la model card cita Unsloth como parte del ecosistema de herramientas) sobre un conjunto compuesto por pasajes recuperados, problemas matematicos, llamadas a herramientas y conversaciones multi-turno. La model card indica que una segunda ronda de entrenamiento no supero a los pesos de la ronda 1b en las puertas de validacion held-out, por lo que la version publicada corresponde a la ronda 1b.

La aportacion tecnica de esta variante NPU es la cadena de conversion: se parte del GGUF Q8_0, se aplica una cuantizacion Q4_0 con `--output-tensor-type Q8_0` y `--token-embedding-type Q8_0`, y el resultado coincide al 99,18% con el BF16 mezclado. El fichero resultante encaja con los kernels HVX `q4_0_tiled` y `q8_0_tiled` de Hexagon HTP v73+. A diferencia de las NPU AMD XDNA 2 (FastFlowLM), que usan ficheros `.q4nx` propietarios limitados a formas densas/Qwen/Llama y no soportan `bailingmoe3`, la NPU Hexagon ejecuta GGUFs estandar Q4_0/Q8_0 directamente, incluyendo este MoE con atencion lineal y MLA. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de contexto largo (hasta 131.072 tokens).
- Razonamiento matematico: la model card reporta 95,5% en 400 preguntas de GSM8K con modo thinking activado.
- Modo thinking con etiquetas think, activable o desactivable; las mediciones de velocidad se realizaron con thinking desactivado.
- Tool calling / function calling, citado como parte del entrenamiento (tool calls) y de las capacidades del modelo.
- Razonamiento multi-paso y uso como agente conversacional (evaluado en tau2-bench como agente de soporte).
- Recuperacion sobre conocimiento estructurado mediante la biblioteca "engram" (evaluado en EngramBench).
- Capacidad multilingue limitada: el unico idioma declarado es el ingles.
- Ejecucion en NPU Qualcomm Hexagon mediante GenieX / `ggml-hexagon`, con binarios HTP firmados por Microsoft para Windows ARM64.

## Casos de uso

- Asistente de soporte al cliente en ingles: el modelo fue evaluado como agente en tau2-bench (recompensa media 0,71 en airline, 0,80 en retail, 0,62 en telecom), por lo que encaja en flujos de atencion multi-turno con politicas y herramientas definidas.
- Razonamiento matematico y resolucion de problemas: con modo thinking alcanza 95,5% en GSM8K, adecuado para tutoria o verificacion de calculos en aplicaciones educativas.
- Consulta sobre documentacion estructurada: el componente engram y EngramBench (86,5% de acierto sobre 503 preguntas con pasajes de la propia tabla) lo hacen util para Q&A sobre tablas y bases de conocimiento internas.
- Agente local con tool calling en portatiles Snapdragon X: al ejecutarse en la NPU Hexagon con 4,71 GB de pesos, permite desplegar un agente de codigo/chat en un equipo de 16 GB de RAM sin GPU dedicada.
- Procesamiento de contexto largo en dispositivo: la ventana de 131.072 tokens permite resumir o analizar documentos extensos localmente, aunque las mediciones de rendimiento se hicieron con 4.096 tokens de contexto.
- Inferencia con presupuesto energetico ajustado: segun la model card, en modo NPU balanced se alcanzan 589M tokens/ano con 30 Wh/dia frente a 158M en CPU (3,74x), lo que lo hace adecuado para asistentes siempre disponibles en movilidad.
- Prototipado de pipelines RAG en ingles: la mezcla 9:1 de entrada/salida usada en las mediciones (2.700 tokens de entrada y 300 de salida por turno) refleja un uso tipico de recuperacion aumentada.

## Benchmarks y rendimiento

Resultados reportados en la model card (protocolo de evaluacion con temperatura 1.0, top_p 0.95, top_k 20, hasta 32K tokens nuevos y ventana completa de 131K):

| Benchmark | Resultado |
|---|---|
| GSM8K (400 preguntas, thinking on) | 95,5% |
| EngramBench (503 preguntas, thinking on) | 86,5% (436/503) |
| tau2-bench airline (recompensa media) | 0,71 |
| tau2-bench retail (recompensa media) | 0,80 |
| tau2-bench telecom (recompensa media) | 0,62 |

Rendimiento de inferencia medido en Snapdragon X (X1-26-100, NPU Hexagon de 45 TOPS, 16 GB LPDDR5x, Windows 11 ARM64), con `Moon-Beam-8B-A1B-Q4_0.gguf`, contexto 4.096, `max_tokens=64`, temperatura 0.0 y thinking desactivado:

| Prompt | Prefill CPU | Prefill NPU | Decode CPU | Decode NPU | TTFT CPU | TTFT NPU | CPU host sin NPU | CPU host con NPU |
|---|---|---|---|---|---|---|---|---|
| Corto (~135 tok) | 255,7 tok/s | 199,7 tok/s | 46,6 tok/s | 27,0 tok/s | 592 ms | 696 ms | 98,9% | 21,5% |
| Medio (~644 tok) | 360,1 tok/s | 321,2 tok/s | 42,4 tok/s | 26,6 tok/s | 1.778 ms | 2.002 ms | 99,6% | 21,5% |
| Largo (~1.796 tok) | 332,4 tok/s | 335,3 tok/s | 36,1 tok/s | 26,5 tok/s | 5.402 ms | 5.353 ms | 99,6% | 21,1% |

La model card tambien reporta tasas de 222,8/56,1 tok/s a 31,81/24,07 W en CPU y 290,2/27,8 tok/s a 10,39/9,36 W en NPU burst, y 276,9/25,1 tok/s a 5,96/6,65 W en NPU balanced. No se han publicado resultados de benchmarks frente a modelos de referencia de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el fichero Q4_0 ocupa 4,71 GB; se necesita ademas memoria para el contexto KV. En el equipo de referencia (16 GB LPDDR5x) funciona con contexto de 4.096 tokens; para contextos cercanos a 131K el consumo de KV crece de forma significativa.
- GPU recomendadas: no se documentan; el fichero esta pensado para CPU y NPU Hexagon. En GPU convencional puede ejecutarse mediante llama.cpp con soporte GGUF, aunque no se aportan cifras.
- NPU objetivo: Qualcomm Hexagon HTP v73+ (Snapdragon X, 45 TOPS en el equipo medido), a traves de `ggml-hexagon` y los binarios firmados de GenieX para Windows ARM64.
- Cabe en hardware de consumo: si, en portatiles Snapdragon X con 16 GB de RAM; no se confirma en otras plataformas.
- Opciones de despliegue: `llama-server` en CPU, `ggml-hexagon` / HTP0 en NPU, y GenieX en Windows on Snapdragon. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: en NPU, decode estable en torno a 26,5-27,0 tok/s y prefill de hasta 335,3 tok/s con prompts largos; en CPU, decode de 36,1-46,6 tok/s y prefill de 255,7-360,1 tok/s. La NPU reduce la carga del CPU host del ~99% al ~21%.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio autor cita la relacion con Ling-3.0-tiny (modelo base del que deriva) y con el GGUF Q8_0 de la misma familia:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Moon-Beam-8B-A1B-NPU (Q4_0) | ~8B totales / ~1B activos | 131.072 | GGUF Q4_0 | MIT | Optimizado para Hexagon NPU |
| Moon-Beam-8B-A1B-GGUF (Q8_0) | ~8B totales / ~1B activos | 131.072 | GGUF Q8_0 | MIT | Mayor precision, mayor tamano |
| Ling-3.0-tiny | no disponible | no disponible | no disponible | no disponible | Base de la que deriva Moon-Beam |

## Limitaciones y advertencias

- Idioma: solo se declara ingles; no hay garantia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: es un modelo de ~1B parametros activos; los resultados en tau2-bench (0,62 en telecom) sugieren margen de error relevante en tareas de agente complejas.
- Contexto: aunque se declaran 131.072 tokens, las mediciones de rendimiento se hicieron con 4.096 tokens; el rendimiento y la calidad en contextos muy largos no estan verificados en la informacion disponible.
- Plataforma: la optimizacion NPU esta ligada a Hexagon HTP v73+ y a binarios firmados de GenieX para Windows ARM64; fuera de ese ecosistema se pierde la ventaja de eficiencia.
- Cuantizacion: Q4_0 introduce perdida de precision respecto a Q8_0/BF16 (99,18% de coincidencia con BF16 mezclado); para tareas sensibles conviene usar el Q8_0.
- Licencia MIT: permite uso comercial, pero el modelo base y los componentes de terceros (Ling-3.0-tiny, GenieX, Unsloth) pueden tener sus propias condiciones que deben revisarse.
- Madurez: 314 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (25 de noviembre de 2026) sin validacion comunitaria amplia.
- La model card incluye afirmaciones de ahorro energetico y economico basadas en supuestos propios del autor (30 Wh/dia, 250 dias laborables, tarifas de 0,17 $/kWh) que no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU
- GGUF base Q8_0: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Notas de modelo y evaluacion: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/blob/main/stats/README.md
- Decision de la ronda 2: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/blob/main/stats/round2_gate_decision.txt
- Repositorio del puente Qualcomm NPU: https://github.com/chadstthomas-svg/unsloth-qualcomm-npu-bridge
- Pull request upstream de Unsloth: https://github.com/unslothai/unsloth/pull/19316
