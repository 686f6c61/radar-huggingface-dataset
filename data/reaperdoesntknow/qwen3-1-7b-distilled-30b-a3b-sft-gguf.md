# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF es la version cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT, publicado por Reaperdoesntrun / Convergent Intelligence LLC (Research Division). Se trata de un modelo de 1.700 millones de parametros derivado de Qwen/Qwen3-1.7B mediante un proceso de destilacion de conocimiento en dos etapas: primero destilacion STEM desde el profesor Qwen/Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de chain-of-thought, y despues un ajuste supervisado (SFT) sobre el dataset Alignment-Lab-AI/Lawyer-Instruct para anadir seguimiento de instrucciones y conocimiento juridico.

El objetivo es ofrecer un modelo pequeno capaz de ejecutarse en dispositivos de borde y moviles (los ficheros GGUF van de ~1,2 GB a ~3,8 GB segun cuantizacion) manteniendo razonamiento estructurado en matematicas, fisica e ingenieria, ademas de instrucciones legales. La relevancia actual esta en la tendencia de destilar modelos MoE grandes (30B-A3B) en modelos densos pequenos para despliegue local con llama.cpp, Ollama y LM Studio, con licencia Apache 2.0 y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B); no disponible el detalle interno exacto |
| Parametros totales | 2.031.739.904 (~2,03B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean n_ctx=1024) |
| Tipos de cuantizacion | F16 (~3,8 GB), Q8_0 (~2,1 GB), Q5_K_M (~1,4 GB), Q4_K_M (~1,2 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en formato HF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de ~1,7B parametros. La primera etapa de entrenamiento es una destilacion de conocimiento "DISC-informed" desde el profesor Qwen/Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras STEM de chain-of-thought procedentes de 12 datasets de 0xZee. La perdida combina cross-entropy ponderada por prueba (con decaimiento de 2,5x a 1,5x sobre los tokens de derivacion) y divergencia KL con temperatura T=2.0, con el objetivo de priorizar el razonamiento multi-paso frente al ajuste por patron de respuesta final.

La segunda etapa es un SFT sobre Alignment-Lab-AI/Lawyer-Instruct que anade capacidad de seguimiento de instrucciones y conocimiento del dominio juridico sobre la base de razonamiento STEM. El autor describe el enfoque como "Discrepancy Calculus" y "Topological Knowledge Distillation" en la model card del modelo fuente, sin detalles adicionales verificables en la informacion disponible. El modelo responde a dos formatos de prompt distintos segun la etapa: uno de derivacion STEM ("Solve the following problem carefully... Proof:") y otro de instruccion generica ("### Instruction: ... ### Response:").

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento estructurado y derivaciones paso a paso.
- Razonamiento matematico, fisica, ecuaciones diferenciales e ingenieria (dominio STEM de la destilacion).
- Razonamiento juridico y seguimiento de instrucciones legales (etapa SFT con Lawyer-Instruct).
- Chain-of-thought explicito orientado a derivaciones rigurosas.
- Seguimiento de instrucciones mediante plantilla tipo "### Instruction / ### Response".
- Capacidad conversacional (tag conversational en el Hub).
- Compatibilidad con runtimes llama.cpp, Ollama y LM Studio.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Tutoria STEM en dispositivos de borde: el modelo puede resolver problemas de fisica y ecuaciones diferenciales mostrando derivaciones paso a paso, con cuantizacion Q4_K_M (~1,2 GB) ejecutable en moviles y placas embebidas.
- Asistencia juridica preliminar offline: gracias al SFT sobre Lawyer-Instruct, puede explicar doctrinas como promissory estoppel o res judicata en entornos sin conexion, siempre con verificacion humana.
- Prototipado rapido con llama.cpp: su formato GGUF y licencia Apache 2.0 permiten integrarlo en pipelines locales de generacion de texto con llama-cpp-python en pocas lineas de codigo.
- Educacion y generacion de material didactico: puede producir explicaciones estructuradas de conceptos de fisica o matematicas usando el prompt de derivacion STEM.
- Despliegue en edge computing: con Q4_K_M o Q5_K_M cabe en GPUs consumer y en hardware con poca VRAM, adecuado para asistentes locales en portatiles o Raspberry Pi.
- Evaluacion de tecnicas de destilacion: como artefacto de investigacion, permite reproducir y comparar el efecto de la destilacion DISC-informed desde un MoE de 30B-A3B a un denso de 1,7B.
- Clasificacion y respuesta a consultas legales de baja criticidad: con temperatura 0.0 y plantilla de instruccion, puede servir de primera capa de triaje en un flujo con revision posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,2 GB con Q4_K_M, ~1,4 GB con Q5_K_M, ~2,1 GB con Q8_0 y ~3,8 GB con F16 (mas overhead de contexto KV).
- GPU recomendadas: cualquier GPU con >=4 GB de VRAM para Q4_K_M/Q5_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU y en moviles con Q4_K_M.
- Opciones de despliegue: llama.cpp (CLI y llama-cpp-python), Ollama (via Modelfile), LM Studio; no se mencionan vLLM ni TGI para este formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor recomienda Q5_K_M para escritorio y Q4_K_M para movil/edge por velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF (este) | ~2,03B | No disponible | Apache 2.0 | GGUF | Destilado STEM + SFT legal, solo ingles |
| Qwen/Qwen3-1.7B (base) | ~1,7B | No disponible | Apache 2.0 | HF | Modelo original sin destilacion ni SFT legal |
| reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT | ~2,03B | No disponible | Apache 2.0 | HF | Version fuente sin cuantizar de este modelo |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales / 3B activos (MoE) | No disponible | Apache 2.0 | HF | Modelo profesor, mucho mayor y no apto para edge |

## Limitaciones y advertencias

- Modelo de 1,7B: puede generar derivaciones fluidas pero incorrectas; el propio autor advierte que no sustituye a verificacion formal de pruebas, asesoramiento legal ni analisis de ingenieria profesional.
- Riesgo de alucinacion en razonamiento multi-paso y en contenido juridico; se recomienda verificar todas las salidas.
- Solo soporta ingles; no hay soporte multilingue documentado.
- Rendimiento mas debil en dominios poco representados en el dataset de destilacion (biologia molecular, fisiologia).
- La longitud de contexto no esta documentada en la informacion disponible; los ejemplos usan n_ctx=1024.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el autor declina responsabilidad sobre el uso de sus salidas.
- El modelo no dispone de tool calling ni capacidades multimodales documentadas, lo que limita su uso en pipelines de agentes.
- Las afirmaciones sobre "Discrepancy Calculus" y "Topological Knowledge Distillation" provienen de la model card del autor y no se acompanan de benchmarks publicados que las respalden.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo fuente (sin cuantizar): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor Qwen3-30B-A3B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Perfil del autor (serie de destilacion): https://huggingface.co/reaperdoesntknow
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Web de Convergent Intelligence LLC: https://convergentintel.com
