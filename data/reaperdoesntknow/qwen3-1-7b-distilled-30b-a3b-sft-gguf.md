# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF es la version cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT, desarrollado por Reaperdoesntrun / Convergent Intelligence LLC (Research Division). Se trata de un modelo de 1.700 millones de parametros derivado de Qwen/Qwen3-1.7B mediante un proceso de destilacion de conocimiento en dos etapas: primero destilacion desde el modelo profesor Qwen/Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de chain-of-thought STEM, y despues un ajuste supervisado (SFT) con datos legales de Alignment-Lab-AI/Lawyer-Instruct.

El modelo busca resolver un problema concreto: disponer de capacidades de razonamiento estructurado (matematicas, fisica, derivaciones paso a paso) y de instrucciones en ambito legal en un tamano que quepa en dispositivos de borde, como un telefono movil. La version GGUF permite su despliegue local mediante llama.cpp, Ollama o LM Studio, con cuantizaciones que van desde F16 (~3,8 GB) hasta Q4_K_M (~1,2 GB).

Su relevancia actual radica en el enfoque de destilacion ponderada por demostraciones ("DISC-informed") y en el hecho de que un modelo de 1,7B parametros pueda ejecutarse en hardware muy modesto manteniendo un rendimiento razonable en dominios STEM y legales, aunque con las limitaciones propias de su escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B); detalles internos no disponibles |
| Parametros totales | 2.031.739.904 (~2,03B segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-1.7B, un transformer denso de 1,7B parametros. El entrenamiento se estructura en dos fases. La primera, denominada "DISC-Informed Knowledge Distillation", destila el comportamiento de Qwen/Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de chain-of-thought STEM procedentes de 12 datasets del usuario 0xZee. La perdida empleada es una entropia cruzada ponderada por demostraciones ("proof-weighted"), con un decaimiento de 2,5x a 1,5x sobre los tokens de derivacion, combinada con divergencia KL a temperatura T=2,0. El objetivo es priorizar el razonamiento multi-paso frente al simple ajuste de patrones de respuesta final.

La segunda fase aplica un ajuste supervisado (SFT) sobre el dataset Alignment-Lab-AI/Lawyer-Instruct para anadir capacidad de seguimiento de instrucciones y conocimiento del dominio legal sobre la base de razonamiento STEM. La model card menciona fundamentos matematicos como "Discrepancy Calculus" y "Topological Knowledge Distillation" (operador de discrepancia Df(x) y descomposicion BV), que segun el autor quedan fijados en los pesos y se preservan tras la cuantizacion. No se dispone de datos sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento estructurado con derivaciones paso a paso (chain-of-thought).
- Razonamiento matematico y fisico, con enfasis en ecuaciones diferenciales y problemas de ingenieria.
- Conocimiento y seguimiento de instrucciones en dominio legal.
- Soporte de dos formatos de prompt diferenciados: derivacion STEM ("Solve the following problem carefully and show a rigorous derivation") e instrucciones ("### Instruction: ... ### Response:").
- Capacidad conversacional (etiqueta conversational en el Hub).
- Compatible con endpoints y con el ecosistema llama.cpp.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de pensamiento explicito con etiquetas think.

## Casos de uso

- Asistente educativo de matematicas y fisica en dispositivos locales: el modelo puede generar derivaciones paso a paso en un telefono o portatil gracias a la cuantizacion Q4_K_M (~1,2 GB), sirviendo como tutor sin conexion.
- Apoyo a estudiantes de derecho para explicar doctrinas juridicas: con el formato "### Instruction:" puede explicar conceptos como promissory estoppel o res judicata y aportar ejemplos trabajados, util como material de estudio preliminar.
- Prototipado de aplicaciones de razonamiento en borde: integrado via llama.cpp o Ollama en asistentes offline para entornos sin acceso a la nube, con latencia baja por el reducido tamano del modelo.
- Generacion de borradores de derivaciones tecnicas en ingenieria: el modelo puede producir planteamientos iniciales de problemas de ecuaciones diferenciales que luego se verifican formalmente.
- Filtrado y preanalisis de consultas legales: como primera capa en un pipeline que clasifica o resume preguntas legales antes de derivarlas a un modelo mayor o a un profesional.
- Investigacion sobre destilacion de conocimiento: el modelo y sus cuantizaciones sirven como caso de estudio reproducible del enfoque DISC-informed con perdida ponderada por demostraciones.
- Despliegue en LM Studio o entornos de escritorio: carga directa de los GGUF para pruebas de concepto y evaluacion comparativa de cuantizaciones (F16 frente a Q5_K_M o Q4_K_M).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; solo indica cualitativamente que el rendimiento es mas fuerte en fisica, ecuaciones diferenciales y seguimiento de instrucciones legales, y mas debil en dominios poco representados como biologia molecular y fisiologia.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: F16 ~3,8 GB; Q8_0 ~2,1 GB; Q5_K_M ~1,4 GB; Q4_K_M ~1,2 GB (mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM es suficiente; el modelo esta pensado para edge y movil, por lo que no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, integradas con suficiente memoria compartida) e incluso en telefonos moviles con Q4_K_M.
- Opciones de despliegue: llama.cpp (CLI y Python via llama_cpp), Ollama (mediante Modelfile), LM Studio y runtimes compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor recomienda Q5_K_M para escritorio y Q4_K_M para movil/edge por velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF (este) | ~2,03B | No disponible | Destilacion STEM + SFT legal | Apache 2.0 | GGUF |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible | Modelo generalista | Apache 2.0 | Safetensors |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales (MoE) | No disponible | Instruct generalista | Apache 2.0 | Safetensors |
| Qwen3-1.7B-Distilled-30B-A3B-SFT (fuente sin cuantizar) | ~2,03B | No disponible | Igual que este, en precision completa | Apache 2.0 | Safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio autor advierte que el modelo puede producir derivaciones fluidas pero incorrectas; no sustituye a la verificacion formal de pruebas, al asesoramiento legal ni al analisis profesional de ingenieria.
- Escala limitada: con 1,7B parametros, el conocimiento factual y la profundidad de razonamiento tienen limites duros frente a modelos mayores.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idioma: solo ingles; no hay soporte declarado de castellano ni otros idiomas.
- Dominios debiles: biologia molecular y fisiologia estan poco representadas, con peor rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con las advertencias de verificacion independiente del autor.
- Caveat de produccion: la longitud de contexto no esta documentada y el ejemplo de uso emplea n_ctx=1024; conviene validar el comportamiento real con contextos largos antes de desplegarlo.
- La cuantizacion Q4_K_M prioriza tamano y velocidad sobre calidad; para tareas sensibles se recomienda Q5_K_M o Q8_0.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo fuente (sin cuantizar): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Modelo relacionado (sin SFT): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
