# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF es la version cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT, desarrollado por Reaperdoesntrun / Convergent Intelligence LLC (Research Division). Se trata de un modelo de 1.700 millones de parametros (2.031.739.904 exactos) construido en dos etapas sobre Qwen/Qwen3-1.7B: primero una destilacion de conocimiento desde Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de chain-of-thought de ambito STEM, y despues un ajuste supervisado (SFT) sobre el dataset Alignment-Lab-AI/Lawyer-Instruct para anadir seguimiento de instrucciones y conocimiento juridico.

El modelo resuelve el problema de disponer de razonamiento estructurado multi-paso (derivaciones matematicas, fisica, ecuaciones diferenciales) y razonamiento juridico en un tamano que cabe en un telefono. La publicacion en GGUF con cuatro niveles de cuantizacion (F16, Q8_0, Q5_K_M, Q4_K_M) lo hace desplegable en llama.cpp, Ollama, LM Studio y cualquier runtime compatible, con un peso minimo de aproximadamente 1,2 GB.

Es relevante ahora porque demuestra la viabilidad de la destilacion selectiva por pesos (proof-weighted cross-entropy con decaimiento 2,5x a 1,5x sobre tokens de derivacion) para transferir capacidades de razonamiento de un MoE de 30B a un denso de 1,7B, manteniendo una licencia Apache 2.0 permisiva para uso comercial. El contexto de entrenamiento declarado en los ejemplos de uso es de 1.024 tokens, muy limitado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; los ejemplos usan n_ctx=1024 |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,0 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de Qwen3-1.7B, sin componentes MoE. El entrenamiento se articula en dos fases. La primera es una destilacion de conocimiento informada por DISC (Discrepancy Calculus) desde el profesor Qwen3-30B-A3B-Instruct-2507 hacia el alumno de 1,7B, usando 6.122 muestras de chain-of-thought STEM provenientes de 12 datasets del usuario 0xZee. La innovacion tecnica declarada es una perdida de entropia cruzada ponderada por prueba (proof-weighted cross-entropy) con decaimiento de 2,5x a 1,5x sobre los tokens de derivacion, combinada con divergencia KL a temperatura T=2,0. El objetivo es priorizar el razonamiento multi-paso frente al simple emparejamiento de patrones de respuesta final.

La segunda fase es un SFT sobre Alignment-Lab-AI/Lawyer-Instruct, que anade capacidad de seguimiento de instrucciones y conocimiento del dominio juridico sobre la base de razonamiento STEM. La model card menciona fundamentos matematicos como el operador de discrepancia Df(x) y una descomposicion BV (variacion acotada) que, segun el autor, quedan codificados en los pesos y se preservan tras la cuantizacion. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO mas alla del SFT descrito.

## Capacidades

- Generacion de texto y razonamiento estructurado con derivaciones paso a paso en matematicas, fisica e ingenieria.
- Razonamiento matematico: demostraciones, ecuaciones diferenciales y problemas de tipo proof.
- Razonamiento juridico y seguimiento de instrucciones en el dominio legal (doctrinas, casos, explicaciones).
- Chain-of-thought explicito mediante dos formatos de prompt: derivacion STEM ("Solve the following problem carefully and show a rigorous derivation") e instrucciones ("### Instruction: ... ### Response:").
- Generacion conversacional en un unico turno; la model card no documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes, razonamiento multi-paso autonomo ni modo thinking con etiquetas think.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No dispone de vision ni audio.

## Casos de uso

- Tutoria de fisica y ecuaciones diferenciales en dispositivos moviles: el modelo cabe en Q4_K_M (~1,2 GB) y puede generar derivaciones paso a paso en un telefono sin conexion, adecuado para entornos educativos con conectividad limitada.
- Asistente de estudio de matematicas offline: con el formato de prompt de derivacion STEM, sirve para resolver problemas de calculo y algebra mostrando el desarrollo, util en aplicaciones de aprendizaje autoGuiado.
- Primer nivel de triaje juridico: con el formato "### Instruction / ### Response", puede explicar doctrinas como promissory estoppel o res judicata y ofrecer ejemplos, como paso previo a la revision por un profesional.
- Prototipado rapido en edge con llama.cpp u Ollama: su tamano reducido permite integrarlo en demos de razonamiento estructurado en Raspberry Pi o portatiles sin GPU dedicada.
- Generacion de explicaciones tecnicas en documentacion interna: puede producir derivaciones y explicaciones de conceptos STEM para wikis o manuales, siempre con verificacion posterior.
- Filtrado y preprocesado de preguntas cientificas: al ser ligero, puede clasificar o reformular consultas STEM antes de enviarlas a un modelo mayor en un pipeline en cascada.
- Experimentacion academica en destilacion: sirve como caso de estudio reproducible de transferencia de razonamiento desde un MoE de 30B a un denso de 1,7B con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar, y unicamente describe cualitativamente el rendimiento como mas fuerte en fisica, ecuaciones diferenciales y seguimiento de instrucciones juridicas, y mas debil en dominios poco representados como biologia molecular y fisiologia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB en F16, 2,1 GB en Q8_0, 1,4 GB en Q5_K_M y 1,2 GB en Q4_K_M (tamanos de fichero declarados; la VRAM real depende del contexto y del runtime).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para Q4_K_M o Q5_K_M; A100 o H100 no son necesarias y aportarian poco a este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU y dispositivos moviles con Q4_K_M.
- Opciones de despliegue: llama.cpp (CLI y bindings de Python via llama_cpp), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El contexto de ejemplo (n_ctx=1024) sugiere que el modelo esta pensado para generaciones cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | 2,03B | no disponible (ejemplos a 1024) | Apache 2.0 | GGUF | Destilado STEM + SFT juridico, solo ingles |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista original, sin destilacion STEM ni SFT juridico |
| Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B (MoE) | no disponible | Apache 2.0 | safetensors | Profesor de la destilacion; requiere hardware muy superior |

La comparacion cuantitativa de rendimiento no esta disponible porque el autor no publica benchmarks. Frente al Qwen3-1.7B base, la diferencia declarada es la especializacion en razonamiento STEM y derecho; frente al profesor de 30B, la ventaja es el despliegue en edge a costa de capacidad bruta.

## Limitaciones y advertencias

- Modelo de 1,7B: puede producir derivaciones fluidas pero incorrectas; la propia model card advierte que no sustituye la verificacion formal de pruebas, el asesoramiento juridico ni el analisis de ingenieria profesional.
- Riesgo de alucinacion elevado en matematicas y derecho, especialmente en pasos intermedios de derivaciones largas.
- Contexto limitado: los ejemplos oficiales usan n_ctx=1024, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles: no hay soporte documentado de castellano ni de otros idiomas.
- Rendimiento desigual por dominio: mas debil en biologia molecular y fisiologia, segun el autor.
- Sin soporte documentado de tool calling, function calling ni uso como agente.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado en el dominio juridico debe revisarse por un profesional; el modelo no constituye asesoramiento legal.
- El SFT juridico se realizo sobre un unico dataset (Lawyer-Instruct), lo que puede introducir sesgos de ese corpus.
- No se han publicado evaluaciones independientes ni benchmarks que respalden las afirmaciones de rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo fuente (SFT): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo de destilacion previo: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset SFT juridico: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Web de Convergent Intelligence LLC: https://convergentintel.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
