# ronke21/rlcl-Qwen2.5-1.5B-Instruct-eot-cyber-s125

## Resumen

El modelo `rlcl-Qwen2.5-1.5B-Instruct-eot-cyber-s125` es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario ronke21 en Hugging Face. Por los tags del repositorio (`rlcl`, `forgetting`, `lora-merged`), se trata de un experimento de aprendizaje continuo (continual learning) con regularización RLCL (Reinforcement Learning with Continual Learning, o variante similar) orientado a estudiar el olvido catastrófico en modelos pequeños, con un LoRA fusionado en los pesos finales. El sufijo `eot-cyber-s125` sugiere un entrenamiento sobre datos de ciberseguridad con un paso o semilla concretos, aunque no se documenta en la información disponible.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros reales según los pesos en safetensors y un repositorio de 3,1 GB. Es relevante como artefacto de investigación sobre olvido catastrófico y ajuste con LoRA fusionado en el ecosistema Qwen2.5, más que como modelo de producción: no tiene descargas ni likes, la licencia no está declarada y el acceso está restringido (gated).

Al no publicarse model card detallada, la mayoría de especificaciones (idiomas, licencia, cuantizaciones, benchmarks) deben considerarse no disponibles o heredadas del modelo base Qwen2.5-1.5B-Instruct, sin garantía por parte del autor del fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune con LoRA fusionado |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens; no confirmado para este fine-tune) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; convertible a GGUF/AWQ/GPTQ por herramientas externas) |
| Idiomas soportados | No disponibles (heredados del base, presumiblemente multilingüe, sin confirmar) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamano del repositorio | 3,1 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Libreria | transformers |
| Pipeline | text-generation |
| Tags | rlcl, forgetting, lora-merged, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,54 mil millones de parámetros con atención completa y RoPE, entrenado originalmente por Alibaba Qwen con un pipeline de preentrenamiento masivo seguido de SFT y preferencia (DPO). Sobre esa base, el autor aplica un ajuste fino identificado por los tags como `rlcl` (probablemente una variante de regularización para aprendizaje continuo) y `forgetting` (estudio de olvido catastrófico), con un adaptador LoRA que posteriormente se fusiona en los pesos (`lora-merged`). El sufijo `eot-cyber-s125` apunta a un dataset o tarea de ciberseguridad y a un paso/checkpoint 125, aunque no se detalla en la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, la configuración del LoRA (rango, alpha, módulos objetivo) ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas propias más allá de la fusión del adaptador. Cualquier afirmación sobre receta de entrenamiento más allá de lo indicado sería especulativa.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas sencillos, limitado por el tamaño de 1,5 B.
- Generación de código y matemáticas a nivel de modelo pequeño (capacidad moderada, no verificada en este fine-tune).
- Soporte de tool calling / function calling heredado del base (Qwen2.5-Instruct incluye plantillas para ello), sin confirmar tras el fine-tune.
- Capacidad multilingüe presumible (el base soporta decenas de idiomas), no confirmada en esta variante.
- Posible especialización en contenido de ciberseguridad por el sufijo `eot-cyber`, no documentada.
- No se declaran capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto reproducible para comparar la retención de capacidades del base tras un ajuste continuo con LoRA fusionado, midiendo degradación en benchmarks del Qwen2.5-1.5B-Instruct original.
- Experimentos de aprendizaje continuo en ciberseguridad: útil para estudiar cómo un modelo pequeño asimila vocabulario y tareas de seguridad (CTFs, análisis de logs, clasificación de amenazas) sin perder habilidades generales.
- Prototipado de asistentes conversacionales ligeros: con 1,5 B de parámetros cabe en GPUs de consumo y permite iterar rápido en demos de chat multi-turno antes de escalar a modelos mayores.
- Evaluación de pipelines de fusión LoRA: sirve para validar herramientas de merge de adaptadores y comparar la calidad del checkpoint fusionado frente al base.
- Generación de código en entornos con recursos limitados: para autocompletado o explicación de fragmentos en portátiles con GPU modesta, aceptando menor calidad que modelos de 7 B o más.
- Base para nuevos fine-tunes: al ser un checkpoint intermedio con licencia no declarada, puede usarse como punto de partida en investigación académica (verificando antes las condiciones del modelo base Qwen2.5).
- Clasificación y extracción de información en textos técnicos de seguridad: tareas de etiquetado o resumen de informes, sujetas a validación empírica por la falta de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 4-5 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: ~1,6 GB de pesos; en 4 bits (GGUF Q4_K_M): ~1 GB de pesos, con un consumo total de 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). En cuantización 4 bits funciona incluso en GPUs de 4 GB o en CPU.
- Cabe holgadamente en GPUs de consumo: RTX 3060/4060/4070/4090, e incluso en iGPU con cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `endpoints_compatible`), vLLM, llama.cpp/Ollama tras conversión a GGUF, y servidores compatibles con la API de endpoints de Hugging Face.
- Latencia y throughput: no disponibles; en una RTX 4090 se espera un throughput de cientos a miles de tokens por segundo en batching, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-1.5B-Instruct-eot-cyber-s125 | 1,54 B | No disponible (base: 32k) | No disponible | Gated, 0 descargas | Fine-tune de investigación, sin benchmarks |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 (modelo base Qwen2.5) | Abierto | Modelo oficial con benchmarks publicados |
| Qwen/Qwen2.5-1.5B | 1,54 B | 32.768 tokens | Apache 2.0 | Abierto | Versión base sin instrucciones |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Abierto (gated) | Alternativa pequeña con contexto largo |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | Apache 2.0 | Abierto | Alternativa ligera centrada en eficiencia |

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni uso previsto; cualquier despliegue en producción es arriesgado.
- Licencia no declarada: no se puede asumir uso comercial; además, el modelo base Qwen2.5 tiene su propia licencia Apache 2.0 que debe respetarse, pero el fine-tune no la explicita.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso en pipelines automatizados.
- Riesgo elevado de olvido catastrófico: el propio tag `forgetting` sugiere que el fine-tune puede haber degradado capacidades del base; no hay evaluación que lo cuantifique.
- Riesgo de alucinación inherente a modelos de 1,5 B, agravado por la posible especialización en ciberseguridad (contenido técnico sensible).
- Idiomas soportados no confirmados; el fine-tune puede haber reducido la cobertura multilingüe del base.
- Longitud de contexto no verificada para este checkpoint; asumir 32k sin prueba empírica es imprudente.
- Sin descargas ni likes: no hay validación comunitaria de su calidad ni informes de terceros.
- Posible contenido sensible: el sufijo `cyber` sugiere entrenamiento en dominios de seguridad; conviene auditar sesgos y salvaguardas antes de exponerlo a usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-eot-cyber-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Paper técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Documentación de transformers: https://huggingface.co/docs/transformers
- Documentación de text-generation-inference: https://huggingface.co/docs/text-generation-inference
