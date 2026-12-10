# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4500.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4500.5062 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus dentro del repositorio github.com/patrickamadeus/imagined-experience. El modelo está especializado en la tarea WebShop, un entorno de compras online simulado donde un agente debe navegar por un catálogo de productos, buscar artículos y completar compras a partir de instrucciones en lenguaje natural. No es un modelo de propósito general, sino un checkpoint intermedio de un experimento de investigación sobre aprendizaje por experiencia imaginada.

El checkpoint corresponde al paso 4.500 de un schedule de 5.062 pasos (aproximadamente 0,89 épocas sobre 20.246 filas), por lo que los pesos son una instantánea a mitad del entrenamiento y no el resultado final de la ejecución. La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only de 3.212.749.824 parámetros con una ventana de contexto de 128.000 tokens en su configuración original.

La relevancia de este modelo es acotada y experimental: sirve como evidencia reproducible de una receta de ajuste fino con datos expertos más filas de reflexión generadas por un modelo profesor (Qwen3.8-27B-FP8), y reporta un resultado concreto en WebShop (44,9 de éxito y 64,5 de score sobre 256 episodios). No está pensado para uso general ni para producción fuera del entorno WebShop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con max length 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible (heredados del modelo base Llama 3.2, sin evaluación específica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.212.749.824 parámetros. El ajuste se realizó con LlamaFactory en modalidad SFT de ajuste completo, con learning rate 1e-5, schedule cosine con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. No se aplicaron técnicas de RLHF ni DPO en esta etapa; el entrenamiento es supervisado sobre pares instrucción-respuesta.

El conjunto de datos combina 15.678 filas expertas publicadas del benchmark WebShop (osunlp/early-experience, webshop/expert_sft.jsonl) con 4.568 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r2, usando Qwen3.8-27B como modelo del mundo. Las alternativas inválidas se representaron como la página sin cambios (MEMOSIM_INVALID=unchanged, decisión D-125) y se filtraron con el modelo base (D-108, D-122). En total, 20.246 filas mezcladas y barajadas, lo que da 0,89 épocas al paso 4.500. El nombre del modelo codifica el benchmark, el modelo base, el brazo experimental (MemoSimInv), el batch efectivo (4 filas por paso) y la etapa con su paso y total de pasos programados.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados de Llama 3.2 3B Instruct.
- Navegación de entornos WebShop: búsqueda de productos, selección de artículos y ejecución de acciones de compra a partir de instrucciones en lenguaje natural.
- Razonamiento multi-paso dentro del entorno de compras (hasta 15 pasos por episodio en la evaluación reportada).
- Aprendizaje por experiencia: el ajuste incorpora filas de reflexión sobre resultados previos, orientadas a mejorar la política del agente.
- Soporte de tool calling y function calling: no documentado específicamente para este checkpoint.
- Capacidades multilingües: no evaluadas; se asumen las del modelo base.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compras: el modelo sirve como política de referencia en el entorno WebShop para comparar recetas de ajuste fino (datos expertos frente a datos expertos más reflexión) y medir éxito y score con el protocolo de validación de verl-agent.
- Reproducción de experimentos: al incluir en `resume/` la configuración exacta, los hashes del dataset y el commit de git, permite reproducir el entrenamiento y verificar los resultados reportados.
- Estudio de aprendizaje por experiencia imaginada: útil para analizar cómo las filas de reflexión generadas por un modelo profesor afectan a la política de un agente de 3B parámetros.
- Evaluación de checkpoints intermedios: al ser una instantánea en el paso 4.500 de 5.062, permite estudiar la curva de aprendizaje y el efecto de continuar el entrenamiento hasta el final del schedule.
- Generación de datos sintéticos de trayectorias: el modelo puede producir episodios de navegación en WebShop que sirvan como material de análisis o de destilación en experimentos posteriores.
- Docencia y divulgación: ejemplo concreto y reproducible de ajuste fino completo de un modelo de 3B con LlamaFactory, útil para explicar pipelines de SFT en entornos de agentes.

## Benchmarks y rendimiento

Evaluación reportada por el autor en WebShop: 256 episodios extraídos como validación de verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos por episodio y temperatura 0,4.

| Metrica | Valor |
|---|---|
| Tasa de exito (success) | 44,9 |
| Score | 64,5 |
| Episodios evaluados | 256 |
| Pasos por episodio | 15 |
| Temperatura de muestreo | 0,4 |
| Checkpoint evaluado | Paso 4.500 de 5.062 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5 a 4,5 GB; en 4 bits, alrededor de 2 a 2,5 GB.
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 con holgura en bf16; también en GPUs de 8 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles con la arquitectura Llama 3.2; para el entorno WebShop se requiere además el simulador y el harness de evaluación (verl-agent).
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv (este) | 3,21B | 128k (entrenado a 4k) | WebShop, agente de compras | llama3.2 | Hugging Face, 20 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen3.8-27B-FP8 (modelo profesor) | 27B aprox. | No disponible | Generación de reflexiones y modelo del mundo | No disponible | Uso interno en el experimento |

No se dispone de datos de rendimiento de los modelos comparables en WebShop bajo el mismo protocolo, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.500 de 5.062): no representa el resultado final del entrenamiento y su rendimiento puede diferir del modelo completado.
- Especialización estrecha: está ajustado para WebShop y no se ha evaluado en tareas generales; su uso fuera de ese entorno degradará con alta probabilidad el rendimiento respecto al modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar acciones o productos inexistentes; en WebShop esto se traduce en pasos inválidos y menor tasa de éxito.
- Sesgos: no documentados por el autor; se heredan los del modelo base Llama 3.2 y los del dataset de entrenamiento (productos y objetivos sintéticos de WebShop).
- Idiomas: no se ha evaluado el comportamiento multilingüe; el entrenamiento se realizó sobre datos en inglés del benchmark.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue.
- Reproducibilidad: el estado del optimizador no se publica (queda en la máquina de entrenamiento), por lo que reanudar el entrenamiento exactamente no es posible solo con este repositorio.
- Uso en producción: no recomendado fuera de investigación; no hay garantías de estabilidad ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4500.5062
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto de WebShop: https://huggingface.co/datasets/osunlp/early-experience
- Documentación de Llama 3.2: https://www.llama.com/
