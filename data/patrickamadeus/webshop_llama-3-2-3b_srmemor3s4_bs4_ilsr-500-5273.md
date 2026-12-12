# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.500.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.500.5273 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus como parte de un experimento de investigación sobre agentes conversacionales en el entorno WebShop (compra online simulada). No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un entrenamiento mayor: concretamente, el paso 500 de un schedule de 5.273 actualizaciones, lo que equivale a 0,09 épocas sobre 21.091 filas de entrenamiento.

El modelo se entrena con LlamaFactory mediante SFT (supervised fine-tuning) sobre una mezcla de 15.678 filas de experto del dataset Early Experience (osunlp) y 5.413 filas de reflexión generadas por el propio Llama-3.2-3B-Instruct a partir de resultados de simulación con un world model Qwen3.8-27B. El objetivo declarado es que el modelo aprenda a navegar tareas de compra en WebShop combinando datos de experto y auto-reflexión.

Es relevante únicamente como artefacto de investigación reproducible: el autor publica solo los pesos (el estado del optimizador queda en la máquina de entrenamiento) y adjunta la configuración exacta, hashes de dataset y commit de git en la carpeta `resume/`. Los resultados reportados son muy pobres (éxito 0,0 y score 1,2 sobre 256 episodios), lo que sugiere que el checkpoint está lejos de ser utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 (3,2 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2 3B: no disponible en la información |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (heredados del modelo base, no documentados por el autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3,2 mil millones de parámetros, y se somete a un full fine-tune (no LoRA ni QLoRA). El entrenamiento usa LlamaFactory SFT con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso, lo que da un total de 5.273 pasos para completar el schedule.

Los datos de entrenamiento combinan dos fuentes: 15.678 filas de experto del split webshop/expert_sft.jsonl de osunlp/early-experience y 5.413 filas de reflexión escritas por el propio Llama-3.2-3B-Instruct base a partir de resultados de simulación con un world model Qwen3.8-27B (MemoSim r3, S4-only), remuestreadas y filtradas según el criterio SRreal (decisión D-108 del repositorio). Las filas se mezclan y barajan conjuntamente. No se documenta RLHF, DPO ni ninguna innovación arquitectónica: es un SFT estándar sobre el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Llama-3.2-3B-Instruct.
- Seguimiento de instrucciones en formato chat (el modelo base es Instruct).
- Navegación de tareas de compra en el entorno WebShop: selección de productos y acciones de compra simuladas (objetivo declarado del entrenamiento).
- Aprendizaje por imitación de experto más auto-reflexión: el modelo ha visto trayectorias de experto y reflexiones generadas por él mismo.
- Tool calling / function calling: no documentado por el autor (el modelo base lo soporta parcialmente, pero no se verifica en este checkpoint).
- Capacidades de agente multi-paso: no verificadas; el resultado reportado en WebShop es 0,0 de éxito.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o auditar el entrenamiento descrito en el repositorio `imagined-experience`, ya que se incluyen configuración, hashes de dataset y commit en `resume/`.
- Estudio de dinámicas de SFT con datos de auto-reflexión: sirve para analizar cómo evoluciona un modelo pequeño al mezclar filas de experto con reflexiones generadas por un world model, comparando checkpoints intermedios.
- Análisis de checkpoints intermedios: al ser el paso 500 de 5.273, es útil para estudiar la curva de aprendizaje temprana y el efecto de un número reducido de actualizaciones (0,09 épocas).
- Baseline para agentes en WebShop: puede emplearse como referencia de un modelo de 3,2 B afinado con SFT antes de aplicar técnicas de RL o de búsqueda.
- Investigación sobre alineación y datos sintéticos: el pipeline de reflexión con Qwen3.8-27B como world model es un caso de estudio de generación de datos sintéticos filtrados.
- Docencia y experimentación con LlamaFactory: la configuración publicada (lr 1e-5, bf16, AdamW 8-bit paginado, warmup 3 %) es un ejemplo reproducible de full fine-tune de un modelo de 3 B en hardware moderado.

No se recomienda su uso en atención al cliente, generación de código en producción ni ninguna aplicación comercial: el rendimiento reportado es prácticamente nulo.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Configuración |
|---|---|---|---|
| WebShop | Tasa de éxito | 0,0 | 256 episodios, seeds 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4 |
| WebShop | Score | 1,2 | misma configuración |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta la evaluación en WebShop del checkpoint en el paso 500 de 5.273.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 8-10 GB en bf16.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB (aunque el autor no publica versiones cuantizadas).
- GPU recomendadas: A100 40 GB, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, siempre que se cuantice o se use bf16 con contexto moderado.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere conversión a GGUF, no publicada por el autor), transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WebShop (éxito / score) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4 (este) | 3,2 B | 4.096 (entrenamiento) | 0,0 / 1,2 | llama3.2 | Hugging Face, 27 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | no evaluado en la información | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | no evaluado en la información | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | no evaluado en la información | MIT | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de 3-4 B) solo puede hacerse en parámetros, contexto y licencia: no hay datos de benchmarks comparables publicados para este checkpoint más allá del resultado en WebShop.

## Limitaciones y advertencias

- Rendimiento prácticamente nulo en la tarea objetivo: éxito 0,0 y score 1,2 sobre 256 episodios en WebShop; no es apto para uso en producción.
- Checkpoint intermedio: solo se han completado 500 de 5.273 pasos (0,09 épocas); el modelo está infraentrenado respecto al schedule previsto.
- Solo se publican pesos: el estado del optimizador no está incluido, por lo que no se puede reanudar el entrenamiento exactamente desde este punto sin reconstruirlo.
- Riesgo elevado de alucinación y de respuestas incoherentes, dado el bajo número de actualizaciones y la mezcla de datos sintéticos de reflexión.
- Idiomas soportados no documentados; se asume el comportamiento del modelo base, pero no se verifica.
- Sin datos de sesgos: no se ha realizado ninguna evaluación de sesgo o toxicidad.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial (política de uso aceptable de Meta, obligación de atribución "Built with Llama" y límite de 700 millones de usuarios mensuales para ciertos usos); conviene revisar el texto completo antes de cualquier despliegue.
- El modelo base Llama-3.2-3B-Instruct tiene un contexto nativo mucho mayor que los 4.096 tokens usados en el entrenamiento; no se garantiza un comportamiento correcto más allá de esa longitud.
- El nombre del repositorio incluye referencias a un arm y un schedule internos del proyecto `imagined-experience`, lo que dificulta su uso fuera de ese contexto de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.500.5273
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience (osunlp): https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Documentación de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
