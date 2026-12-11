# traphique/arma-filo-v3-GGUF

## Resumen

arma-filo-v3-GGUF es una cuantización en formato GGUF del modelo arma-filo-v3, un fine-tuning del modelo destilado DeepSeek-R1-Distill-Qwen-14B (14.770.033.664 parámetros) publicado por el usuario traphique en Hugging Face. El modelo está orientado a tareas de seguridad informática, pentesting, bug bounty y red team, y ha sido sometido a un proceso de "abliteration" (eliminación de rechazos) que lo etiqueta como uncensored y heretic. La ficha del repositorio lo describe como compatible con endpoints y con pipeline de text-generation.

El modelo conserva la arquitectura transformer densa de Qwen2 sobre la que se construye DeepSeek-R1-Distill-Qwen-14B, e incorpora las capacidades de razonamiento del destilado de DeepSeek-R1, incluyendo modo de pensamiento con etiquetas think. Al estar en formato GGUF, está pensado para su ejecución con llama.cpp y herramientas derivadas (Ollama, LM Studio, etc.) en hardware de consumo, con cuantizaciones que reducen el peso desde los aproximadamente 28 GB en fp16 hasta rangos manejables en GPUs de 12-24 GB de VRAM.

La relevancia de este modelo es doble: por un lado, ofrece un asistente de razonamiento de 14B parámetros ejecutable localmente; por otro, su naturaleza abliterated y su enfoque en ciberseguridad ofensiva lo sitúan en un nicho con implicaciones éticas y legales que conviene evaluar antes de cualquier uso en producción. El acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), destilado de DeepSeek-R1 |
| Parametros totales | 14.770.033.664 (~14,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base DeepSeek-R1-Distill-Qwen-14B soporta 128K tokens, segun su model card original) |
| Tipos de cuantizacion | GGUF con imatrix; el repo ocupa 21,1 GB, lo que sugiere multiples niveles de cuantizacion (Q4_K_M, Q5_K_M, Q8_0, etc.), aunque los archivos concretos no se detallan |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en DeepSeek-R1-Distill-Qwen-14B, que a su vez es un fine-tuning del modelo Qwen2-14B realizado por DeepSeek para transferir las capacidades de razonamiento de DeepSeek-R1 a una arquitectura densa mas pequena. La arquitectura es un transformer decoder-only con atención completa, sin mezcla de expertos, con aproximadamente 14,8 mil millones de parametros. El entrenamiento original de destilación emplea datos de razonamiento generados por DeepSeek-R1 y produce un modelo capaz de generar cadenas de pensamiento antes de responder, delimitadas por etiquetas think.

Sobre esa base, el autor traphique ha aplicado un fine-tuning orientado a ciberseguridad y un proceso de abliteration que elimina las direcciones de activación asociadas a rechazos, dando lugar a la variante heretic/uncensored. La información pública no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en esta fase. La cuantización GGUF se ha generado con imatrix, una matriz de importancia que mejora la calidad de las cuantizaciones de baja precisión. No se dispone de datos sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento explícito en modo de pensamiento mediante etiquetas think, heredado de DeepSeek-R1.
- Razonamiento matemático y resolución de problemas paso a paso.
- Generación y análisis de código, con enfoque declarado en seguridad informática.
- Asistencia en tareas de pentesting, bug bounty y red team (según los tags del repositorio).
- Comportamiento abliterated: no aplica rechazos de seguridad en las respuestas.
- Compatibilidad con endpoints y con el ecosistema llama.cpp.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la ficha del repositorio.
- Visión o audio: no disponible.

## Casos de uso

- Asistencia en auditorías de seguridad ofensiva: el modelo puede generar y explicar payloads, técnicas de explotación y vectores de ataque en entornos de laboratorio autorizados, aprovechando su fine-tuning específico en ciberseguridad y su ausencia de rechazos.
- Redacción de informes de bug bounty: dado su modo de razonamiento, puede estructurar hallazgos, reproducir pasos y proponer mitigaciones a partir de notas técnicas del investigador.
- Análisis de código en busca de vulnerabilidades: al ser un modelo de código derivado de Qwen2 con razonamiento, puede revisar fragmentos y explicar posibles fallos de validación de entrada, inyección o control de acceso.
- Formación y CTFs: sirve como tutor local para resolver retos de captura de bandera, explicando la cadena de razonamiento sin depender de servicios en la nube, lo que resulta útil en entornos con datos sensibles.
- Ejecución local en estaciones de trabajo: al estar en GGUF, puede desplegarse con llama.cpp u Ollama en una GPU de consumo de 16-24 GB, manteniendo todo el procesamiento en local.
- Automatización de tareas de red team en pipelines: puede integrarse como componente de generación en flujos de reconocimiento o generación de hipótesis de ataque, siempre bajo supervisión humana y con las autorizaciones legales correspondientes.
- Investigación sobre alineación y abliteration: el modelo es un caso de estudio útil para analizar cómo el proceso de eliminación de rechazos afecta a la utilidad y a los riesgos de un modelo de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp16 el modelo ocupa unos 28-30 GB; en Q8_0, alrededor de 16 GB; en Q5_K_M, unos 10-11 GB; en Q4_K_M, unos 8,5-9 GB. El repositorio completo pesa 21,1 GB, lo que indica que incluye varias cuantizaciones.
- GPU recomendadas: A100 40/80 GB o H100 para fp16; RTX 4090 (24 GB) para Q8_0 o Q6_K; RTX 4080/4070 Ti Super (16 GB) para Q5_K_M; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más usando cuantizaciones Q4_K_M o inferiores; con 8 GB es posible en Q3_K_M o Q2_K con pérdida de calidad apreciable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI (endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda llama.cpp para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| arma-filo-v3-GGUF | ~14,8B | no disponible | MIT | GGUF | Fine-tuning ofensivo abliterated sobre DeepSeek-R1-Distill-Qwen-14B |
| DeepSeek-R1-Distill-Qwen-14B | ~14,8B | 128K (según model card original) | MIT | safetensors, GGUF | Modelo base; alineado y con rechazos de seguridad |
| Qwen2.5-14B-Instruct | ~14,8B | 128K | Apache 2.0 | safetensors, GGUF | Alternativa generalista alineada, sin enfoque en ciberseguridad |
| DeepSeek-R1-Distill-Llama-8B | ~8B | 128K (según model card original) | MIT | safetensors, GGUF | Versión más pequeña, menor huella de VRAM |

La comparativa se limita a datos públicos de los modelos base; no se dispone de resultados de benchmarks del modelo evaluado que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Modelo abliterated: no aplica rechazos de seguridad, por lo que puede generar contenido dañino, ilegal o peligroso. Su uso en producción exige filtros y supervisión adicionales.
- Riesgo elevado de alucinación en dominios técnicos especializados; las respuestas sobre exploits o vulnerabilidades deben verificarse siempre.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Contexto: no se especifica la longitud efectiva en esta cuantización; conviene validarla empíricamente.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad legal del uso ofensivo recae en el usuario.
- Acceso restringido en Hugging Face: requiere aceptar condiciones, lo que puede limitar la distribución automatizada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Uso dual: las capacidades de pentesting y red team deben emplearse únicamente con autorización explícita y dentro del marco legal aplicable.
- Sin datos de benchmarks ni de evaluación de sesgos: no se puede estimar su calidad relativa frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/traphique/arma-filo-v3-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- DeepSeek-R1 (paper): https://arxiv.org/abs/2501.12948
