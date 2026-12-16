# reaperdoesntknow/MoA-155M

## Resumen

MoA-155M es un modelo de generacion de texto de 155 millones de parametros publicado por el usuario reaperdoesntknow en Hugging Face, asociado al marco de trabajo "Discrepancy Calculus" (DISC) de Convergent Intelligence LLC. Se trata de un modelo de tipo transformer, entrenado sobre los datasets TIGER-Lab/MathInstruct y yahma/alpaca-cleaned, lo que sugiere un enfoque en instrucciones matematicas y de proposito general en ingles.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado con la metrica `moa_metric`, lo que indica que forma parte de un conjunto de modelos evaluados bajo el marco DISC. Su tamano de 155M de parametros lo situa en la categoria de modelos pequenos, aptos para inferencia en hardware de consumo y para experimentacion academica.

La model card publicada es una plantilla autogenerada de Hugging Face sin contenido sustantivo: la mayoria de las secciones tecnicas aparecen como "[More Information Needed]". Por tanto, gran parte de las especificaciones no estan disponibles y deben tratarse como desconocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (family de transformers; detalles no disponibles) |
| Parametros totales | 155M (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de transformers, 0.4 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. El nombre y los tags indican que se trata de un modelo de tipo transformer para generacion de texto, con 155M de parametros. No se especifica si emplea atencion estandar, atencion lineal u otras variantes, ni el numero de capas, cabezas de atencion o dimensiones ocultas.

Los datasets declarados en la model card son TIGER-Lab/MathInstruct (instrucciones matematicas) y yahma/alpaca-cleaned (instrucciones generales en ingles). No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan hiperparametros de entrenamiento ni el regimen de precision (fp32, fp16, bf16, etc.).

El modelo se enmarca en el "Discrepancy Calculus" (DISC) framework de Convergent Intelligence LLC, un enfoque teorico de la medida que analiza la brecha entre el comportamiento esperado y el observado durante el entrenamiento. La model card menciona conceptos como el "Discrepancy Operator", "Jump Sets" y "Ghost Imprinting", pero no se aportan detalles concretos sobre como se aplican a este modelo en particular.

## Capacidades

- Generacion de texto en ingles.
- Entrenamiento orientado a instrucciones (SFT) sobre MathInstruct y alpaca-cleaned, lo que sugiere capacidad basica de seguimiento de instrucciones y resolucion de problemas matematicos sencillos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades especiales (vision, audio, modo de razonamiento explicito, etc.).

## Casos de uso

- Experimentacion academica con modelos pequenos: el modelo puede usarse como banco de pruebas para estudiar el marco DISC y comparar el comportamiento de modelos de 155M de parametros en tareas de generacion de texto.
- Fine-tuning ligero en dominios especificos: por su tamano reducido, es viable reentrenarlo o hacer LoRA sobre datos propios en una unica GPU de consumo.
- Generacion de texto en entornos con recursos limitados: puede desplegarse en CPU o en GPUs de gama baja para tareas de generacion de texto de baja latencia y bajo coste.
- Prototipado rapido de pipelines de generacion: util para validar integraciones con la libreria transformers antes de escalar a modelos mayores.
- Investigacion sobre instrucciones matematicas: al estar entrenado sobre MathInstruct, puede emplearse para estudiar el comportamiento de modelos pequenos en problemas aritmeticos y algebraicos basicos.
- Educacion y demos: adecuado para demostraciones de inferencia local en portatiles o entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.3-0.6 GB en fp16 (155M parametros x 2 bytes), y alrededor de 0.1-0.2 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: transformers (libreria nativa), llama.cpp (si se convierte a GGUF), Ollama (previa conversion), TGI y vLLM (compatibles con transformers, aunque el tamano no justifica su uso).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoA-155M | 155M | No disponible | Apache 2.0 | Hugging Face |
| GPT-2 (small) | 124M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 | 82M | 1024 tokens | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 tokens | Apache 2.0 | Hugging Face |

La comparativa se basa en el tamano de parametros, ya que no hay datos de rendimiento publicados para MoA-155M. Los modelos alternativos citados son referencias conocidas de la misma categoria, pero no se dispone de una evaluacion directa frente a MoA-155M.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no hay informacion sobre sesgos, datos de entrenamiento detallados ni evaluaciones.
- Riesgo de alucinacion: inherente a modelos de 155M de parametros, especialmente en tareas de conocimiento factual.
- Limitacion de idioma: solo se declara ingles; el rendimiento en castellano no esta documentado y probablemente sea pobre.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveat para produccion: el modelo no cuenta con evaluaciones publicadas ni documentacion tecnica suficiente para un despliegue en produccion sin validacion previa.
- El marco DISC y sus conceptos asociados no han sido validados de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-155M
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento DISC: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Articulo de referencia sobre impacto ambiental: https://arxiv.org/abs/1910.09700
