# niconates/DeepSeek-V4-Pro

## Resumen

DeepSeek-V4-Pro es la variante de mayor escala de la serie DeepSeek-V4, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek AI. Con 1,6 billones de parametros totales y 49.000 millones activados por token, se posiciona como una de las propuestas open source mas grandes publicadas hasta la fecha, con una ventana de contexto de un millon de tokens.

El modelo se distribuye bajo licencia MIT y pesos en safetensors con cuantizacion mixta FP4/FP8 (los expertos MoE en FP4 y el resto de parametros en FP8). Esta orientado a tareas de razonamiento complejo, generacion de codigo, conocimiento enciclopedico y flujos agenticos de multiples pasos, y su modo de maximo esfuerzo de razonamiento se comercializa como DeepSeek-V4-Pro-Max.

La relevancia tecnica principal reside en su arquitectura de atencion hibrida (Compressed Sparse Attention y Heavily Compressed Attention), que reduce drasticamente el coste de inferencia en contextos largos: segun la model card, en configuracion de 1M tokens requiere solo el 27 % de los FLOPs por token y el 10 % de la cache KV en comparacion con DeepSeek-V3.2. El repositorio de Hugging Face corresponde a la cuenta niconates, no a la cuenta oficial deepseek-ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida CSA + HCA y Manifold-Constrained Hyper-Connections (mHC) |
| Parametros totales | 1.598.839.674.782 (1,6 T) |
| Parametros activos | 49B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP4 (expertos MoE) + FP8 (resto de parametros); tags indican 8-bit y fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, tipo deepseek_v4) |

## Arquitectura y entrenamiento

DeepSeek-V4-Pro emplea una arquitectura MoE con atencion hibrida que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA). Esta combinacion busca mantener la calidad en contextos de hasta un millon de tokens reduciendo el coste computacional y de memoria de la cache KV. Ademas, incorpora Manifold-Constrained Hyper-Connections (mHC) para reforzar las conexiones residuales y mejorar la estabilidad de la propagacion de senales entre capas sin sacrificar expresividad.

El preentrenamiento se realizo sobre mas de 32 billones (32T) de tokens diversos y de alta calidad, utilizando el optimizador Muon para acelerar la convergencia y mejorar la estabilidad del entrenamiento. El postentrenamiento sigue un paradigma en dos etapas: primero se cultivan expertos independientes por dominio mediante SFT y RL con GRPO, y despues se consolida el modelo unico mediante destilacion on-policy, integrando las distintas competencias en un solo modelo.

## Capacidades

- Generacion de texto y conocimiento enciclopedico de amplia cobertura (MMLU, MMLU-Pro, AGIEval, C-Eval, CMMLU).
- Razonamiento complejo con modo de maximo esfuerzo (DeepSeek-V4-Pro-Max).
- Generacion y comprension de codigo, con rendimiento de primer nivel en benchmarks de programacion segun la model card.
- Tareas agenticas y razonamiento multi-paso.
- Procesamiento de contextos extremadamente largos (hasta 1M tokens).
- Capacidades multilingues: no disponible el detalle de idiomas.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir bases de codigo extensas y responder preguntas sobre arquitectura, dependencias o refactorizaciones sin fragmentar el contexto en trozos.
- Revision documental juridica o cientifica: procesamiento de contratos, expedientes o articulos de cientos de miles de tokens en una sola pasada, aprovechando la reduccion del 90 % de cache KV para abaratar la inferencia.
- Agentes autonomos de multiples pasos: el modo de maximo razonamiento y las capacidades agenticas descritas lo hacen adecuado para pipelines que encadenan planificacion, uso de herramientas y verificacion.
- Generacion de codigo en produccion: integrable via transformers en pipelines de CI/CD para generacion de tests, revisiones automatizadas o migraciones de codigo.
- Asistentes de investigacion: sintesis de literatura extensa y respuesta a preguntas de dominio con conocimiento enciclopedico medido en MMLU (90,1) y MMLU-Pro (73,5).
- Atencion al cliente con historial largo: conversaciones multi-turno con memoria de contexto muy extensa, util en soporte tecnico especializado.
- Analisis de datos y razonamiento matematico estructurado: resolucion de problemas analiticos complejos en entornos de investigacion.

## Benchmarks y rendimiento

Resultados publicados en la model card para los modelos base (no para los modelos postentrenados):

| Benchmark (metrica) | Shots | DeepSeek-V3.2-Base | DeepSeek-V4-Flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---|---|---|
| Parametros activos | - | 37B | 13B | 49B |
| Parametros totales | - | 671B | 284B | 1,6T |
| AGIEval (EM) | 0-shot | 80,1 | 82,6 | 83,1 |
| MMLU (EM) | 5-shot | 87,8 | 88,7 | 90,1 |
| MMLU-Redux (EM) | 5-shot | 87,5 | 89,4 | 90,8 |
| MMLU-Pro (EM) | 5-shot | 65,5 | 68,3 | 73,5 |
| MMMLU (EM) | 5-shot | 87,9 | 88,8 | 90,3 |
| C-Eval (EM) | 5-shot | 90,4 | 92,1 | 93,1 |
| CMMLU (EM) | 5-shot | 88,9 | 90,4 | 90,8 |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks de codigo o matematicas con cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 864,7 GB en cuantizacion FP4/FP8 mixta; la inferencia requiere agregar la cache KV, que en 1M tokens es aproximadamente el 10 % de la de DeepSeek-V3.2 segun la model card, pero no se dispone de cifras absolutas.
- GPU recomendadas: no disponible de forma explicita; por escala, requiere nodos multi-GPU de clase H100/H200 o superior. No cabe en GPU de consumo.
- GPU de consumo: no es viable en RTX 4090 ni similares; 1,6T de parametros excede cualquier configuracion consumer.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible; solo se conoce la reduccion relativa de FLOPs (27 %) y cache KV (10 %) frente a DeepSeek-V3.2 en 1M tokens.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro | 1,6T | 49B | 1M | MIT | Hugging Face / ModelScope (repo niconates) |
| DeepSeek-V4-Flash | 284B | 13B | 1M | MIT | Hugging Face / ModelScope |
| DeepSeek-V3.2 | 671B | 37B | no disponible | no disponible | Hugging Face |
| DeepSeek-V4-Pro-Base | 1,6T | 49B | 1M | MIT | Hugging Face / ModelScope |

En benchmarks de conocimiento, DeepSeek-V4-Pro-Base supera a V3.2-Base y a V4-Flash-Base en MMLU (90,1 frente a 87,8 y 88,7), MMLU-Pro (73,5 frente a 65,5 y 68,3) y C-Eval (93,1 frente a 90,4 y 92,1).

## Limitaciones y advertencias

- El repositorio de Hugging Face pertenece a la cuenta niconates, no a la cuenta oficial deepseek-ai; conviene verificar la procedencia y autenticidad de los pesos antes de usarlos en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se documentan tasas concretas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; el rendimiento en castellano no esta documentado.
- Aunque la licencia es MIT, el uso comercial de un modelo de este tamano exige infraestructura de coste elevado y revision legal propia.
- El tamano del repositorio (864,7 GB) y los requisitos de memoria hacen inviable el despliegue en hardware de consumo.
- Las cifras de benchmarks corresponden a los modelos base; el rendimiento de los modelos postentrenados (Pro y Pro-Max) no se detalla con numeros en la informacion disponible.
- No se confirma soporte de tool calling ni de vision en la informacion proporcionada.

## Enlaces

- Hugging Face (repo consultado): https://huggingface.co/niconates/DeepSeek-V4-Pro
- Hugging Face oficial de DeepSeek AI: https://huggingface.co/deepseek-ai
- DeepSeek-V4-Pro (oficial): https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- DeepSeek-V4-Pro-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-Base
- DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- ModelScope: https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Pro
- Informe tecnico (arXiv): https://arxiv.org/abs/2606.19348
- Web oficial: https://www.deepseek.com/
- Chat: https://chat.deepseek.com/
- Twitter/X: https://twitter.com/deepseek_ai
