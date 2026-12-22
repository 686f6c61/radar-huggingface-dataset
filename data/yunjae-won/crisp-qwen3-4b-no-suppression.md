# yunjae-won/CRISP-Qwen3-4B-No-Suppression

## Resumen

CRISP-Qwen3-4B-No-Suppression es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won en el marco del proyecto CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se entrena mediante destilación por contraste de conocimiento: un profesor Qwen3-14B con un prompt estándar de matemáticas se compara contra una política de referencia negativa (el mismo Qwen3-14B con un prompt que omite la instrucción de ocultar errores intencionados), y la recompensa resultante guía al estudiante Qwen3-4B. El resultado es un modelo de 4.022 millones de parámetros orientado a la resolución de problemas matemáticos con razonamiento paso a paso.

La relevancia de esta ficha radica en que documenta una técnica de destilación contrastiva experimental (asociada al artículo arXiv:2612.15491, fechado en ICLR 2027 según la model card) aplicada a un modelo denso de 4B, con un checkpoint entrenado durante solo 50 pasos sobre el split de matemáticas de OpenThoughts (30.000 muestras). La model card reporta un Accuracy@12 medio del 32,67 % en el checkpoint step-50, evaluado sin modo thinking y con 12 muestras por problema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | No disponible en la informacion proporcionada |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022 millones de parámetros. El ajuste se realiza mediante destilación de conocimiento contrastiva: la recompensa compara las salidas de un profesor Qwen3-14B bajo el prompt estándar de matemáticas frente a una política de referencia negativa, que es el mismo Qwen3-14B con un prompt que omite la instrucción de ocultar errores intencionados. La variante "No suppression" se refiere a la configuración de esa política de referencia.

El entrenamiento emplea el split de matemáticas de OpenThoughts (dataset `yunjae-won/openthoughts_math_30k_opsd_split`, 30.000 muestras), con un coeficiente KL (β) de 0,05 y 50 pasos de entrenamiento. Se publican checkpoints cada 10 pasos desde step-10 hasta step-50, y la rama `main` apunta al checkpoint step-50. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO adicional.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`.
- Razonamiento matemático paso a paso (el entrenamiento se centra en el split de matemáticas de OpenThoughts).
- Destilación de razonamiento desde un profesor de mayor tamaño (Qwen3-14B) hacia un estudiante de 4B.
- Evaluación en problemas de competición matemática: AMC23, AIME24, AIME25, HMMT25 (febrero y noviembre).
- Compatibilidad con text-generation-inference y endpoints compatibles según los tags del Hub.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking activado (la evaluación se realizó con el thinking desactivado).

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado específicamente sobre el split de matemáticas de OpenThoughts y evaluado en AMC23, AIME24, AIME25 y HMMT25, por lo que es adecuado para generar soluciones paso a paso en ese dominio.
- Generación de cadenas de razonamiento para destilación: al ser un estudiante destilado de Qwen3-14B, puede emplearse como generador de trazas de razonamiento en pipelines de destilación o aumento de datos matemáticos.
- Investigación en destilación contrastiva: el modelo sirve como referencia reproducible para estudiar el efecto de la política de referencia negativa ("No suppression") frente a otras variantes del método CRISP.
- Evaluación comparativa de checkpoints: los checkpoints intermedios (step-10 a step-50) permiten analizar la evolución del Accuracy@12 durante el entrenamiento.
- Prototipado de asistentes matemáticos en entornos con recursos limitados: con 4B de parámetros, es viable desplegarlo en una GPU de consumo para pruebas de razonamiento matemático.
- Análisis de reconocimiento de errores: la model card indica que la Tabla 9 compara el reconocimiento de errores entre prompts usando el mismo checkpoint, lo que lo hace útil para estudiar cómo el modelo detecta errores en sus propias soluciones.

## Benchmarks y rendimiento

La model card reporta un único dato agregado, sin desglose por benchmark individual:

| Metrica | Valor | Condiciones |
|---|---|---|
| Accuracy@12 medio (step-50) | 32,67 % | Media sobre AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre; thinking desactivado; 12 muestras por problema; temperatura 1,0; top-p 1,0; sin corte top-k; límite de 16.384 tokens nuevos |

No se han publicado en la información disponible resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; el repositorio ocupa 16,1 GB.
- VRAM estimada con cuantización de 8 bits: alrededor de 4-5 GB de pesos; con 4 bits, alrededor de 2,5-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con contexto largo; RTX 4090 o RTX 3090 para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB con cuantización de 8 o 4 bits (estimación).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-No-Suppression | 4,02B | No disponible | Accuracy@12 medio 32,67 % (5 benchmarks, thinking off) | No disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B (base) | 4,02B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen3-14B (profesor) | 14B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone en la información proporcionada de datos comparativos de parámetros, contexto, rendimiento o licencia para los modelos de referencia; la comparación numérica queda por tanto no disponible.

## Limitaciones y advertencias

- Licencia no disponible: antes de cualquier uso comercial es imprescindible verificar la licencia del modelo base Qwen3-4B y la del propio ajuste.
- Idiomas soportados no documentados: no hay garantía de comportamiento multilingüe más allá de lo heredado del modelo base.
- Riesgo de alucinación: como todo modelo de razonamiento matemático, puede producir pasos intermedios plausibles pero incorrectos; la evaluación se hizo con 12 muestras por problema, lo que indica variabilidad en las salidas.
- El rendimiento reportado (32,67 % de Accuracy@12 medio) es moderado y corresponde a problemas de competición; no debe extrapolarse a otros dominios.
- Entrenamiento muy corto (50 pasos) sobre un dataset específico de matemáticas: el modelo puede degradar capacidades generales del Qwen3-4B original fuera del dominio matemático.
- La evaluación se realizó con el modo thinking desactivado; el comportamiento con thinking activado no está documentado.
- No se documentan sesgos conocidos ni restricciones específicas de uso en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Suppression
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Suppression/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Artículo: https://arxiv.org/abs/2612.15491
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
