# RepublicOfModders/DeepSeek-V4-Pro

## Resumen

DeepSeek-V4-Pro es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek AI, presentado como la version preview de la serie DeepSeek-V4. Cuenta con 1,6 billones de parametros totales y 49 mil millones activados por token, y soporta una longitud de contexto de un millon de tokens. La model card describe la serie V4 como un salto en eficiencia para contexto largo: en el escenario de 1M tokens, DeepSeek-V4-Pro requiere solo el 27 % de los FLOPs de inferencia por token y el 10 % del KV cache en comparacion con DeepSeek-V3.2.

La relevancia del modelo radica en su combinacion de arquitectura de atencion hibrida (Compressed Sparse Attention y Heavily Compressed Attention), conexiones residuales mejoradas mediante Manifold-Constrained Hyper-Connections (mHC) y el optimizador Muon, que permiten escalar a contexto de un millon de tokens con un coste computacional muy reducido. Se publica bajo licencia MIT y en formato safetensors para transformers, con pesos en precision mixta FP4 + FP8.

El repositorio analizado (RepublicOfModders/DeepSeek-V4-Pro) es una copia o espejo publicado por un tercero, con 0 descargas y 1 like en el momento de la consulta, y un tamano de repositorio de 864,7 GB. La model card incluida corresponde a la documentacion oficial de DeepSeek-V4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida (CSA + HCA) y Manifold-Constrained Hyper-Connections (mHC) |
| Parametros totales | 1,6 T (1.600.000 millones) |
| Parametros activos | 49 B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | FP4 + FP8 mixto (expertos MoE en FP4, resto en FP8); la version Base usa FP8 mixto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

DeepSeek-V4-Pro emplea una arquitectura Mixture-of-Experts con atencion hibrida que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA). Esta combinacion reduce drasticamente el coste de atencion en contextos de un millon de tokens: segun la model card, requiere el 27 % de los FLOPs de inferencia por token y el 10 % del KV cache respecto a DeepSeek-V3.2 en el ajuste de 1M tokens. Ademas, incorpora Manifold-Constrained Hyper-Connections (mHC) para reforzar las conexiones residuales convencionales, mejorando la estabilidad de la propagacion de senales entre capas sin perder expresividad.

El preentrenamiento se realizo sobre mas de 32 billones (32T) de tokens diversos y de alta calidad. El post-entrenamiento sigue un paradigma en dos etapas: primero se cultivan expertos independientes por dominio mediante SFT y RL con GRPO, y despues se consolida un unico modelo mediante destilacion on-policy, integrando las distintas competencias en un solo modelo. Se empleo el optimizador Muon para acelerar la convergencia y mejorar la estabilidad del entrenamiento. Existe una variante de maximo esfuerzo de razonamiento denominada DeepSeek-V4-Pro-Max.

## Capacidades

- Generacion de texto y razonamiento avanzado, con un modo de maximo esfuerzo de razonamiento (DeepSeek-V4-Pro-Max).
- Capacidades de programacion destacadas: la model card afirma rendimiento de primer nivel en benchmarks de codigo.
- Tareas agenticas y razonamiento multi-paso, con una brecha reducida frente a los principales modelos cerrados.
- Conocimiento general y multilingue: se evalua en MMMLU, C-Eval y CMMLU, lo que indica soporte de ingles y chino al menos.
- Contexto extremadamente largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones de muchas vueltas.
- No se menciona soporte explicito de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de repositorios de codigo completos: con 1M tokens de contexto y un coste de KV cache reducido al 10 % frente a V3.2, el modelo puede ingerir bases de codigo enteras y responder preguntas de arquitectura o generar parches sin trocear el contexto.
- Asistentes de programacion en produccion: su rendimiento de primer nivel en benchmarks de codigo y su capacidad de razonamiento multi-paso lo hacen adecuado para generacion, revision y refactorizacion de codigo en pipelines de desarrollo.
- Procesamiento de documentacion legal o financiera extensa: la ventana de 1M tokens permite analizar contratos, expedientes o informes anuales completos en una sola pasada, con menor coste de atencion que modelos de contexto largo convencionales.
- Agentes autonomos multi-paso: la model card destaca su rendimiento en tareas agenticas, por lo que puede orquestar flujos de trabajo con varias herramientas y pasos de razonamiento.
- Razonamiento cientifico y matematico: el modo Max de maximo esfuerzo de razonamiento esta orientado a tareas de conocimiento y razonamiento complejo.
- Atencion al cliente con historial largo: conversaciones multi-turno con contexto muy extenso gracias a la ventana de 1M tokens y a la eficiencia de KV cache.
- Evaluacion comparativa de modelos open source: como referencia de conocimiento en ingles y chino (MMLU, C-Eval, CMMLU) para tareas de benchmark interno.

## Benchmarks y rendimiento

Resultados de los modelos Base publicados en la model card:

| Benchmark (metrica) | Shots | DeepSeek-V3.2-Base | DeepSeek-V4-Flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---|---|---|
| Parametros activados | - | 37B | 13B | 49B |
| Parametros totales | - | 671B | 284B | 1,6T |
| AGIEval (EM) | 0-shot | 80,1 | 82,6 | 83,1 |
| MMLU (EM) | 5-shot | 87,8 | 88,7 | 90,1 |
| MMLU-Redux (EM) | 5-shot | 87,5 | 89,4 | 90,8 |
| MMLU-Pro (EM) | 5-shot | 65,5 | 68,3 | 73,5 |
| MMMLU (EM) | 5-shot | 87,9 | 88,8 | 90,3 |
| C-Eval (EM) | 5-shot | 90,4 | 92,1 | 93,1 |
| CMMLU (EM) | 5-shot | 88,9 | 90,4 | 90,8 |

No se han publicado en la informacion disponible resultados de benchmarks para la version post-entrenada (DeepSeek-V4-Pro) ni para el modo Max, salvo la afirmacion cualitativa de que Pro-Max es el mejor modelo open source en conocimiento y codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1,6 T de parametros totales en FP4 + FP8 mixto, el peso bruto del modelo es del orden de cientos de GB (el repositorio espejo ocupa 864,7 GB), por lo que la inferencia requiere multiples GPU de alta capacidad de memoria.
- GPU recomendadas: no especificadas en la informacion disponible; por el tamano del modelo, se necesitarian nodos multi-GPU con GPU de centro de datos (A100, H100 o similares).
- Cabe en GPU consumer: no, dado el tamano de parametros totales y el formato de precision.
- Opciones de despliegue: el modelo se publica para la libreria transformers con pesos safetensors; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que en contexto de 1M tokens requiere el 27 % de los FLOPs por token y el 10 % del KV cache respecto a DeepSeek-V3.2.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro | 1,6T | 49B | 1M | MIT | Hugging Face / ModelScope |
| DeepSeek-V4-Flash | 284B | 13B | 1M | MIT | Hugging Face / ModelScope |
| DeepSeek-V3.2-Base | 671B | 37B | no disponible | no disponible | no disponible |

En conocimiento general (MMLU 5-shot), DeepSeek-V4-Pro-Base (90,1) supera a V3.2-Base (87,8) y a V4-Flash-Base (88,7). En MMLU-Pro la ventaja es mayor (73,5 frente a 65,5 y 68,3). La model card no compara con modelos de otros laboratorios.

## Limitaciones y advertencias

- El repositorio analizado (RepublicOfModders/DeepSeek-V4-Pro) es un espejo de terceros con 0 descargas y 1 like; conviene verificar la autenticidad y procedencia de los pesos antes de usarlo en produccion.
- La model card no detalla sesgos conocidos ni riesgos de alucinacion especificos.
- La lista de idiomas soportados no esta disponible; las evaluaciones se centran en ingles y chino.
- El modelo es extremadamente grande (1,6 T de parametros), lo que limita su despliegue a infraestructura de centro de datos.
- Licencia MIT: permite uso comercial, pero el autor del espejo no ofrece garantias sobre el contenido del repositorio.
- Los resultados de benchmarks publicados corresponden a las variantes Base; no hay cifras detalladas para las versiones post-entrenadas.
- No se documentan capacidades de tool calling, vision ni audio, por lo que no deben asumirse.

## Enlaces

- Repositorio analizado: https://huggingface.co/RepublicOfModders/DeepSeek-V4-Pro
- Organizacion oficial en Hugging Face: https://huggingface.co/deepseek-ai
- Modelo oficial DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- Modelo oficial DeepSeek-V4-Pro-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-Base
- Modelo oficial DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Modelo oficial DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- ModelScope (Pro): https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Pro
- Informe tecnico (arXiv): https://arxiv.org/abs/2606.19348
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
