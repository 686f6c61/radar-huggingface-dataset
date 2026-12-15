# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2500.5248

## Resumen

`webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2500.5248` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. El modelo está especializado en la tarea de compra online simulada WebShop, dentro de un pipeline de entrenamiento en dos etapas que combina un modelo del mundo (world model) con aprendizaje por imitación de transiciones expertas.

El checkpoint corresponde al paso 2.500 de una planificación de 5.248 pasos en la segunda etapa (IL), tras completar 6.215 pasos de la primera etapa (WM). Se distribuyen únicamente los pesos; el estado del optimizador y la configuración exacta de entrenamiento residen en el repositorio del autor. Con 3.606.752.256 parámetros y 7,2 GB de tamaño de repositorio, es un modelo de 3B orientado a investigación en agentes interactivos, no a uso general.

Su relevancia radica en que documenta un experimento reproducible de entrenamiento de agentes sobre WebShop con datos de experiencia temprana, incluyendo métricas de éxito y puntuación en episodios de validación. No obstante, es un snapshot intermedio de una ejecución de investigación, con muy baja adopción (30 descargas, 0 likes) y sin model card completa más allá de la información de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2, fine-tune completo de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | No disponibles (heredados de Llama-3.2-3B-Instruct) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer denso de 3.606.752.256 parámetros. El ajuste se realizó con LlamaFactory SFT, full fine-tune, learning rate 1e-5, planificador coseno con 3% de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas encadenadas. La primera (WM, world model) usa 24.860 filas de modelo del mundo que mapean (estado, acción) a la siguiente observación real, combinando transiciones expertas y alternativas propuestas por Llama-3.2-3B-Instruct con sus resultados reales; se completó en 6.215 pasos (1,00 épocas). La segunda etapa (IL, imitation learning) usa 15.678 filas expertas del dataset `osunlp/early-experience` (webshop/expert_sft.jsonl) y el checkpoint publicado es el paso 2.500 de 5.248 (0,64 épocas). El lote efectivo es de 4 filas por paso de optimizador.

## Capacidades

- Generación de texto y razonamiento en el dominio de compra online simulada (WebShop).
- Ejecución de acciones interactivas de agente en entornos WebShop (búsqueda, selección de productos, compra).
- Aprendizaje de transiciones de entorno mediante el modelo del mundo entrenado en la primera etapa.
- Capacidades heredadas de Llama-3.2-3B-Instruct: generación de texto, razonamiento básico, código y matemáticas elementales, aunque no se han evaluado en este checkpoint.
- Soporte multilingüe heredado del modelo base (no verificado en esta ficha).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en agentes interactivos sobre WebShop: el modelo está entrenado específicamente para episodios de compra simulada y puede evaluarse con el protocolo de validación de verl-agent (semillas 1000+, 1.000 productos, metas sintéticas, 15 pasos).
- Reproducción de experimentos de world model + imitation learning: sirve como referencia para replicar la ejecución `NR_RUN=srrwsiwm`, rama `repro/srreal` del repositorio `imagined-experience`.
- Estudio de checkpoints intermedios: al ser un snapshot en el paso 2.500 de 5.248, permite analizar la evolución del rendimiento durante el entrenamiento IL.
- Generación de transiciones sintéticas de entorno: la etapa WM entrenó al modelo para predecir la siguiente observación a partir de estado y acción, útil para aumentar datos de entrenamiento de agentes.
- Evaluación comparativa de métodos de ajuste: sirve como línea base para comparar full fine-tune con LoRA u otras variantes sobre el mismo dataset WebShop.
- Prototipado de políticas de agente en entornos de comercio electrónico simulado: con 4.096 tokens de contexto puede mantener historiales de interacción de varios pasos.
- Análisis de alineación con transiciones expertas: el modelo imita acciones expertas del dataset `early-experience`, útil para estudiar sesgos de imitación.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| WebShop (validacion) | 256 episodios, semillas 1000+, 1.000 productos, metas sinteticas, 15 pasos, temperatura 0.4 | Success 18.4, Score 35.6 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de WebShop corresponden al checkpoint en el paso 2.500 de 5.248, no al modelo final de la planificación.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7-8 GB para los pesos (3,6B parámetros), más overhead de activaciones y KV cache; en torno a 10-12 GB en total para contexto de 4.096 tokens.
- VRAM estimada en cuantización 8-bit: aproximadamente 4-5 GB; en 4-bit: aproximadamente 2,5-3 GB (no se han publicado pesos cuantizados, habría que generarlos).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alto rendimiento; RTX 4090, RTX 3090 o RTX A6000 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en GPUs de 8-12 GB requeriría cuantización 8-bit o 4-bit.
- Opciones de despliegue: vLLM, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), TGI y Transformers con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal (este) | 3,6B | 4.096 tokens | WebShop success 18.4, score 35.6 | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens (modelo base) | No evaluado en WebShop en la informacion disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop de referencia (verl-agent) | no disponible | no disponible | Protocolo de validacion usado como referencia | no disponible | no disponible |
| Otros fine-tunes de Llama-3.2-3B | no disponible | no disponible | no disponible | llama3.2 (heredada) | no disponible |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.500 de 5.248 en la etapa IL), no el modelo final de la planificación; su rendimiento puede ser inferior al de un entrenamiento completado.
- Solo se publican los pesos; el estado del optimizador y la configuración exacta de entrenamiento están en el repositorio del autor, lo que limita la reproducibilidad directa.
- El modelo está especializado en WebShop y no se ha evaluado en tareas generales; su uso fuera de ese dominio no está documentado.
- La licencia llama3.2 impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Llama; debe revisarse antes de cualquier despliegue en producción.
- Riesgo de alucinación en observaciones del entorno: al haber sido entrenado como world model, puede predecir transiciones inexistentes; en uso real conviene validar con el entorno.
- Sesgos heredados de Llama-3.2-3B-Instruct y de los datasets WebShop y early-experience, no auditados en esta ficha.
- No se documentan capacidades multilingües verificadas ni soporte de tool calling o function calling en este checkpoint.
- La model card no incluye información sobre cuantizaciones publicadas ni sobre el pipeline de inferencia recomendado.
- Adopción muy baja (30 descargas, 0 likes) y fecha de creación posterior a la información de referencia; conviene verificar la vigencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.2500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience
- Dataset early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Referencia de validacion verl-agent: no disponible como enlace directo en la informacion proporcionada
- Paper de WebShop: no disponible en la informacion proporcionada
