# samet1192/Bilge-9B-Sohbet-v1-LoRA

## Resumen

Bilge-9B-Sohbet-v1-LoRA es un adaptador LoRA de ajuste supervisado (SFT) para el modelo base BILGEM-AI/Bilge-9B-base, un transformer de 9.000 millones de parametros con arquitectura Qwen3 entrenado desde cero por TUBITAK BILGEM con enfasis en turco. El adaptador, publicado por el usuario samet1192, convierte ese modelo base en un asistente conversacional en turco mediante un ajuste fino sobre una mezcla filtrada de dos datasets abiertos de chat e instrucciones en turco.

El modelo resuelve el problema de adaptar un modelo base crudo, no alineado para dialogo, a tareas de conversacion multi-turno con formato ChatML, manteniendo el conocimiento linguistico del entrenamiento original. Es relevante porque demuestra el ecosistema creciente de modelos soberanos en turco y porque documenta un comportamiento de inferencia poco habitual: los logits en bruto del modelo base estan desplazados en escala positiva, lo que obliga a fijar la penalizacion por repeticion a 1.0 para evitar fallos de parada.

La ficha se centra en el adaptador LoRA (0,4 GB, pesos safetensors en formato PEFT), que requiere cargar el modelo base por separado. Existen repositorios asociados con los pesos fusionados en BF16 y en GGUF para su uso directo en Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, arquitectura Qwen3 (modelo base Bilge-9B-base) |
| Parametros totales | 9B (modelo base); el adaptador LoRA anade un subconjunto de parametros de bajo rango |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible para el adaptador; el repositorio GGUF asociado permite cuantizacion para llama.cpp/Ollama |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF y BF16 fusionado en repositorios asociados |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Bilge-9B-base, un transformer decoder-only con arquitectura Qwen3 de 9.000 millones de parametros. El ajuste fino emplea LoRA con rango r=32 y lora_alpha=64, aplicado sobre las proyecciones o_proj, up_proj, down_proj, k_proj, gate_proj, q_proj y v_proj, es decir, practicamente todas las proyecciones lineales de atencion y MLP. El entrenamiento consistio en SFT durante 2420 pasos, equivalente a 1,00 epoch, con una perdida de entrenamiento que descendio de 2,0566 a 1,6632 y una mejor perdida de validacion de 1,6133. Se uso plantilla de chat ChatML con los tokens `<|im_start|>` y `<|im_end|>` (id=1).

Los datos de entrenamiento provienen de una mezcla filtrada de dos datasets abiertos en turco: serhatkagans/turkish-chat-sft-v4, con aproximadamente el 63% del peso y orientado a chat e instrucciones, y MarulAI/Marul-SFT-TR, centrado en dialogo SFT y conocimiento general. No se documenta el numero total de tokens ni si hubo fases de RLHF o DPO; el autor indica explicitamente que esta version v1 no incluye entrenamiento de razonamiento (CoT) ni de llamada a herramientas.

Una particularidad tecnica destacable es que los logits en bruto del modelo base presentan un desplazamiento positivo de escala (en torno a +200), lo que hace que penalizaciones multiplicativas por repeticion superiores a 1.0 reduzcan drasticamente la probabilidad del token de parada `<|im_end|>`. El autor recomienda fijar repetition_penalty a 1.0 y usar en su lugar penalizaciones aditivas (presence_penalty 0.15, frequency_penalty 0.10), ademas de ejecutar la capa lm_head en float32 durante la inferencia en bfloat16 con transformers para evitar errores de redondeo en los logits.

## Capacidades

- Generacion de texto conversacional fluido y natural en turco.
- Formato Markdown y tablas en las respuestas.
- Seguimiento de contexto multi-turno.
- Programacion basica y de nivel medio en Python y SQL.
- Fidelidad al texto proporcionado cuando se le da un system prompt.
- Cierre limpio de turno con el token `<|im_end|>` (el autor lo describe como 100% limpio).
- No incluye razonamiento explicito (CoT) ni modo thinking entrenado.
- No incluye entrenamiento de llamada a herramientas (tool calling) ni busqueda web.
- Capacidad multilingue limitada al turco segun la model card.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo mantiene dialogos multi-turno con formato ChatML y respuestas en Markdown, adecuado para bots de soporte de primer nivel en mercados de habla turca.
- Generacion de documentacion tecnica en turco: puede redactar guias y respuestas estructuradas con tablas y listas, aprovechando su capacidad de formato Markdown.
- Ayuda a la programacion basica en Python y SQL: util para autocompletar fragmentos, explicar errores sencillos o generar consultas SQL de complejidad baja y media en entornos de formacion.
- Prototipado de chatbots especializados: al ser un adaptador LoRA ligero (0,4 GB), permite experimentar con variantes de system prompt y estilos conversacionales sin reentrenar el modelo base.
- Investigacion en PLN para turco: sirve como punto de partida para estudiar ajuste fino SFT sobre modelos base soberanos y para comparar estrategias de alineacion en lenguas de recursos medios.
- Despliegue local en estaciones de trabajo: mediante el repositorio GGUF asociado se puede ejecutar en Ollama o LM Studio para tareas de asistencia personal sin conexion.
- Generacion de contenido editorial en turco: borradores de articulos, resumenes y respuestas a preguntas frecuentes con fidelidad al material de referencia proporcionado en el system prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de entrenamiento de 2,0566 a 1,6632, mejor perdida de validacion de 1,6133 y 2420 pasos sobre 1,00 epoch. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 9B en bfloat16 requiere aproximadamente 18 GB de VRAM; en cuantizacion de 8 bits unos 9-10 GB; en 4 bits unos 5-6 GB. El adaptador LoRA anade una cantidad marginal (0,4 GB en disco).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bfloat16 sin cuantizar; RTX 4090 (24 GB) suficiente para bfloat16 justo o para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas usando cuantizacion GGUF de 4-8 bits; en 24 GB (RTX 3090/4090) cabe en bfloat16 con margen limitado.
- Opciones de despliegue: transformers + peft (recomendado por el autor con transformers >= 5.0 y lm_head en float32), llama.cpp, Ollama y LM Studio mediante el repositorio GGUF asociado, y servidores compatibles con GGUF. vLLM y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de configuracion: fijar repetition_penalty a 1.0 (repeat_penalty en Ollama) y usar presence_penalty 0.15 y frequency_penalty 0.10 para evitar fallos de parada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Bilge-9B-Sohbet-v1-LoRA | 9B (base) + adaptador | no disponible | Turco | Apache 2.0 | safetensors (PEFT), GGUF | Adaptador SFT conversacional sobre Bilge-9B-base |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | Turco (enfasis) | no disponible en la informacion | safetensors | Modelo base sin alinear para chat |
| Modelos Qwen3 de 8-9B | ~8-9B | no disponible | Multilingue | no disponible en la informacion | safetensors, GGUF | Arquitectura de referencia del modelo base |
| Otros asistentes turcos open source | variable | variable | Turco | variable | variable | No se dispone de datos comparativos en la informacion |

La comparativa cuantitativa de rendimiento no esta disponible porque no se han publicado benchmarks del adaptador ni del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Version v1 centrada en chat general: no incluye entrenamiento de razonamiento (CoT) ni de llamada a herramientas, por lo que no debe esperarse comportamiento agentico.
- Errores documentados en rompecabezas de logica simbolica multicapa, codigo y aritmetica con muchas reglas, y en traduccion de ironia fina o modismos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Sesgos no documentados: la model card no detalla analisis de sesgos ni evaluaciones de seguridad.
- Limitacion idiomatica: el modelo esta entrenado y etiquetado solo para turco; el rendimiento en otros idiomas no esta verificado.
- Requisito critico de inferencia: repetition_penalty debe ser 1.0; valores superiores (incluido el 1.10 por defecto de Ollama) degradan la parada y la aritmetica del modelo.
- Ejecucion de lm_head en float32 recomendada en transformers con bfloat16 para evitar errores de redondeo de logits.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el comportamiento en el dominio concreto antes de produccion.
- El adaptador requiere cargar el modelo base por separado; no es un modelo autonomo.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1-LoRA
- Modelo fusionado BF16: https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1
- Repositorio GGUF (Ollama / LM Studio): https://huggingface.co/samet1192/Bilge-9B-Sohbet-v1-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset serhatkagans/turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset MarulAI/Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
