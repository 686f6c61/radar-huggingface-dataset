# yuhuanstudio/Yunmo-Next-1B-Instruct

## Resumen

Yunmo-Next-1B-Instruct es un modelo de lenguaje de 1.008 millones de parametros (1.008B) desarrollado por YuhuanStudio, resultado del ajuste fino por instrucciones del modelo base Yunmo-Next-1B-Base. Se trata de un modelo experimental de investigacion orientado al chino tradicional, entrenado desde cero sobre 19.76B de tokens y con una arquitectura hibrida que combina atencion GQA con atencion lineal KDA (Kimi Delta Attention), ademas de Attention Residuals de bajo rango. El ajuste fino por instrucciones se realizo sobre 1.757B de tokens empaquetados con una ventana de contexto de 16K tokens.

El modelo implementa un protocolo de chat con un canal de razonamiento opcional, cuatro niveles de esfuerzo de razonamiento y soporte para llamadas a herramientas (tool calls). Su relevancia radica en que explora una arquitectura hibrida de atencion lineal en un tamano muy reducido, ejecutable en una sola GPU de consumo (RTX 4070 Ti de 12 GB), lo que lo convierte en un banco de pruebas accesible para investigacion sobre arquitecturas eficientes.

Es importante senalar que el propio autor lo describe explicitamente como un checkpoint de investigacion y no como un asistente capaz: el modelo base vio aproximadamente 1/1.400 de los tokens de preentrenamiento de modelos comparables como LFM2.5-1.2B, y los resultados en tareas de conocimiento estan cerca del nivel de azar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 60 capas con celdas `GQA -> KDA -> KDA -> KDA`, Attention Residuals de bajo rango, atencion lineal Kimi Delta Attention |
| Parametros totales | 1.008.058.231 (1.008B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (entrenado a 16K) |
| Tipos de cuantizacion | BF16 (pesos de entrenamiento exactos), FP32 (upcast exacto); versiones cuantizadas adicionales listadas en el repo (formato MLX para Mac) |
| Idiomas soportados | Chino (zh, con enfasis en chino tradicional) e ingles (en) |
| Licencia | Apache-2.0 (pesos, tokenizador y codigo de inferencia; los datos de entrenamiento no se redistribuyen) |
| Formato de pesos | safetensors (`model.safetensors` en BF16, `model.fp32.safetensors` en FP32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 60 capas que alterna celdas de atencion: una celda de Grouped Query Attention (GQA) seguida de tres celdas de Kimi Delta Attention (KDA), un mecanismo de atencion lineal. Ademas incorpora Attention Residuals de bajo rango, una innovacion que reduce el coste de las conexiones residuales. Esta combinacion busca reducir el coste computacional y de memoria de la atencion estandar manteniendo capacidad expresiva, algo especialmente relevante en modelos pequenos que deben ejecutarse en hardware limitado.

El preentrenamiento del modelo base se realizo desde cero sobre 19.761B de tokens. El ajuste fino por instrucciones consistio en una epoca con 26.802 actualizaciones de 65.536 tokens cada una (1.757B de tokens empaquetados en total), con 815.984.577 tokens objetivo supervisados, a partir de 1.861.379 conversaciones procedentes de 35 fuentes (34 datasets publicos y un pequeno conjunto de ejemplos de identidad). Entre los datasets utilizados figuran AM-Thinking-v1-Distilled, UltraData-SFT-2605, tulu-3-sft-mixture, smoltalk, Toucan-1.5M, Nemotron-SFT-Competitive-Programming-v2 y varios conjuntos de destilacion de DeepSeek-R1 y Qwen3, ademas de datos en chino tradicional (tw-instruct-500k, tw-reasoning-instruct-50k). El entrenamiento se realizo en BF16 en una unica RTX 4070 Ti de 12 GB durante aproximadamente 5,3 dias. El ajuste fino ensena un protocolo de chat con canal de razonamiento opcional, cuatro niveles de esfuerzo de razonamiento y llamadas a herramientas.

## Capacidades

- Generacion de texto conversacional en chino tradicional e ingles, con protocolo de chat definido mediante plantilla.
- Canal de razonamiento opcional con cuatro niveles de esfuerzo de razonamiento configurables.
- Llamadas a herramientas (tool calls) integradas en el protocolo de chat.
- Decodificacion restringida por gramatica (grammar-constrained decoding) en el runtime empaquetado.
- Generacion por lotes de tamano 1 en el bucle de continuacion de `generate` (greedy o temperatura/top-p) con decodificacion mediante CUDA graphs.
- Soporte de calculo de perplejidad y log-likelihood mediante `forward` con logits y loss para lotes con padding a la derecha.
- Capacidades de codigo y matematicas presentes en el entrenamiento (datasets de programacion competitiva y destilados de razonamiento), aunque con rendimiento bajo segun los benchmarks.
- Capacidad multilingue limitada a chino (con enfasis en tradicional) e ingles.

## Casos de uso

- Investigacion sobre arquitecturas hibridas de atencion lineal: el modelo sirve como banco de pruebas reproducible de la combinacion GQA + KDA + Attention Residuals de bajo rango, con codigo de entrenamiento y runtime publicados, para estudiar el comportamiento de la atencion lineal en modelos de ~1B.
- Experimentacion con protocolos de razonamiento y esfuerzo variable: los cuatro niveles de esfuerzo de razonamiento permiten estudiar el compromiso entre longitud de cadena de pensamiento y calidad de respuesta en un modelo pequeno.
- Pruebas de decodificacion restringida por gramatica: el runtime empaquetado implementa grammar-constrained decoding, util para investigar la aplicacion de gramaticas a la salida de un modelo conversacional.
- Desarrollo y depuracion de pipelines de tool calling en entornos de investigacion: el soporte de llamadas a herramientas permite validar integraciones de agentes en un modelo ligero antes de escalar a modelos mayores.
- Evaluacion de ajuste fino en chino tradicional: el modelo esta orientado al chino tradicional y entrenado con datasets especificos de Taiwan (tw-instruct-500k, tw-reasoning-instruct-50k), lo que lo hace adecuado para estudiar el comportamiento de modelos pequenos en esa variante linguistica.
- Docencia y formacion en ajuste fino de LLM: el hecho de que el ajuste fino completo se ejecutara en una RTX 4070 Ti de 12 GB en 5,3 dias, con codigo y reportes publicados, lo convierte en un caso practico accesible para aprender el flujo completo de preentrenamiento, SFT y evaluacion.
- Inferencia en hardware de consumo para prototipos: al caber en una GPU de 12 GB en BF16 (y en FP32 con unos 4 GB solo para los pesos), permite prototipar aplicaciones conversacionales en local, siempre que no se requiera calidad de asistente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (sin verificacion independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | prompt_level_strict_acc | 44,7 |
| GSM8K (chat, greedy) | acc | 13,9 |
| HumanEval | pass@1 | 15,9 |
| MMLU (chat, subconjunto de 1.140 items) | acc | 29,0 |
| TMMLU+ (chat, subconjunto de 990 items) | acc | 23,0 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El autor advierte que el modelo esta cerca del nivel de azar en preguntas de conocimiento de opcion multiple y que el ajuste fino enseno el formato de respuesta y razonamiento mucho mejor que su contenido.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP32 ocupan aproximadamente 4 GB; en BF16, unos 2 GB. Con overhead de runtime y contexto de 16K, se estima un uso de entre 4 y 8 GB segun precision y longitud de secuencia (estimacion propia a partir del tamano de parametros).
- GPU recomendadas: el entrenamiento se realizo en una RTX 4070 Ti de 12 GB; la inferencia requiere una GPU NVIDIA con soporte de Triton para los kernels KDA (por ejemplo, RTX 4070 Ti, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas NVIDIA con al menos 12 GB de VRAM; no hay ruta de CPU ni de Apple Silicon en PyTorch (para Mac existen versiones MLX listadas en el repo).
- Opciones de despliegue: `transformers` (probado con la version 5.14.1 y flash-linear-attention 0.5.2, con `trust_remote_code=True`), runtime CLI empaquetado con el repo (implementa el protocolo de chat, canal de razonamiento y decodificacion restringida por gramatica) y versiones MLX para Mac. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Yunmo-Next-1B-Instruct | 1,008B | 16.384 tokens | Hibrida GQA + KDA (atencion lineal) | Apache-2.0 | Checkpoint de investigacion; 19,76B tokens de preentrenamiento; MMLU 29,0, GSM8K 13,9, HumanEval 15,9, IFEval 44,7 |
| LFM2.5-1.2B | ~1,2B | no disponible | no disponible | no disponible | Unico modelo comparable que declara su presupuesto de tokens segun el autor; Yunmo-Next-1B vio aproximadamente 1/1.400 de sus tokens de preentrenamiento |
| Otros modelos de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo citado por el autor como referencia de presupuesto de entrenamiento; no se han proporcionado resultados de benchmarks de los modelos alternativos.

## Limitaciones y advertencias

- Checkpoint de investigacion, no un asistente capaz: el propio autor lo advierte explicitamente. El modelo base vio aproximadamente 1/1.400 de los tokens de preentrenamiento de LFM2.5-1.2B.
- Rendimiento en conocimiento cerca del azar: MMLU 29,0 y TMMLU+ 23,0 en subconjuntos de opcion multiple; el ajuste fino enseno el formato de respuesta y razonamiento mucho mejor que su contenido.
- Capacidades de codigo y matematicas muy limitadas: HumanEval pass@1 de 15,9 y GSM8K acc de 13,9.
- Riesgo de alucinacion elevado: al estar cerca del azar en conocimiento factual, es esperable que genere contenido incorrecto con formato convincente.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento con datasets de destilacion y datos en chino tradicional puede introducir sesgos propios de esas fuentes.
- Limitaciones de idioma: solo chino (con enfasis en tradicional) e ingles; no hay soporte declarado para otras lenguas.
- Restricciones de licencia: pesos, tokenizador y codigo de inferencia bajo Apache-2.0, lo que permite uso comercial; sin embargo, los datos de entrenamiento no se redistribuyen, por lo que no se pueden reproducir exactamente los datos de SFT.
- Dependencia de hardware: la inferencia en PyTorch requiere GPU NVIDIA con Triton (kernels KDA); no hay ruta de CPU ni Apple Silicon en PyTorch (solo versiones MLX para Mac).
- `generate` en `transformers` no aplica la gramatica del protocolo; para decodificacion restringida por gramatica hay que usar el runtime empaquetado.
- Contexto limitado a 16.384 tokens, insuficiente para tareas de contexto largo.
- Resultados de benchmarks no verificados de forma independiente (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuhuanstudio/Yunmo-Next-1B-Instruct
- Modelo base: https://huggingface.co/yuhuanstudio/Yunmo-Next-1B-Base
- Informe tecnico (PDF): https://github.com/YuhuanStudio/Yunmo-Next-1B/blob/main/paper/yunmo-next-1b.pdf
- Repositorio de reportes: https://github.com/YuhuanStudio/Yunmo-Next-1B
- Reporte de ajuste fino por instrucciones: https://github.com/YuhuanStudio/Yunmo-Next-1B/blob/main/reports/instruct.md
- Codigo de entrenamiento: https://github.com/YuhuanStudio/Yunmo-Next
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
