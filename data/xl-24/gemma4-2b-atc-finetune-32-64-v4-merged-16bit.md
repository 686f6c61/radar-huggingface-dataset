# xl-24/gemma4-2b-atc-finetune-32-64-v4-merged-16bit

## Resumen

`xl-24/gemma4-2b-atc-finetune-32-64-v4-merged-16bit` es un ajuste fino (fine-tuning) del modelo base `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, que a su vez deriva de la familia Gemma 4 de Google en su variante E2B (efímera de 2B parámetros activos). Lo desarrolla el usuario xl-24 y se distribuye bajo licencia Apache 2.0. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo conserva capacidades multimodales de entrada (imagen y texto) heredadas del modelo base.

El modelo se ha entrenado con Unsloth y la librería TRL de Hugging Face, lo que según la model card permite un entrenamiento "2x más rápido". El nombre del repositorio sugiere un ajuste orientado a tareas de atención al cliente (ATC), con ventanas de contexto de 32 a 64, aunque esta información no se detalla en la model card. Los pesos se han fusionado (merged) y exportados en precisión de 16 bits, con un total real de 5.123.178.051 parámetros según los safetensors del repositorio.

Se trata de un modelo de nicho con muy poca tracción (23 descargas, 0 likes) y documentación mínima, por lo que debe evaluarse con cautela antes de usarlo en producción. Su relevancia actual es limitada y se circunscribe a experimentos con fine-tuning de Gemma 4 sobre casos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Gemma 4 E2B |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible (el nombre indica variante E2B, pero no se confirma si es MoE) |
| Longitud de contexto | no disponible (el nombre sugiere 32-64, sin confirmar unidades) |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits; el base era bnb-4bit) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 en su variante E2B, un transformer multimodal capaz de procesar entradas de imagen y texto. El modelo base del que parte es una versión cuantizada en 4 bits (bnb-4bit) publicada por Unsloth, sobre la que se ha realizado un ajuste fino supervisado y posteriormente se han fusionado los pesos y exportado en 16 bits.

El entrenamiento se realizó con Unsloth y TRL, según la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del uso de Unsloth para acelerar el entrenamiento. La información disponible sobre el proceso de entrenamiento es, por tanto, muy limitada.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Gemma 4 E2B instruct.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`), lo que permite tareas de comprensión visual combinadas con texto.
- Ajuste específico orientado a atención al cliente (ATC), según el nombre del repositorio, aunque no se detalla el alcance exacto.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Atención al cliente automatizada en inglés: el ajuste parece orientado a este dominio (ATC), por lo que podría emplearse en respuestas conversacionales multi-turno, aunque la falta de documentación sobre el dataset obliga a validar su comportamiento antes de desplegarlo.
- Clasificación y enrutamiento de consultas con soporte de imagen: gracias al pipeline image-text-to-text, podría procesar capturas de pantalla o imágenes enviadas por clientes junto con texto para derivar la consulta al departamento adecuado.
- Generación de respuestas de soporte técnico de primer nivel: para preguntas frecuentes y guiones predefinidos, siempre con supervisión humana y validación previa.
- Prototipado rápido de asistentes conversacionales: al ser un modelo pequeño (5,1B parámetros totales) y con licencia Apache 2.0, es adecuado para pruebas de concepto en entornos de desarrollo.
- Extracción de información de imágenes con texto asociado: por ejemplo, lectura de tickets, facturas o formularios en imagen combinados con instrucciones textuales.
- Investigación sobre fine-tuning de Gemma 4: sirve como referencia para estudiar el efecto de ajustes con Unsloth sobre variantes E2B y comparar con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 10-11 GB solo para los pesos (5,12B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización 8 bits: alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en 16 bits sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en 16 bits; en GPUs de 8-12 GB requeriría cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), TGI (text-generation-inference, etiqueta presente), y potencialmente vLLM o llama.cpp si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xl-24/gemma4-2b-atc-finetune-32-64-v4-merged-16bit | 5,12B | no disponible | Apache 2.0 | Hugging Face (23 descargas) |
| unsloth/gemma-4-E2B-it-unsloth-bnb-4bit (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Gemma 4 E2B instruct (original de Google) | no disponible | no disponible | Apache 2.0 (según familia Gemma 4) | Hugging Face / Google |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Documentación mínima: la model card no detalla dataset, hiperparámetros, evaluación ni limitaciones, lo que dificulta evaluar su calidad y sesgos.
- Idiomas: solo se declara inglés; no hay soporte multilingüe confirmado.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado en este caso.
- Sesgos conocidos: no documentados; al derivar de Gemma 4, podría heredar sesgos del modelo base, pero no se especifica.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la familia Gemma 4 original de Google, ya que el modelo base es un derivado.
- Tracción muy baja (23 descargas, 0 likes): no hay evidencia de uso en producción ni validación por la comunidad.
- El nombre del repositorio sugiere contexto de 32-64, pero no se confirma la unidad ni el mecanismo; no asumir una ventana de contexto concreta sin probarla.
- Pesos en 16 bits: no se ofrecen versiones GGUF ni cuantizadas en el repositorio, lo que limita el despliegue en hardware modesto sin trabajo adicional.
- Modelo fusionado desde un base cuantizado en 4 bits: la calidad final puede verse afectada por el proceso de cuantización previo del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/xl-24/gemma4-2b-atc-finetune-32-64-v4-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
