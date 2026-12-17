# shadowtalkai/Shadow-1-Whisper-E2B

## Resumen

Shadow-1-Whisper-E2B es un modelo de generacion de texto en formato GGUF publicado por shadowtalkai (ShadowTalk AI, Karachi, Pakistan) y distribuido bajo licencia Apache 2.0. Aunque el repositorio se denomina "E2B", la model card aclara que el adaptador LoRA se entreno sobre google/gemma-4-E4B-it y que los pesos publicados corresponden al modelo Gemma 4 E4B fusionado, con 4,5B parametros efectivos y 8B totales gracias a Per-Layer Embeddings. El checkpoint base que figura en los metadatos del Hub es google/gemma-4-E2B, lo que introduce una discrepancia entre metadatos y model card que conviene verificar antes de desplegarlo.

El modelo esta orientado a un asistente conversacional con privacidad como argumento central: ejecucion local/offline en el navegador o en portatil, RAG con citas inline, generacion de JSON estructurado para graficos y diagramas (ECharts, Mermaid, Bento), matematicas y SQL deterministas, y soporte bilingue ingles/urdu. Su relevancia actual radica en que empaqueta un fine-tune de Gemma 4 en un unico GGUF Q4_K_M de 5,3 GB, desplegable con Ollama o llama.cpp en equipos de consumo con 6 GB o mas de RAM/VRAM, con plantilla de chat y system prompt calibrados incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 Dense Edge, 42 capas, Per-Layer Embeddings, vocabulario de 262K |
| Parametros totales | 7.463.013.674 segun metadatos del Hub (8B totales segun model card, con Per-Layer Embeddings) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 128.000 tokens en el modelo base; num_ctx por defecto en Ollama: 8.192 |
| Tipos de cuantizacion | Q4_K_M (unico peso publicado) |
| Idiomas soportados | Ingles (en), urdu y roman urdu (ur); 140+ idiomas preentrenados heredados de Gemma 4 |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (text-only) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer denso de la familia Gemma 4 "Dense Edge" con 42 capas, Per-Layer Embeddings y un vocabulario de 262.144 tokens. Sobre ese checkpoint se aplico un fine-tune LoRA que posteriormente se fusiono en el modelo base antes de exportar a GGUF Q4_K_M (5,3 GB). La model card indica que los pesos publicados son los del Gemma 4 E4B entrenado, porque las formas de los pesos LoRA estan ligadas a la arquitectura base; training_metadata.json registra el checkpoint exacto. El resultado del entrenamiento reportado es una eval loss final de 0,1046.

El repositorio incluye artefactos de despliegue calibrados: un Modelfile para Ollama, un system prompt especifico de ShadowTalk AI con reglas P0-P2, una plantilla de chat Gemma 4 con delimitadores de turno y una configuracion de muestreo (temperature 0,5, top_p 0,9, top_k 40, num_ctx 8192). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, urdu y roman urdu.
- Generacion de JSON estructurado para visualizaciones: ECharts (line, bar, area, pie, donut, radar, scatter, sankey), diagramas Mermaid (flowchart, sequence, mindmap, er, gantt) e infografias Bento.
- RAG local con respuestas restringidas al contexto recuperado y citas inline del tipo [S1], [S2], con rechazo explicito a fabricar hechos ausentes.
- Aritmetica multi-paso (descuentos, impuestos, probabilidades) y consultas SQL analiticas (agregaciones, filtros, ordenacion).
- Generacion, refactorizacion y depuracion de codigo dentro del entorno Agentic /ide de ShadowTalk.
- Traduccion y respuesta limpia entre ingles, urdu en escritura arabe y roman urdu.
- Explicaciones sobre calibracion de privacidad (WebGPU/IndexedDB local con AES-256-GCM frente a tier gratuito compartido y enrutado BYOK sin proxy).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (la invocacion de llama.cpp de ejemplo usa reasoning-budget 0).

## Casos de uso

- Espacio de trabajo privado offline: ejecutar Q&A, redaccion y resumen sin enviar prompts a servidores externos, combinado con el modo privado AES-256-GCM y el kill switch de ShadowTalk; el GGUF de 5,3 GB cabe en portatiles con 6 GB de RAM/VRAM.
- RAG documental local con citas: ingerir PDFs, notas o contratos en un pipeline IndexedDB del lado del cliente y obtener respuestas ancladas exclusivamente a los fragmentos recuperados con citas [S1]/[S2], util para revision de contratos y busqueda interna.
- Generacion instantanea de graficos y diagramas: pedir en chat un payload JSON de shadowvisual para renderizar graficos ECharts interactivos, diagramas Mermaid o tarjetas comparativas en informes y dashboards.
- Asistencia ligera de codigo y SQL: companero local para informes SQL, helpers en Python/TypeScript y revisiones rapidas de codigo en estaciones de trabajo modestas.
- Flujos bilingues ingles/urdu: redaccion, traduccion y resumen para equipos regionales, estudiantes y fundadores individuales que operan en urdu y roman urdu.
- Atencion al cliente en contexto largo: con 128.000 tokens de contexto en el base y num_ctx configurable, gestionar conversaciones multi-turno con historial extenso y politicas de empresa insertadas como contexto recuperado.
- Analisis de casos limite en codigo: depuracion y deteccion de edge cases dentro del IDE agentico de ShadowTalk, aprovechando la ventana de contexto amplia para cargar ficheros completos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ShadowTalk 16-Prompt Evaluation | Overall Rubric Score (%) | 43,8 | Evaluacion interna sobre ShadowTalk Internal Eval Suite (shadowtalk-eval-16) |
| Entrenamiento | Eval loss final | 0,1046 | Reportado en la model card |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5,3 GB para el fichero Q4_K_M, mas overhead de contexto; la model card indica equipos con 6 GB o mas de RAM/VRAM.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano, cabe en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060/4060 Ti de 8 GB o superiores) y en A100/H100 sin problema.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M y al menos 6 GB disponibles.
- Opciones de despliegue: Ollama (pull directo desde el Hub o Modelfile local), llama.cpp (llama-cli), LM Studio; tambien se menciona ejecucion local via WebGPU/IndexedDB en el cliente de ShadowTalk.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shadow-1-Whisper-E2B | 4,5B efectivos / 8B totales (Gemma 4 E4B) | 128.000 (base); 8.192 por defecto en Ollama | Rubric score 43,8 en eval interna; sin benchmarks publicos estandar | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| google/gemma-4-E4B-it (base) | ~4,5B efectivos | 128.000 | No disponible en la informacion proporcionada | Gemma Terms (no confirmado en la informacion disponible) | Checkpoint original en Hugging Face |
| google/gemma-4-E2B (metadatos del Hub) | No disponible | No disponible | No disponible | No disponible | Referenciado como base_model en metadatos |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Discrepancia de nomenclatura y base: el repositorio se llama E2B y los metadatos del Hub apuntan a google/gemma-4-E2B, pero la model card afirma que el LoRA se entreno sobre google/gemma-4-E4B-it y que los pesos son de E4B. Verificar training_metadata.json antes de asumir tamano o comportamiento.
- Evaluacion muy limitada: el unico resultado publicado es un rubric score de 43,8 sobre una suite interna de 16 prompts, sin benchmarks estandar comparables.
- Riesgo de alucinacion: aunque el modelo esta calibrado para RAG con rechazo a fabricar hechos, no hay evaluacion publica de tasas de alucinacion fuera del modo RAG.
- Cobertura idiomatica: el soporte declarado se centra en ingles y urdu/roman urdu; el resto de los 140+ idiomas de Gemma 4 son preentrenamiento heredado, sin fine-tune ni evaluacion especifica.
- Licencia: el repositorio declara Apache 2.0, pero al derivar de Gemma 4 conviene revisar los terminos del modelo base para uso comercial en produccion.
- Unica cuantizacion disponible: solo se publica Q4_K_M; no hay variantes Q8, FP16 ni BF16 para escenarios que requieran mayor precision.
- Contexto efectivo reducido por defecto: aunque el base soporta 128.000 tokens, la configuracion de Ollama usa num_ctx 8192, lo que limita el contexto real si no se ajusta.
- Dependencia de artefactos propietarios: parte de las capacidades (shadowvisual, system prompt, reglas P0-P2) estan acopladas al ecosistema ShadowTalk AI y su plantilla de chat.

## Enlaces

- Hugging Face: https://huggingface.co/shadowtalkai/Shadow-1-Whisper-E2B
- Modelo base referenciado: https://huggingface.co/google/gemma-4-E2B
- Modelo base segun model card: https://huggingface.co/google/gemma-4-E4B-it
- Sitio del producto: https://shadowtalk-ai.com
