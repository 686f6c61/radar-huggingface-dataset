# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.1500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4_ILSR.1500.5052 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct especializado en actuar como agente en el entorno WebShop, un banco de pruebas de compra online simulado. Lo publica el usuario patrickamadeus en Hugging Face y forma parte de una línea de experimentos sobre aprendizaje de agentes mediante "early experience", el método descrito por Zhang et al. en arXiv 2510.08558.

El modelo no es un asistente general: es un checkpoint intermedio de un entrenamiento supervisado de 5.052 actualizaciones, del que se liberan los pesos correspondientes a la actualización 1.500 (aproximadamente 0,30 épocas sobre 20.207 filas). La particularidad del entrenamiento es la mezcla de demostraciones humanas expertas con filas de reflexión generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas ejecutadas por el modelo base en el entorno.

Con 3.606.752.256 parámetros reales en safetensors y una ventana de entrenamiento de 4.096 tokens, es un modelo pequeño pensado para investigación en agentes y para reproducir experimentos de razonamiento multi-paso con interacción con entorno. Su relevancia es metodológica más que de producto: documenta con detalle la receta de datos, el hardware y el protocolo de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, derivado de meta-llama/Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento; contexto nativo de Llama 3.2 3B Instruct: 131.072 tokens (no verificado en este checkpoint) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponible (heredados del modelo base, mayoritariamente inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (bf16); tamaño del repo 7,2 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones: transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU y normalización RMSNorm. El ajuste es completo (todos los parámetros), no LoRA, en bf16 con gradient checkpointing, usando LlamaFactory sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. El optimizador es paged AdamW de 8 bits, learning rate 1e-05 con schedule coseno y 3% de warmup, semilla 0, batch de 4 filas por actualización (una por GPU) y longitud máxima de 4.096 tokens. La pérdida se calcula sobre todos los turnos del asistente en cada fila, incluidas las filas multiturno.

El conjunto de entrenamiento combina 15.678 filas expertas liberadas del dataset osunlp/early-experience (demostraciones humanas del entorno WebShop) con 4.529 filas de reflexión escritas por Qwen3.8-27B. Para generar estas reflexiones, el modelo base propuso acciones alternativas en cada estado experto, cada una se ejecutó en el entorno y Qwen3.8-27B (con modo thinking desactivado) redactó tres reflexiones por estado siguiendo el prompt de la sección 4.3 del paper. Solo se conservó una reflexión si era completa, evitaba las palabras prohibidas del release y hacía que el modelo base eligiera la acción experta; se usó la primera válida y se descartaron los estados sin ninguna. El método subyacente es Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558).

## Capacidades

- Interacción con entorno WebShop: el modelo emite acciones de búsqueda y compra en el simulador y procesa observaciones textuales del entorno.
- Razonamiento multi-paso orientado a objetivos: planifica secuencias de búsqueda, filtrado y selección de producto en episodios de hasta 15 pasos.
- Generación de texto en inglés heredada del modelo base Llama 3.2 3B Instruct.
- Aprendizaje por reflexión: el entrenamiento incorpora reflexiones sobre consecuencias de acciones alternativas, lo que refuerza la corrección de decisiones.
- Seguimiento de instrucciones del formato de agente de WebShop (no se documenta soporte genérico de tool calling más allá de este entorno).
- No se documentan capacidades de visión, audio ni modo thinking explícito en este checkpoint.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir y extender el método de early experience comparando este checkpoint con el modelo base y con otros brazos del mismo experimento.
- Evaluación de agentes en entornos simulados: usar WebShop como banco de pruebas controlado para medir tasas de éxito con objetivos sintéticos y catálogos de 1.000 productos.
- Estudio de destilación de reflexiones: analizar cómo las reflexiones generadas por un modelo mayor (Qwen3.8-27B) filtradas por resultado mejoran la política de un modelo pequeño de 3B.
- Baseline para ajuste fino con LlamaFactory: la receta completa (bf16, ZeRO-2, paged AdamW 8-bit, LR 1e-05) sirve como configuración de referencia para fine-tunes de agentes en 4×A100 40GB.
- Generación de datos sintéticos de trayectorias: el modelo puede producir rollouts en WebShop que alimenten pipelines de filtrado y selección de experiencias.
- Docencia y divulgación: ejemplo compacto y documentado de un pipeline completo de SFT para agentes, con datos, hardware y métricas publicados.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de exito en WebShop | 30,1% | Checkpoint 1.500 de 5.052; 256 episodios, semillas 1000+, catálogo de 1.000 productos, objetivos sintéticos, máximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que no existe conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 7,2 GB solo para pesos; con caché KV y overhead de inferencia, 10-12 GB en GPU.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB.
- GPU de datacenter recomendadas: A100 40GB (usadas en entrenamiento), H100, L40S.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB) en bf16; en GPUs de 8 GB requiere cuantización a 4 bits.
- Despliegue: compatible con vLLM, TGI, llama.cpp y Ollama tras conversión a GGUF; el formato publicado es safetensors.
- Entrenamiento de referencia: 4×A100 40GB con DeepSpeed ZeRO-2, batch de 4 filas y longitud máxima de 4.096 tokens.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38 (este) | 3,6B | 4.096 en entrenamiento | Agente WebShop | llama3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131.072 | Asistente general | llama3.2 | Hugging Face, ampliamente disponible |
| Otros brazos del experimento early-experience | no disponible | no disponible | Agente WebShop | no disponible | no disponible |

No se dispone de datos públicos de benchmarks de los otros brazos del experimento ni de modelos comparables específicos para WebShop en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 1.500 de 5.052; no es el modelo final del schedule y su rendimiento no representa el máximo alcanzado.
- Evaluación optimista: sin conjunto de validación separado, la tasa de éxito del 30,1% está sesgada al alza.
- Dominio estrecho: entrenado exclusivamente para WebShop; no debe usarse como asistente general ni para tareas fuera del entorno.
- Desajuste train/test documentado: el entrenamiento usa demostraciones humanas sobre el catálogo completo y el test usa objetivos sintéticos sobre 1.000 productos, lo que limita la generalización de las cifras.
- Riesgo de alucinación: como todo modelo de 3B, puede generar acciones o productos inexistentes en el catálogo; el entorno WebShop penaliza estas acciones pero no las elimina.
- Idiomas: no se documentan; se heredan del modelo base, con predominio del inglés.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos de la Llama 3.2 Community License antes de cualquier despliegue productivo.
- Sin optimizador incluido: solo se publican pesos, por lo que no es posible reanudar el entrenamiento desde este checkpoint sin reconstruir el estado.
- Sesgos: no se documentan evaluaciones de sesgo; los heredados del corpus de Llama 3.2 y de las demostraciones humanas de WebShop pueden persistir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.1500.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper del método: https://arxiv.org/abs/2510.08558
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
