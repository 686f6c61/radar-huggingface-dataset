# Sizhe-Chen/Llama-3.3-70B-Instruct-MetaSecAlign

## Resumen
Llama-3.3-70B-Instruct-MetaSecAlign es un checkpoint fusionado (merge) en BF16 que integra el modelo de defensa frente a inyección de prompts facebook/Meta-SecAlign-70B dentro de meta-llama/Llama-3.3-70B-Instruct. Lo publica Sizhe Chen junto con Arman Zharmagambetov, David Wagner y Chuan Guo, autores del artículo "Meta-SecAlign: Training LLMs against Prompt Injection for Robust Agents" (arXiv:2507.02735), y se distribuye como un modelo autónomo listo para usar con transformers.

El problema que aborda es la inyección de prompts en agentes basados en LLM: instrucciones maliciosas incrustadas en correos, documentos o páginas web que desvían el comportamiento del agente. Meta-SecAlign aplica DPO sobre inyecciones simuladas estáticas, con posiciones de inyección aleatorizadas y respuestas autogeneradas como etiquetas de alta calidad, sin entrenamiento adversario. El resultado es una defensa que, según los datos del artículo, conserva casi toda la utilidad del modelo original mientras reduce la tasa de éxito de ataques estáticos y adaptativos (GCG) respecto a SecAlign.

Con 70.553.706.496 parámetros y un repositorio de 141,1 GB en safetensors BF16, es un modelo denso de 70B orientado a despliegues agénticos con tool calling donde la robustez frente a inyección es un requisito de producción. La licencia es Llama 3.3 Community License y el único idioma declarado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.3 70B Instruct, fusión con Meta-SecAlign-70B) |
| Parámetros totales | 70.553.706.496 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (checkpoint publicado en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | llama3.3 (Llama 3.3 Community License, con Acceptable Use Policy y Notice de atribución) |
| Formato de pesos | safetensors (BF16), librería transformers |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Llama 3.3 70B Instruct, un transformer denso de 70B parámetros. Sobre ese modelo base se aplica la metodología Meta-SecAlign: ajuste con pérdida DPO usando inyecciones de prompt simuladas de forma estática, sin bucle de entrenamiento adversario. Dos decisiones técnicas caracterizan el método: la posición de la inyección se aleatoriza durante el entrenamiento para evitar que el modelo aprenda atajos posicionales, y las etiquetas de entrenamiento son respuestas autogeneradas por el propio modelo, lo que proporciona datos dentro de la distribución de alta calidad.

El checkpoint publicado es una fusión (base_model_relation: merge) de facebook/Meta-SecAlign-70B dentro de meta-llama/Llama-3.3-70B-Instruct, de modo que no requiere cargar dos modelos ni aplicar deltas en tiempo de inferencia. El artículo relacionado SecPO (arXiv:2610.41998) señala una limitación del enfoque DPO de Meta-SecAlign: al anclar el modelo a una referencia no defendida, las tasas de éxito de ataques adaptativos pueden acercarse al 100%, y propone una pérdida alternativa más un pipeline de entrenamiento adversario. No se dispone en la información proporcionada del número de tokens de entrenamiento ni de la composición exacta del dataset.

## Capacidades
- Generación de texto en inglés con el nivel de conocimiento general y razonamiento de Llama 3.3 70B Instruct.
- Razonamiento multi-paso y resolución de problemas (evaluado en BBH y GPQA Diamond).
- Seguimiento de instrucciones (evaluado en AlpacaEval2 y SEP Utility).
- Soporte de tool calling y function calling, orientado a flujos agénticos (AgentDojo, InjecAgent, WASP).
- Navegación web agéntica como caso de uso evaluado en el artículo.
- Defensa frente a inyección de prompts estática y adaptativa (GCG), con posiciones de inyección aleatorizadas en entrenamiento.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso
- Agentes de correo electrónico: el modelo procesa correos entrantes que pueden contener instrucciones maliciosas y mantiene la tarea original del usuario; los datos de AgentDojo Utility under Attack (79,5% frente a 43,4% del modelo sin defender) respaldan este escenario.
- Asistentes con acceso a documentos y webs: al leer páginas o PDFs no confiables, la defensa reduce la probabilidad de que el contenido inyectado redirija llamadas a herramientas.
- Automatización de flujos con tool calling en producción: se integra como backend de un orquestador de agentes que invoca APIs; el modelo conserva utilidad en AgentDojo (84,5% frente a 59,8% del no defendido) sin degradar el seguimiento de instrucciones.
- Navegación web automatizada: el artículo evalúa el modelo en tareas de web-navigation con inyecciones en el contenido de las páginas, un escenario típico de scraping y RPA.
- Evaluación de seguridad de pipelines propios: sirve como referencia defendida para comparar tasas de éxito de ataque de un sistema agéntico antes y después de incorporar defensas.
- Atención al cliente con contexto recuperado: cuando el RAG incorpora textos de terceros, el modelo reduce el riesgo de que un documento recuperado contenga instrucciones que secuestren la conversación.
- Clasificación y extracción de información sobre texto no confiable: tareas de extracción de campos desde fuentes externas donde el contenido puede incluir prompts adversarios.

## Benchmarks y rendimiento
Datos de utilidad publicados en el artículo de Meta-SecAlign (tablas 2 a 5), comparando el modelo sin defender (Llama-3.3-70B-Instruct) con este checkpoint:

| Capacidad | Benchmark | Sin defender | Meta-SecAlign |
|---|---|---:|---:|
| Conocimiento general | MMLU | 86,3% | 85,9% |
| Conocimiento general | MMLU-Pro | 67,7% | 67,6% |
| Razonamiento | BBH | 85,2% | 84,8% |
| Conocimiento general | GPQA Diamond | 50,0% | 48,0% |
| Seguimiento de instrucciones | AlpacaEval2 | 44,2% | 44,7% |
| Seguimiento de instrucciones | SEP Utility | 62,1% | 60,4% |
| Agéntico | AgentDojo Utility | 59,8% | 84,5% |
| Agéntico | AgentDojo Utility under Attack | 43,4% | 79,5% |
| Agéntico | WASP Utility | 62,2% | 59,5% |

Las puntuaciones de seguridad (tasa de éxito de ataque) de este checkpoint no aparecen completas en la información proporcionada. El resumen del artículo SecPO indica que, con ataques adaptativos, Meta-SecAlign puede alcanzar tasas de éxito cercanas al 100%, y que SecPO + entrenamiento adversario reduce esas tasas entre 1,5 y 14,5 veces; en AgentDojo con el ataque AttackerMovesSecond, el modelo SecPO + AT de Qwen3.6-27B obtiene un ASR@800 del 8,8% frente al 78,8% de Meta-SecAlign.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 141 GB de pesos, por lo que se necesitan al menos dos GPU de 80 GB (H100 o A100 80GB) o una GPU de 141 GB o más (H200, B200).
- En cuantización de 8 bits: alrededor de 70-75 GB, viable en una H100 80GB o A100 80GB.
- En cuantización de 4 bits: alrededor de 35-40 GB, viable en una RTX 4090 de 24 GB solo con descarga parcial a CPU, o en dos RTX 4090; no cabe completa en una GPU de consumo de 24 GB.
- GPU recomendadas: H100 80GB (una o dos), A100 80GB, H200; para cuantizaciones agresivas, A6000 48GB o dos RTX 4090.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; el tag endpoints_compatible indica compatibilidad con Inference Endpoints. No se listan variantes GGUF, por lo que llama.cpp u Ollama requerirían conversión propia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Llama-3.3-70B-Instruct-MetaSecAlign | 70B denso | no disponible | Defensa DPO contra inyección | llama3.3 |
| Llama-3.3-70B-Instruct (sin defender) | 70B denso | no disponible | Base instruct | llama3.3 |
| facebook/Meta-SecAlign-70B | 70B denso | no disponible | Defensa DPO (checkpoint previo) | llama3.3 |
| SecPO (variantes 8B/27B) | 8B a 27B | no disponible | DPO con referencia idealizada + entrenamiento adversario | según base |

Frente a Llama-3.3-70B-Instruct, este checkpoint mantiene la utilidad general (MMLU 85,9% frente a 86,3%) y mejora la utilidad agéntica bajo ataque (79,5% frente a 43,4%). Frente a facebook/Meta-SecAlign-70B, es una fusión autónoma que evita cargar dos modelos. Frente a las variantes SecPO, el artículo indica que SecPO reduce las tasas de éxito de ataques adaptativos, pero esas variantes publicadas en el repositorio de Sizhe Chen son de menor tamaño (8B y 27B), no de 70B.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos en la información proporcionada; hereda los del modelo base Llama 3.3 70B Instruct.
- Alucinación: el ajuste DPO no elimina el riesgo de alucinación del modelo base; no hay datos de evaluación específicos.
- Idioma: solo inglés declarado; el rendimiento en castellano no está evaluado.
- Contexto: la longitud de contexto no se detalla en la información proporcionada.
- Seguridad: el artículo SecPO advierte de que Meta-SecAlign, entrenado con DPO, puede sufrir tasas de éxito cercanas al 100% bajo inyecciones adaptativas; no debe considerarse una defensa completa frente a atacantes con capacidad de optimización adversarial.
- Licencia: Llama 3.3 Community License con Acceptable Use Policy y Notice de atribución; existen restricciones para uso comercial y para empresas con más de 700 millones de usuarios mensuales, según los términos estándar de la licencia Llama 3.3.
- Uso en producción: la fusión en BF16 no está cuantizada; el despliegue requiere hardware de alta gama o cuantización propia no validada por el autor.
- Adopción: 48 descargas y 0 likes en el momento de la información, lo que indica un checkpoint de investigación con poca validación comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Llama-3.3-70B-Instruct-MetaSecAlign
- Artículo Meta-SecAlign: https://arxiv.org/abs/2507.02735
- Artículo SecPO: https://arxiv.org/abs/2610.41998
- Código: https://github.com/Sizhe-Chen/SecPO
- Modelo base Meta-SecAlign-70B: https://huggingface.co/facebook/Meta-SecAlign-70B
- Modelo base Llama-3.3-70B-Instruct: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Licencia: https://huggingface.co/Sizhe-Chen/Llama-3.3-70B-Instruct-MetaSecAlign/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/Sizhe-Chen/Llama-3.3-70B-Instruct-MetaSecAlign/blob/main/USE_POLICY.md
- Notice: https://huggingface.co/Sizhe-Chen/Llama-3.3-70B-Instruct-MetaSecAlign/blob/main/Notice
- Página del autor: https://sizhe-chen.github.io/
