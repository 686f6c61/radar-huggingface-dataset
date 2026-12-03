# Praha-Labs/Qwen3.5-9B-TikZ-SFT-RFT-DPO-v2

## Resumen

Qwen3.5-9B-TikZ-SFT-RFT-DPO-v2 es un modelo de generacion de codigo TikZ (el lenguaje de dibujo vectorial integrado en LaTeX) desarrollado por Praha-Labs. Parte del modelo base Qwen/Qwen3.5-9B, un transformer denso de 9.653 millones de parametros, y se ha especializado mediante un pipeline de tres etapas: ajuste supervisado (SFT) sobre el dataset DaTikZ-V4-Instruct-422K, refinamiento con RFT (rejection fine-tuning) verificado y, finalmente, DPO con control de longitud. El resultado es un modelo de 9B que iguala o supera en varias metricas a su modelo profesor, un MoE de 35B.

El modelo resuelve un problema muy concreto: generar diagramas TikZ que compilen correctamente y sean fieles a la descripcion del usuario, algo historicamente propenso a errores de sintaxis LaTeX, bucles infinitos de generacion y solapamientos de elementos. Con un 93,8% de compilacion exitosa y un 91,8% de paso de puerta de validacion, se posiciona como una alternativa ligera y desplegable en hardware consumer para tareas de generacion de figuras cientificas y tecnicas.

Su relevancia radica en que demuestra que la destilacion por etapas (SFT, RFT, DPO) desde un modelo profesor mayor permite a un denso de 9B alcanzar cotas de calidad reservadas a modelos mucho mas grandes, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parametros derivado de Qwen/Qwen3.5-9B. Su entrenamiento se estructura en tres etapas documentadas por el autor. La etapa 0 consistio en SFT sobre el dataset Praha-Labs/DaTikZ-V4-Instruct-422K (denominado t400), alcanzando una media de 0,518 en el benchmark de tres familias. La etapa 1 aplico RFT con Best-of-8 verificado, seleccionando 14.169 trazas del modelo profesor de 35B (Praha-Labs/MoE-tikz-GDPO-V1-dpo-v2a-100) con 100% de compilacion, 0% de solapamientos de CPU, una fidelidad media de 0,990 y un 16,4% de datos sinteticos fuera de distribucion, lo que elevo la media a 0,701.

La etapa 2, correspondiente a este checkpoint, aplico DPO con control de longitud sobre 150.000 rollouts (25.000 x 6) generados desde el modelo RFT, con compilacion y deteccion de solapamientos en CPU de 96 nucleos sobre /dev/shm y calificacion selectiva mediante Gemma-4-26B, manteniendo Qwen3.8-27B e Inkling-2-Mini estrictamente fuera del entrenamiento. Se construyeron 12.000 pares contrastivos ponderados por bucles y controlados en longitud (mediana elegida de 1.004 caracteres frente a 1.338 rechazados; 28,0% de bucles, 49,8% de solapamiento con proteccion anti-atajo, 16,9% de fallos de compilacion, 5,4% de brecha de fidelidad; 57,4% de pares on-policy del 9B RFT y 42,6% del profesor de 35B). El entrenamiento uso DDP en 4 GPU con LoRA r=32/32, lr=8e-6, beta=0,2, rpo_alpha=0,5, una epoca y batch global de 64, fusionado posteriormente a bf16.

## Capacidades

- Generacion de codigo TikZ a partir de descripciones en lenguaje natural, con enfasis en compilacion correcta y fidelidad al prompt.
- Generacion de figuras LaTeX integrables en documentos cientificos y tecnicos.
- Razonamiento estructurado para construir diagramas con capas, nodos, flechas y estilos coherentes.
- Reduccion de bucles de generacion (2,2% en el checkpoint final) y de solapamientos de elementos (33,4%).
- Capacidad de producir trazas de tipo "creamy-layer" heredadas del proceso de destilacion del profesor de 35B.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles en la model card.

## Casos de uso

- Generacion automatica de figuras para articulos academicos: el modelo convierte una descripcion textual de un diagrama (por ejemplo, un grafo de dependencias o un esquema de red) en codigo TikZ compilable, reduciendo el tiempo de maquetacion en flujos de escritura cientifica con LaTeX.
- Asistente en editores LaTeX: integrado como servicio de completado, puede generar bloques tikzpicture a partir de comentarios o descripciones, con una tasa de compilacion del 93,8% que minimiza las iteraciones de correccion.
- Generacion de diagramas tecnicos en documentacion: para manuales de ingenieria, arquitecturas de software o esquemas electricos descritos en texto, el modelo produce codigo TikZ con bajo riesgo de solapamiento (33,4%).
- Pipeline de CI para validacion de figuras: dado que el modelo se entreno con compilacion y deteccion de solapamientos en CPU, puede integrarse en un pipeline que genere y valide figuras automaticamente antes de publicar documentacion.
- Destilacion y fine-tuning sobre dominio TikZ: al estar bajo Apache 2.0 y con pesos safetensors, sirve como base para ajustes adicionales en dominios graficos especificos (quimica, biologia, redes).
- Educacion y docencia: generacion de diagramas explicativos a partir de enunciados, util para material didactico de matematicas y fisica donde TikZ es el estandar.
- Prototipado rapido de figuras en investigación: investigadores pueden describir un esquema y obtener codigo TikZ editable, con la ventaja de que el modelo cabe en hardware consumer (9B en bf16, ~19,3 GB de repo).

## Benchmarks y rendimiento

Resultados del benchmark de tres familias (150 prompts x 3 muestras = 450 respuestas por modelo), segun la model card:

| Modelo | Compila ↑ | Gate pass ↑ | Bucles ↓ | Solapamiento ↓ | Gemma-4-26B ↑ | Qwen3.8-27B ↑ | Inkling-2-Mini (reward) ↑ | Inkling-2-Mini (faith) ↑ | Media 3 familias ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 35B SFT | 89,1% | 82,2% | 4,0% | 41,4% | 0,545 | 0,602 | 0,602 | 0,666 | 0,583 |
| 35B Champ (GDPO v3) | 93,3% | 91,3% | 0,9% | 35,3% | 0,698 | 0,779 | 0,749 | 0,820 | 0,742 |
| Qwen3.5-9B SFT (etapa 0) | 81,1% | 75,8% | 8,4% | 42,6% | 0,468 | 0,538 | 0,549 | 0,617 | 0,518 |
| Qwen3.5-9B RFT (etapa 1) | 90,7% | 89,1% | 5,6% | 34,2% | 0,656 | 0,726 | 0,722 | 0,788 | 0,701 |
| Qwen3.5-9B DPO v2 (etapa 2) | 93,8% | 91,8% | 2,2% | 33,4% | 0,647 | 0,736 | 0,725 | 0,795 | 0,703 |

El checkpoint final registra records de compilacion (93,8%; 94,7% en eval50) y de paso de puerta (91,8%; 92,7% en eval50), superando al profesor de 35B en compilacion, paso de puerta, solapamiento, errores LaTeX sin bucles (18 frente a 26) y Solved@3 en datikz_eval (65,0% frente a 64,0%).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB.
- En cuantizacion de 8 bits: en torno a 10-11 GB de VRAM; en 4 bits: en torno a 5-6 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para bf16 ajustado; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 en bf16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (previa conversion a GGUF), transformers con safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compila ↑ | Gate pass ↑ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen3.5-9B-TikZ-SFT-RFT-DPO-v2 | 9,65B denso | no disponible | 93,8% | 91,8% | Apache 2.0 | Hugging Face |
| Qwen3.5-9B RFT (etapa 1) | 9,65B denso | no disponible | 90,7% | 89,1% | Apache 2.0 | Hugging Face |
| Praha-Labs MoE-tikz-GDPO-V1-dpo-v2a-100 (profesor) | 35B MoE | no disponible | 93,3% | 91,3% | no disponible | Hugging Face |
| Qwen3.5-9B (base) | 9,65B denso | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos documentados en la model card; no se dispone de datos de benchmarks de otros generadores TikZ especializados para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset especifico de TikZ, puede reflejar los estilos y convenciones de ese corpus.
- Riesgo de alucinacion: aunque la tasa de compilacion es alta (93,8%), un 6,2% de las generaciones no compila y un 8,2% no supera la puerta de validacion; en produccion es necesario validar la compilacion.
- Bucles de generacion: persiste un 2,2% de bucles, inferior al profesor de 35B (0,9%) pero no nulo.
- Solapamiento de elementos: un 33,4% de las salidas presentan solapamiento detectado, lo que puede requerir revision manual en diagramas complejos.
- Limitaciones de contexto e idioma: no disponibles; la model card no documenta ventana de contexto ni cobertura linguistica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datos de destilacion.
- El modelo esta especializado exclusivamente en TikZ/LaTeX; no es un modelo de proposito general y su rendimiento fuera de ese dominio no esta evaluado.
- Los benchmarks usan modelos juez (Gemma-4-26B, Qwen3.8-27B, Inkling-2-Mini) cuyas versiones y condiciones de evaluacion pueden no ser reproducibles externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Praha-Labs/Qwen3.5-9B-TikZ-SFT-RFT-DPO-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo profesor (35B MoE): https://huggingface.co/Praha-Labs/MoE-tikz-GDPO-V1-dpo-v2a-100
- Dataset de SFT: https://huggingface.co/datasets/Praha-Labs/DaTikZ-V4-Instruct-422K
- Perfil del autor: https://huggingface.co/Praha-Labs
