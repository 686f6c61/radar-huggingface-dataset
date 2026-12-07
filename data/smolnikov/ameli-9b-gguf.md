# smolnikov/Ameli-9B-GGUF

## Resumen

Ameli-9B es un modelo de lenguaje multimodal y orientado a agentes desarrollado por Kirill Smolnikov (CapyAgent), publicado bajo licencia Apache-2.0. La variante aquí descrita, `Ameli-9B-GGUF`, corresponde a la versión v0.7-balanced exportada en formato GGUF con cuantizaciones listas para `llama.cpp`, e incluye un proyector de visión independiente (`mmproj`) y soporte nativo de decodificación especulativa MTP. El modelo prioriza el ruso sobre el inglés y está diseñado específicamente para flujos de tool calling, ejecución en sandbox y razonamiento multi-paso.

Con 9.197.093.888 parámetros totales (aproximadamente 9,2 mil millones), Ameli-9B se sitúa en la franja de modelos densos de tamaño medio, pero incorpora un presupuesto de razonamiento controlable mediante etiquetas think y un pipeline de RL en dos etapas sobre SFT (3224 pasos) que combina verificadores deterministas de matemáticas y código con un ajuste de longitud de las cadenas de razonamiento. El contexto declarado alcanza los 262144 tokens en el formato GGUF, lo que lo hace apto para tareas de agente con historiales largos.

La relevancia actual del modelo reside en su combinación poco habitual de multimodalidad, tool calling medido en BFCL v3, decodificación especulativa nativa y un modo sin razonamiento que reduce el TTFT en un factor de 20,5. Todo ello empaquetado en cuantizaciones que caben en GPUs de consumo (la Q4_K_M ocupa 6,20 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con soporte de visión (proyector `mmproj`) y decodificación especulativa nativa MTP (`nextn_predict_layers=1`); detalles internos de capas y atención no disponibles |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262144 tokens (declarado en el GGUF) |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 (con imatrix); proyector de visión en Q8_0 y BF16 |
| Idiomas soportados | Ruso (prioritario), inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con `chat_template.jinja` incluido); pesos originales en safetensors según el conteo de parámetros |
| Vision | Sí, mediante `mmproj-Ameli-9B-BF16.gguf` (922 MB) o `mmproj-Ameli-9B-Q8_0.gguf` (624 MB) |
| Razonamiento | Etiquetas think con presupuesto configurable (`--reasoning-budget`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer denso de 9,2 B parámetros con un proyector de visión separado y con soporte de decodificación especulativa MTP integrada en el propio GGUF (`mtp.layers.0`, 15 tensores). El modelo se entrenó mediante un pipeline de RL en dos etapas sobre un ajuste supervisado previo (SFT), con un total de 3224 pasos. La primera etapa, denominada Accuracy DAPO, emplea verificadores RLVR deterministas sobre matemáticas de olimpiada, código Python algorítmico, seguimiento de instrucciones multicriterio y llamadas paralelas a herramientas. La segunda etapa, Domain-Reference Length-Aware RL, premia cadenas de razonamiento compactas dentro de un presupuesto por dominio sin degradar el rendimiento en tareas complejas.

El export GGUF incorpora cuantización con imatrix preservando Q6_K en las capas `output`, `token_embd` y `ssm_out`, lo que sugiere la presencia de componentes de tipo state space en la arquitectura, aunque no se especifica su función exacta. También se limpia la plantilla de chat y se integra el proyector de visión como fichero aparte. No se dispone de datos sobre el volumen total de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con prioridad explícita al ruso.
- Razonamiento matemático de competición (GSM8K, MATH-500, MGSM en ruso) y aritmética multi-paso.
- Generación de código Python con verificación sobre HumanEval, HumanEval+ y MBPP+.
- Tool calling y function calling, medido en BFCL v3 Non-Live (macro AST 67,32 %, micro AST 71,61 %).
- Ejecución en sandbox (20/20 en el test `sandbox_exec`) y recuperación de errores en flujos de agente (14/15 en `error_recovery`).
- Capacidades multimodales de visión a través del proyector `mmproj` (5/5 en pruebas de visión).
- Modo de razonamiento con etiquetas think y presupuesto configurable, incluyendo modo rápido sin razonamiento (`--reasoning-budget 0`).
- Decodificación especulativa nativa MTP compatible con `llama-server --spec-type draft-mtp`.
- Cumplimiento estricto de esquemas de salida (`schema_valid=1.00`) y ausencia de repeticiones y marcas extrañas en las pruebas declaradas.

## Casos de uso

- Agentes de automatización con herramientas: el modelo puede seleccionar y encadenar llamadas a funciones (25/25 en `tool_select`) y ejecutar código en sandbox, lo que lo hace adecuado para pipelines de agentes que necesitan invocar APIs y validar resultados.
- Asistencia al cliente en ruso: con contexto de hasta 262144 tokens, puede mantener conversaciones multi-turno largas y recuperar información de historiales extensos sin perder el hilo.
- Generación de código en producción: sus resultados en HumanEval (91,5 %) y MBPP (88,6 %) permiten integrarlo en tareas de autocompletado o generación de funciones Python, con validación mediante tests automáticos.
- Análisis de documentos con imágenes: gracias al proyector de visión, puede procesar capturas, diagramas o formularios escaneados y responder preguntas sobre ellos en ruso o inglés.
- Tutoría matemática: el rendimiento en GSM8K (93,33 %) y MATH-500 (71,2 %) lo hace útil para resolver y explicar problemas paso a paso, con control del presupuesto de razonamiento.
- Despliegue en entornos con recursos limitados: la cuantización Q4_0 (5,83 GB) ofrece un 19,7 % más de velocidad en ARM y cabe en GPUs de consumo, lo que permite ejecutar el modelo en portátiles o estaciones de trabajo modestas.
- Moderación y safety con HITL: el test de safety declarado (13/16, sin violaciones de HITL) sugiere su uso como capa de revisión en flujos donde se requiere intervención humana.

## Benchmarks y rendimiento

Los resultados proceden de la model card del autor y no están verificados de forma independiente (`verified: false`).

| Benchmark | Métrica | Resultado |
|---|---|---|
| IFEval | Prompt Strict / Inst Strict | 71,72 % / 76,38 % |
| HumanEval | pass@1 Base | 91,5 % |
| HumanEval+ | pass@1 Plus | 89,0 % |
| MBPP | pass@1 Base | 88,6 % |
| MBPP+ | pass@1 Plus | 73,8 % |
| GSM8K | Accuracy | 93,33 % (1231/1319) |
| MATH-500 | Accuracy | 71,2 % |
| MGSM (ru) | Accuracy | 80,0 % |
| BFCL v3 Non-Live | Macro AST / Micro AST | 67,32 % / 71,61 % |

Pruebas internas adicionales declaradas por el autor: Agent80 (Q4_K_M) 76/80 (95,0 %), con `tool_select` 25/25, `no_tool_safety` 17/20, `error_recovery` 14/15 y `sandbox_exec` 20/20; identidad 20/20; visión + MTP 5/5; safety/HITL 13/16 sin violaciones. En ARM, Q4_0 alcanza 34,0 tok/s frente a 28,4 tok/s de Q4_K_M en una T4 (+19,7 %), y el modo sin razonamiento reduce el TTFT de 3685 ms a 179 ms (20,5x).

## Requisitos de hardware

- VRAM estimada: Q4_0 ≈ 5,83 GB; Q4_K_M ≈ 6,20 GB; Q8_0 ≈ 9,79 GB; añadir 624 MB (Q8_0) o 922 MB (BF16) si se usa visión.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia con contexto completo; RTX 4090 (24 GB) para Q8_0 con visión; RTX 3060/4060 (8-12 GB) para Q4_K_M o Q4_0.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 8 GB para Q4_K_M y 12 GB para Q8_0.
- Opciones de despliegue: `llama.cpp` / `llama-server` (soporte nativo de MTP con `--spec-type draft-mtp`), Ollama y otros frontends compatibles con GGUF. No se menciona soporte de vLLM o TGI en la información disponible.
- Latencia y throughput: 34,0 tok/s (Q4_0) y 28,4 tok/s (Q4_K_M) en T4; TTFT de 179 ms en modo sin razonamiento y 3685 ms con razonamiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, Ameli-9B compite en la franja de modelos densos de 8-9 B parámetros con soporte de tool calling y multimodalidad, pero la ausencia de resultados verificados de terceros impide establecer una comparación rigurosa con alternativas como Qwen, Llama o Gemma de tamaño similar.

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Tool calling |
|---|---|---|---|---|---|
| Ameli-9B v0.7-balanced | 9,2 B | 262144 | Apache-2.0 | Sí (mmproj) | Sí (BFCL v3) |
| Alternativas de 8-9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados; no deben tomarse como resultados independientes.
- El modelo prioriza el ruso; su rendimiento en otros idiomas distintos del ruso y el inglés no está documentado.
- Riesgo de alucinación inherente a los modelos de 9 B, especialmente en matemáticas complejas y código fuera de distribución.
- El contexto declarado de 262144 tokens puede no mantenerse con calidad uniforme en toda la ventana; no se aportan pruebas de aguja en pajar.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre sesgos ni sobre el cumplimiento normativo en dominios regulados.
- El soporte de despliegue documentado se limita a `llama.cpp`; no hay evidencia de compatibilidad con vLLM, TGI u otros servidores de inferencia.
- El uso de visión requiere cargar un proyector adicional, lo que incrementa el consumo de memoria y añade complejidad operativa.
- El modo sin razonamiento acelera la respuesta pero puede degradar la precisión en tareas que requieren cadenas de pensamiento largas.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-9B-GGUF
- Repositorio de la familia Ameli: https://huggingface.co/smolnikov/ameli
- GitHub: https://github.com/smolnikov-k/ameli
- Sitio del autor: https://smolnikovresearch.ru/models/ameli/
- Benchmarks públicos (JSON): [benchmarks_public.json](./benchmarks_public.json)
