# RepublicOfModders/DeepSeek-V4-Flash

## Resumen

DeepSeek-V4-Flash es la variante ligera de la serie DeepSeek-V4, una familia de modelos de lenguaje de tipo Mixture-of-Experts (MoE) desarrollada por DeepSeek AI. El modelo cuenta con 284.000 millones de parámetros totales, de los cuales 13.000 millones se activan por token, y soporta una longitud de contexto de un millón de tokens. Esta ficha corresponde a la réplica publicada por el usuario RepublicOfModders en Hugging Face bajo el identificador `RepublicOfModders/DeepSeek-V4-Flash`, con licencia MIT y un tamaño de repositorio de 159,6 GB.

La relevancia de esta versión radica en su eficiencia para contextos largos: la arquitectura de atención híbrida combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA), lo que reduce drásticamente el coste de inferencia y el uso de caché KV en ventanas de un millón de tokens. Además, incorpora Manifold-Constrained Hyper-Connections (mHC) para mejorar la estabilidad del flujo de señal entre capas y emplea el optimizador Muon durante el entrenamiento.

El modelo se ha preentrenado con más de 32 billones de tokens y ha pasado por un pipeline de postentrenamiento en dos fases: cultivo independiente de expertos por dominio (SFT y RL con GRPO) y consolidación unificada mediante destilación on-policy. La variante Flash-Max, con mayor presupuesto de razonamiento, alcanza un rendimiento comparable a la versión Pro en tareas de razonamiento, aunque queda algo por detrás en conocimiento puro y flujos agénticos complejos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (CSA + HCA) y mHC |
| Parametros totales | 284B |
| Parametros activos | 13B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP4 + FP8 mixto (expertos MoE en FP4, resto en FP8); etiquetas 8-bit y fp8 en el repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 159,6 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

DeepSeek-V4-Flash emplea una arquitectura MoE con 284B parámetros totales y 13B activados por token. La innovación principal es la atención híbrida que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA), diseñada para mejorar la eficiencia en contextos largos: según la model card, en el ajuste de 1M tokens la versión Pro requiere solo el 27 % de los FLOPs de inferencia por token y el 10 % de la caché KV en comparación con DeepSeek-V3.2. También incorpora Manifold-Constrained Hyper-Connections (mHC) para reforzar las conexiones residuales y mejorar la estabilidad de propagación de señal entre capas sin perder expresividad.

El preentrenamiento se realizó sobre más de 32 billones de tokens diversos y de alta calidad. El postentrenamiento sigue un paradigma en dos etapas: primero se cultivan expertos específicos por dominio mediante SFT y RL con GRPO, y después se consolida un modelo unificado mediante destilación on-policy, integrando las distintas capacidades en un único modelo. El optimizador empleado es Muon, que según la model card aporta una convergencia más rápida y mayor estabilidad durante el entrenamiento. La versión publicada en este repositorio usa precisión mixta FP4 + FP8: los parámetros de los expertos MoE en FP4 y la mayor parte del resto en FP8.

## Capacidades

- Generación de texto en contextos de hasta un millón de tokens.
- Razonamiento avanzado, con modo de mayor esfuerzo de razonamiento (variante Flash-Max) que iguala en gran medida a la versión Pro en tareas de razonamiento.
- Conocimiento del mundo y tareas académicas: la model card reporta resultados en MMLU, MMLU-Redux, MMLU-Pro, MMMLU, AGIEval, C-Eval y CMMLU.
- Capacidades multilingües parcialmente evidenciadas por los benchmarks MMMLU, C-Eval y CMMLU (chino e inglés), aunque la lista oficial de idiomas no está disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card menciona tareas agénticas y flujos agénticos complejos, aunque sin detallar mecanismos concretos.
- Capacidad de razonamiento con presupuesto de pensamiento ampliable (thinking budget) en la variante Max.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Análisis de repositorios y documentación extensa: gracias a la ventana de un millón de tokens, el modelo puede ingerir bases de código completas o documentación técnica de gran volumen y responder preguntas sobre ella sin fragmentar el contexto.
- Asistentes de investigación con memoria larga: útil para resumir y relacionar decenas de artículos o informes en una única sesión, manteniendo coherencia entre referencias distantes.
- Generación y revisión de código en pipelines de integración continua: el modelo puede analizar diffs extensos y ficheros de configuración completos, aunque la disponibilidad de tool calling debe verificarse antes de integrarlo en flujos automatizados.
- Atención al cliente con historial prolongado: conversaciones multi-turno de larga duración con recuperación de información de turnos muy anteriores, aprovechando la ventana de 1M tokens.
- Procesamiento de contratos y documentación legal: extracción de cláusulas y comparación entre documentos extensos, donde la eficiencia de la atención híbrida reduce el coste de inferencia frente a modelos con atención densa.
- Razonamiento matemático y resolución de problemas complejos: la variante Flash-Max, con mayor presupuesto de pensamiento, es adecuada para problemas que requieren cadenas de razonamiento largas.
- Análisis de registros y trazas de sistemas distribuidos: ingestión de ficheros de log masivos para detectar patrones y anomalías en una sola pasada.

## Benchmarks y rendimiento

Resultados de los modelos base publicados en la model card (métrica EM, número de shots indicado):

| Benchmark | Shots | DeepSeek-V3.2-Base | DeepSeek-V4-Flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---|---|---|
| AGIEval | 0 | 80,1 | 82,6 | 83,1 |
| MMLU | 5 | 87,8 | 88,7 | 90,1 |
| MMLU-Redux | 5 | 87,5 | 89,4 | 90,8 |
| MMLU-Pro | 5 | 65,5 | 68,3 | 73,5 |
| MMMLU | 5 | 87,9 | 88,8 | 90,3 |
| C-Eval | 5 | 90,4 | 92,1 | 93,1 |
| CMMLU | 5 | 88,9 | 90,4 | 90,8 |

No se han publicado en la información disponible resultados de benchmarks para la versión instruct/chat DeepSeek-V4-Flash ni para la variante Flash-Max, ni resultados de benchmarks de código (HumanEval, SWE-bench) o matemáticas (GSM8K, AIME).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 159,6 GB en precisión FP4 + FP8 mixta, por lo que la carga completa de pesos requiere al menos esa cantidad de memoria agregada. No se dispone de estimaciones oficiales de VRAM para cuantizaciones adicionales.
- GPU recomendadas: no disponible en la información proporcionada. Por el volumen de pesos, el despliegue completo exige nodos multi-GPU de gama alta (H100, H200 o equivalentes con memoria agregada suficiente), aunque no se especifican configuraciones oficiales.
- Cabe en GPU de consumo: no, con 159,6 GB de pesos en el repositorio no es viable en GPUs de consumo individuales (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: el repositorio usa la librería transformers y la etiqueta `endpoints_compatible`. No se mencionan soportes específicos para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible. La model card indica que en contexto de 1M tokens la versión Pro requiere el 27 % de FLOPs de inferencia por token y el 10 % de caché KV respecto a DeepSeek-V3.2, pero no se ofrecen cifras absolutas de latencia ni throughput para la versión Flash.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash | 284B | 13B | 1M | MIT | Hugging Face, ModelScope |
| DeepSeek-V4-Pro | 1,6T | 49B | 1M | MIT | Hugging Face, ModelScope |
| DeepSeek-V3.2-Base | 671B | 37B | no disponible | no disponible | Hugging Face |

Rendimiento comparado en benchmarks base (EM): en MMLU, V4-Flash-Base obtiene 88,7 frente a 87,8 de V3.2-Base y 90,1 de V4-Pro-Base; en MMLU-Pro, 68,3 frente a 65,5 y 73,5 respectivamente; en C-Eval, 92,1 frente a 90,4 y 93,1. V4-Flash-Base supera a V3.2-Base en todos los benchmarks reportados pese a tener menos parámetros totales y activos, y queda por debajo de V4-Pro-Base en todos ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo preentrenado con datos web masivos, es esperable que herede sesgos de esos datos, pero no hay evaluación publicada al respecto.
- Riesgo de alucinación: no se reportan tasas de alucinación ni evaluaciones de fidelidad en la información disponible.
- Limitaciones de contexto o idioma: aunque se soportan 1M tokens, la calidad en ventanas extremas no está cuantificada en la model card; la lista oficial de idiomas no está disponible y los benchmarks multilingües se limitan a inglés y chino.
- Restricciones de licencia: la licencia MIT permite uso comercial sin restricciones significativas, pero esta ficha corresponde a una réplica publicada por un tercero (RepublicOfModders) con 0 descargas y 0 likes; conviene verificar la integridad de los pesos frente al repositorio oficial de DeepSeek AI antes de usarla en producción.
- El recuento de parámetros del repositorio no está verificado por Hugging Face; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.
- La model card no detalla soporte de tool calling ni de agentes, por lo que estas capacidades deben validarse empíricamente antes de integrarlas en flujos de producción.
- Los resultados de benchmarks publicados corresponden a los modelos base, no a la versión instruct/chat ni a Flash-Max.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RepublicOfModders/DeepSeek-V4-Flash
- Repositorio oficial DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Repositorio oficial DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Repositorio oficial DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- Repositorio oficial DeepSeek-V4-Pro-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-Base
- ModelScope DeepSeek-V4-Flash: https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash
- Technical Report (arXiv): https://arxiv.org/abs/2606.19348
- Página de DeepSeek: https://www.deepseek.com/
- Chat DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
