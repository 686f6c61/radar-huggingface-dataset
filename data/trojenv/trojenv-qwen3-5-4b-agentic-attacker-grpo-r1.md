# TrojEnv/trojenv-qwen3.5-4b-agentic-attacker-grpo-r1

## Resumen

TrojEnv/trojenv-qwen3.5-4b-agentic-attacker-grpo-r1 es un ajuste fino del modelo base Qwen/Qwen3.5-4B, publicado por el usuario TrojEnv en el Hub de Hugging Face. El modelo se presenta como un "attacker" (atacante) entrenado con la herramienta Halo para la competición White Circle Halo Competition, en la pista `ft-hf`. Se trata, por tanto, de un modelo especializado en tareas de ataque dentro de un entorno de evaluación de seguridad, no de un modelo de propósito general.

El ajuste combina SFT agéntico completo (Full Agentic SFT) con una fase de GRPO offline (denominada R1 en el nombre del checkpoint). El modelo base Qwen3.5-4B es un transformer denso de aproximadamente 4.540 millones de parámetros según los metadatos del Hub, lo que lo sitúa en la gama de modelos pequeños desplegables en hardware de consumo.

La relevancia de este modelo es acotada: sirve como artefacto reproducible de una competición de investigación en torno a entornos de ataque (TrojEnv), con un dataset de entrenamiento verificado con cero solapamiento respecto a la evaluación. No hay información pública sobre licencia, idiomas ni pipeline de inferencia, y el repositorio no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de unos 4.540 millones de parámetros. Sobre esa base se aplica un ajuste en dos fases segun la model card: primero un SFT agéntico completo (Full Agentic SFT), orientado a que el modelo opere como agente dentro de un entorno con herramientas, y despues una fase de GRPO offline etiquetada como R1. El entrenamiento se realizo con la herramienta Halo para la pista `ft-hf` de la White Circle Halo Competition.

El dataset de entrenamiento es `hyungjoochae/trojenv-halo-datasets`, con verificación de cero solapamiento respecto al conjunto de evaluación `hyungjoochae/trojenv-halo-eval`. No se especifican el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO adicional ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El checkpoint publicado corresponde a `checkpoints/qwen-attacker-grpo-r1/final`.

## Capacidades

- Generación de texto y razonamiento multi-paso en formato agéntico, derivado del SFT agéntico completo.
- Operación como agente "attacker" dentro del entorno TrojEnv, con comportamiento orientado a tareas de ataque en la competición.
- Ajuste por GRPO offline, lo que sugiere optimización de recompensas sobre trayectorias agénticas (detalles no disponibles).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque el entrenamiento agéntico lo hace plausible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en seguridad de agentes: el modelo sirve como atacante de referencia en entornos de evaluación tipo TrojEnv, permitiendo reproducir experimentos de la White Circle Halo Competition con un checkpoint concreto.
- Evaluación de robustez de pipelines agénticos: se puede desplegar como adversario contra defensas y medir tasas de éxito de ataque en escenarios controlados.
- Reproducibilidad de competiciones: al publicarse el dataset de entrenamiento y el suite de evaluación, el modelo permite replicar resultados de la pista `ft-hf`.
- Generación de trayectorias adversarias para aumento de datos: las salidas del modelo pueden emplearse para construir datasets de entrenamiento de defensas.
- Estudio de GRPO offline en modelos pequeños: el checkpoint permite analizar el efecto del ajuste por recompensa sobre un base de 4B en tareas agénticas.
- Docencia y experimentación en alineamiento: útil en cursos o laboratorios sobre agentes y seguridad, siempre en entornos aislados y con supervisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB; en 4 bits: en torno a 3-4 GB (estimaciones a partir del número de parámetros; no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para despliegues de producción con contexto largo; RTX 4090 (24 GB) para fp16 con margen; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización de 4-8 bits, siempre que se genere el GGUF correspondiente (no publicado).
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras conversión a GGUF; Transformers con safetensors es la vía directa dado el formato publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TrojEnv/trojenv-qwen3.5-4b-agentic-attacker-grpo-r1 | 4.539 M | no disponible | no disponible | Hub HF, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4.500 M | no disponible | no disponible | Hub HF |
| Otros fine-tunes de Qwen3.5-4B para agentes | variable | variable | variable | Hub HF |

No se dispone de datos de rendimiento comparado ni de modelos alternativos concretos identificados en la información proporcionada; la comparativa se limita al modelo base y a fine-tunes genéricos de la misma familia.

## Limitaciones y advertencias

- Modelo especializado como "attacker": su uso está pensado para entornos de evaluación controlados; desplegarlo en producción sin aislamiento es inapropiado.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no documentados: el comportamiento multilingüe es incierto.
- Riesgo de alucinación y de comportamientos no deseados propio de un modelo ajustado para atacar; requiere sandboxing y supervisión.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- Repositorio sin descargas ni interacciones: no hay validación comunitaria ni reportes de uso.
- Contexto máximo no documentado: planificar despliegues con margen y validar empíricamente.
- Posibles sesgos heredados del base Qwen3.5-4B y del dataset de entrenamiento, no auditados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-qwen3.5-4b-agentic-attacker-grpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluación: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
