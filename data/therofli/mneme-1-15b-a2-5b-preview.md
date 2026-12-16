# TheRofli/mneme-1-15B-A2.5B-preview

## Resumen

mneme-1 Preview es un ajuste fino (fine-tune) del modelo open source MiniCPM5-15B-A2.5B de OpenBMB, desarrollado por el usuario TheRofli y publicado en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, disenado con un enfoque "local-first": prioriza su ejecucion en hardware de consumo o servidores modestos manteniendo capacidades de nivel frontier en generacion de codigo, tool calling y salida estructurada.

El modelo aborda un problema concreto: los agentes locales necesitan modelos que combinen razonamiento, llamadas a funciones fiables y respuestas estructuradas sin requerir GPUs de datacenter. mneme-1 se entrena con tecnicas de reinforcement learning (GSPO) y datos de alta calidad (Toucan, Nemotron, Codeforces, LeetCode, OpenR1-Math), y anade una capacidad singular llamada "mneme-relay": el modelo puede preparar un handoff o traspaso de contexto para que un modelo de mayor tamano continue la tarea.

Es relevante ahora porque demuestra que un MoE de 15B con 2.5B activos puede alcanzar resultados competitivos en benchmarks exigentes (MMLU-Pro 78.5%, BFCL v3 85.8%, LiveCodeBench v6 56.6%) con licencia Apache 2.0, lo que facilita su adopcion comercial y su despliegue en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en MiniCPM5-15B-A2.5B |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks se evaluan a 16K y 4K, pero no se declara el maximo oficial) |
| Tipos de cuantizacion | No disponible (se publican pesos en safetensors; el autor no detalla cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

mneme-1 se construye como un fine-tune del modelo base openbmb/MiniCPM5-15B-A2.5B, que emplea una arquitectura Mixture-of-Experts con 15B parametros totales y 2.5B activos. Al ser un fine-tune, hereda la estructura del transformer MoE del modelo base, con enrutamiento disperso que activa solo una fraccion de los expertos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso de 15B.

El entrenamiento combina varias fuentes de datos orientadas a agentes, codigo, matematicas e instrucciones: Agent-Ark/Toucan-1.5M, nvidia/Nemotron-SFT-Agentic-v2, nvidia/Nemotron-SFT-SWE-v2, open-r1/codeforces, newfacade/LeetCodeDataset, allenai/IF_multi_constraints_upto5, nvidia/Nemotron-Instruction-Following-Chat-v1, open-r1/OpenR1-Math-220k y nvidia/Nemotron-Science-v1. El autor indica el uso de reinforcement learning con GSPO (Group Sequence Policy Optimization) como tecnica de optimizacion destacada. Ademas, el modelo incorpora una funcionalidad propia denominada "mneme-relay" que permite preparar un handoff estructurado para que un modelo mayor continue la tarea, algo poco comun en modelos de este tamano.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Razonamiento y resolucion de problemas matematicos (AIME 2025+2026 Avg@8 de 67.1%).
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench v6 Pass@1 de 56.6%).
- Tool calling y function calling estructurado (BFCL v3 core macro accuracy de 85.8%).
- Salida estructurada (structured output) apta para pipelines que requieren JSON u otros formatos estrictos.
- Seguimiento de instrucciones complejas con multiples restricciones (IFBench prompt strict 56.3%; Multi-IF mean prompt strict 78.9%).
- Capacidades de agente y razonamiento multi-paso, con soporte para preparar handoffs ("mneme-relay") hacia modelos mayores.
- Modo de razonamiento con etiquetas think (el autor menciona reinforcement learning y reasoning; la model card no detalla el formato, pero el tag reasoning esta presente).
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, tickets, CRM) gracias a su BFCL v3 de 85.8% y su soporte de function calling estructurado.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD o asistentes de IDE para autocompletar, revisar y corregir codigo, con un Pass@1 de 56.6% en LiveCodeBench v6, adecuado para tareas de codigo asistido.
- Agentes autonomos locales: al ser un modelo local-first con 2.5B activos, es viable ejecutarlo en una estacion de trabajo para agentes que orquestan herramientas (busqueda, ejecucion de comandos, APIs) sin depender de la nube.
- Razonamiento matematico y tutoring: su Avg@8 de 67.1% en AIME 2025+2026 lo hace util para explicar problemas matematicos paso a paso en aplicaciones educativas o de analisis tecnico.
- Extraccion de datos estructurados: su capacidad de structured output permite convertir texto no estructurado (correos, informes, logs) en JSON validado para alimentar bases de datos o pipelines ETL.
- Orquestacion con handoff a modelos mayores: mediante "mneme-relay", el modelo puede atender la fase inicial de una tarea (recoleccion de contexto, descomposicion) y preparar un traspaso limpio a un modelo de mayor tamano cuando la tarea excede su capacidad.
- Seguimiento de instrucciones con restricciones multiples: util en generacion de contenido con reglas estrictas (formatos, longitudes, prohibiciones) gracias a sus resultados en IFBench y Multi-IF.
- Evaluacion y prototipado de agentes: al tener licencia Apache 2.0 y pesos abiertos, sirve como banco de pruebas para investigar tecnicas de RL y agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (BF16, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| LiveCodeBench v6 (test6, 16K) | Pass@1 (%) | 56.6 |
| AIME 2025 + 2026 (16K) | Avg@8 (%) | 67.1 |
| BFCL v3 core (11 categorias single-turn, 4K) | Macro accuracy (%) | 85.8 |
| IFBench (16K) | Prompt strict (%) | 56.3 |
| MMLU-Pro (1.008 preguntas, 16K) | Exact match (%) | 78.5 |
| Multi-IF (300 dialogos en ingles, 8K por turno) | Mean prompt strict (%) | 78.9 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la model card; los datos anteriores son los unicos declarados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30 GB para los pesos completos (el repo ocupa 30.0 GB), por lo que se necesita una GPU con 32 GB o mas (A100 40GB, H100, RTX A6000) para BF16 sin cuantizar.
- En cuantizacion de 8 bits: ~15-16 GB de VRAM, viable en RTX 4090 (24 GB) o RTX 3090.
- En cuantizacion de 4 bits: ~8-9 GB de VRAM, viable en GPUs consumer como RTX 4070, RTX 3080 o incluso RTX 3060 de 12 GB.
- Al ser un MoE con 2.5B parametros activos, el throughput en inferencia es mas cercano al de un modelo de 2.5B que al de uno denso de 15B, aunque la memoria necesaria sigue dependiendo del total de pesos.
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad con el ecosistema MiniCPM5 es esperable soporte en vLLM, llama.cpp y Ollama, aunque el autor no lo detalla explicitamente en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mneme-1 Preview | 15B | ~2.5B | No disponible | Apache 2.0 | Hugging Face (abierto) |
| MiniCPM5-15B-A2.5B (base) | 15B | ~2.5B | No disponible | No disponible en la informacion | Hugging Face (abierto) |
| Alternativas de tamano similar (p. ej. Qwen MoE 14B-30B, DeepSeek MoE pequenos) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. El unico punto de referencia directo es su modelo base MiniCPM5-15B-A2.5B, del que hereda arquitectura y parametros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al entrenarse principalmente con datos en ingles y de codigo/matematicas, es esperable un sesgo hacia dominios tecnicos y anglosajones.
- Riesgo de alucinacion: como cualquier LLM, puede generar contenido plausible pero incorrecto, especialmente en dominios fuera de codigo, matematicas y agentes.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para ingles (en); no se garantiza un buen rendimiento en castellano u otros idiomas. La longitud maxima de contexto no esta declarada oficialmente (los benchmarks usan 16K y 4K).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y distribucion, con obligacion de incluir aviso de licencia y atribucion. Verificar el cumplimiento de la licencia del modelo base MiniCPM5-15B-A2.5B, que puede tener condiciones adicionales.
- Caveats para produccion: es una version "preview" (preliminar), con solo 94 descargas y 3 likes en el momento de la consulta; los benchmarks son declarados por el autor y no han sido verificados de forma independiente. No se recomienda su uso en produccion critica sin una evaluacion propia.
- El modelo esta especializado en agentes, codigo y salida estructurada; para tareas genericas de conocimiento o conversacion abierta puede no ser la mejor opcion frente a modelos generalistas del mismo tamano.

## Enlaces

- Hugging Face: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Informe tecnico: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview/blob/main/docs/TECHNICAL_REPORT.md
- Benchmarks: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview/blob/main/docs/BENCHMARK.md
- Limitaciones: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview/blob/main/docs/LIMITATIONS.md
- System prompt de mneme-relay: https://huggingface.co/TheRofli/mneme-1-15B-A2.5B-preview/blob/main/mneme_relay_system_prompt.txt
