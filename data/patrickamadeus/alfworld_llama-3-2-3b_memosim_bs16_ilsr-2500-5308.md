# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2500.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2500.5308 es un ajuste fino completo (full fine-tune) del modelo instructivo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en tareas de agente sobre ALFWorld, un entorno de referencia basado en TextWorld que plantea tareas domésticas (localizar, recoger, calentar, limpiar o colocar objetos) mediante razonamiento y acciones textuales. No es un modelo de propósito general, sino un checkpoint experimental orientado a la investigación en agentes que interactúan con entornos.

El nombre del repositorio codifica la configuración del entrenamiento: benchmark (`alfworld`), modelo base (`Llama-3.2-3B`), variante de entrenamiento (`MemoSim`), tamaño de lote efectivo (`bs16`) y un bloque de etapa `ILSR.2500.5308` que indica que los pesos corresponden al paso 2.500 de un calendario de 5.308 pasos, es decir, un snapshot tomado a mitad del entrenamiento (aproximadamente 0,94 épocas sobre 42.461 filas).

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 36 descargas, sin pipeline declarado y sin documentación de idiomas. Su interés principal reside en la metodología de entrenamiento (combinación de datos expertos con filas de reflexión generadas por un modelo mayor y simuladas por MemoSim) y en el resultado reportado de 80,5 % de éxito en el split seen de ALFWorld con 128 episodios, un dato que conviene interpretar con cautela por el tamaño reducido de la evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 (3,61 mil millones, según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (max length); contexto nativo del base no declarado en la información disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2 con 3,61 mil millones de parámetros, inicializado desde meta-llama/Llama-3.2-3B-Instruct y sometido a un ajuste fino completo (no LoRA). El entrenamiento se realizó con LlamaFactory SFT en bf16, con paged AdamW de 8 bits, tasa de aprendizaje 1e-5, calendario coseno con un 3 % de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0. El lote efectivo fue de 16 filas por paso, donde cada paso equivale a una actualización del optimizador.

La etapa documentada, etiquetada ILSR, combina dos fuentes de datos mezcladas y barajadas: 21.335 filas expertas liberadas de osunlp/early-experience (alfworld/expert_sft.jsonl) y 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y de sus resultados simulados con MemoSim (r2), filtradas con el modelo base. En total, 42.461 filas, sobre las que el paso 2.500 representa aproximadamente 0,94 épocas. El checkpoint publicado es un snapshot intermedio de un calendario de 5.308 pasos, no el modelo final. La innovación metodológica destacable es el uso de reflexiones sintéticas con resultados simulados para aumentar los datos de entrenamiento de agente, en lugar de depender únicamente de trayectorias expertas.

## Capacidades

- Razonamiento y actuación en entornos textuales de tipo ALFWorld: interpretación de observaciones, selección de acciones y seguimiento de objetivos domésticos multi-paso.
- Generación de texto en formato instructivo heredada del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso orientado a agentes: el entrenamiento con filas de reflexión busca mejorar la planificación y la corrección de errores durante la interacción.
- Soporte de tool calling / function calling: no disponible de forma específica en la información proporcionada; el modelo base lo soporta, pero el ajuste fino puede haber alterado este comportamiento.
- Capacidades multilingües: no disponibles; no se documentan idiomas y el entrenamiento se realizó sobre datos en inglés de ALFWorld.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes de entorno textual: el modelo sirve como política de referencia para reproducir experimentos en ALFWorld y comparar metodologías de entrenamiento (SFT con datos expertos frente a SFT con reflexiones sintéticas).
- Evaluación de técnicas de aumento de datos para agentes: permite estudiar si las filas de reflexión generadas por un modelo mayor y simuladas con MemoSim mejoran la tasa de éxito frente a un ajuste fino solo con datos expertos.
- Línea base en experimentos de aprendizaje por imitación: con 3,61 mil millones de parámetros y un ajuste completo, es un punto de comparación asequible para pipelines de investigación que no pueden costear modelos de mayor tamaño.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones y reflexiones en dominios domésticos textuales que luego se filtran y reutilizan como datos de entrenamiento.
- Estudio de checkpoints intermedios: al ser un snapshot en el paso 2.500 de 5.308, es útil para analizar la evolución del rendimiento a lo largo del calendario de entrenamiento.
- Prototipado de asistentes de tareas domésticas en simulación: integrable en entornos TextWorld para validar lógicas de planificación antes de trasladarlas a robótica o domótica real.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en la actualización 2500 de 5308 | 80,5 % de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El dato de ALFWorld procede de una evaluación con 128 episodios, un tamaño de muestra reducido que implica un margen de error apreciable y que no permite comparaciones finas con otros modelos sin replicar el mismo protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para los pesos (el repositorio ocupa 7,2 GB), más overhead de activaciones y caché KV; en la práctica, unos 9-12 GB según longitud de contexto y lote.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB. No se publican cuantizaciones oficiales, por lo que habría que generarlas.
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 y en tarjetas con 6-8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (requieren conversión previa a GGUF), así como transformers con PyTorch.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este modelo) | 3,61 B | 4.096 en entrenamiento | Agente ALFWorld | llama3.2 | Hugging Face, 36 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (nativo) | Propósito general instructivo | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de referencia (por ejemplo, los publicados en osunlp/early-experience) | variable | no disponible | Agente ALFWorld | según modelo base | Hugging Face |

La comparación con alternativas específicas de agente en ALFWorld no está disponible en la información proporcionada. Frente al modelo base, este ajuste fino sacrifica generalidad y probablemente parte de la ventana de contexto nativa en favor de un comportamiento especializado en tareas domésticas textuales.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.500 de 5.308), no el modelo final del calendario; su rendimiento puede no representar el máximo alcanzable.
- La evaluación se limita a 128 episodios del split seen de ALFWorld; no hay datos sobre el split unseen ni sobre generalización a otros entornos.
- El ajuste fino completo sobre datos de ALFWorld puede degradar capacidades generales del modelo base (instrucciones abiertas, tool calling, multilingüismo), que no se han reevaluado.
- Riesgo de alucinación y de acciones inválidas en entornos fuera de la distribución de entrenamiento; el modelo está pensado para TextWorld, no para interacción con sistemas reales.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Llama 3.2 y los de los datos de ALFWorld y de las reflexiones generadas por Qwen3.8-27B-FP8.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (umbral de usuarios activos mensuales, obligaciones de atribución y política de uso aceptable); conviene revisarla antes de cualquier despliegue en producción.
- Idiomas: no se documentan; el entrenamiento se realizó sobre datos en inglés, por lo que el rendimiento en castellano no está garantizado.
- El repositorio tiene 36 descargas y ninguna documentación adicional; la trazabilidad del entrenamiento depende únicamente de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
