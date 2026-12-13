# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3500.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3500.5273 es un fine-tune completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El modelo está especializado en la tarea WebShop, un entorno de compras online simulado donde un agente debe navegar por un catálogo de productos y ejecutar acciones para completar objetivos de compra sintéticos. No se trata de un modelo de propósito general, sino de un checkpoint experimental dentro de una línea de investigación sobre datos de "experiencia imaginada" y reflexión sintética.

El checkpoint corresponde al paso 3.500 de un schedule de 5.273 pasos (aproximadamente 0,66 épocas sobre 21.091 filas de entrenamiento). Se inicializó desde Llama-3.2-3B-Instruct y se entrenó con LlamaFactory en modo SFT, con precisión bf16 y una longitud máxima de 4.096 tokens. El modelo se distribuye únicamente como pesos en formato safetensors, sin estado del optimizador, y el repositorio incluye un directorio `resume/` con la configuración exacta, hashes del dataset y el commit de git.

Su relevancia es acotada: sirve como artefacto reproducible de un experimento de investigación sobre agentes en entornos de compra, no como modelo listo para producción general. El número de descargas (25) y la ausencia de likes confirman su carácter de publicación técnica de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2-3B: no disponible en la informacion |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2-3B-Instruct: un transformer decoder-only denso con 3.212.749.824 parámetros, sobre el que se aplica un fine-tune completo (no LoRA ni adaptadores). El entrenamiento se realizó con LlamaFactory en modo SFT, learning rate 1e-5, schedule cosine con 3% de warmup por etapa, precisión bf16, paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo fue de 4 filas por paso, y el checkpoint publicado corresponde al paso 3.500 de 5.273 (0,66 épocas).

El dataset de la etapa 1 combina 15.678 filas expertas publicadas en osunlp/early-experience (webshop/expert_sft.jsonl) con 5.413 filas de reflexión generadas por el propio Llama-3.2-3B-Instruct base a partir de resultados de MemoSim r3 S4-only, usando un world model Qwen3.8-27B, remuestreadas y filtradas según el criterio SRreal (decisión D-108 del proyecto). El nombre del checkpoint codifica el benchmark (webshop), el modelo base, el brazo experimental (SRmemoR3S4), el batch (bs4) y la etapa con sus pasos. No se reporta uso de RLHF ni DPO; el entrenamiento es SFT supervisado sobre filas experto y de reflexión mezcladas.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct, aunque el fine-tune está orientado a la tarea WebShop.
- Ejecución de acciones en el entorno WebShop: búsqueda de productos, navegación por resultados, selección de variantes y finalización de compra.
- Razonamiento multi-paso dentro de episodios de compra (hasta 15 pasos por episodio en la evaluación reportada).
- Generación de filas de reflexión sobre resultados de episodios (capacidad utilizada durante la construcción del dataset, no necesariamente preservada como habilidad desplegable).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible en la informacion.

## Casos de uso

- Investigación en agentes para entornos de compra: el modelo sirve como política de referencia para reproducir los resultados del experimento SRmemoR3S4 en WebShop, comparando checkpoints intermedios del mismo schedule.
- Evaluación de datos sintéticos de reflexión: permite medir el efecto de mezclar filas experto con filas de reflexión generadas por un world model, aislando la contribución de cada componente del dataset.
- Baseline para fine-tuning de agentes con LlamaFactory: la configuración exacta (lr 1e-5, cosine con 3% warmup, bf16, paged AdamW 8-bit, max length 4.096) es reutilizable como punto de partida para otros entornos de agente.
- Estudio de currículos de entrenamiento: al publicarse un checkpoint intermedio (paso 3.500 de 5.273), permite analizar la evolución de la política a lo largo del schedule y detectar cuándo se estabiliza el rendimiento.
- Reproducibilidad de experimentos: el directorio `resume/` con hashes del dataset y commit de git facilita la réplica exacta del entrenamiento en otras máquinas.
- Docencia y divulgación sobre agentes LLM: un modelo de 3B parámetros con una tarea acotada y métricas claras (success 34,0; score 61,4) es adecuado para demostraciones prácticas de agentes en entornos simulados.

## Benchmarks y rendimiento

Evaluación reportada por el autor en WebShop, con 256 episodios muestreados según la validación de verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos por episodio y temperatura 0,4:

| Metrica | Valor |
|---|---|
| Success rate | 34,0 |
| Score | 61,4 |
| Checkpoint | update 3500 de 5273 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; con 4.096 tokens de contexto conviene reservar 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB. Estas cuantizaciones no se publican en el repo y requerirían conversión manual.
- GPU recomendadas: A100, H100 o L40S para evaluación a escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 en bf16; en GPUs de 8-12 GB sería necesario cuantizar.
- Opciones de despliegue: vLLM o TGI para servir en bf16; llama.cpp u Ollama tras convertir los pesos a GGUF; el formato publicado es safetensors, por lo que la conversión es un paso previo obligatorio para llama.cpp.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4 (este) | 3,21 B | 4.096 (entrenamiento) | WebShop | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (nativo) | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop de osunlp/early-experience | no disponible | no disponible | WebShop | no disponible | Hugging Face (dataset y modelos del paper) |

La comparación con alternativas especializadas en WebShop queda limitada porque no se dispone de sus especificaciones en la informacion proporcionada. Frente al modelo base, este checkpoint sacrifica generalidad y ventana de contexto a cambio de especialización en la tarea de compra.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para WebShop; su rendimiento fuera de ese entorno no está evaluado y previsiblemente degrada respecto al modelo base.
- Checkpoint intermedio: los pesos corresponden al paso 3.500 de 5.273, no al final del schedule; el autor no reporta resultados del checkpoint final.
- Ventana de contexto efectiva de 4.096 tokens por el entrenamiento, muy inferior al contexto nativo de Llama 3.2-3B.
- Riesgo de alucinación en la selección de productos y en la generación de acciones inválidas dentro del entorno; el success rate del 34,0 implica que dos tercios de los episodios no se completan con éxito.
- Idiomas soportados no documentados; el dataset de entrenamiento (expert_sft.jsonl de early-experience) está en inglés, por lo que el uso en castellano no está validado.
- Licencia llama3.2: uso comercial permitido bajo los términos de la Llama 3.2 Community License, con obligaciones de atribución ("Built with Llama") y restricciones de la política de uso aceptable de Meta; conviene revisar los términos antes de un despliegue comercial.
- Sesgos: no documentados por el autor; al derivar de Llama-3.2-3B-Instruct hereda los sesgos del modelo base, no evaluados en esta ficha.
- Sin cuantizaciones publicadas ni pipeline declarado en Hugging Face; el despliegue requiere trabajo adicional de conversión y configuración.
- Repositorio de 12,9 GB con pesos duplicados potencialmente (safetensors más `resume/`), lo que aumenta los requisitos de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3500.5273
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de referencia: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Documentación de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
