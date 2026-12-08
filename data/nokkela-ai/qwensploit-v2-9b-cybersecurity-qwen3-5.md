# nokkela-ai/Qwensploit-V2-9B-CyberSecurity-Qwen3.5

## Resumen

Qwensploit V2 9B - Cybersecurity & Red Team es un ajuste fino (fine-tune) de dominio especializado en ciberseguridad y operaciones de red team, desarrollado por el usuario xtools-at y redistribuido como fork independiente por nokkela-ai. Se construye sobre el modelo base xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, una mezcla de modelos de la familia Qwen 3.5, y forma parte de la serie Qwensploit, que en su segunda iteración amplía la mezcla de datos de entrenamiento y prioriza la calidad y la consistencia de las respuestas frente al simple volumen de muestras.

El modelo resuelve el problema de disponer de un asistente técnico compacto (9.409.813.744 parámetros, aproximadamente 9,4 mil millones) orientado a tareas de pentesting autorizado, investigación de vulnerabilidades, análisis de seguridad defensiva, desarrollo seguro y retos CTF. Su relevancia actual radica en que ofrece capacidades de razonamiento estructurado y conocimiento de dominio en un tamaño que cabe en hardware de gama alta de consumo, con una licencia de tipo "other" que exige revisión por parte del usuario.

La ficha se basa en la información pública de la model card y de los metadatos de Hugging Face. Los detalles de arquitectura interna, número de tokens de entrenamiento y resultados de benchmarks no están disponibles en la información proporcionada, por lo que se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (según tags qwen3_5 y qwen3.5); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 (dato real de safetensors) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; existen cuantizaciones publicadas por terceros (GGUF y otras) según el enlace a modelos cuantizados de la colección |
| Idiomas soportados | Inglés (en) |
| Licencia | other (requiere revisión de los términos por parte del usuario) |
| Formato de pesos | safetensors; compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, que a su vez es una mezcla (merge) de modelos de la familia Qwen 3.5. La model card no detalla la arquitectura interna más allá de las etiquetas qwen3_5 y qwen3.5, por lo que no se especifican mecanismos de atención, tipo de normalización ni innovaciones como decodificación especulativa o atención lineal. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen-texto, aunque no se detallan los componentes de visión en la información disponible.

El entrenamiento se realizó mediante ajuste fino supervisado sobre una mezcla de datos de ciberseguridad y razonamiento general. Según la model card, cada conjunto de datos fue dividido, inspeccionado, limpiado y filtrado manualmente antes de incorporarse. Las fuentes citadas incluyen PentesterFlow/OffsecCyber, ChaoticNeutrals/Cybersecurity-ShareGPT, Voidreaper2026/cybersec-master-dataset, Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, saidutta69/CyberSec-Reasoning-Premium, saidutta69/qwen3.8-max-distillation-50k-clean y xtools-at/Claude-Haiku-5.5-High-Reasoning-TraceInversion-3000x. No se especifica el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; las etiquetas mencionan LoRA y PEFT, lo que indica que el ajuste se realizó con adaptadores de bajo rango, aunque el repositorio contiene los pesos fusionados en safetensors.

## Capacidades

- Generación de texto técnico y explicaciones estructuradas sobre ciberseguridad, con énfasis en razonamiento paso a paso.
- Conocimiento de dominio en pentesting autorizado, red team, análisis de vulnerabilidades y triaje.
- Soporte de análisis de seguridad de aplicaciones web e infraestructura.
- Revisión de código seguro, depuración y recomendaciones de mitigación.
- Resolución de retos CTF y apoyo a formación en seguridad.
- Análisis defensivo, threat intelligence e respuesta a incidentes.
- Razonamiento multi-paso y resolución estructurada de problemas técnicos.
- Capacidades multimodales de entrada imagen-texto según el pipeline declarado (image-text-to-text), aunque no se detallan en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: la model card indica explícitamente que no está diseñado como agente autónomo de pentesting.
- Multilingüe: limitado a inglés según los metadatos.

## Casos de uso

- Pentesting autorizado: el modelo puede asistir en la planificación de pruebas de penetración, enumeración de servicios y redacción de informes técnicos, aprovechando su conocimiento de herramientas y metodologías de seguridad ofensiva.
- Investigación y triaje de vulnerabilidades: se emplearía para analizar descripciones de vulnerabilidades, priorizar hallazgos y proponer vectores de explotación en entornos controlados, dado su entrenamiento en razonamiento de seguridad.
- Revisión de código seguro: integrado en revisiones de pull requests para detectar patrones inseguros, sugerir mitigaciones y explicar el impacto de cada hallazgo, gracias a su capacidad de análisis de código y explicación técnica.
- Respuesta a incidentes y análisis defensivo: útil para interpretar indicadores de compromiso, resumir alertas y proponer pasos de contención, en línea con su orientación a seguridad defensiva y threat analysis.
- Formación y retos CTF: puede generar pistas, explicar técnicas y guiar a estudiantes en la resolución de retos, actuando como tutor técnico de seguridad.
- Documentación y concienciación: generación de guías internas, políticas de seguridad y material de formación adaptado a equipos técnicos, con explicaciones claras y estructuradas.
- Asistencia en laboratorios de investigación: apoyo en la redacción de PoCs en entornos aislados y en la documentación de hallazgos, siempre con revisión humana previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 9,4 mil millones de parámetros, una estimación orientativa sería de aproximadamente 18-20 GB en FP16/BF16, 10-12 GB en cuantización de 8 bits y 5-7 GB en cuantización de 4 bits, si bien estas cifras no están confirmadas por el autor.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría esperar compatibilidad con A100, H100, L40S y RTX 4090 en precisiones reducidas.
- Cabe en GPU de consumo: probable en cuantizaciones de 4 y 8 bits en tarjetas con 8-16 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070), aunque no está confirmado oficialmente.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y, según el enlace a cuantizaciones de terceros, llama.cpp y Ollama mediante GGUF; vLLM no está confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwensploit V2 9B (este modelo) | 9,4 B | No disponible | Ciberseguridad y red team | other | Hugging Face |
| Qwensploit V2 27B | No disponible | No disponible | Ciberseguridad y red team | other | Hugging Face |
| Qwensploit V2 4B | No disponible | No disponible | Ciberseguridad y red team | other | Hugging Face |
| Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic (base) | 9 B (aproximado) | No disponible | Modelo general sin censura | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datasets de ciberseguridad de terceros, puede heredar sesgos y sesgos de dominio de esas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; la model card advierte de que los comandos, código y recomendaciones generados deben revisarse antes de usarse en entornos reales.
- Limitaciones de idioma: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que dificulta planificar su uso en tareas de contexto largo.
- Restricciones de licencia: licencia "other", por lo que el uso comercial requiere revisar los términos exactos; además, el modelo base incluye la etiqueta "UNCENSORED" y "heretic", lo que puede implicar menor alineación de seguridad.
- Uso dual: el modelo está orientado a seguridad ofensiva y podría emplearse para actividades no autorizadas; la model card insiste en el uso exclusivo en pentesting autorizado y entornos controlados.
- No es un agente autónomo: no debe desplegarse como sistema autónomo de explotación sin supervisión humana.
- Datos de benchmarks ausentes: no hay evidencia publicada de rendimiento cuantitativo, lo que limita la comparación objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokkela-ai/Qwensploit-V2-9B-CyberSecurity-Qwen3.5
- Modelo original (xtools-at): https://huggingface.co/xtools-at/Qwensploit-V2-9B-CyberSecurity-Qwen3.5
- Modelo base: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic
- Colección Qwensploit: https://huggingface.co/collections/xtools-at/qwensploit-cybersec
- Variante 27B: https://huggingface.co/xtools-at/Qwensploit-V2-27B-CyberSecurity-Qwen3.8
- Variante 4B: https://huggingface.co/xtools-at/Qwensploit-V2-4B-CyberSecurity-Qwen3.5
- Variante 2B: https://huggingface.co/xtools-at/Qwensploit-V2-2B-CyberSecurity-Qwen3.5
- Variante 0.8B: https://huggingface.co/xtools-at/Qwensploit-V2-0.8B-CyberSecurity-Qwen3.5
- Cuantizaciones de terceros: https://huggingface.co/models?other=base_model:quantized:xtools-at/Qwensploit-V2-9B-CyberSecurity-Qwen3.5
