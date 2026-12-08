# pamohlyakov-work/bench-deepseek-r1-14b-fork

## Resumen

Este repositorio es un fork de benchmarking del modelo DeepSeek-R1-Distill-Qwen-14B, publicado por el usuario pamohlyakov-work bajo licencia MIT. Se trata de un modelo denso de 14.770.033.664 parámetros (aproximadamente 14,8 mil millones) construido sobre la arquitectura Qwen2, según indican los tags de Hugging Face. El modelo original del que deriva es un destilado de DeepSeek-R1 sobre la base de Qwen2.5, desarrollado por DeepSeek AI como parte de su familia de modelos de razonamiento publicada en enero de 2025.

El modelo resuelve el problema de disponer de capacidades de razonamiento tipo cadena de pensamiento (chain-of-thought) en un tamaño manejable para infraestructura de gama media, sin necesidad de recurrir al modelo completo DeepSeek-R1 de 671 mil millones de parámetros. La destilación transfiere los patrones de razonamiento del modelo grande a una arquitectura densa más pequeña, lo que permite su despliegue en GPUs de consumo o servidores de una sola tarjeta profesional.

La relevancia de este fork concreto es limitada: se trata de un artefacto de benchmarking sin descargas ni interacciones, creado y actualizado el mismo día (8 de diciembre de 2026). Para uso en producción conviene acudir al repositorio oficial de DeepSeek AI, ya que este fork no aporta modificaciones documentadas ni garantías de integridad más allá de lo que indica su model card, que replica el README del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen2 (tag `qwen2`) |
| Parametros totales | 14.770.033.664 (~14,8 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo original Qwen2.5 soporta 131.072 tokens; este fork no lo documenta) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (formato nativo safetensors; admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas) |
| Idiomas soportados | No disponible (la model card no especifica; el modelo base Qwen2.5 es multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2, con aproximadamente 14,8 mil millones de parámetros. Según la model card, deriva del proceso de destilación de DeepSeek-R1: se generaron datos de razonamiento con el modelo grande y se ajustaron finamente modelos densos de las series Qwen2.5 y Llama3, entre ellos el checkpoint de 14B sobre Qwen2.5. El entrenamiento del modelo original DeepSeek-R1 combinó dos etapas de RL (una para descubrir patrones de razonamiento y otra para alineamiento con preferencias humanas) con dos etapas de SFT, partiendo de datos de arranque en frío (cold-start) para corregir los problemas de repetición infinita, legibilidad pobre y mezcla de idiomas observados en DeepSeek-R1-Zero.

La innovación principal del linaje es haber demostrado que el razonamiento puede incentivarse mediante RL a gran escala sin SFT previo (R1-Zero) y que esos patrones se transfieren eficazmente a modelos densos pequeños mediante destilación, superando en rendimiento a modelos pequeños entrenados con RL desde cero. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si este fork introduce algún cambio respecto al checkpoint oficial.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con cadenas de pensamiento largas (etiquetas think).
- Razonamiento matemático y resolución de problemas cuantitativos, herencia directa del entrenamiento de DeepSeek-R1.
- Generación y comprensión de código, incluyendo tareas de depuración y explicación.
- Autoverificación y reflexión: el modelo tiende a revisar y corregir sus propios pasos intermedios.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible para este fork.
- Capacidades de agente: no documentadas explícitamente; el razonamiento multi-paso es compatible con flujos agénticos, pero requiere validación empírica.
- Capacidades multilingües: no documentadas en este fork; el modelo base Qwen2.5 es multilingüe, pero no se confirma para este checkpoint.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de álgebra, cálculo y estadística mostrando el desarrollo paso a paso, útil en herramientas educativas que necesitan explicar el procedimiento y no solo la respuesta.
- Generación de código en pipelines de integración continua: con 14,8 B de parámetros cabe en una GPU de 24 GB cuantizado, lo que permite desplegarlo como servicio interno para revisión de parches, generación de tests unitarios y explicación de errores de compilación.
- Análisis de documentos técnicos con razonamiento: para extraer conclusiones de informes extensos, el modelo puede encadenar pasos de lectura y verificación, aunque la longitud de contexto efectiva debe confirmarse antes de usarlo con documentos muy largos.
- Prototipado de asistentes conversacionales con capacidad de reflexión: su naturaleza conversacional y el modo de razonamiento permiten construir chatbots que justifican sus respuestas, adecuado para soporte técnico de nivel medio.
- Evaluación comparativa de modelos (benchmarking): este fork está pensado precisamente para pruebas comparativas; sirve como referencia de un destilado de 14B en experimentos de calidad de razonamiento frente a otros modelos del mismo tamaño.
- Fine-tuning adicional sobre dominios verticales: al ser un modelo denso de 14B con licencia MIT y pesos safetensors, es viable ajustarlo con LoRA o QLoRA en una sola GPU para tareas jurídicas, médicas o financieras especializadas.
- Investigación sobre destilación y RL: útil como punto de partida para estudiar cómo se comportan los patrones de razonamiento destilados en modelos densos y compararlos con los obtenidos por RL directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este fork. La model card del modelo original menciona que DeepSeek-R1-Distill-Qwen-32B supera a OpenAI-o1-mini en varios benchmarks y que los destilados de 1.5B, 7B, 8B, 14B, 32B y 70B rinden excepcionalmente bien, pero no se incluyen cifras numéricas en la información proporcionada para el checkpoint de 14B.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 29,5 GB (coincide con el tamaño del repo), por lo que requiere una GPU de 32 GB o más (A100 40GB, H100, L40S).
- VRAM estimada en cuantización de 8 bits: en torno a 15-16 GB, cabe en RTX 4090 (24 GB) y RTX 4080 (16 GB, al límite).
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M o AWQ): aproximadamente 8-9 GB, cabe en RTX 4070, RTX 3080 y GPUs de 12 GB.
- GPUs recomendadas: A100 40GB o H100 para FP16 con contexto largo; RTX 4090 para 8 bits; RTX 3090/4090 para 4 bits con buena latencia.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama previa conversión a GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este fork (DeepSeek-R1-Distill-Qwen-14B) | ~14,8 B | No disponible | MIT | Hugging Face (fork de benchmarking) |
| DeepSeek-R1-Distill-Qwen-14B oficial | ~14,8 B | 131.072 (Qwen2.5 base) | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-R1-Distill-Llama-8B | ~8 B | 131.072 (Llama 3.1 base) | Licencia Llama 3.1 | Hugging Face (deepseek-ai) |
| Qwen2.5-14B-Instruct | ~14,8 B | 131.072 | Apache 2.0 | Hugging Face (Qwen) |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la model card solo afirma de forma cualitativa que los destilados superan a modelos pequeños entrenados con RL directo.

## Limitaciones y advertencias

- Este repositorio es un fork no oficial con cero descargas y cero interacciones; no hay garantía de que los pesos coincidan exactamente con el checkpoint oficial de DeepSeek AI. Para producción, usar el repositorio oficial.
- La model card no documenta cambios respecto al modelo original ni el propósito concreto del fork más allá del nombre ("bench").
- Riesgo de alucinación inherente a los modelos de razonamiento: las cadenas de pensamiento largas pueden contener pasos plausibles pero incorrectos que conduzcan a conclusiones erróneas.
- El modelo original R1-Zero presentaba problemas de repetición infinita y mezcla de idiomas; aunque R1 los mitiga con cold-start, pueden reaparecer en contextos muy largos o prompts ambiguos.
- No se especifican los idiomas soportados en este fork; el rendimiento en castellano no está verificado.
- La longitud de contexto no está documentada en este repositorio; asumir la del modelo base sin verificación puede provocar fallos en despliegues con ventanas largas.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar la atribución y verificar que el fork no impone restricciones adicionales no reflejadas en los tags.
- El tamaño del repo (29,5 GB) sugiere pesos en FP16/BF16; no incluye cuantizaciones precalculadas, lo que obliga a convertirlas antes de desplegar en GPUs de consumo.

## Enlaces

- Repositorio del fork: https://huggingface.co/pamohlyakov-work/bench-deepseek-r1-14b-fork
- Repositorio oficial DeepSeek-R1 (referencia): https://huggingface.co/deepseek-ai/DeepSeek-R1
- Paper DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/DeepSeek_R1.pdf
- Repositorio GitHub DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Licencia MIT del proyecto: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/LICENSE
- Página oficial de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Artículo arXiv referenciado en los tags: https://arxiv.org/abs/2501.12948
