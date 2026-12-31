# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF es la version cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT, desarrollado por Reaperdoesntrun / Convergent Intelligence LLC: Research Division. El modelo parte de Qwen/Qwen3-1.7B como base y lo entrena en dos fases: primero destila conocimiento de Qwen/Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de razonamiento STEM con cadena de pensamiento, y despues aplica SFT con el dataset Alignment-Lab-AI/Lawyer-Instruct para anadir seguimiento de instrucciones y conocimiento legal.

El resultado es un modelo de aproximadamente 2.031 millones de parametros que cabe en dispositivos moviles y de borde, con capacidad para derivaciones estructuradas de matematicas y fisica, razonamiento legal basado en instrucciones y generacion de texto conversacional. Su relevancia actual radica en la combinacion de un modelo base de 1.7B con una destilacion especifica orientada a STEM y legal, empaquetada en GGUF para despliegue local con llama.cpp, Ollama y LM Studio.

La licencia Apache 2.0 y el soporte de llama.cpp lo convierten en una opcion accesible para experimentacion en entornos con recursos limitados, si bien el autor advierte que no sustituye a verificacion formal de pruebas, asesoramiento legal ni analisis de ingenieria profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B; no se especifica variante concreta) |
| Parametros totales | 2.031.739.904 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso en llama_cpp.py emplea n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una destilacion en dos etapas sobre Qwen3-1.7B. La primera etapa, denominada DISC-Informed Knowledge Distillation, toma 6.122 muestras de cadena de pensamiento STEM procedentes de 12 datasets de 0xZee y entrena al estudiante a partir de las salidas del profesor Qwen/Qwen3-30B-A3B-Instruct-2507. La perdida combina cross-entropy ponderada por prueba (2,5x a 1,5x con decaimiento sobre los tokens de derivacion) y divergencia KL con temperatura 2,0. El objetivo declarado es enfatizar el razonamiento multi-paso frente al ajuste por coincidencia de respuesta final.

La segunda etapa aplica SFT sobre Alignment-Lab-AI/Lawyer-Instruct, anadiendo seguimiento de instrucciones y conocimiento del dominio legal sobre la base de razonamiento STEM. El autor describe una "Discrepancy Calculus" y una "Topological Knowledge Distillation" como marco matematico del pipeline; no se detallan hiperparametros en la model card de la variante GGUF, que remite al modelo fuente. No se reportan datos sobre RLHF, DPO ni decodificacion especulativa. Tampoco se especifica composicion exacta del dataset ni numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso con derivaciones estructuradas en matematicas, fisica e ingenieria.
- Capacidad de seguimiento de instrucciones adquirida en la fase de SFT.
- Conocimiento y razonamiento basico de dominio legal (por ejemplo, preguntas tipo "What is res judicata?").
- Soporte de dos formatos de prompt: derivacion STEM (instruccion mas "Proof:") y seguimiento de instrucciones ("### Instruction:" / "### Response:").
- Generacion conversacional de un solo turno segun el pipeline declarado (text-generation).
- Capacidades multilingues: solo ingles declarado.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta un modo de razonamiento explicito ni etiquetas think en la model card; el razonamiento se obtiene via prompt de derivacion.

## Casos de uso

- Asistencia en derivaciones matematicas y fisicas en local: el modelo responde a prompts de tipo "Problem / Proof" generando pasos de derivacion; adecuado para prototipos educativos en portatil o movil gracias a su tamano de 1,2-1,4 GB en Q4/Q5.
- Primera linea de consulta legal en ingles: responde preguntas de conceptos juridicos (res judicata, promissory estoppel) con temperatura 0 y seguimiento de instrucciones, util como borrador inicial que despues revisa un profesional.
- Tutoria automatica de ejercicios STEM en aplicaciones de borde: la cuantizacion Q4_K_M (~1,2 GB) permite integrarlo en apps de escritorio o movil con llama.cpp y generar explicaciones paso a paso sin conexion.
- Generacion de documentacion tecnica y demostraciones didacticas en notebooks: el formato de prompt SFT permite pedir explicaciones estructuradas de conceptos de ingenieria.
- Filtrado y clasificacion de problemas STEM: el modelo puede identificar pasos de derivacion en enunciados para pipelines de enriquecimiento de datasets de investigacion.
- Integracion en flujos legales de bajo riesgo (resumen de conceptos, glosarios, preguntas frecuentes) en entornos con requisitos de soberania de datos, ejecutando el modelo on-premise en CPU/GPU de consumo.
- Evaluacion comparativa de destilacion: sirve como referencia reproducible para investigadores que estudian la transferencia de razonamiento de un profesor de 30B (MoE) a un estudiante de 1.7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,8 GB para F16, 2,1 GB para Q8_0, 1,4 GB para Q5_K_M y 1,2 GB para Q4_K_M (tamanos de archivo declarados por el autor).
- GPU recomendadas: no se indican modelos concretos; el runtime declarado es llama.cpp, por lo que funciona en GPU de consumo y en CPU.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM con Q4_K_M/Q5_K_M; incluso en CPU o moviles con Q4_K_M.
- Opciones de despliegue: llama.cpp (CLI y Python con llama_cpp), Ollama (mediante Modelfile), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. El autor recomienda Q5_K_M para escritorio y Q4_K_M para movil/borde, describiendo Q4_K_M como la opcion mas rapida.
- Contexto de ejemplo: llama_cpp.py usa n_ctx=1024; el autor no documenta un valor maximo de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | ~2,03B | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3-1.7B (base) | ~1,7B | no disponible | sin datos en esta ficha | Apache 2.0 (segun ecosistema Qwen3) | HF |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | ~30B (MoE, parametros activos no disponibles) | no disponible | sin datos en esta ficha | no disponible en esta informacion | HF |
| reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B (sin SFT) | ~1,7B | no disponible | sin benchmarks publicados | no disponible en esta informacion | HF (96 descargas segun la card) |

La comparativa se limita a los modelos relacionados citados en la model card; los datos de contexto, rendimiento y licencias de los modelos Qwen originales no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte explicitamente de que el modelo puede producir derivaciones fluidas pero incorrectas.
- No es sustituto de verificacion formal de pruebas, asesoramiento legal ni analisis de ingenieria profesional; hay que verificar las salidas de forma independiente.
- Solo ingles declarado; no se garantiza calidad en otros idiomas.
- Rendimiento desigual por dominio: el autor indica que es mas fuerte en fisica, ecuaciones diferenciales y seguimiento de instrucciones legales, y mas debil en dominios subrepresentados como biologia molecular y fisiologia.
- Tamano reducido (1.7B): capacidad limitada para tareas complejas de razonamiento largo o conocimiento enciclopedico.
- Contexto no documentado en la ficha; los ejemplos usan 1.024 tokens, por lo que no conviene asumir ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (0xZee y Lawyer-Instruct) y del modelo base Qwen3-1.7B.
- La model card incluye descripciones de un marco matematico propio ("Discrepancy Calculus", "Topological Knowledge Distillation") sin validacion externa en la informacion disponible.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo fuente (SFT): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo sin SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset SFT: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Autor de datasets de destilacion: https://huggingface.co/0xZee
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Entidad: https://convergentintel.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
