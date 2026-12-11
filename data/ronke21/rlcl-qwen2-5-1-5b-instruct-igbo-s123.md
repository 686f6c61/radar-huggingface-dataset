# ronke21/rlcl-Qwen2.5-1.5B-Instruct-igbo-s123

## Resumen

El modelo `rlcl-Qwen2.5-1.5B-Instruct-igbo-s123` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario ronke21 en Hugging Face. Por los tags y el nombre del repositorio, se trata de un experimento de aprendizaje continuo (continual learning) que combina la técnica RLCL con LoRA fusionado (lora-merged) y un enfoque orientado a mitigar el olvido catastrófico (forgetting) al adaptar el modelo al idioma igbo. El sufijo `s123` sugiere una semilla o una variante concreta del experimento dentro de una serie de pruebas.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5, con 1.543.714.304 parámetros totales (aproximadamente 1,5 mil millones), y mantiene la ventana de contexto nativa de la familia Qwen2.5 (hasta 32.768 tokens, aunque este dato no se confirma explícitamente en la información del repositorio). Su relevancia es principalmente investigadora: sirve como referencia para estudiar cómo se comporta un modelo pequeño al adaptarse a un idioma de bajos recursos como el igbo sin degradar sus capacidades originales en inglés y otros idiomas.

El acceso al repositorio está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. No se han publicado datos sobre licencia, idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, derivada de Qwen2.5) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en el repositorio (la familia Qwen2.5 soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | No disponible (el nombre indica adaptacion al igbo; el modelo base es multilingue) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas, normalización RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Alibaba con un corpus multilingüe de gran escala y posteriormente alineado mediante instrucciones y preferencias (SFT y optimización de preferencias). Sobre esta base, el autor aplica un ajuste fino con LoRA que luego fusiona en los pesos finales (tag `lora-merged`), lo que produce un checkpoint con los mismos 1,5 mil millones de parámetros pero con los adaptadores ya integrados.

El nombre del repositorio sugiere el uso de RLCL (una variante de aprendizaje continuo con regularización) aplicada a datos en igbo, con el objetivo de reducir el olvido catastrófico de las capacidades previas del modelo. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, la configuración exacta de LoRA (rango, alpha, módulos objetivo) ni si se aplicaron etapas adicionales de RLHF o DPO. Tampoco se documentan innovaciones técnicas más allá de la combinación de RLCL con la fusión de LoRA.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones multi-turno.
- Generación de código y resolución de problemas matemáticos sencillos, en línea con las capacidades del modelo base de 1,5B.
- Adaptación al idioma igbo como capacidad específica del ajuste fino (según el nombre del repositorio; no verificada en la información disponible).
- Soporte de tool calling y function calling heredado del modelo base (Qwen2.5-Instruct incluye plantillas para ello).
- Capacidades multilingües parciales del modelo base original (el grado de retención tras el ajuste en igbo no está documentado).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en este checkpoint.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como punto de comparación para medir cuánto se degrada el rendimiento en inglés y otros idiomas tras el ajuste continuo en igbo, usando evaluaciones antes y después del fine-tuning.
- Procesamiento de lengua igbo: generación y resumen de texto en igbo en entornos de investigación lingüística, siempre que se valide la calidad real del ajuste con evaluaciones propias.
- Prototipado de asistentes conversacionales de bajo coste: al tener 1,5B parámetros, puede ejecutarse en una sola GPU consumer para demos de chat multi-turno en entornos de desarrollo.
- Reproducción de experimentos de aprendizaje continuo: el repositorio permite replicar la receta RLCL + LoRA fusionado sobre otros idiomas de bajos recursos y comparar resultados.
- Evaluación de pipelines de alineación: útil para estudiar cómo afecta la fusión de LoRA a las capacidades instruct originales del modelo base en tareas de instrucciones.
- Base para ajustes posteriores: al ser un checkpoint pequeño y denso, puede servir como punto de partida para fine-tunings adicionales en tareas específicas con recursos limitados.
- Docencia y formación: ejemplo práctico de adaptación lingüística de un modelo pequeño para cursos de NLP y aprendizaje continuo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para los pesos, más overhead de activaciones y caché KV (en torno a 4-5 GB en total con contexto moderado).
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6-2 GB para los pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1-1,5 GB para los pesos, aunque no se confirman versiones GGUF o AWQ publicadas.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente en fp16; para producción a mayor escala, A100 o H100 permiten mayor throughput por batching.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más en fp16, y en tarjetas con 4 GB usando cuantización.
- Opciones de despliegue: transformers (librería indicada en el repositorio), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp u Ollama si se generan cuantizaciones GGUF (no confirmadas).
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera una latencia baja en una sola GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rlcl-Qwen2.5-1.5B-Instruct-igbo-s123 | 1,54B | No disponible (base: 32.768) | No disponible | Gated en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 (modelo base) | Publico en Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,49B | 32.768 tokens | Apache 2.0 | Publico en Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Gated en Hugging Face |

La comparación directa más relevante es con el modelo base Qwen2.5-1.5B-Instruct, del que este checkpoint deriva: comparten arquitectura y tamaño, pero difieren en el ajuste en igbo y en las condiciones de acceso. No hay datos de rendimiento publicados para el modelo ajustado que permitan comparar calidad.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- Licencia no especificada: al no indicarse licencia, no se puede garantizar el uso comercial; conviene contactar con el autor o consultar la del modelo base (Apache 2.0) como referencia, sin que ello sustituya la del checkpoint.
- Riesgo de olvido catastrófico: aunque el nombre del repositorio sugiere mitigación mediante RLCL, no hay evaluaciones publicadas que confirmen la retención de capacidades en inglés u otros idiomas.
- Calidad del ajuste en igbo no verificada: no se documentan métricas, dataset ni proceso de evaluación, por lo que el rendimiento real en igbo es incierto.
- Riesgo de alucinación: inherente a los modelos de 1,5B parámetros, especialmente en tareas de razonamiento complejo y contextos largos.
- Sesgos: no documentados; el modelo base puede arrastrar sesgos de sus datos de entrenamiento y el ajuste en igbo podría introducir sesgos específicos no evaluados.
- Limitaciones de contexto: la ventana efectiva tras el ajuste no está documentada; el modelo base soporta 32.768 tokens, pero no se confirma que el checkpoint los mantenga.
- Uso en producción: no recomendado sin una evaluación propia exhaustiva, dado el carácter experimental del repositorio (2 descargas, 0 likes, sin documentación de resultados).
- Idiomas soportados no declarados: la ficha de Hugging Face no lista idiomas, lo que dificulta planificar su uso multilingüe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-igbo-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
