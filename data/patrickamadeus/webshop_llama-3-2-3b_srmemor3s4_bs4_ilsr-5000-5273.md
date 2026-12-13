# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.5000.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.5000.5273 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus como parte de un experimento de investigación sobre agentes de navegación web. El modelo está especializado en WebShop, un entorno de compras online simulado donde el agente debe interpretar instrucciones en lenguaje natural y ejecutar acciones sobre un catálogo de productos para completar una compra.

El checkpoint publicado corresponde al paso 5.000 de un calendario de 5.273 pasos, es decir, aproximadamente 0,95 épocas sobre un conjunto de 21.091 filas. El entrenamiento combina 15.678 filas expertas del dataset Early Experience de WebShop con 5.413 filas de reflexión generadas por el propio Llama-3.2-3B-Instruct a partir de resultados de simulación (MemoSim r3 S4 con un world model basado en Qwen3.8-27B). Es, por tanto, un artefacto de investigación más que un modelo de propósito general.

La relevancia del modelo es acotada: sirve para reproducir y auditar un brazo concreto (SRmemoR3S4) de un estudio sobre experiencia imaginada en agentes, y su utilidad práctica queda restringida al dominio WebShop. No hay información publicada sobre idiomas soportados ni sobre rendimiento fuera de ese benchmark.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.2 de 3B parámetros en configuración decoder-only, con atención por causalidad estándar y sin mecanismos MoE ni SSM. El ajuste es completo (no LoRA ni adaptadores), realizado con LlamaFactory SFT en bf16, optimizador paged AdamW de 8 bits, learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0.

El conjunto de entrenamiento consta de 21.091 filas: 15.678 filas expertas del split webshop/expert_sft.jsonl del dataset osunlp/early-experience, más 5.413 filas de reflexión generadas por el Llama-3.2-3B-Instruct base a partir de resultados de MemoSim r3 S4 (con un world model basado en Qwen3.8-27B), remuestreadas y filtradas según el criterio SRreal (decisión D-108 del proyecto). El batch efectivo es de 4 filas por paso, lo que da 5.273 actualizaciones del optimizador para cubrir 0,95 épocas. El estado del optimizador no se publica; solo los pesos y, en la carpeta `resume/`, la configuración exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct, aunque el ajuste fino puede haber degradado parte de estas capacidades fuera del dominio WebShop.
- Ejecución de acciones sobre el entorno WebShop: búsqueda de productos, navegación por resultados, selección de variantes y finalización de compra.
- Interpretación de instrucciones de compra en lenguaje natural y mapeo a secuencias de acciones.
- Aprendizaje por imitación de trayectorias expertas combinado con datos de reflexión autogenerados.
- No se documenta soporte de tool calling genérico, function calling, agentes multi-paso fuera de WebShop, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües: no disponibles en la información publicada.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el pipeline de github.com/patrickamadeus/imagined-experience para replicar el brazo SRmemoR3S4 y comparar con otras variantes del estudio.
- Evaluación de agentes en WebShop: usar el modelo como política base en el entorno WebShop con los mismos parámetros de evaluación (256 episodios, 1.000 productos, 15 pasos, temperatura 0,4) para obtener métricas comparables de success y score.
- Estudio de datos de reflexión sintética: analizar cómo influyen las 5.413 filas de reflexión generadas por el modelo base en el comportamiento final del agente.
- Auditoría de ajustes finos completos: inspeccionar el efecto de un full fine-tune sobre un modelo de 3B en una tarea estrecha y medir la degradación de capacidades generales.
- Línea base para comparativas de agentes: emplear el checkpoint como referencia en experimentos que comparen políticas entrenadas con imitación frente a otras estrategias (RL, prompting).
- Docencia y divulgación: ilustrar el flujo completo de un experimento de agentes (generación de datos, filtrado, SFT, evaluación) con un artefacto reproducible y de tamaño manejable.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, 15 pasos, temperatura 0,4) | Success | 37,9 |
| WebShop (mismas condiciones) | Score | 55,8 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 4.096 tokens conviene prever 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contexto completo.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 en bf16; en GPUs con 8-12 GB (RTX 3060 12 GB, RTX 4070) requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. El formato publicado es safetensors, por lo que para llama.cpp u Ollama habría que convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4 (este) | 3,21B | 4.096 | Agente WebShop | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 | Propósito general | llama3.2 | Hugging Face |
| Modelos de agente WebShop del proyecto Early Experience | no disponible | no disponible | Agente WebShop | no disponible | no disponible |

La comparación directa con otras políticas entrenadas para WebShop no está disponible en la información proporcionada. Frente a su modelo base, este checkpoint reduce drásticamente el contexto efectivo (de 128.000 a 4.096 tokens) y especializa el comportamiento en una única tarea.

## Limitaciones y advertencias

- Modelo de investigación: es un checkpoint intermedio (paso 5.000 de 5.273), no el resultado final del calendario de entrenamiento.
- Dominio muy restringido: entrenado exclusivamente para WebShop; su rendimiento fuera de ese entorno no está documentado y probablemente sea deficiente.
- Contexto limitado a 4.096 tokens, muy inferior al contexto nativo de Llama-3.2-3B-Instruct.
- Riesgo de alucinación en acciones y selección de productos, inherente a los agentes entrenados por imitación con datos parcialmente sintéticos.
- Los datos de reflexión provienen de un world model (Qwen3.8-27B) y pueden introducir sesgos o errores sistemáticos en las trayectorias aprendidas.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe correcto.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Llama 3.2, que incluyen restricciones y obligaciones de atribución ("Built with Llama").
- Sin métricas de benchmarks generales publicadas; no se puede evaluar la degradación de capacidades generales tras el fine-tune.
- El estado del optimizador no se publica, lo que impide reanudar el entrenamiento exactamente desde este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.5000.5273
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (WebShop): https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
