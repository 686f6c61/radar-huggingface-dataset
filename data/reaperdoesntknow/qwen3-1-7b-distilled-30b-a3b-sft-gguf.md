# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF es la version cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT, un modelo de lenguaje de 1.700 millones de parametros derivado de Qwen/Qwen3-1.7B mediante destilacion de conocimiento desde Qwen/Qwen3-30B-A3B-Instruct-2507. Lo desarrolla Convergent Intelligence LLC (Research Division), bajo el alias reaperdoesntknow, y esta pensado para despliegue local y en dispositivos de borde mediante llama.cpp y runtimes compatibles.

El modelo se entrena en dos fases: una destilacion sobre 6.122 muestras de chain-of-thought de ambito STEM (matematicas, fisica, ingenieria) con perdida de entropia cruzada ponderada por derivacion y divergencia KL a temperatura 2.0, seguida de un ajuste supervisado (SFT) sobre el dataset Alignment-Lab-AI/Lawyer-Instruct para anadir seguimiento de instrucciones y conocimiento juridico. El resultado es un modelo pequeno que cabe en un telefono y que prioriza derivaciones estructuradas y razonamiento paso a paso frente a la coincidencia de patrones en la respuesta final.

Su relevancia actual radica en que demuestra que la destilacion selectiva desde un MoE de 30.000 millones de parametros (con 3.000 millones activos) puede transferir capacidades de razonamiento a un modelo de 1.7B con licencia Apache 2.0, distribuible en cuantizaciones de entre 1,2 GB y 3,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-1.7B); destilado desde un MoE Qwen3-30B-A3B-Instruct-2507 |
| Parametros totales | 2.031.739.904 (segun metadatos del Hub) |
| Parametros activos | No aplica (el modelo final es denso; el profesor era MoE con 3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de uso emplean n_ctx=1024 |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura densa de Qwen3-1.7B y se somete a dos etapas de entrenamiento. La primera es una destilacion de conocimiento informada por el marco DISC (Discrepancy Calculus) desde el profesor Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de chain-of-thought STEM procedentes de 12 datasets del usuario 0xZee. La perdida combina entropia cruzada ponderada por prueba (con decaimiento de 2.5x a 1.5x sobre los tokens de derivacion) y divergencia KL a temperatura 2.0, con el objetivo de enfatizar el razonamiento multi-paso por encima de la imitacion de respuestas finales.

La segunda etapa aplica un ajuste supervisado sobre Alignment-Lab-AI/Lawyer-Instruct para incorporar seguimiento de instrucciones y conocimiento del dominio juridico sobre el esqueleto de razonamiento STEM ya adquirido. El autor afirma que las fronteras estructurales detectadas por DISC durante el entrenamiento quedan fijadas en los pesos y se preservan tras la cuantizacion. No se documentan en la informacion disponible detalles como el numero total de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con enfasis en derivaciones estructuradas y razonamiento paso a paso.
- Razonamiento matematico y fisico: el autor senala mejor rendimiento en fisica y ecuaciones diferenciales.
- Razonamiento juridico y seguimiento de instrucciones en el dominio legal tras la fase de SFT.
- Soporte de dos formatos de prompt diferenciados: uno de derivacion STEM ("Solve the following problem carefully and show a rigorous derivation") y otro de instruccion ("### Instruction: ... ### Response:").
- Modo conversacional (etiqueta `conversational` en los metadatos del Hub).
- Capacidad de chain-of-thought implicita en el entrenamiento; la model card menciona etiquetas think en el contexto de la serie, aunque no se detalla su uso en este checkpoint.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision ni audio.

## Casos de uso

- Tutoria de fisica y matematicas en dispositivos de borde: con la cuantizacion Q4_K_M (1,2 GB) el modelo cabe en un telefono o en una Raspberry Pi y puede resolver derivaciones paso a paso con el prompt de "Proof:" para estudiantes sin conexion.
- Asistente juridico de primera linea en aplicaciones de escritorio: la fase SFT sobre Lawyer-Instruct permite responder preguntas sobre conceptos como res judicata o promissory estoppel con el formato "### Instruction:", util como borrador previo a revision profesional.
- Generacion de explicaciones tecnicas en herramientas de documentacion: el modelo produce derivaciones estructuradas que pueden insertarse como borradores en manuales de ingenieria, siempre con verificacion humana.
- Prototipado rapido de asistentes conversacionales en ingles: al ser compatible con llama.cpp, Ollama y LM Studio, permite levantar un endpoint local en minutos para pruebas de concepto.
- Filtrado y pre-analisis de problemas STEM en pipelines de datos: el modelo puede clasificar o esbozar soluciones de ejercicios antes de pasarlos a un modelo mayor, reduciendo coste computacional.
- Educacion en entornos con recursos limitados: su tamano reducido y licencia Apache 2.0 permiten distribuirlo en aulas o laboratorios sin GPU dedicada, usando cuantizacion Q5_K_M (1,4 GB) en portatiles.
- Generacion de borradores de argumentacion legal en ingles: util para despachos pequenos que quieran un primer borrador local y privado antes de la revision de un abogado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB con Q4_K_M, 1,4 GB con Q5_K_M, 2,1 GB con Q8_0 y 3,8 GB con F16 (tamanos de fichero indicados por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 o superiores para Q8_0 y F16. En entornos de servidor, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU; el autor lo orienta a movil y edge con Q4_K_M.
- Opciones de despliegue: llama.cpp (CLI y Python via llama-cpp-python), Ollama (mediante Modelfile), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Los ejemplos de la model card usan n_ctx=1024 y max_tokens=512 con temperatura 0.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF (este) | 2,03B | No disponible | Apache 2.0 | GGUF | Destilado de Qwen3-30B-A3B-Instruct-2507 + SFT legal |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en la informacion | Apache 2.0 | Safetensors, GGUF | Modelo base oficial de Qwen, sin destilacion STEM ni SFT legal |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30B totales / 3B activos | No disponible en la informacion | Apache 2.0 | Safetensors | Profesor MoE; mucho mayor y no apto para edge |
| reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT | 2,03B | No disponible | Apache 2.0 | Safetensors (HF) | Modelo fuente sin cuantizar; 65 descargas |

## Limitaciones y advertencias

- Es un modelo de 1,7B: puede producir derivaciones fluidas pero incorrectas; el propio autor advierte que no sustituye la verificacion formal de pruebas, el asesoramiento legal ni el analisis de ingenieria profesional.
- Rendimiento mas debil en dominios poco representados en el entrenamiento, como biologia molecular y fisiologia.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion en razonamiento legal y matematico, especialmente en problemas largos o fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el autor recomienda verificar todas las salidas.
- El contexto efectivo no esta documentado; los ejemplos usan 1024 tokens, por lo que no debe asumirse una ventana larga.
- No se documentan capacidades de tool calling ni de agentes; no es adecuado para pipelines que requieran function calling.
- Los metadatos del Hub indican 0 likes y 9.874 descargas; el proyecto es de un autor individual y no cuenta con validacion independiente publicada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo fuente (SFT): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo previo (sin SFT): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset SFT: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Web del desarrollador: https://convergentintel.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
