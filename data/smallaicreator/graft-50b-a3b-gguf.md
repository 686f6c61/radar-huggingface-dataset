# SmallAICreator/GRAFT-50B-A3B-GGUF

## Resumen
GRAFT-50B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por UltraLabs (publicado en Hugging Face bajo el alias SmallAICreator). Se trata de un ajuste fino del modelo Qwen3-Next-80B-A3B-Instruct de Alibaba, reducido mediante una técnica propia denominada GRAFT hasta algo menos de dos tercios de su tamano original, y posteriormente "curado" mediante destilacion desde el modelo de 80B. El resultado es un modelo de 50.664 millones de parametros totales con solo unos 3.200 millones activos por token, lo que le permite generar texto a una velocidad comparable a la de un modelo de 3B.

La relevancia de este modelo radica en su eficiencia: mantiene gran parte del conocimiento de un modelo de 80B con un coste de inferencia mucho menor, y se distribuye en formato GGUF cuantizado (Q4_K_M, 30,9 GB) listo para ejecutarse en llama.cpp. Incluye una plantilla de chat ChatML con soporte de tool calling embebida y una actualizacion orientada a agentes (SFT2) publicada en diciembre de 2026.

Arquitectura hibrida Qwen3-Next con 48 capas (36 Gated DeltaNet y 12 de atencion con compuertas), 320 expertos (10 activos por token mas uno compartido) y tamano oculto de 2048. La licencia es Apache 2.0 y el idioma principal es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Next hibrida: 48 capas (36 Gated DeltaNet + 12 de atencion con compuertas), MoE con 320 expertos |
| Parametros totales | 50.664.487.680 (50,7B) |
| Parametros activos | 3,2B por token (10 expertos activos + 1 compartido) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en llama.cpp); contexto largo barato: solo 12 de 48 capas mantienen cache KV |
| Tipos de cuantizacion | GGUF Q4_K_M (30,9 GB la version base; 31,6 GB la SFT2) |
| Idiomas soportados | Ingles (english first) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-Next-80B-A3B-Instruct, una arquitectura hibrida que combina capas Gated DeltaNet (un mecanismo de atencion lineal) con capas de atencion tradicional con compuertas. GRAFT-50B-A3B conserva 48 capas, 320 expertos (10 activos por token mas uno compartido) y un tamano oculto de 2048, pero reduce el total de parametros a 50,7B. La tecnica GRAFT, desarrollada por UltraLabs, reduce el modelo original a menos de dos tercios de su tamano y despues lo "cura" mediante destilacion desde el modelo de 80B original, ademas de ensenarle su propia identidad (nombre y creador) sin necesidad de system prompt.

La version SFT2 es una segunda ronda de ajuste fino supervisado sobre el modelo base, orientada a uso como agente: se entreno con conversaciones en las que cada llamada a herramienta se ejecuto realmente y sus resultados se verificaron, con el objetivo de encadenar llamadas (ejecutar codigo, leer y escribir ficheros, buscar) y finalizar la tarea, reducir la invencion de hechos y seguir con mas fidelidad el system prompt. No se menciona el uso de RLHF ni DPO en la informacion disponible. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades
- Generacion de texto conversacional en ingles con respuestas directas (sin bloque de pensamiento en la version SFT2; la base tampoco usa etiquetas think segun la model card).
- Razonamiento matematico paso a paso (GSM8K 97,2%, AIME 2025 36,7%).
- Generacion de codigo (HumanEval 84,1% pass@1, LiveCodeBench v6 35,1%).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` y plantilla ChatML embebida en el GGUF, compatible con `tools` de estilo OpenAI.
- Capacidades de agente multi-paso en la version SFT2: encadenamiento de llamadas a herramientas y finalizacion de tareas.
- Autoconocimiento de identidad sin system prompt (sabe su nombre y creador).
- Capacidades multilingues limitadas al ingles como idioma principal.
- Sin soporte de vision ni audio segun la informacion disponible.

## Casos de uso
- Agentes autonomos de codigo: la version SFT2 puede encadenar llamadas a herramientas para ejecutar codigo, leer y escribir ficheros y buscar informacion, finalizando tareas multi-paso; es adecuada por su entrenamiento con resultados reales de herramientas y su bajo coste de inferencia (3,2B activos).
- Asistente de programacion en local: con HumanEval del 84,1% y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD para generar y explicar codigo en una GPU de 48 GB o incluso en CPU.
- Razonamiento matematico asistido: su 97,2% en GSM8K y 36,7% en AIME 2025 lo hacen util para tutoria o resolucion de problemas paso a paso en entornos con recursos limitados.
- Despliegue en servidores sin GPU: segun la model card, funciona solo con CPU si cabe en RAM, con 8,8 tokens/s medidos en un servidor de 24 nucleos; util para prototipos y entornos air-gapped.
- Chat de atencion al cliente en ingles: gestiona conversaciones multi-turno con 32K de contexto y un coste de cache KV bajo (menos de 1 GB para 32K), lo que permite mantener historiales largos en memoria.
- Procesamiento de documentos largos con recuperacion: la prueba needle in a haystack supera 15/15 a 8K, 16K y 32K, lo que lo hace apto para extraccion de datos en documentos extensos.
- Experimentacion e investigacion: al ser un modelo reducido por destilacion con licencia Apache 2.0, sirve para estudiar tecnicas de compresion de MoE y para fine-tuning posterior en hardware de gama media.

## Benchmarks y rendimiento
Resultados publicados por el autor, ejecutados sobre el fichero Q4_K_M exacto con llama.cpp, decodificacion greedy y sin system prompt:

| Benchmark | Configuracion | GRAFT-50B-A3B |
|---|---|---|
| MMLU | 14.042 preguntas, zero-shot, letra de respuesta | 77,4% |
| GSM8K | primeros 250 problemas de test, paso a paso | 97,2% |
| HumanEval | 164 problemas, pass@1, codigo ejecutado contra tests | 84,1% |
| LiveCodeBench v6 | 131 problemas (feb-abr 2025), pass@1, limite 16K | 35,1% (facil 28/31, medio 15/39, dificil 3/61) |
| AIME 2025 | 30 problemas (I + II), limite 14K, respuesta entera exacta | 36,7% (11/30) |
| GPQA Diamond | 159 de 198 preguntas (corte por tiempo), zero-shot, limite 8K | 35,2% (56/159; 47 alcanzaron el limite, 50% de acierto en las terminadas) |
| Humanity's Last Exam | 500 aleatorias de 2.158 (442 terminadas), limite 8K | 3,6% (16/442; biologia/medicina 14,6% el mejor) |
| Needle in a haystack | passkey de 5 digitos a 10%/50%/90% de profundidad | 15/15 (3/3 a 8K, 16K y 32K) |

La version SFT2 no ha sido evaluada con benchmarks segun la model card (early release).

## Requisitos de hardware
- Memoria: aproximadamente 31 GB para el modelo Q4_K_M; se necesita 32 GB de RAM mas una GPU, o 48 GB o mas de RAM/VRAM.
- GPU: una sola GPU de 48 GB (por ejemplo A100 80GB, H100, o RTX 6000 Ada de 48 GB) aloja el modelo completo; en GPUs con menos VRAM puede mantenerse parte de los expertos en RAM del sistema con `--n-cpu-moe N`.
- CPU: funciona solo con CPU si cabe en RAM; 8,8 tokens/s medidos en un servidor de 24 nucleos.
- GPU de consumo: no se especifica compatibilidad con RTX 4090 (24 GB) para el modelo completo; requeriria descarga parcial de expertos a CPU.
- Despliegue: llama.cpp (llama-cli, llama-server), y cualquier aplicacion GGUF con soporte de Qwen3-Next; vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Contexto: 32K de contexto necesita menos de 1 GB de cache KV gracias a que solo 12 de 48 capas mantienen cache.
- Latencia y throughput: no disponibles salvo el dato de 8,8 tokens/s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | MMLU | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|
| GRAFT-50B-A3B | 50,7B / 3,2B | 32K (recomendado) | 77,4% | 84,1% | Apache 2.0 | GGUF |
| Qwen3-Next-80B-A3B-Instruct (modelo base) | 80B / 3B (aprox.) | no disponible | no disponible | no disponible | Apache 2.0 | safetensors |
| Otros MoE de ~50B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa queda limitada a los datos del propio GRAFT.

## Limitaciones y advertencias
- Idioma: entrenado principalmente en ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Alucinacion: la model card reconoce que la version SFT2 se entreno para reducir hechos inventados, lo que implica que la version base puede inventar mas; en GPQA Diamond solo acerto el 50% de las preguntas que termino.
- Razonamiento limitado en tareas muy dificiles: AIME 2025 36,7%, GPQA Diamond 35,2% y Humanity's Last Exam 3,6% indican techo bajo en razonamiento experto.
- Limite de tokens: varios benchmarks alcanzaron el tope de tokens (47 preguntas de GPQA sin responder), lo que sugiere que el modelo puede divagar en problemas complejos.
- La version SFT2 es un early release sin benchmarks; para chat general o conocimiento se recomienda la version base segun el autor.
- No se documentan sesgos especificos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-Next, cuyas condiciones deben verificarse por separado.
- Requiere una version reciente de llama.cpp con soporte de Qwen3-Next; otras herramientas de inferencia no estan confirmadas.
- El contexto maximo real no se especifica mas alla de los 32K recomendados; no se confirma si soporta ventanas mayores.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SmallAICreator/GRAFT-50B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Perfil del autor: https://huggingface.co/SmallAICreator
- Repositorio de llama.cpp (soporte Qwen3-Next): no disponible en la informacion proporcionada
- Paper o blog de la tecnica GRAFT: no disponible en la informacion proporcionada
