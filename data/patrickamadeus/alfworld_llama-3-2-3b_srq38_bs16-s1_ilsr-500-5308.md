# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.500.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un entrenamiento orientado específicamente al benchmark ALFWorld, un entorno de tareas domésticas en texto (TextWorld) que evalúa la capacidad de un agente para planificar y ejecutar acciones multi-paso.

El modelo resuelve el problema de adaptar un LLM compacto de 3.600 millones de parámetros a tareas de razonamiento agéntico y toma de decisiones secuencial en entornos simulados. Es relevante para investigadores que trabajan en agentes basados en lenguaje, planificación de acciones y aprendizaje por imitación con reflexión, ya que documenta una receta de entrenamiento concreta (SFT sobre filas de experto más filas de reflexión generadas por otro modelo).

Arquitectura transformer decoder-only de Llama 3.2, con 3.606.752.256 parámetros reales según los pesos en safetensors. El checkpoint corresponde al paso 500 de un schedule de 5.308 pasos, es decir, un 0,19 de época sobre 42.457 filas de entrenamiento. Se publica solo el estado de los pesos, sin el optimizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y aplica un ajuste fino completo con LlamaFactory SFT. La configuración declarada incluye learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 1.

El conjunto de entrenamiento combina 21.335 filas de experto liberadas de `osunlp/early-experience` (alfworld/expert_sft.jsonl) con 21.122 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas con el modelo base. El batch efectivo es de 16 filas por paso, y el checkpoint publicado corresponde al paso 500 de 5.308, lo que equivale a 0,19 épocas sobre las 42.457 filas totales. El estado del optimizador no se publica; el directorio `resume/` contiene la configuración exacta, hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento en el marco de tareas domésticas de ALFWorld.
- Planificación de acciones multi-paso en un entorno de texto (TextWorld).
- Aprendizaje por imitación de trayectorias de experto combinado con reflexión sobre alternativas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: sí, orientado a ALFWorld.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación en agentes basados en lenguaje: el modelo sirve como referencia para reproducir experimentos de SFT con filas de experto y reflexión en ALFWorld, comparando el rendimiento en el split seen con 128 episodios.
- Evaluación de planificación secuencial: permite medir la tasa de éxito en tareas domésticas de TextWorld con 50 pasos, temperatura 0,4 y semillas 1000+.
- Estudio de checkpoints intermedios: al publicarse en el paso 500 de 5.308, es útil para analizar la evolución del rendimiento a lo largo del entrenamiento y el efecto de las primeras épocas.
- Reproducibilidad de recetas de ajuste fino: la configuración detallada (lr, warmup, precisión, optimizer) permite replicar el pipeline con LlamaFactory.
- Base para experimentos de destilación o reflexión: las filas de reflexión generadas por Qwen3.8-27B-FP8 documentan un método de aumento de datos que puede reutilizarse en otros entornos.
- Análisis de alineación en dominios restringidos: el modelo permite estudiar cómo un LLM de 3B se comporta en tareas de acción con recompensa binaria, útil para investigar sesgos de planificación.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, 50 pasos, temperatura 0,4, semillas 1000+ | 76,6 de éxito (pesos en el update 500 de 5.308) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (cuantizaciones no publicadas por el autor, pero convertibles con herramientas estándar).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para bf16 con contexto de 4.096 tokens; para producción con concurrencia, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB en bf16 con contexto reducido, y en GPUs de 8 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un modelo Llama 3.2, es compatible con el ecosistema estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6 B | 4.096 | Ajuste fino para ALFWorld | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | Instrucción general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos ALFWorld de referencia (p. ej. osunlp/early-experience) | no disponible | no disponible | SFT sobre ALFWorld | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.308), no un modelo final; su rendimiento puede no representar el del entrenamiento completo.
- El ajuste está especializado en ALFWorld y puede degradar capacidades generales del modelo base fuera de ese dominio.
- Riesgo de alucinación en tareas abiertas: al ser un fine-tune sobre un entorno cerrado, no hay garantías de fidelidad fuera de TextWorld.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe tras el ajuste.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Llama 3.2, que incluyen restricciones y obligaciones de atribución.
- No se publica el estado del optimizador ni cuantizaciones oficiales; la reproducibilidad exacta requiere el directorio `resume/` del repositorio de GitHub.
- El nombre del modelo codifica la receta y el paso, lo que puede dificultar su integración en pipelines automatizados sin un mapeo explícito.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience
- Documentación de Llama 3.2: https://www.llama.com/
