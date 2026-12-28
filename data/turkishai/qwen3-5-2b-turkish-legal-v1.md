# turkishai/Qwen3.5-2B-Turkish-Legal-v1

## Resumen

Qwen3.5-2B-Turkish-Legal-v1 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-2B, desarrollado originalmente por el usuario de Hugging Face sinanelms y redistribuido por turkishai, especializado en derecho turco (hukuk) y en generacion de texto en turco. El problema que aborda es la respuesta legal en turco con y sin recuperacion documental (RAG), reduciendo la fabricacion de referencias normativas (alucinacion estatutaria) mediante un entrenamiento en dos fases: SFT con mascara solo en el turno del asistente y DPO con correcciones reales.

El modelo cuenta con 1.881.825.088 parametros (aproximadamente 1,88 mil millones), se distribuye en formato safetensors bajo licencia Apache 2.0 y su repositorio ocupa 3,8 GB. Es relevante porque demuestra que un modelo de menos de 2B parametros puede alcanzar puntuaciones moderadas en tareas legales turcas cuando se especializa con datos especificos del dominio, ofreciendo una alternativa ligera y desplegable en hardware de consumo para asistencia juridica y revision documental en turco.

La model card reporta una puntuacion global del 65,00 %, con resultados diferenciados segun se emplee RAG hibrido (67,45 %) o no se emplee (62,55 %), lo que subraya la dependencia del contexto documental en tareas donde la recuperacion de normativa es critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; existe repositorio GGUF del autor original (`sinanelms/Qwen3.5-2B-Turkish-Legal-v1-GGUF`) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5 con aproximadamente 1,88 mil millones de parametros. Sobre esa base se aplico un proceso de ajuste en dos etapas documentado en la model card: primero un SFT con mascara aplicada unicamente a los turnos del asistente (Assistant-Only Masked SFT) sobre 18.098 filas del dataset Turkish Legal Arena, con rango LoRA r=64; despues un DPO con 3.450 pares de correcciones reales (Real-Correction DPO) con rango LoRA r=32.

La innovacion principal es el enfoque de evaluacion y entrenamiento orientado a reducir alucinaciones en citas legales: se combinan datos de preguntas legales turcas, casos practicos, NLI juridico comercial y pruebas adversariales, con evaluacion dual RAG / sin RAG para medir la dependencia del modelo respecto a la evidencia documental. La model card no detalla la composicion completa del dataset ni el numero total de tokens de entrenamiento, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generacion de texto y respuestas conversacionales en turco centradas en derecho turco.
- Razonamiento juridico asistido por contexto documental (RAG hibrido) y sin contexto (no-RAG).
- Analisis de casos y preguntas abiertas de contenido legal.
- NLI juridico comercial (inferencia de relacion textual en ambito mercantil).
- Resolucion de preguntas tipo test de derecho (tipo OSYM y MMLU Hukuk).
- Comportamiento adversarial: tasa de deteccion del 87,50 % en pruebas RAG disenadas para provocar fabricacion de fuentes.
- Capacidad conversacional multiparticipante segun el tag `conversational`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia juridica interna para despachos: el modelo puede responder consultas sobre normativa turca con apoyo de recuperacion documental, aprovechando los resultados de RAG hibrido (67,45 % global) frente a la modalidad sin RAG (62,55 %). Es adecuado por su tamano reducido y su licencia Apache 2.0.
- Revision de clausulas contractuales: dado su entrenamiento en NLI juridico comercial (75,33 % en Ticari Legal-NLI 150), sirve para clasificar relaciones entre clausulas y resumir implicaciones mercantiles en espanol juridico turco.
- Preparacion de examenes y material didactico de derecho turco: el modelo rinde el 61,67 % en MMLU Hukuk 227 y el 74,00 % en Enes Bilgi 100, lo que permite usarlo como generador de preguntas y explicaciones para estudiantes.
- Analisis de expedientes y casos practicos: con un 60,00 % en Enes Vaka 100, puede apoyar la identificacion de hechos y la estructura de una respuesta a un supuesto practico cuando se le suministra el expediente en el contexto.
- Deteccion de respuestas sin fundamento: la tasa de captura adversarial del 87,50 % permite integrarlo como capa de control que marque respuestas donde el modelo no deberia citar articulos sin evidencia.
- Despliegue en entornos con recursos limitados: al tener 1,88B parametros y existir una version GGUF, es viable ejecutarlo en estaciones de trabajo o portatiles para herramientas de consulta legal interna sin enviar datos a servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo (9-Suite Evaluation Breakdown):

| Metrica | Puntuacion |
|---|---:|
| Global (Overall Score) | 65,00 % |
| Hybrid RAG v5 | 67,45 % |
| No-RAG Composite | 62,55 % |
| Val BPB | 0,6375 |
| Turkish Fertility (tok/100ch) | 32,35 |
| 649 Non-OSYM Overall | 55,27 % |
| Enes Bilgi 100 | 74,00 % |
| Enes Vaka 100 | 60,00 % |
| Ticari Legal-NLI 150 | 75,33 % |
| MMLU Hukuk 227 | 61,67 % |
| HMK 72 No-RAG | 5,35 % |
| HMK 72 Hybrid RAG v5 | 24,99 % |
| TRLawBench 97 OSYM | 22,68 % |
| OpenQA No-RAG | 69,23 % |
| OpenQA Hybrid RAG v5 | 81,30 % |
| Master Strat200 No-RAG | 69,81 % |
| Master Strat200 Hybrid RAG v5 | 74,83 % |
| Adversarial Catch Rate RAG | 87,50 % |
| Casos fabricados (total) | 12 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,88B parametros, en precision completa (fp32) serian unos 7,5 GB; en bfloat16/float16 alrededor de 3,8 GB; en cuantizacion de 8 bits aproximadamente 2 GB; en 4 bits en torno a 1,1-1,3 GB. Estas cifras son estimaciones calculadas a partir del numero de parametros, no datos publicados en la model card.
- GPU recomendadas: cualquier GPU con 8 GB de VRAM o mas permite ejecutar el modelo en fp16. GPUs de centro de datos como A100, H100 o L40S son sobredimensionadas; GPUs de consumo como RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090 son suficientes.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas usando cuantizacion de 4 bits (GGUF), y en tarjetas de 8 GB o mas en precision nativa bf16.
- Opciones de despliegue: transformers (formato safetensors nativo), llama.cpp y Ollama mediante el repositorio GGUF del autor original, y motores compatibles con la API de endpoints (el repositorio tiene tag `endpoints_compatible`). vLLM y TGI no se mencionan en la informacion, aunque son compatibles en principio con un modelo transformers de esta arquitectura.
- Latencia y throughput estimados: no disponibles; la model card no publica medidas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Turkish-Legal-v1 | ~1,88B | No disponible | Apache 2.0 | Legal turco (SFT + DPO + RAG) | Hugging Face (repositorio actual y GGUF) |
| Qwen/Qwen3.5-2B (modelo base) | ~1,88B | No disponible | Apache 2.0 (segun el base) | Generalista multilingue | Hugging Face |
| sinanelms/Qwen3.5-2B-Turkish-Legal-v1 | ~1,88B | No disponible | Apache 2.0 | Legal turco; origen de los pesos | Hugging Face |

El repositorio actual es una copia redistribuida por turkishai que conserva los pesos del modelo de sinanelms; no existen datos en la informacion proporcionada sobre otros modelos especializados en derecho turco para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos: el modelo se ha ajustado solo sobre datos legales turcos y solo soporta el idioma turco (`tr`), por lo que no debe esperarse calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: aunque el entrenamiento DPO y las pruebas adversariales (87,50 % de deteccion) reducen la fabricacion de fuentes, la model card reporta un total de 12 casos fabricados en las pruebas. En una tarea como HMK 72, la puntuacion sin RAG es del 5,35 % y con RAG hibrido solo del 24,99 %, lo que indica que este tipo de consultas requiere siempre verificacion humana.
- Limitaciones de contexto: la longitud de contexto no se documenta en la informacion disponible; no debe asumirse una ventana larga sin comprobarla en el modelo base.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificacion y redistribucion, pero exige conservar el aviso de copyright y las atribuciones de los autores originales (sinanelms).
- Atribucion: el repositorio se presenta como copia de los pesos de sinanelms/Qwen3.5-2B-Turkish-Legal-v1; para citar el trabajo original debe usarse ese repositorio.
- Caveat de produccion: el modelo no sustituye asesoramiento juridico profesional; debe integrarse con un sistema de recuperacion documental (RAG) y con controles de citacion para evitar referencias a articulos inexistentes.
- Repositorio de escasa traccion: 64 descargas y 0 likes en el momento de redactar, sin revision por parte de terceros publicada en la informacion disponible.

## Enlaces

- Repositorio actual en Hugging Face: https://huggingface.co/turkishai/Qwen3.5-2B-Turkish-Legal-v1
- Repositorio original (sinanelms): https://huggingface.co/sinanelms/Qwen3.5-2B-Turkish-Legal-v1
- Version GGUF del autor original: https://huggingface.co/sinanelms/Qwen3.5-2B-Turkish-Legal-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de benchmark de alucinacion legal turca: https://huggingface.co/datasets/LawChatAI/turkish-legal-statutory-hallucination-benchmark
- Tarjeta de demostracion (Turkish AI): https://turkishai-blog.static.hf.space/kartlar/qwen3-5-2b-turkish-legal-v1.html
- Articulo relacionado sobre pruebas con datos juridicos: https://turkishai-blog.static.hf.space/posts/hukuk-verisinde-test.html
- Listado de modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
