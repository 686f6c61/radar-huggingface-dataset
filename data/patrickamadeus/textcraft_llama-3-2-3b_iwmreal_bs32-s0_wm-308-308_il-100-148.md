# patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s0_WM.308.308_IL.100.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_IWMreal_bs32-s0_WM.308.308_IL.100.148` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. Su propósito es actuar como agente dentro del entorno TextCraft, un benchmark de fabricación de objetos basado en texto donde el modelo debe planificar y ejecutar acciones (recoger materiales, craftear objetos intermedios) para alcanzar un objetivo. No es un modelo de propósito general: es una instantánea de investigación orientada a evaluar el rendimiento de un agente LLM en una tarea concreta.

El nombre del repositorio codifica el pipeline de entrenamiento. Se compone de dos etapas: una primera de modelado del mundo (world-model) sobre 9.855 filas que representan transiciones (estado, acción) → siguiente observación, completada a los 308 pasos (1 época); y una segunda de imitation learning sobre 2.992 trayectorias expertas del dataset `osunlp/early-experience`, de la que se publican los pesos en el paso 100 de un total de 148. Por tanto, los pesos publicados son una instantánea intermedia de la segunda etapa, no el modelo final del schedule.

La relevancia es acotada pero clara para quien investigue agentes LLM en entornos textuales: ofrece un punto de referencia reproducible (semilla 0, batch efectivo 32, lr 1e-5) con un resultado declarado de 47,1 % de éxito en los 170 objetivos de TextCraft sin trayectoria publicada, evaluados a 20 rondas y temperatura 0,4. El modelo base es Llama 3.2 3B Instruct, con 3.606.752.256 parámetros reales según safetensors y un repositorio de 7,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo del base Llama 3.2 3B: 128.000 tokens |
| Tipos de cuantizacion | No disponible (repo solo con safetensors en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible en la model card (heredados del base Llama 3.2, multilingüe oficial: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, inicializado desde `meta-llama/Llama-3.2-3B-Instruct` y ajustado mediante SFT con LlamaFactory en modalidad full fine-tune (no LoRA). La configuración de entrenamiento es: learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0. Un paso equivale a una actualización del optimizador sobre 32 filas (batch efectivo).

El entrenamiento se divide en dos etapas secuenciales. La primera, denominada `WM.308.308`, entrena al modelo como modelador del mundo sobre 9.855 filas de tipo (estado, acción) → siguiente observación, compuestas por resultados reales del entorno IWM más transiciones expertas; se completan 308 pasos, equivalentes a 1,00 época. La segunda, `IL.100.148`, es imitation learning sobre 2.992 trayectorias expertas liberadas (`osunlp/early-experience`, `textcraft/expert_sft.jsonl`), una fila por paso; el schedule prevé 148 pasos (1,07 épocas) pero los pesos publicados corresponden al paso 100, es decir, a una instantánea intermedia. No se incluye el estado del optimizador. No se documentan fases de RLHF ni DPO, ni innovaciones arquitectónicas más allá del ajuste estándar.

## Capacidades

- Generación de texto y razonamiento de tipo instruct, heredados del modelo base Llama 3.2 3B Instruct.
- Planificación de acciones secuenciales en entornos textuales: selección de acciones de recogida y crafteo para alcanzar un objetivo de fabricación.
- Modelado del mundo: predicción de la siguiente observación dado un estado y una acción (capacidad entrenada explícitamente en la primera etapa).
- Seguimiento de instrucciones multi-turno dentro de un episodio de hasta 20 rondas.
- Capacidad multilingüe heredada del base (no verificada ni declarada en la model card para este ajuste).
- No se documenta soporte de tool calling, function calling, agentes multi-paso genéricos, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en agentes LLM sobre entornos textuales: el modelo sirve como baseline reproducible para comparar estrategias de modelado del mundo frente a imitation learning puro en TextCraft, gracias a que el nombre del repo documenta batch, semilla y pasos.
- Evaluación de planificación a corto plazo: útil para medir cómo un LLM de 3B resuelve cadenas de dependencias (recoger madera → fabricar tablón → fabricar objeto) en episodios de hasta 20 rondas.
- Estudio de modelado del mundo en LLMs: la primera etapa del entrenamiento convierte al modelo en un predictor de transiciones, aprovechable para experimentos de planificación con búsqueda sobre el modelo.
- Reproducción de experimentos: al fijar semilla 0, lr 1e-5 y schedule coseno, permite replicar el pipeline con LlamaFactory y comparar instantáneas intermedias (paso 100 frente a paso 148).
- Generación de trayectorias sintéticas para data augmentation: el modelo puede producir secuencias de acciones plausibles en TextCraft que luego se filtren con el entorno real.
- Docencia y divulgación: ejemplo compacto (3B, cabe en GPU de consumo) de fine-tune completo con dos etapas sobre un dataset pequeño, útil para explicar SFT, imitation learning y modelado del mundo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft | Tasa de éxito | 47,1 | 170 objetivos sin trayectoria publicada, un episodio por objetivo, 20 rondas, temperatura 0,4; pesos en la actualización 100 de 148 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y KV cache; presupuesto práctico de 10-12 GB para contextos de 4.096 tokens.
- En cuantización de 8 bits: aproximadamente 3,6-4 GB de pesos; en 4 bits: aproximadamente 1,8-2,5 GB. Estas cuantizaciones no están publicadas en el repo y habría que generarlas.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia cómoda en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 (16 GB) e incluso en GPUs de 12 GB con cuantización 8 bits.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp y Ollama (estos dos últimos requieren convertir los safetensors a GGUF previamente).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B (este) | 3,6 B | 4.096 en entrenamiento (128k nativo del base) | Agente TextCraft | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Propósito general | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de la familia Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Propósito general | Apache 2.0 (mayoría de variantes) | Hugging Face |

La comparación directa con otros ajustes para TextCraft no está disponible en la información proporcionada; el dato de 47,1 % de éxito no puede contextualizarse frente a alternativas sin resultados publicados de referencia.

## Limitaciones y advertencias

- Es una instantánea intermedia (paso 100 de 148): el modelo final del schedule no está publicado y el rendimiento podría diferir.
- Entrenado exclusivamente para TextCraft; su uso como modelo de propósito general degradará con probabilidad el comportamiento instruct original.
- El resultado de 47,1 % se obtuvo con temperatura 0,4 y 20 rondas; no hay evaluación a otras temperaturas ni con más rondas.
- Riesgo de alucinación inherente a los LLM: puede proponer acciones no válidas en el entorno o inventar objetos y recetas.
- Sesgos: no documentados en la model card; se heredan los del modelo base Llama 3.2, no auditados aquí.
- Idiomas: la model card no declara idiomas soportados; el ajuste se realizó sobre un dataset en inglés, lo que puede degradar el multilingüismo del base.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License (restricciones para entidades con más de 700 millones de usuarios mensuales, requisitos de atribución "Built with Llama" y políticas de uso aceptable).
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde esta instantánea.
- Cero descargas y un solo like en el momento de la consulta: no hay validación comunitaria ni reportes independientes de reproducibilidad.
- El repositorio ocupa 7,2 GB, coherente con pesos bf16 de 3,6 B de parámetros; no incluye tokenizador empaquetado distinto del base ni artefactos de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s0_WM.308.308_IL.100.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
