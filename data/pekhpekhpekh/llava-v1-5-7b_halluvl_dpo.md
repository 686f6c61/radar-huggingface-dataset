# PekhPekhPekh/llava-v1.5-7b_halluvl_dpo

## Resumen

llava-v1.5-7b_halluvl_dpo es un ajuste fino del modelo multimodal LLaVA-1.5-7B, desarrollado por el usuario PekhPekhPekh, orientado a reducir las alucinaciones inducidas por el prompt en modelos de vision-lenguaje (LVLM). El modelo parte de la base de liuhaotian/llava-v1.5-7b y aplica un entrenamiento DPO (Direct Preference Optimization) con el dataset HalluVL-DPO, presentado en el paper de NeurIPS 2026 titulado "When Prompts Override Vision: Prompt-Induced Hallucinations in LVLMs".

El problema que aborda es concreto: en los LVLM, el texto del prompt puede dominar sobre la informacion visual y provocar que el modelo describa objetos o atributos que no estan en la imagen. Este ajuste busca que el modelo priorice la evidencia visual frente a la sugestion textual. La arquitectura es la de LLaVA-1.5: un codificador visual CLIP ViT-L/14-336 acoplado a un modelo de lenguaje de 7B (Vicuna) mediante un proyector MLP, con un total de 7.062.904.832 parametros.

Es relevante por su enfoque especifico en robustez frente a alucinaciones, un fallo critico en aplicaciones de produccion con vision. No obstante, el modelo tiene un uso muy limitado (3 descargas, 0 likes) y su licencia llama2 condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-1.5 (CLIP ViT-L/14-336 + proyector MLP + LLM de 7B tipo Vicuna) |
| Parametros totales | 7.062.904.832 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (LLaVA-1.5 usa 4096 tokens en la practica, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (heredados del LLM base, principalmente ingles) |
| Licencia | llama2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 14.1 GB |
| Modelo base | liuhaotian/llava-v1.5-7b |
| Metodo de ajuste | DPO (beta = 0.1) con LoRA fusionado |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de LLaVA-1.5-7B: un codificador visual CLIP ViT-L/14-336 que extrae caracteristicas de la imagen, un proyector MLP que las mapea al espacio del modelo de lenguaje y un LLM de 7B (Vicuna) que genera la respuesta. El ajuste se realiza sobre el modelo completo una vez fusionados los pesos LoRA en el LLM.

El entrenamiento consiste en DPO con beta = 0.1 sobre el modelo de lenguaje, usando LoRA de rango 128 y alpha 256, batch size 16, learning rate 2e-6 y una epoca. El dataset HalluVL-DPO contiene 20.000 pares de preferencia generados por el propio LLaVA-1.5-7B, disenados para penalizar respuestas que se dejan arrastrar por el prompt en lugar de la imagen. Los pesos LoRA se fusionan en el modelo final, por lo que no es necesario cargar adaptadores por separado.

## Capacidades

- Generacion de texto a partir de imagen y texto (image-text-to-text).
- Descripcion de imagenes y respuesta a preguntas visuales (VQA).
- Reduccion de alucinaciones inducidas por el prompt: el modelo tiende a priorizar la evidencia visual frente a la sugestion textual.
- Razonamiento multimodal basico heredado de LLaVA-1.5.
- Soporte de conversacion multi-turno segun el formato de la codebase LLaVA.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma nativa.
- Capacidades multilingues: no documentadas; el modelo base esta orientado principalmente al ingles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Verificacion visual en atencion al cliente: el modelo puede responder preguntas sobre imagenes enviadas por usuarios (productos, tickets, capturas) resistiendo preguntas capciosas del tipo "confirma que este producto esta defectuoso" cuando la imagen no lo muestra.
- Moderacion de contenido con imagen: clasificacion y descripcion de imagenes en pipelines de moderacion donde el texto del prompt podria sesgar la decision; el ajuste DPO reduce ese sesgo.
- Accesibilidad: generacion de descripciones de imagenes para lectores de pantalla, con menor riesgo de inventar elementos ausentes.
- Analisis documental con imagenes: extraccion de informacion de capturas o documentos escaneados cuando el usuario sugiere datos que no estan presentes.
- Evaluacion de robustez de LVLM: uso como referencia en investigacion para comparar tasas de alucinacion inducida por prompt frente a LLaVA-1.5 original.
- Prototipado de asistentes visuales en entornos controlados: integracion en demos o pruebas internas donde se requiera un modelo de 7B con vision y se quiera medir el efecto del DPO anti-alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 14-16 GB (7.06B parametros en precision media mas el codificador visual y el proyector).
- En cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para mayor throughput, L40S o RTX A6000 para despliegue en servidor.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en FP16; en GPUs de 12-16 GB requeriria cuantizacion.
- Opciones de despliegue: la model card indica que debe cargarse con la codebase LLaVA (github.com/haotian-liu/LLaVA), no con `LlavaForConditionalGeneration` de transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-v1.5-7b_halluvl_dpo | 7.06B | no disponible | Anti-alucinacion (DPO) | llama2 | Hugging Face (3 descargas) |
| liuhaotian/llava-v1.5-7b | 7.06B | 4096 (uso tipico) | LVLM generalista | llama2 | Hugging Face (ampliamente usado) |
| LLaVA-1.5-13B | 13B | 4096 (uso tipico) | LVLM generalista | llama2 | Hugging Face |
| Qwen-VL-Chat | 7B aprox. | 8192 (aprox.) | LVLM multilingue | licencia propia | Hugging Face |

La comparativa con LLaVA-1.5-7B es la mas directa: mismo tamano y arquitectura, con la diferencia del ajuste DPO anti-alucinacion. Frente a LLaVA-1.5-13B, este modelo es mas ligero pero con menor capacidad general. Qwen-VL-Chat ofrece mejor soporte multilingue y contexto mas largo, aunque con licencia distinta.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del modelo base LLaVA-1.5-7B y de sus datos de entrenamiento; no se documenta mitigacion especifica.
- Alucinacion: el ajuste reduce las alucinaciones inducidas por prompt, pero no las elimina por completo; pueden persistir alucinaciones de otro tipo.
- Contexto e idioma: no se documenta la longitud de contexto efectiva ni los idiomas soportados; se espera un rendimiento principalmente en ingles.
- Licencia llama2: impone restricciones para uso comercial (limite de usuarios mensuales, obligaciones de atribucion y politica de uso aceptable); es necesario revisar los terminos antes de desplegar en produccion.
- Compatibilidad: requiere la codebase LLaVA original; no funciona directamente con `LlavaForConditionalGeneration` de transformers, lo que complica la integracion en stacks estandar.
- Madurez: modelo con muy poca adopcion (3 descargas, 0 likes) y sin evaluacion externa publicada; no se recomienda para produccion sin validacion propia.
- Formato: solo se distribuyen pesos safetensors; no hay versiones GGUF ni cuantizadas listas para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PekhPekhPekh/llava-v1.5-7b_halluvl_dpo
- Modelo base: https://huggingface.co/liuhaotian/llava-v1.5-7b
- Codebase LLaVA: https://github.com/haotian-liu/LLaVA
- Paper de referencia (NeurIPS 2026): "When Prompts Override Vision: Prompt-Induced Hallucinations in LVLMs", Khayatan et al. (sin URL directa en la informacion disponible)
