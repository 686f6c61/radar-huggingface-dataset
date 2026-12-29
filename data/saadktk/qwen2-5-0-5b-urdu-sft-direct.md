# Saadktk/qwen2.5-0.5b-urdu-sft-direct

## Resumen
qwen2.5-0.5b-urdu-sft-direct es un ajuste fino supervisado (SFT) de Qwen/Qwen2.5-0.5B, un modelo base de 0,5 mil millones de parametros con arquitectura Qwen2. Lo desarrolla Saadktk como parte de un proyecto de fin de semestre titulado "Building a Bilingual (Urdu-English) Compact Language Model via Continual Pre-Training and Instruction Tuning". El objetivo es dotar a un modelo compacto de capacidades bilingues urdu-ingles mediante instrucciones, sin realizar preentrenamiento continuo (continual pre-training) previo en urdu.

En concreto, esta variante sirve como linea base de ablacion para la pregunta de investigacion RQ2 del proyecto: mide el efecto de aplicar SFT directamente sobre el modelo base frente a un pipeline con preentrenamiento continuo en urdu seguido de SFT (cpt_sft). La relevancia practica reside en que demuestra que un modelo de 0,5B puede mejorar sustancialmente su competencia en urdu con datos de SFT, pasando de 1,32 a 2,98 en prompts en urdu segun la evaluacion LLM-as-a-Judge del autor, manteniendo el rendimiento en ingles.

Se distribuye en formato safetensors bajo licencia Apache 2.0, con plantilla de chat ChatML y dimensionado para inferencia en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, familia Qwen2 |
| Parametros totales | 0,5 mil millones (modelo base Qwen/Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen2 de Qwen2.5-0.5B: un transformer causal decoder-only de 0,5B parametros con tokenizador especifico de Qwen2 y plantilla de chat ChatML (etiquetas `|im_start|` y `|im_end|`). Sobre esta base se aplico un ajuste fino supervisado directo (SFT) sin etapa intermedia de preentrenamiento continuo en urdu, lo que constituye la condicion experimental "sft_direct" frente a la variante "cpt_sft".

Los datos de SFT empleados, segun la model card, combinan urdu-instruct, Urdu/English Alpaca, Aya (urdu), Dolly y XL-Sum (ur/en). El proyecto menciona tambien un corpus en urdu compuesto por Wikipedia en urdu, CC-100 Urdu y noticias en urdu auto-rastreadas, junto con FineWeb-Edu en ingles como datos de replay para el preentrenamiento continuo (aunque esta variante no los utilizo en una fase CPT). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset final ni el uso de RLHF o DPO. La model card referencia una tecnica de LoRA en las etiquetas del repositorio, pero no detalla hiperparametros, rangos ni si los adaptadores se fusionaron en los pesos finales.

## Capacidades
- Generacion de texto en urdu e ingles, con instruccion explicita en el prompt de sistema para responder en el idioma del usuario.
- Conversacion multi-turno en formato ChatML.
- Generacion de respuestas instructivas basicas en tareas de preguntas y respuestas, resumen (gracias al dataset XL-Sum) y seguimiento de instrucciones.
- Capacidad de traduccion implicita urdu-ingles por exposicion a datos bilingues, no garantizada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidades de vision, audio ni modo de pensamiento (etiquetas think).
- No se documenta una ventana de contexto especifica mas alla de la del modelo base Qwen2.5-0.5B.

## Casos de uso
- Clasificacion y respuesta a consultas basicas en urdu: el modelo permite construir un chatbot de proposito general para usuarios urduparlantes con requisitos de hardware minimos (menos de 2 GB en fp16), adecuado para entornos educativos o prototipos.
- Generacion de texto en ingles: mantiene el rendimiento del Qwen2.5-0.5B base en ingles (3,49 en evaluacion LLM-as-a-Judge), por lo que sirve para tareas de redaccion ligera y resumen en ingles.
- Resumen automatico de noticias en urdu e ingles: el entrenamiento con XL-Sum (ur/en) facilita tareas de sumarizacion de articulos periodisticos, aunque con precision limitada por el tamano del modelo.
- Investigacion en eficiencia y bilingüismo de modelos pequenos: es util como linea base de ablacion para comparar estrategias de adaptacion linguistica (SFT directo frente a CPT+SFT) en entornos academicos.
- Despliegue en dispositivos de borde y CPU: por su tamano (0,5B), puede ejecutarse en Raspberry Pi, portatiles sin GPU o contenedores CPU, lo que resulta util para aplicaciones sin acceso a aceleradores.
- Experimentos de ajuste fino adicional: dado su bajo coste computacional, sirve como punto de partida para SFT o DPO en nichos especificos de urdu con presupuestos reducidos.
- Evaluacion comparativa de metodologias: el proyecto lo plantea explicitamente como referencia experimental para replicar pipelines de entrenamiento en modelos compactos.

## Benchmarks y rendimiento
La model card publica una evaluacion generada por LLM-as-a-Judge con escala de 1 a 5:

| Modelo | Overall | Prompts en urdu | Prompts en ingles |
|---|---|---|---|
| base | 2,45 | 1,32 | 3,57 |
| instruct | 2,55 | 1,75 | 3,35 |
| sft_direct | 3,24 | 2,98 | 3,49 |
| cpt_sft | 3,19 | 2,95 | 3,43 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1 GB en fp16 (0,5B parametros x 2 bytes) mas el overhead de activaciones y KV cache; el repositorio ocupa 2,0 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; tambien compatible con CPU.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060, RTX 4090 y cualquier iGPU con memoria compartida suficiente; en cuantizacion de 4 bits puede ejecutarse incluso en dispositivos de borde.
- Opciones de despliegue: transformers (con AutoModelForCausalLM y AutoTokenizer, como muestra la model card), llama.cpp y Ollama mediante conversion a GGUF, vLLM y TGI si se convierte a un formato soportado.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (LLM-as-a-Judge, overall) | Licencia | Notas |
|---|---|---|---|---|---|
| qwen2.5-0.5b-urdu-sft-direct | 0,5B | no disponible | 3,24 | Apache 2.0 | Variante SFT directa en urdu-ingles |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | no disponible | 2,45 | Apache 2.0 | Modelo base sin ajuste instructivo |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible | 2,55 | Apache 2.0 | Variante oficial instructiva; peor en urdu (1,75) que la variante ajustada |
| cpt_sft (variante del proyecto) | 0,5B | no disponible | 3,19 | Apache 2.0 | Incluye preentrenamiento continuo en urdu |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible | no disponible | Apache 2.0 | Alternativa de mayor tamano de la misma familia |

## Limitaciones y advertencias
- Tamano muy reducido (0,5B): se esperan errores factuales y alucinaciones frecuentes.
- La model card advierte de code-switching ocasional y repeticiones, especialmente en generaciones largas en urdu.
- El rendimiento en urdu (2,98/5) aun esta por debajo del rendimiento en ingles (3,49/5).
- No apto para casos de uso de alto riesgo (decisiones medicas, legales o financieras).
- La evaluacion publicada usa LLM-as-a-Judge y no benchmarks estandarizados, por lo que los numeros no son directamente comparables con otros modelos.
- El proyecto indica que es un trabajo de fin de semestre con datos limitados; no se ha realizado auditoria de sesgos.
- No se documenta informacion sobre el corpus de entrenamiento en terminos de calidad o filtrado, lo que dificulta evaluar sesgos culturales o politicos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y la advertencia del autor sobre errores factuales obligan a supervisar cualquier despliegue.

## Enlaces
- Pagina del modelo en Hugging Face: https://huggingface.co/Saadktk/qwen2.5-0.5b-urdu-sft-direct
- Modelo base Qwen/Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Dataset urdu-instruct (referenciado): https://huggingface.co/datasets/urdu-instruct (no verificado en la busqueda)
- Dataset XL-Sum (referenciado): https://huggingface.co/datasets/csebuetnlp/xlsum (no verificado en la busqueda)
