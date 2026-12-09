# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.5297.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.5297.5297 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El modelo está especializado en la tarea WebShop, un entorno de compra online simulado en el que un agente debe navegar por un catálogo de productos, buscar artículos y completar compras a partir de instrucciones en lenguaje natural. No se trata de un modelo de propósito general, sino de un checkpoint experimental orientado a investigación en agentes.

El entrenamiento se realizó con LlamaFactory mediante SFT (supervised fine-tuning), con un learning rate de 1e-5, schedule coseno con un 3% de warmup, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El checkpoint publicado corresponde al paso 5.297 de un schedule de 5.297 pasos, es decir, una época completa sobre 21.185 filas (15.678 filas de experto del dataset Early Experience de WebShop más 5.507 filas de reflexión generadas por el propio modelo base a partir de resultados de MemoSim r2).

La relevancia de este modelo es acotada: se enmarca en un experimento de investigación sobre aprendizaje por experiencia imaginada (repositorio imagined-experience), y su utilidad práctica se limita a la reproducción de resultados y a la experimentación con agentes en entornos WebShop. No está pensado como modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.212.749.824 (3,21 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama-3.2-3B-Instruct; la model card no los detalla) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 3,21 mil millones de parámetros, resultado de un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct. No se introducen cambios arquitectónicos: se conserva la estructura del modelo base y se modifican únicamente los pesos mediante SFT. El entrenamiento usó LlamaFactory, con learning rate 1e-5, schedule coseno con 3% de warmup, bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El dataset de la etapa ILSR combina 15.678 filas de experto del conjunto Early Experience de WebShop (osunlp/early-experience, webshop/expert_sft.jsonl) con 5.507 filas de reflexión generadas por el propio Llama-3.2-3B-Instruct a partir de resultados de MemoSim r2, usando un modelo del mundo Qwen3.8-27B. Las filas se remuestrearon y filtraron según el procedimiento SRreal (decisión D-108 del repositorio). El paso 5.297 corresponde a 1,00 épocas sobre 21.185 filas con batch efectivo de 4 filas por paso. El estado del optimizador no se publica; solo los pesos. El directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento dentro del dominio de compras online simulado (WebShop).
- Ejecución de acciones de agente en un entorno WebShop: búsqueda de productos, navegación por resultados y selección de artículos.
- Seguimiento de instrucciones multi-paso para completar objetivos de compra.
- Ajuste específico sobre filas de experto y filas de reflexión, orientado a la toma de decisiones secuencial.
- Capacidades generales heredadas del modelo base Llama-3.2-3B-Instruct, aunque no evaluadas ni garantizadas tras el ajuste.
- Soporte de tool calling: no disponible de forma explícita en la model card.
- Capacidades multimodales, de audio o modo thinking: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite replicar los resultados reportados en WebShop (éxito 35,5, score 56,7) dentro del pipeline de imagined-experience, usando el directorio `resume/` para verificar configuración y hashes.
- Evaluación de agentes en entornos simulados: sirve como política de agente para comparar estrategias de búsqueda y compra en WebShop frente a otros checkpoints del mismo run.
- Estudio de aprendizaje por experiencia imaginada: permite analizar el efecto de mezclar filas de experto con filas de reflexión generadas por el propio modelo en el rendimiento final.
- Baseline para ablaciones: al ser un fine-tune completo sobre Llama-3.2-3B-Instruct, puede usarse como referencia en experimentos que varíen el dataset, el arm o el número de pasos.
- Investigación sobre generalización de agentes: útil para medir cuánto del comportamiento aprendido en WebShop se transfiere a otros entornos de compra o navegación.
- Docencia y experimentación con agentes LLM: su tamaño de 3,21 mil millones de parámetros permite desplegarlo en hardware modesto para prácticas y demostraciones.

## Benchmarks y rendimiento

Resultados reportados en la model card para WebShop (256 episodios, validación estilo verl-agent, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4):

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop | Success rate | 35,5 |
| WebShop | Score | 56,7 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas de propósito general. No se dispone de comparaciones numéricas con modelos alternativos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos (3,21 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; en la práctica, en torno a 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB para pesos; en 4 bits, alrededor de 2 GB para pesos (aunque no se publican pesos cuantizados oficiales).
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 o cuantizada.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB usando cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el repo solo contiene safetensors, por lo que la conversión es necesaria para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.5297.5297 | 3,21 mil millones | 4.096 tokens (entrenamiento) | Agente WebShop (fine-tune completo) | llama3.2 | Hugging Face (31 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 mil millones | 128.000 tokens (modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face (ampliamente disponible) |
| Qwen2.5-3B-Instruct | 3,09 mil millones | 32.768 tokens | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82 mil millones | 128.000 tokens | Propósito general, instrucciones | MIT | Hugging Face |

La comparación directa con estos modelos es limitada: el checkpoint de patrickamadeus está especializado en WebShop y no se han publicado resultados en benchmarks generales, mientras que los modelos base y alternativos están evaluados en tareas generales. La licencia llama3.2 impone restricciones adicionales frente a Apache 2.0 o MIT.

## Limitaciones y advertencias

- Modelo especializado: el ajuste fino completo sobre WebShop puede degradar capacidades generales del modelo base; no se han evaluado tareas fuera del dominio.
- Riesgo de alucinación: al ser un modelo de 3,21 mil millones de parámetros ajustado con SFT, puede generar acciones o productos inexistentes en el catálogo, especialmente fuera de la distribución de entrenamiento.
- Contexto limitado: el entrenamiento usó una longitud máxima de 4.096 tokens, inferior a la ventana nativa del modelo base (128.000 tokens); no se garantiza buen comportamiento con contextos más largos.
- Idiomas: la model card no especifica idiomas soportados; el entrenamiento se realizó sobre datos de WebShop en inglés, por lo que el rendimiento en castellano no está garantizado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia de Llama 3.2 antes de cualquier uso en producción.
- Estado del optimizador no publicado: solo se incluyen los pesos; la reproducibilidad exacta del entrenamiento depende del contenido del directorio `resume/`.
- Baja adopción: 31 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.
- Fecha de creación en 2026: el checkpoint es reciente y no ha sido sometido a auditorías externas.
- No se publican pesos cuantizados oficiales; cualquier cuantización debe realizarla el usuario bajo su responsabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.5297.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience (WebShop): https://huggingface.co/datasets/osunlp/early-experience
- Documentación de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Entorno WebShop (verl-agent): https://github.com/langfengQ/verl-agent
