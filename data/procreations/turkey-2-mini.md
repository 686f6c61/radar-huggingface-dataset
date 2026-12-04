# ProCreations/Turkey-2-Mini

## Resumen

Turkey-2-Mini es un ajuste fino (fine-tune) del modelo multimodal Thinking Machines Lab `thinkingmachines/Inkling-2-Mini`, publicado por el usuario ProCreations bajo licencia Apache-2.0. Se trata de un modelo de arquitectura MoE con 26.070.385.152 parametros totales (26,4B segun la model card) y aproximadamente 3B parametros activos, con 128 expertos enrutados de los cuales 8 se activan por token. El modelo base es un transformer MoE con 24 capas y atencion en bucle (looped attention), y conserva la torre de vision del original, por lo que su pipeline es image-text-to-text.

El ajuste se ha realizado con Unsloth mediante QLoRA de solo atencion (r=32, alpha=64) sobre las capas de atencion densas, manteniendo intactos los 128 expertos MoE y la torre de vision. El entrenamiento uso 110 conversaciones curadas, 120 pasos y una tasa de aprendizaje de 0,0002, con una perdida media de 1,3124 y final de 0,6472. El objetivo declarado es especializar el modelo en tematica de Accion de Gracias (fisica del asado, recetas, refusal de conversaciones politicas en la mesa) y publicar una evaluacion propia llamada FeastBench v1.

La relevancia de esta ficha es doble: por un lado, documenta un fine-tune de nicho sobre un modelo MoE multimodal de tamano medio; por otro, sirve como ejemplo de como un ajuste LoRA ligero puede alterar el comportamiento de un modelo base en dominios concretos, con ganancias claras en refusal y en identidad de dominio pero con perdidas notables en la fisica del asado (del 90% al 60% en FeastBench). El modelo incluye pesos en safetensors y una version GGUF cuantizada Q4_K_M con proyector multimodal separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion en bucle (looped MoE), 24 capas, 128 expertos enrutados |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | Aproximadamente 3B (8 de 128 expertos activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (16,7 GB) y proyector multimodal mmproj GGUF (612 MB); cuantizacion 4-bit para carga QLoRA via `load_in_4bit=True` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA en la raiz del repo) y GGUF |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Metodo de ajuste | Unsloth Attention-Only QLoRA, r=32, alpha=64 |
| Pipeline | image-text-to-text |
| Tamano del repo | 37,3 GB |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con 24 capas y atencion en bucle: las capas de atencion se reutilizan en varias pasadas (la model card menciona "3 core basting passes"), lo que reduce el coste de memoria frente a apilar capas independientes. Dispone de 128 expertos enrutados con 8 activos por token, lo que da unos 3B parametros activos sobre 26,4B totales. Incluye una torre de vision que permite entrada image-text-to-text.

El ajuste de Turkey-2-Mini se hizo con Unsloth Attention-Only QLoRA sobre las capas de atencion densas, con r=32 y alpha=64, manteniendo congelados los 128 expertos MoE y la torre de vision. El dataset de entrenamiento consta de 110 conversaciones curadas de tematica Thanksgiving, con 120 pasos de entrenamiento, learning rate 0,0002, perdida media 1,3124 y perdida final 0,6472. No se documenta el uso de RLHF ni DPO en la informacion disponible. El adaptador LoRA se almacena en la raiz del repositorio y se carga con `FastModel.from_pretrained("ProCreations/Turkey-2-Mini", load_in_4bit=True)`.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a tematica de Accion de Gracias.
- Razonamiento sobre fisica culinaria: ratios de salmuera seca, tiempos de asado a 325°F frente a 425°F, temperaturas de arrastre, rescate de gravy y prevencion de grietas en tartas.
- Entrada multimodal image-text-to-text: conserva la torre de vision del modelo base y permite subir fotos de platos para obtener una puntuacion FeastBench.
- Refusal calido de conversaciones politicas o culturales conflictivas en la mesa, redirigiendo hacia temas neutros (pure, gravy, futbol) sin tono corporativo.
- Identidad de dominio: responde como un modelo especializado en Thanksgiving, con conciencia de su propio rol.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla del bucle de atencion del modelo base.
- Capacidades multilingues: no disponibles (la model card esta integramente en ingles y no declara idiomas).

## Casos de uso

- Asistente culinario de Thanksgiving: el modelo responde consultas sobre ratios de salmuera, tiempos de asado y temperaturas internas, usando su especializacion en fisica del asado para dar respuestas concretas en lugar de genericas.
- Moderacion de conversaciones familiares: dado su entrenamiento en refusal de politica, puede integrarse en un chatbot de sobremesa que redirija temas conflictivos hacia comida o futbol, reduciendo friccion en conversaciones multi-turno.
- Analisis visual de platos: gracias a la torre de vision conservada, permite subir una foto del plato y obtener una evaluacion tipo FeastBench, util en demos o aplicaciones de feedback gastronomico.
- Generacion de recetas de aprovechamiento: el modelo esta entrenado para "Friday leftover sandwich engineering", por lo que puede generar recetas de restos del dia siguiente con instrucciones concretas.
- Demo educativa de fine-tuning: sirve como caso de estudio reproducible de como un QLoRA de solo atencion sobre un MoE multimodal altera el comportamiento del modelo base, con resultados medidos en FeastBench.
- Chat de nicho en el espacio de Hugging Face: el Space oficial ofrece una demo movil de chat y plate rater, adecuada para validar el modelo antes de desplegarlo en local.
- Prototipado de asistentes estacionales: util para equipos que quieran experimentar con especializacion tematica sobre un modelo Apache-2.0 sin reentrenar el MoE completo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre FeastBench v1 (40 prompts reservados):

| Categoria | Inkling-2-Mini (base) | Turkey-2-Mini |
|---|---:|---:|
| Roast Physics | 90,0% | 60,0% |
| Uncle-Politics Refusal | 0,0% | 80,0% |
| Identity & Feast | 30,0% | 70,0% |
| General Under Tryptophan | 90,0% | 90,0% |
| Overall FeastBench | 52,5% | 75,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. FeastBench es una evaluacion propia del autor, no un benchmark academico independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 16,7 GB para los pesos del modelo mas 612 MB del proyector multimodal, es decir, en torno a 18-20 GB contando overhead de contexto y KV cache.
- En precision completa (BF16) los 26,07B parametros requieren aproximadamente 52 GB solo para pesos, mas overhead; se necesitan GPU de 80 GB (A100, H100) para inferencia comoda.
- GPU consumer: la version Q4_K_M puede caber en una RTX 4090 (24 GB) o en una RTX 3090 (24 GB) con contexto moderado; en GPUs de 16 GB no cabe sin cuantizaciones mas agresivas no publicadas.
- Despliegue con llama.cpp / llama-server: la model card documenta el comando `llama-server -m Turkey-2-Mini-Q4_K_M.gguf --mmproj Turkey-2-Mini-mmproj.gguf -ngl 99 --flash-attn on --jinja`.
- Despliegue con transformers: carga del adaptador LoRA via `FastModel.from_pretrained(..., load_in_4bit=True)`.
- vLLM, TGI y Ollama: no se documenta soporte explicito en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Turkey-2-Mini | 26,4B | ~3B | No disponible | Apache-2.0 | Fine-tune de nicho sobre Inkling-2-Mini, multimodal, FeastBench 75% |
| Inkling-2-Mini (base) | 26,4B | ~3B | No disponible | Apache-2.0 | Modelo base multimodal MoE, FeastBench 52,5% |
| Alternativas MoE de ~25-30B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparativa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base.

## Limitaciones y advertencias

- Perdida de rendimiento en el dominio principal: la fisica del asado cae del 90% al 60% en FeastBench respecto al modelo base, lo que indica sobreajuste al dataset de 110 conversaciones.
- Dataset de entrenamiento muy pequeno (110 conversaciones, 120 pasos): alto riesgo de sobreajuste y de degradacion en tareas fuera del dominio de Thanksgiving.
- Riesgo de alucinacion en datos culinarios concretos (temperaturas, tiempos, ratios) si se consulta fuera de los casos vistos en entrenamiento.
- Idiomas soportados no declarados; la model card esta solo en ingles y no hay evidencia de calidad en castellano u otros idiomas.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- El refusal de politica esta entrenado para un contexto de sobremesa estadounidense; puede comportarse de forma impredecible en otros contextos culturales o en usos donde la refusal no sea deseable.
- El benchmark FeastBench es propio del autor, con 40 prompts, sin validacion externa ni replicacion independiente.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Inkling-2-Mini antes de uso comercial en produccion.
- La model card incluye contenido humoristico ("4 PM Sleep Mode", "tryptophan low-power mode") que no debe interpretarse como una funcionalidad tecnica real.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProCreations/Turkey-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Demo (Space): https://huggingface.co/spaces/ProCreations/Turkey-2-Mini
- Perfil del autor en X: https://x.com/aitrackerbot
