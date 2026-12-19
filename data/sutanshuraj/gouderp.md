# SutanshuRaj/GoudERP

## Resumen

GoudERP-8B es un modelo de lenguaje de 8.190.735.360 parámetros derivado de Qwen/Qwen3-8B mediante preentrenamiento adaptado al dominio (domain-adaptive pre-training), dos fases de ajuste fino supervisado (SFT) y una fusión final TIES contra el modelo base. Lo desarrolla el usuario SutanshuRaj y está orientado a Enterprise Resource Planning (ERP), HCM, SCM y a los ecosistemas Oracle, Workday, SAP y Salesforce.

El problema que aborda es la falta de modelos abiertos especializados en procesos empresariales complejos (reglas contables, configuración de módulos, flujos de aprobación, integraciones entre sistemas). Según la model card, obtiene una precisión de 87,1 en un benchmark ERP propio, por delante de modelos abiertos de hasta 50 veces más parámetros, manteniendo a la vez las capacidades generales del Qwen3-8B original en GSM8K, AIME 2024, MMLU-Pro y BFCL.

Es relevante porque demuestra que un ajuste de dominio bien construido sobre un modelo de 8B puede competir con modelos MoE de 30B a 397B en tareas verticales, con la ventaja de caber en una sola GPU en bfloat16 y de disponer de cuantizaciones GGUF comunitarias para ejecución en CPU o portátil. La ventana de contexto operativa es de 40.960 tokens según el ejemplo de despliegue con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (valor usado en el ejemplo de `vllm serve`; la model card no detalla el máximo nativo) |
| Tipos de cuantizacion | bfloat16 nativo; GGUF comunitario Q2_K (3,3 GB), Q4_K_S / Q4_K_M (4,8-5,0 GB), Q8_0 (8,7 GB), F16 (16,4 GB) |
| Idiomas soportados | Ingles (declarado en la model card y en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB); GGUF en el repo comunitario mradermacher/GoudERP-GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B, un transformer denso de 8B parámetros, sin cambios estructurales. El entrenamiento se organiza en cuatro etapas según la model card: preentrenamiento adaptado al dominio con texto ERP (documentación, referencias de API, esquemas y web filtrada) mezclado con texto general; SFT fase 1 con conversaciones ERP (un turno, opción múltiple y multiturno) mezcladas con datos generales de instrucción; SFT fase 2 con razonamiento ERP, reglas de negocio, tool calling y datos generales de razonamiento; y finalmente una fusión TIES por tensor de pesos.

La fusión TIES descrita es: `theta_final = theta_SFT + 0.7 * trim_0.3(theta_base - theta_SFT)`. Es decir, para cada tensor se selecciona el 30% de entradas que el ajuste fino movió más y se devuelven un 70% hacia los valores de Qwen3-8B. El objetivo declarado es recuperar capacidades generales perdidas durante el ajuste (la tabla de evaluación muestra que tras el SFT puro GSM8K cae de 95,1 a 72,3 y MMLU-Pro de 73,1 a 46,5, y la fusión restaura ambos). Los datos se generaron a partir de una taxonomía ERP: consultas y preguntas redactadas por un LLM, páginas web recuperadas y puntuadas por relevancia, y respuestas fundamentadas en las páginas retenidas. El modelo conserva el modo de razonamiento de Qwen3, con etiquetas think antes de la respuesta.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con bloque de razonamiento previo a la respuesta.
- Especialización en dominios ERP, HCM, SCM y en los productos Oracle, Workday, SAP y Salesforce.
- Tool calling y function calling, evaluado en BFCL v4 (17 categorías estándar).
- Razonamiento multiturno y tareas agénticas, evaluado en tau2-bench en los dominios airline, retail y telecom.
- Capacidades matemáticas y de razonamiento general conservadas respecto al base: GSM8K, MATH-500, AIME 2024 y AIME 2025.
- Capacidades multilingües limitadas al inglés según la model card.
- Seguimiento de instrucciones (IFEval) y opción múltiple (MMLU-Pro).
- Plantilla de chat estándar de Qwen3 y compatibilidad con el parser de razonamiento `qwen3` en vLLM.

## Casos de uso

- Asistencia a administradores de ERP: responder preguntas sobre configuración de módulos, reglas de contabilidad intercompañía o flujos de aprobación, con la ventaja de que el modelo ha visto documentación y referencias de API de Oracle, SAP, Workday y Salesforce durante el preentrenamiento adaptado.
- Integración en un asistente conversacional de soporte interno: con 40.960 tokens de contexto puede mantener conversaciones multiturno largas sobre un caso de negocio concreto y recuperar detalles mencionados varios turnos atrás.
- Automatización de flujos con tool calling: conectar el modelo a APIs de ERP mediante function calling para consultar pedidos, crear asientos o lanzar aprobaciones, aprovechando que el rendimiento en BFCL es casi idéntico al de Qwen3-8B (58,5 frente a 58,7 en el overall restringido).
- Generación de documentación y guías de configuración: redactar procedimientos paso a paso sobre módulos ERP a partir de esquemas y referencias, tarea donde la perplejidad sobre texto ERP retenido baja de 5,61 (base) a 3,86.
- Agente de atención al cliente en telecomunicaciones, retail o aerolíneas: los resultados de tau2-bench (0,427 en airline, 0,307 en retail, 0,211 en telecom) lo hacen utilizable como base para agentes de gestión de incidencias, siempre que se acepte que los Nemotron de 30B-A3B están por delante en esas tareas.
- Clasificación y resolución de preguntas de opción múltiple sobre procesos empresariales: el benchmark propio incluye preguntas de opción múltiple, útil para formación interna o certificaciones.
- Despliegue en portátil o host sin GPU: mediante las cuantizaciones GGUF Q4_K_S / Q4_K_M (4,8-5,0 GB) en llama.cpp, LM Studio u Ollama, para prototipos o demos de bajo coste.

## Benchmarks y rendimiento

Benchmark ERP propio (2.614 turnos, 1.832 conversaciones, juez gpt-oss-120b sin nombres de modelo y sin razonamiento, intervalos de confianza por bootstrap pareado con 4.000 remuestreos):

| Modelo | Params | Overall | Accuracy |
|---|---|---|---|
| GoudERP-8B | 8B | 87,7 | 87,1 |
| Nemotron-Cascade-2-30B-A3B | 30B (3B activos) | 87,6 | 85,3 |
| Nemotron-3-Nano-30B-A3B | 30B (3B activos) | 87,1 | 86,2 |
| Qwen3-235B-A22B | 235B (22B activos) | 87,0 | 86,5 |
| Qwen3-32B | 32B | 86,9 | 86,5 |
| Sarvam-105B | 105B | 86,1 | 86,1 |
| Qwen3.5-397B-A17B | 397B (17B activos) | 85,8 | 86,2 |
| Qwen3-8B (base) | 8B | 85,1 | 85,2 |
| Gemma-4-26B-A4B-it | 26B (4B activos) | 84,3 | 85,6 |

Según la model card, GoudERP tiene la mayor precisión de todos los modelos comparados (p <= 0,016) y el mayor overall, empatado estadísticamente con Nemotron-Cascade-2-30B-A3B (p = 0,51) y por delante del resto (p < 0,001).

Capacidades generales:

| Benchmark | Qwen3-8B (base) | Tras fine-tuning | GoudERP-8B |
|---|---|---|---|
| GSM8K | 95,1 | 72,3 | 95,2 |
| MATH-500 | 95,8 | 63,0 | 95,0 |
| AIME 2024 | 74,8 | 52,2 | 74,9 |
| AIME 2025 | 64,8 | 32,3 | 62,8 |
| MMLU-Pro | 73,1 | 46,5 | 75,4 |
| IFEval | 84,1 | 52,1 | 79,5 |

AIME promediado sobre 64 muestras por problema; IFEval como precisión estricta a nivel de prompt. Muestreo: temperature 0,6, top-p 0,95, top-k 20.

BFCL v4 restringido a 17 categorías estándar (el overall no es comparable con la tabla pública del leaderboard):

| Modelo | Overall | Non-live | Live | Multi-turn | Hallucination |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B | 72,5 | 85,0 | 82,1 | 60,8 | 86,0 |
| Nemotron-3-Nano-30B-A3B | 66,1 | 82,4 | 80,5 | 50,1 | 83,0 |
| Gemma-4-26B-A4B-it | 61,6 | 75,5 | 80,8 | 44,4 | 79,9 |
| Qwen3-8B (base) | 58,7 | 84,1 | 80,9 | 35,8 | 79,7 |
| GoudERP-8B | 58,5 | 83,9 | 80,3 | 35,3 | 81,2 |
| Nemotron-Cascade-2-30B-A3B | 54,2 | 40,4 | 77,3 | 46,4 | 68,2 |

tau2-bench (pass^1, 3 ensayos, gpt-oss-120b como simulador de usuario, no comparable con leaderboard): GoudERP obtiene airline 0,427, retail 0,307, telecom 0,211, frente a 0,273 / 0,342 / 0,170 de Qwen3-8B. Los dos Nemotron de 30B-A3B están por delante en estas tareas.

Perplejidad:

| Modelo | Texto ERP retenido | Oracle University | WikiText-2 |
|---|---|---|---|
| Qwen3-8B (base) | 5,61 | 7,38 | 8,36 |
| Tras preentrenamiento continuado | 4,93 | 5,84 | 6,62 |
| Tras fine-tuning | 3,27 | 6,33 | 11,18 |
| GoudERP-8B | 3,86 | 6,40 | 8,50 |

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 16,4 GB de pesos, más overhead de activaciones y KV cache; se recomienda GPU con 24 GB o más para contexto largo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 con contexto ajustado, y en GPUs de 8-12 GB usando GGUF Q4_K_S / Q4_K_M (4,8-5,0 GB) o Q2_K (3,3 GB).
- Opciones de despliegue: vLLM (`vllm serve SutanshuRaj/GoudERP --reasoning-parser qwen3 --max-model-len 40960`), Transformers con `device_map="auto"`, llama.cpp, LM Studio y Ollama mediante GGUF comunitario; también text-generation-inference según los tags del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | ERP (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoudERP-8B | 8B denso | 40.960 (configurado) | 87,1 | Apache 2.0 | Hugging Face + GGUF comunitario |
| Qwen3-8B (base) | 8B denso | no disponible en la ficha | 85,2 | Apache 2.0 | Hugging Face |
| Nemotron-3-Nano-30B-A3B | 30B (3B activos) | no disponible en la ficha | 86,2 | no disponible | Hugging Face |
| Qwen3-32B | 32B denso | no disponible en la ficha | 86,5 | Apache 2.0 | Hugging Face |

GoudERP-8B mejora al base en +1,9 puntos de accuracy ERP y +2,3 en MMLU-Pro, a cambio de una ligera caída en IFEval (79,5 frente a 84,1) y AIME 2025 (62,8 frente a 64,8). Frente a Nemotron-3-Nano-30B-A3B, GoudERP es más preciso en ERP pero queda por detrás en BFCL overall (58,5 frente a 66,1) y en tau2-bench.

## Limitaciones y advertencias

- El bloque de razonamiento puede no cerrarse: en el 1,7% de las respuestas del benchmark el modelo termina sin emitir la etiqueta de cierre, dejando la respuesta dentro del bloque sin cerrar. Un cliente que oculte razonamiento no cerrado mostrará al usuario una respuesta vacía; la model card recomienda cerrar el bloque al final de la generación en lugar de descartarlo.
- Idioma: solo inglés declarado; no hay soporte multilingüe verificado.
- Riesgo de alucinación en detalles de producto ERP: el modelo puede inventar nombres de parámetros, transacciones o rutas de menú; en BFCL la categoría Hallucination puntúa 81,2, ligeramente por encima del base (79,7) pero por debajo de Qwen3.5-397B-A17B (86,0).
- Rendimiento en tareas agénticas multiturno limitado: BFCL multi-turn 35,3 y tau2-bench telecom 0,211, por detrás de modelos MoE de 30B.
- El benchmark ERP es propio del autor, con juez gpt-oss-120b y sin comparabilidad directa con leaderboards públicos; los resultados deben interpretarse con cautela.
- El overall de BFCL está restringido a 17 categorías y no es comparable con el leaderboard público.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones heredadas de Qwen3-8B.
- El modelo tiene 18 descargas y 1 like en el Hub: es un artefacto reciente con poca validación comunitaria independiente.
- El contexto máximo nativo no está documentado en la model card; el valor de 40.960 procede del ejemplo de despliegue y debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SutanshuRaj/GoudERP
- Cuantizaciones GGUF comunitarias: https://huggingface.co/mradermacher/GoudERP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
