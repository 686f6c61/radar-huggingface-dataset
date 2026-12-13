# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.4000.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.4000.5273 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea de compra online del benchmark WebShop, un entorno de agente en el que el modelo debe navegar por un catálogo de productos, buscar artículos y completar compras a partir de instrucciones en lenguaje natural. No se trata de un modelo de propósito general, sino de un checkpoint de investigación orientado a evaluar técnicas de entrenamiento con datos de "experiencia imaginada" (reflection rows generadas por un modelo del mundo).

El modelo se construye sobre la arquitectura transformer decoder-only de Llama 3.2 3B (3.212.749.824 parámetros reales según safetensors), con un contexto de entrenamiento de 4.096 tokens. El checkpoint publicado corresponde al paso 4.000 de una planificación de 5.273 pasos, es decir, una instantánea intermedia del entrenamiento (0,76 épocas sobre 21.091 filas), no un modelo final convergido. El autor solo publica los pesos; el estado del optimizador permanece en la máquina de entrenamiento.

La relevancia de este modelo es acotada y fundamentalmente de investigación: sirve para reproducir y auditar un experimento concreto sobre aprendizaje por imitación con datos expertos más filas de reflexión sintéticas, dentro del repositorio github.com/patrickamadeus/imagined-experience. No está pensado para uso en producción ni para tareas fuera del entorno WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin documentar) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3,2 mil millones de parámetros con atención por grupos (GQA) y RoPE, tal como lo define el modelo base. El entrenamiento se realizó con LlamaFactory en modalidad SFT (supervised fine-tuning) de ajuste completo, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso, donde un paso equivale a una actualización del optimizador.

Los datos de entrenamiento de la etapa publicada (ILSR) combinan 15.678 filas expertas del dataset Early Experience de WebShop (osunlp/early-experience, archivo webshop/expert_sft.jsonl) con 5.413 filas de reflexión generadas por el propio Llama-3.2-3B-Instruct base a partir de resultados del brazo MemoSim r3 S4, usando un modelo del mundo Qwen3.8-27B, remuestreadas y filtradas según el procedimiento SRreal (decisión D-108 del repositorio). En total, 21.091 filas barajadas conjuntamente, de las que el checkpoint al paso 4.000 representa 0,76 épocas. La innovación metodológica destacable es el uso de "reflection rows" sintéticas para aumentar los datos expertos, una técnica de aprendizaje por experiencia imaginada, no una innovación arquitectónica.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno WebShop: búsqueda de productos, navegación por el catálogo y selección de artículos mediante acciones textuales.
- Seguimiento de instrucciones multi-paso en el contexto de compra online (hasta 15 pasos por episodio según la evaluación del autor).
- Generación de código y matemáticas básicas: capacidad residual del modelo base, no evaluada específicamente en este checkpoint.
- Soporte de tool calling / function calling: no documentado en la model card; no se garantiza en este ajuste.
- Capacidades multilingües: no documentadas; dependen del modelo base y no se han evaluado tras el ajuste.
- Modo thinking, visión o audio: no disponibles.
- Capacidad especial: especialización en la política de agente de WebShop, no transferible por diseño a otros dominios.

## Casos de uso

- Investigación en aprendizaje por imitación con datos sintéticos: el modelo sirve para reproducir el experimento SRmemoR3S4 y comparar el efecto de las filas de reflexión frente a solo datos expertos, usando el checkpoint al paso 4.000 como referencia intermedia.
- Evaluación de agentes en WebShop: permite ejecutar episodios del benchmark con la política ajustada (256 episodios, 15 pasos, temperatura 0,4) y contrastar la métrica de éxito y score con el modelo base.
- Auditoría de checkpoints intermedios: al ser una instantánea a 0,76 épocas, es útil para estudiar la dinámica de entrenamiento y el sobreajuste temprano en tareas de agente con contexto de 4.096 tokens.
- Reproducibilidad de pipelines de entrenamiento: el repositorio incluye configuración exacta, hashes de datasets y commit de git, lo que permite replicar el ajuste con LlamaFactory y verificar resultados.
- Estudio de la brecha entre datos expertos y datos generados: comparando este modelo con un ajuste solo con expert_sft.jsonl se puede cuantificar la contribución de las 5.413 filas de reflexión.
- Docencia y demostraciones de agentes basados en LLM: el modelo es lo bastante pequeño (3,2B) para ejecutarse en una GPU de consumo y mostrar el ciclo completo de un agente de compra en un entorno controlado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, 15 pasos, temperatura 0,4) | Success rate | 31,6 |
| WebShop (mismas condiciones) | Score | 44,8 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de comparación directa con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos (3,2B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB, más overhead.
- GPU recomendadas: A100 o H100 para evaluación a gran escala del benchmark; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante con cuantización; en bf16 completo requiere al menos 10-12 GB.
- Opciones de despliegue: transformers con safetensors (formato publicado), vLLM o TGI para serving, llama.cpp u Ollama si se convierte a GGUF (no publicado por el autor).
- Latencia y throughput: no disponibles; el autor no documenta mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4 (este) | 3,21B | 4.096 | Agente WebShop (checkpoint intermedio) | llama3.2 | Hugging Face, 27 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop de referencia (p. ej. los del paper Early Experience) | variable | variable | Agente WebShop | variable | repositorios de investigación |

La comparación directa de rendimiento con el modelo base en WebShop no se ha publicado en la información disponible; el autor solo reporta las métricas de este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 5.273 (0,76 épocas), por lo que no representan un modelo convergido ni el mejor checkpoint de la planificación.
- Especialización estrecha: el ajuste está orientado exclusivamente a la política de agente de WebShop; su uso fuera de ese entorno degrada las capacidades del modelo base y no está evaluado.
- Riesgo de alucinación: como todo LLM, puede generar acciones o identificadores de producto inexistentes; en WebShop esto se traduce en episodios fallidos.
- Sesgos: no documentados por el autor; hereda los sesgos del modelo base Llama 3.2 y de los datos expertos de WebShop, que pueden reflejar sesgos de catálogo y de género en productos.
- Idiomas: no se documenta el comportamiento multilingüe tras el ajuste; el entrenamiento se realizó presumiblemente en inglés (dataset WebShop).
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de cualquier uso en producción.
- Contexto limitado a 4.096 tokens en entrenamiento, muy por debajo de los 128K del modelo base; no se debe asumir la ventana extendida.
- Sin estado del optimizador ni scripts de conversión a GGUF publicados; la reproducibilidad completa depende del repositorio externo.
- No apto para producción: ausencia de evaluaciones de robustez, seguridad o sesgo, y solo 27 descargas indican un artefacto de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.4000.5273
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience de WebShop: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- WebShop (benchmark): https://webshop-pnlp.github.io/
