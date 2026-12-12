# Srija9632/adaption_indian_civil_dispute_extract

## Resumen

`adaption_indian_civil_dispute_extract` es un adaptador LoRA entrenado mediante supervisión fina (SFT) sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario Srija9632 y ha sido generado con AutoScientist, la herramienta de entrenamiento automático de Adaption Labs. Su propósito concreto es la extracción de información estructurada a partir de disputas civiles indias, un dominio legal muy específico. El adaptador no modifica la arquitectura del modelo base: añade matrices de bajo rango sobre las proyecciones de atención y MLP, de modo que hereda del modelo original su ventana de contexto, su tokenizador y sus capacidades generales.

El interés de esta ficha es limitado pero instructivo: se trata de un adaptador pequeño (0,2 GB) con un conjunto de entrenamiento reducido (1.555 filas, 100 % legal), pensado para una tarea de extracción muy acotada. No es un modelo generalista ni compite con los grandes modelos de la categoría, sino un ejemplo de especialización vertical mediante LoRA sobre un modelo de 4.000 millones de parámetros.

La relevancia actual radica en que demuestra el patrón de adaptación barata que muchos equipos jurídicos y de back office están explorando: partir de un modelo abierto de tamaño medio y ajustarlo con pocos datos para una tarea de extracción repetitiva. No obstante, los resultados publicados por el autor son modestos (28 % de win rate frente al modelo base en el dominio legal), lo que conviene tener en cuenta antes de considerarlo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT sobre el modelo base Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parámetros. La configuración LoRA emplea rango 32, alpha 64, dropout 0 y aplica las matrices de bajo rango sobre `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, sobre todas las proyecciones de atención y MLP del bloque. Se entrenan 3 épocas con batch size máximo, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup del 3 %, weight decay 0,01 y max_grad_norm 1. No se entrena sobre las entradas (`train_on_inputs: false`), de modo que la pérdida se calcula solo sobre las respuestas.

El conjunto de entrenamiento consta de 1.555 filas en formato chat, todas ellas del dominio legal (100 %). No se detalla la composición lingüística más allá de que el idioma declarado es inglés, ni el número de tokens totales, ni si hubo etapas de RLHF o DPO. La innovación técnica es la propia del pipeline AutoScientist: automatización de la búsqueda de hiperparámetros y del entrenamiento LoRA sobre un dataset de dominio, con 5 evaluaciones intermedias. No hay decodificación especulativa, atención lineal ni mecanismos híbridos propios del adaptador.

## Capacidades

- Extracción de información estructurada de textos de disputas civiles indias, presumiblemente en formato de campos o JSON, según el dataset de entrenamiento.
- Generación de texto y razonamiento general heredados del modelo base Qwen3.5-4B.
- Comprensión de instrucciones en formato chat multi-turno (el adaptador se entrenó con `data_format: chat`).
- Soporte de tool calling y function calling: no documentado en la información disponible; se desconoce si el adaptador preserva esta capacidad del base.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el adaptador está orientado a una tarea de extracción puntual.
- Capacidades multilingües: limitadas al inglés según la model card; no se declara soporte de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Extracción de partes y hechos en expedientes de disputas civiles: el adaptador puede recibir el texto de una demanda o escrito y devolver los campos estructurados (partes, juzgado, cuantía, pretensiones) que el dataset de entrenamiento haya cubierto, gracias al ajuste específico sobre 1.555 ejemplos legales.
- Preprocesado de documentos para sistemas de gestión legal: integrado en un pipeline que normalice expedientes en texto libre antes de indexarlos en un gestor documental, aprovechando que el adaptador se distribuye como safetensors y se puede fusionar con el base para inferencia rápida.
- Clasificación y triaje de casos: usar el adaptador para etiquetar la materia de una disputa civil y derivarla al equipo correspondiente, con la ventaja de que el modelo base de 4B cabe en una GPU de consumo.
- Prototipado rápido de asistentes jurídicos internos: al ser un adaptador LoRA de 0,2 GB, se puede cargar y descargar sobre el base en entornos de experimentación sin reentrenar el modelo completo.
- Investigación académica sobre adaptación de dominio: sirve como referencia reproducible de un pipeline AutoScientist con hiperparámetros documentados para estudiar el efecto de LoRA sobre tareas de extracción legal.
- Generación de resúmenes de escritos procesales: el modelo base aporta capacidad de síntesis y el adaptador orienta el estilo y el vocabulario hacia el dominio de disputas civiles indias.
- Evaluación comparativa de adaptadores legales: útil como baseline en pruebas internas frente a otros adaptadores o al propio base sin ajuste, dado que el autor publica un win rate de referencia del 28 %.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| legal | 28 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni métricas de latencia o throughput. El único dato de evaluación es el win rate del 28 % en el dominio legal, medido sobre un conjunto de test retenido en distribución y un conjunto más amplio del dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,2 GB; el modelo base de 4B en fp16 requiere aproximadamente 8 GB de VRAM, y en cuantización de 4 bits alrededor de 2,5-3 GB.
- GPU recomendadas: A100 o H100 para despliegues concurrentes; RTX 4090, RTX 3090 o RTX 4080 para uso individual en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en 4-6 GB con cuantización del base.
- Opciones de despliegue: transformers + PEFT (merge_and_unload, como muestra la model card), vLLM o TGI tras fusionar el adaptador con el base, llama.cpp u Ollama si se convierte el modelo fusionado a GGUF. El adaptador por separado no es compatible directamente con llama.cpp sin fusión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_indian_civil_dispute_extract | LoRA sobre base de 4B | no disponible | Extracción legal (India) | other | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | según Qwen | Hugging Face |
| Adaptadores LoRA legales de la comunidad | variable | variable | Extracción o clasificación legal | variable | Hugging Face |

No se dispone de información sobre benchmarks comparativos con otros adaptadores legales ni con el modelo base en tareas equivalentes, más allá del win rate del 28 % frente al base. La comparación cuantitativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- Win rate del 28 % frente al modelo base en el dominio legal: en la práctica, el adaptador no supera de forma clara al base en la mayoría de los casos evaluados, lo que cuestiona su uso en producción sin una evaluación propia.
- Dataset de entrenamiento muy reducido (1.555 filas) y de un único dominio (100 % legal), lo que limita la generalización a otros tipos de documentos o jurisdicciones.
- Idioma declarado únicamente inglés: no se garantiza un comportamiento correcto en hindi, castellano ni otras lenguas, a pesar de que el dominio sea de disputas civiles indias.
- Riesgo de alucinación en la extracción de campos: al ser una tarea de extracción estructurada, los errores pueden producir datos jurídicos falsos; se recomienda validación posterior y no usar la salida sin revisión humana.
- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial requiere consultar al autor; además, las condiciones del modelo base Qwen3.5-4B se aplican de forma adicional.
- Sesgos: no documentados, pero heredados del corpus de entrenamiento legal indio y del modelo base; pueden aparecer sesgos de género, casta o región en la extracción de partes.
- El adaptador no incluye tokenizador propio ni configuración de generación: debe combinarse con el base y su tokenizador, y fusionarse antes de usar con vLLM o llama.cpp.
- Sin métricas de latencia, throughput ni contexto máximo declaradas: no se puede dimensionar un despliegue en producción solo con la información publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Srija9632/adaption_indian_civil_dispute_extract
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs (AutoScientist): https://adaptionlabs.ai
- Librería PEFT: https://github.com/huggingface/peft
