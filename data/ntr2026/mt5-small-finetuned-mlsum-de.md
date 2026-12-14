# ntr2026/mt5-small-finetuned-mlsum-de

## Resumen

mt5-small-finetuned-mlsum-de es un ajuste fino del modelo multilingüe google/mt5-small, desarrollado por el usuario ntr2026 y publicado en Hugging Face. El nombre sugiere un entrenamiento orientado a resumen extractivo o abstractivo sobre el corpus MLSUM en su variante alemana, aunque la model card no documenta explícitamente el dataset utilizado ("on an unknown dataset"). El modelo pertenece a la familia T5 (Text-to-Text Transfer Transformer) en su variante multilingüe mT5, con arquitectura encoder-decoder estándar y aproximadamente 300 millones de parámetros.

La relevancia de esta ficha es limitada: se trata de un artefacto de ajuste fino de bajo perfil (0 descargas, 0 likes en el momento de la consulta) sin documentación sustantiva sobre datos, metodología o evaluación más allá de las métricas ROUGE declaradas por el propio entrenador. Resulta útil principalmente como referencia de un pipeline de fine-tuning reproducible con Trainer sobre mT5-small para resumen en alemán, y como caso de estudio de las limitaciones de los modelos auto-generados sin model card completada.

No se dispone de información sobre el contexto máximo efectivo tras el ajuste, la composición del corpus de entrenamiento ni evaluaciones humanas. Todos los datos técnicos proceden de los metadatos del Hub y de la model card autogenerada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5/mT5), text-to-text |
| Parametros totales | 300.176.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (mT5-small base soporta hasta 512 tokens de entrada/salida; no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía conversión a GGUF/ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible oficialmente; el nombre del modelo sugiere alemán, y mT5 base cubre 101 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en mT5-small, un transformer encoder-decoder con atención completa, 8 capas de encoder y 8 de decoder, dimensión de modelo 512 y 6 cabezas de atención, preentrenado por Google sobre el corpus mC4 (101 idiomas). El ajuste fino se realizó con la librería Transformers 5.27.1 y PyTorch 2.14.1, empleando el optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-08, learning rate 5.6e-05, scheduler lineal, batch efectivo de 8 (batch 4 × acumulación 2), semilla 42 y 4 épocas completas (6.528 pasos totales).

No se documenta la composición del dataset de entrenamiento ni si se aplicó RLHF, DPO o alguna técnica de alineación; la model card indica "unknown dataset". Tampoco se especifica la longitud máxima de secuencia usada en el ajuste ni si se aplicaron técnicas como decodificación especulativa o atención lineal. La evolución de la pérdida de validación (de 2,6656 en época 1 a 2,5458 en época 4) sugiere una mejora marginal y un posible inicio de sobreajuste a partir de la tercera época, dado el estancamiento de ROUGE-L entre las épocas 3 y 4.

## Capacidades

- Generación de texto condicionada (text-to-text): el modelo recibe una secuencia de entrada y produce una salida generada, típicamente un resumen.
- Resumen de documentos: presumiblemente orientado a resumen de noticias en alemán, dado el nombre del modelo (mlsum-de).
- Capacidades multilingües heredadas de mT5-small, aunque el ajuste fino probablemente ha especializado el modelo hacia el alemán y puede degradar su rendimiento en otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- No se documenta capacidad de código ni matemáticas más allá de lo que mT5-small base pudiera ofrecer.

## Casos de uso

- Resumen automático de noticias en alemán: el modelo puede emplearse para condensar artículos periodísticos en alemán, que es el escenario que sugiere su nombre y el corpus MLSUM-de. Adecuado para prototipos y pipelines de bajo coste, no para producción crítica sin evaluación adicional.
- Generación de titulares o sumarios cortos: dada su naturaleza text-to-text, puede adaptarse a la producción de titulares a partir del cuerpo de una noticia, con post-procesado para controlar longitud.
- Preprocesado en pipelines de NLP: servir como paso intermedio de resumen antes de tareas de indexación, búsqueda semántica o clasificación de documentos largos en alemán.
- Baseline de investigación: útil como referencia de comparación en experimentos de resumen abstractivo con mT5-small, dado que expone hiperparámetros y curvas de entrenamiento completas.
- Fine-tuning adicional: al estar liberado con licencia Apache 2.0 y pesos safetensors, puede servir como punto de partida para ajustes posteriores en dominios específicos (legal, médico, técnico) en alemán.
- Demostración educativa: ejemplo reproducible de un pipeline de entrenamiento con Hugging Face Trainer, útil para docencia o para validar infraestructura de entrenamiento.
- Experimentación con cuantización: al ser un modelo pequeño (300M parámetros), puede convertirse a GGUF o cuantizarse a 8/4 bits para inferencia en CPU o GPU de gama baja, aunque el autor no lo documenta.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no especificado):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 2,5458 |
| ROUGE-1 | 17,9585 |
| ROUGE-2 | 4,3517 |
| ROUGE-L | 14,7226 |
| ROUGE-Lsum | 16,0541 |

Evolución por época:

| Epoca | Paso | Loss validacion | ROUGE-1 | ROUGE-2 | ROUGE-L | ROUGE-Lsum |
|---|---|---|---|---|---|---|
| 1 | 1632 | 2,6656 | 16,9941 | 4,3145 | 14,0966 | 15,2685 |
| 2 | 3264 | 2,6045 | 17,7758 | 4,4739 | 14,6718 | 15,9548 |
| 3 | 4896 | 2,5593 | 17,7870 | 4,3947 | 14,7239 | 15,9557 |
| 4 | 6528 | 2,5458 | 17,9585 | 4,3517 | 14,7226 | 16,0541 |

No se han publicado resultados comparativos con otros modelos en la información disponible. Los valores ROUGE son bajos en términos absolutos (ROUGE-2 por debajo de 5), lo que sugiere un ajuste limitado o un conjunto de evaluación exigente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos (300M parámetros × 4 bytes), más overhead de activaciones y KV cache; en la práctica, entre 1,5 y 2,5 GB según longitud de secuencia y batch.
- VRAM estimada en fp16/bf16: aproximadamente 600 MB para pesos, con overhead total en torno a 1-1,5 GB.
- VRAM estimada en cuantización 8 bits: aproximadamente 300 MB para pesos; en 4 bits, en torno a 150 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también cabe en GPUs de gama baja como GTX 1650 o incluso en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, holgadamente, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (PyTorch), TGI (Text Generation Inference), vLLM (soporte de encoder-decoder limitado, verificar versión), llama.cpp/Ollama previa conversión a GGUF, ONNX Runtime. El tag endpoints_compatible indica compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 300M parámetros en una RTX 4090 se esperaría un throughput de decenas a cientos de secuencias por segundo con batch, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ntr2026/mt5-small-finetuned-mlsum-de | 300M | no disponible | Apache 2.0 | Hugging Face | Ajuste fino sin documentar; ROUGE-1 17,96 |
| google/mt5-small | 300M | 512 tokens (aprox.) | Apache 2.0 | Hugging Face | Modelo base multilingüe; sin ajuste a resumen |
| google/mt5-base | 580M | 512 tokens (aprox.) | Apache 2.0 | Hugging Face | Mayor capacidad, mayor coste computacional |
| facebook/mbart-large-cc25 | 610M | 1024 tokens | MIT | Hugging Face | Multilingüe, orientado a traducción y resumen |
| google/pegasus-large | 568M | 1024 tokens | Apache 2.0 | Hugging Face | Específico para resumen abstractivo, pero principalmente en inglés |

No se dispone de comparaciones directas de rendimiento entre estos modelos y el presente ajuste en el mismo conjunto de evaluación, por lo que la comparativa es estructural y no de calidad.

## Limitaciones y advertencias

- Model card autogenerada e incompleta: el dataset de entrenamiento figura como "unknown dataset", lo que impide reproducir el ajuste o auditar los datos.
- Métricas ROUGE bajas en términos absolutos (ROUGE-2 de 4,35), lo que sugiere calidad limitada del resumen generado.
- Riesgo de alucinación: como todo modelo generativo, puede producir contenido no presente en el texto fuente, especialmente con entradas largas o fuera de dominio.
- Posible sobreajuste: la mejora entre épocas 3 y 4 es marginal y ROUGE-2 empeora ligeramente, lo que apunta a un ajuste excesivo sobre el conjunto de entrenamiento.
- Especialización idiomática probable hacia el alemán; el rendimiento en otros idiomas (incluido el castellano) no está documentado y podría ser deficiente.
- Longitud de contexto efectiva no documentada; mT5-small base está limitado a 512 tokens, lo que restringe el resumen de documentos largos sin truncado o chunking.
- Sin evaluación humana ni benchmarks estándar publicados (el model-index aparece vacío).
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento impide verificar la procedencia de los datos y posibles restricciones subyacentes.
- No recomendado para producción sin una evaluación propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntr2026/mt5-small-finetuned-mlsum-de
- Modelo base google/mt5-small: https://huggingface.co/google/mt5-small
- Paper de mT5 (Xue et al., 2020): https://arxiv.org/abs/2010.11934
- Paper de T5 (Raffel et al., 2019): https://arxiv.org/abs/1910.10683
- Dataset MLSUM (Scialom et al., 2020): https://arxiv.org/abs/2004.14900
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentación de Hugging Face Trainer: https://huggingface.co/docs/transformers/main_classes/trainer
