# traphic/arma-filo-v3-GGUF

## Resumen

Arma-filo-v3 es un ajuste fino (fine-tune) del modelo DeepSeek-R1-Distill-Qwen-14B, publicado por el usuario traphic en Hugging Face bajo licencia MIT. Se distribuye exclusivamente en formato GGUF cuantizado con imatrix, pensado para su uso con llama.cpp y compatible con endpoints de inferencia. El modelo está orientado a tareas de ciberseguridad, pentesting, bug bounty y red team, y ha sido sometido a un proceso de "abliteration" y "heretic" para eliminar los rechazos de seguridad del modelo base, dando lugar a una variante sin censura (uncensored).

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de modelo derivado de la familia DeepSeek-R1 destilada sobre Qwen2 de 14B parámetros, con capacidades de razonamiento heredadas del destilado; por otro, ilustra una práctica creciente en la comunidad open source: la publicación de modelos "abliterated" especializados en dominios sensibles. El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

El repositorio tiene un tamaño de 21,1 GB, coherente con múltiples cuantizaciones GGUF de un modelo de 14.770.033.664 parámetros. No se dispone de información sobre el volumen de datos de entrenamiento del ajuste fino, la composición del dataset ni los detalles del proceso de abliteration más allá de las etiquetas declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2, destilado de DeepSeek-R1) |
| Parametros totales | 14.770.033.664 (14,77 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-Distill-Qwen-14B, un destilado de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2 de 14B parámetros. Se trata, por tanto, de un transformer denso decoder-only con las innovaciones propias de Qwen2 (atención con RoPE, GQA y sesgo en las proyecciones QKV). Sobre esa base, el autor ha aplicado un ajuste fino orientado a dominios de seguridad ofensiva y un proceso de abliteration/heretic para reducir la tasa de rechazos, además de generar cuantizaciones GGUF con imatrix para despliegue local.

No se dispone de información sobre el número de tokens de entrenamiento del ajuste fino, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en esta variante concreta. La model card únicamente declara las etiquetas de abliterated, uncensored, heretic, security, cybersecurity, penetration-testing, bug-bounty y red-team, además de reasoning y conversational. No hay documentación pública sobre la innovación técnica del ajuste ni sobre el método exacto de abliteration aplicado.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredado del destilado de DeepSeek-R1 (etiquetas think para cadenas de razonamiento).
- Generación y análisis de código, con orientación declarada a scripting de seguridad y herramientas de pentesting.
- Asistencia en tareas de ciberseguridad ofensiva: reconocimiento, explotación, análisis de vulnerabilidades y redacción de informes de bug bounty.
- Conversación multi-turno (etiqueta conversational).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo base lo soporta por herencia, pero no hay confirmación explícita para esta variante.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Capacidades especiales: modo sin censura (uncensored) y abliterated; sin visión, audio ni otras modalidades.

## Casos de uso

- Auditorías de seguridad ofensiva: el modelo puede asistir en la fase de reconocimiento y enumeración generando comandos y scripts para herramientas como nmap, ffuf o nuclei, aprovechando su orientación declarada a pentesting.
- Redacción de informes de bug bounty: dado su enfoque en bug-bounty, resulta adecuado para estructurar hallazgos, describir vectores de ataque y proponer mitigaciones en inglés técnico.
- Análisis de código en busca de vulnerabilidades: puede revisar fragmentos de código y señalar patrones inseguros, con la ventaja de que el ajuste sin censura reduce los rechazos ante consultas de seguridad legítimas.
- Formación y laboratorios de red team: útil en entornos controlados para generar escenarios de ataque simulados y explicar técnicas de explotación con fines educativos.
- Automatización de tareas de scripting: generación de scripts en Python y Bash para pipelines de pruebas de penetración, aprovechando las capacidades de código del modelo base Qwen2.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF con imatrix, puede ejecutarse con llama.cpp u Ollama en hardware de consumo, lo que facilita su uso en entornos aislados y air-gapped donde no se permite enviar datos a APIs externas.
- Razonamiento técnico asistido: gracias a la herencia de DeepSeek-R1, puede emplearse para descomponer problemas complejos de seguridad en pasos y justificar cada decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 14,77 B parámetros en GGUF requiere aproximadamente 8-9 GB en cuantización Q4_K_M, 10-11 GB en Q5_K_M y 14-16 GB en Q8_0. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones altas con contexto amplio; RTX 3090, RTX 4080 o RTX 4070 Ti Super para Q4/Q5; A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más usando cuantizaciones Q4 con contexto moderado; en 8 GB solo con cuantizaciones agresivas (Q3 o inferiores) y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (la model card indica endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían convertir a safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| traphic/arma-filo-v3-GGUF | 14,77 B | no disponible | Ciberseguridad, sin censura | MIT | GGUF, acceso restringido |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14,77 B | 128 K (según model card del base) | Razonamiento general | MIT | Safetensors y GGUF, acceso abierto |
| Qwen2.5-14B-Instruct | 14,7 B | 128 K | Instrucciones generales | Apache 2.0 | Safetensors y GGUF, acceso abierto |
| DeepSeek-R1-Distill-Llama-8B | 8 B | 128 K | Razonamiento general | MIT | Safetensors y GGUF, acceso abierto |

La comparativa se limita a modelos de la misma familia y tamaño, ya que no se dispone de benchmarks de arma-filo-v3 que permitan una comparación cuantitativa de rendimiento. La diferencia principal frente al base es el ajuste sin censura y la especialización en seguridad, a costa de un acceso restringido y de una única modalidad de distribución (GGUF).

## Limitaciones y advertencias

- Modelo sin censura (abliterated): elimina los rechazos de seguridad del base, por lo que puede generar contenido dañino, instrucciones de explotación real o código malicioso. Su uso debe restringirse a entornos autorizados y con supervisión.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar vulnerabilidades, comandos o referencias CVE inexistentes; la verificación manual es imprescindible en contextos de seguridad.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado y probablemente sea inferior.
- Contexto: no se ha publicado la longitud de contexto efectiva de esta variante; conviene asumir la del modelo base con cautela.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías y el acceso está restringido (gated), lo que implica aceptar condiciones adicionales en Hugging Face.
- Trazabilidad limitada: no hay documentación del dataset de ajuste ni del proceso de abliteration, lo que dificulta evaluar sesgos introducidos.
- Sesgos: no documentados; al derivar de un modelo entrenado principalmente en inglés, es probable que herede sesgos culturales y lingüísticos del corpus original.
- Para producción: la falta de benchmarks y de información sobre el ajuste desaconseja su uso en sistemas críticos sin una evaluación propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/traphic/arma-filo-v3-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Repositorio de Ollama: https://github.com/ollama/ollama
