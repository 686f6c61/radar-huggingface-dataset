# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.500.5297 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El nombre codifica el experimento: entrenamiento sobre el entorno WebShop (tarea de compra navegando en web), brazo de ablación "SRmemo", batch size 4, semilla 2 y paso 500 de un total de 5.297 pasos. No es un modelo de propósito general listo para producción, sino un artefacto de investigación reproducible dentro del repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal).

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only denso, 3.606.752.256 parámetros reales según safetensors) y solo se han publicado los pesos, sin estado del optimizador. El repositorio incluye un directorio `resume/` con la configuración exacta de entrenamiento, hashes del dataset y commit de git, lo que lo convierte en material útil para reproducibilidad de experimentos de agentes sobre WebShop más que para uso directo como asistente.

Su relevancia es limitada y muy específica: sirve como punto de control para estudiar dinámicas de entrenamiento con memoria episódica/estructurada (la etiqueta "SRmemo") en tareas de decisión secuencial con lenguaje, y para comparar curvas de aprendizaje en pasos tempranos (500 de 5.297). No hay pipeline declarado, no hay idiomas declarados y las descargas son mínimas (4), lo que refleja su carácter de artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base Llama-3.2-3B-Instruct: 131.072 tokens según el modelo original, no verificada en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite las cuantizaciones estándar de Llama 3.2 vía llama.cpp/GGUF, no documentadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3. El checkpoint no introduce cambios estructurales; el ajuste fino se aplica sobre los pesos del modelo base. El tamaño del repo (7,2 GB) es coherente con pesos en fp16/bf16 más el directorio `resume/`.

El entrenamiento corresponde al paso 500 de un schedule de 5.297 pasos, con batch size 4 (bs4-s2) y brazo experimental "SRmemo" (probablemente "structured/symbolic recurrent memory", aunque el autor no lo explicita en la model card). La tarea es WebShop, un entorno de compra en línea con instrucciones en lenguaje natural. El autor documenta que solo se publican pesos y que el estado del optimizador permanece en la máquina de entrenamiento; la reproducibilidad se delega al directorio `resume/`, que contiene config, hashes del dataset y commit de git. No se especifican número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct, aunque potencialmente degradados o especializados tras 500 pasos de ajuste en WebShop.
- Ejecución de tareas de agente en entornos web simulados (selección de productos, navegación por resultados, finalización de compra) según el dominio de entrenamiento.
- Posible soporte de memoria estructurada ("SRmemo") para mantener estado entre pasos de una trayectoria, si el brazo experimental funciona como se espera; no verificado empíricamente en la información disponible.
- Soporte de tool calling / function calling: no disponible de forma explícita; se hereda el del base Instruct, pero no hay confirmación tras el fine-tuning.
- Capacidades multilingües: no disponibles (no declaradas).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de agentes en WebShop: cargar el checkpoint en el pipeline del repo `imagined-experience` para replicar la curva de aprendizaje en el paso 500 y contrastar con otros brazos (SRmemo vs. baseline).
- Ablación de mecanismos de memoria: comparar este checkpoint con el modelo base y con otros pasos del mismo run para aislar el efecto del brazo SRmemo sobre la tasa de éxito en tareas de compra.
- Estudio de dinámicas de entrenamiento temprano: analizar cómo evolucionan las capacidades del modelo entre el paso 500 y el 5.297, midiendo olvido catastrófico de las capacidades Instruct originales.
- Docencia e investigación en aprendizaje por refuerzo con lenguaje: usar el checkpoint como ejemplo reproducible de fine-tuning sobre un entorno de decisión secuencial con recompensa.
- Evaluación de robustez de agentes: someter el modelo a variaciones del entorno WebShop (catálogos distintos, instrucciones ambiguas) para medir generalización fuera de distribución.
- Base para continuación de entrenamiento: al incluir `resume/` con config, hashes y commit, permite reanudar el run en otra máquina si se dispone del estado del optimizador original.
- No se recomienda su uso como asistente general, chatbot de atención al cliente ni generación de código en producción, dado su carácter de checkpoint intermedio y la falta de evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 7,2 GB solo de pesos, más overhead de activaciones y KV cache; práctico en GPUs con 12-16 GB.
- Cuantización a 8 bits: ~3,6 GB de pesos; a 4 bits: ~1,8-2 GB, lo que permite ejecución en GPUs consumer de 6-8 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 40/80 GB, H100 para entrenamiento o evaluación a gran escala; RTX 3060 12 GB o similar para inferencia cuantizada.
- Cabe en GPU consumer: sí, en RTX 3060/4060 Ti 16 GB y superiores en bf16; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM, TGI, llama.cpp/Ollama tras conversión a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo (este) | 3,6 B | no disponible | llama3.2 | Hugging Face (4 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 131.072 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, propósito general |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128K con RoPE scaling) | Apache 2.0 | Hugging Face | Alternativa open source permisiva |
| Gemma-2-2B-it | 2,6 B | 8.192 tokens | Gemma Terms | Hugging Face | Alternativa de Google, contexto corto |

La comparación de rendimiento con estos modelos no es posible: no hay benchmarks publicados para este checkpoint y su dominio (WebShop) no es directamente comparable con evaluaciones generales.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 500 de 5.297 pasos, por lo que el modelo probablemente no ha convergido y su comportamiento puede ser inestable.
- Sin evaluación publicada: no hay métricas de éxito en WebShop, MMLU, HumanEval ni ninguna otra tarea; no se puede afirmar su calidad.
- Especialización estrecha: el ajuste en WebShop puede degradar capacidades generales del base Instruct (olvido catastrófico), especialmente en generación de código y matemáticas.
- Idiomas no declarados: se desconoce si conserva el multilingüismo del base; el castellano no está garantizado.
- Licencia Llama 3.2: restricciones de uso comercial, obligación de atribución ("Built with Llama") y cláusulas de la Llama 3.2 Community License; revisar antes de cualquier despliegue.
- Riesgo de alucinación: heredado del base y potencialmente amplificado por el ajuste en un dominio concreto; no hay mitigaciones documentadas.
- Sesgos: no evaluados; se heredan los del corpus de preentrenamiento de Llama 3.2.
- Reproducibilidad parcial: el estado del optimizador no está publicado, por lo que reanudar el entrenamiento exactamente no es posible sin acceso a la máquina original.
- Sin pipeline declarado en Hugging Face: la carga requiere especificar la tarea manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.500.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno WebShop (referencia): https://github.com/princeton-nlp/WebShop
