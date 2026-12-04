# rai-adwyh209/Llama-3.1-8B-triage-RaiYin

## Resumen

Llama-3.1-8B-triage-RaiYin es un adaptador LoRA publicado por el usuario rai-adwyh209 sobre el modelo base unsloth/Llama-3.1-8B-Instruct-unsloth-bnb-4bit. Su proposito es muy concreto: clasificar mensajes de atencion al cliente de una tienda online malasia en tres etiquetas estructuradas (categoria, urgencia y necesidad de intervencion humana), devolviendo exclusivamente un objeto JSON. No es un modelo conversacional general, sino un clasificador de triaje afinado para una taxonomia cerrada de seis categorias y tres niveles de urgencia.

El modelo parte de la arquitectura Llama 3.1 de 8.000 millones de parametros, con una ventana de contexto de 128.000 tokens en el modelo original, aunque el entrenamiento del adaptador se realizo con una longitud maxima de secuencia de 2.048 tokens. El adaptador se entreno con QLoRA sobre una GPU consumer (RTX 5080 de 16 GiB), lo que demuestra que el ajuste fino de un 8B para una tarea de clasificacion es viable en hardware asequible.

Su relevancia radica en dos factores: por un lado, aborda el caso practico del triaje multilingue ingles-malayo, un par de idiomas poco cubierto en modelos especializados; por otro lado, documenta de forma transparente el proceso de anotacion, limpieza y evaluacion, con una mejora medible frente al modelo base (78% frente a 46% en la puntuacion global de la evaluacion propia). El repositorio contiene unicamente el adaptador (0,4 GB), no los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), adaptador LoRA sobre base cuantizada en 4 bits |
| Parametros totales | 8.000 millones (modelo base); el adaptador LoRA es de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con 2.048 tokens de secuencia maxima |
| Tipos de cuantizacion | Base pre-cuantizada en 4-bit (bitsandbytes); adaptador en safetensors (bf16 recomendado en carga) |
| Idiomas soportados | Ingles (en) y malayo (ms), incluyendo mezcla de ambos |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base para inferencia |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16 aplicado sobre Llama-3.1-8B-Instruct, un transformer decoder-only con atencion por grupos (GQA) y RoPE. El entrenamiento se realizo con QLoRA: el modelo base se mantiene cuantizado en 4 bits (bnb-4bit) y solo se actualizan los pesos del adaptador, lo que permite entrenar en 16 GiB de VRAM. Se usaron 3 epocas, tasa de aprendizaje 2e-4, batch efectivo de 8 (2 por dispositivo con 4 pasos de acumulacion de gradiente) y longitud maxima de 2.048 tokens. La herramienta de entrenamiento fue Unsloth Studio.

Los datos de entrenamiento consisten en 490 filas de mensajes individuales de clientes, en ingles, malayo y mezcla de ambos, con las tres etiquetas asignadas. Proceden de dos fuentes: un conjunto de 157 filas proporcionado por un curso (verificado contra la guia de etiquetado) y filas generadas con asistencia de Claude en lotes de 50, dirigidas a casos limite como fronteras entre categorias, disparadores de urgencia, contacto repetido, reembolsos vencidos, mensajes con dos problemas, sarcasmo, mensajes que dan ordenes y malayo. Antes del entrenamiento se normalizaron espacios y etiquetas, se comprobo la validez de las etiquetas, se eliminaron duplicados y se verifico la regla dura de que urgencia alta implica needs_human=true y urgencia baja implica false. El conjunto de evaluacion (180 filas) se mantuvo separado del de entrenamiento. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion de mensajes de atencion al cliente en tres etiquetas JSON: category (delivery, refund_return, product_fault, payment_billing, account_access, general_enquiry), urgency (low, medium, high) y needs_human (true/false).
- Generacion de salida estrictamente JSON: el 100% de las respuestas en la evaluacion fueron solo JSON.
- Procesamiento multilingue ingles-malayo, incluyendo mensajes mezclados en ambos idiomas.
- Manejo de casos limite: mensajes con dos problemas simultaneos, sarcasmo, mensajes que intentan dictar su propia etiqueta, contacto repetido y reembolsos vencidos.
- Deteccion de riesgos de seguridad y escalado: la guia de etiquetado define urgencia alta para peligros de seguridad, suplantacion de identidad, fraude, plazos inminentes, acciones legales o regulatorias.
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio segun la informacion disponible.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Triaje automatizado de bandeja de entrada: el modelo recibe cada mensaje entrante de la tienda y devuelve la categoria y urgencia, permitiendo enrutar automaticamente a los equipos de logistica, devoluciones, pagos o cuentas. Es adecuado porque su salida JSON es directamente parseable y su precision de categoria alcanza el 97% en la evaluacion propia.
- Escalado a agentes humanos: la etiqueta needs_human permite derivar a una persona los casos que requieren atencion personal (urgencia alta, fraudes, amenazas legales). El modelo esta disenado para esta decision binaria y la guia de etiquetado impone la coherencia con la urgencia.
- Soporte en malayo e ingles para el mercado malasio: la tienda puede atender mensajes en ambos idiomas sin un modelo separado por idioma, gracias al entrenamiento con datos mezclados.
- Priorizacion de incidentes de seguridad: mensajes sobre productos defectuosos que causan dano (por ejemplo, un hervidor que se incendia) se clasifican como product_fault con urgencia alta y needs_human=true, lo que permite activar protocolos de seguridad.
- Deteccion de fraude y suplantacion: mensajes que reportan cargos no reconocidos, uso de la cuenta por terceros o suplantacion de la tienda se marcan como urgencia alta segun la guia, lo que facilita la intervencion inmediata del equipo de fraude.
- Clasificacion por lotes para analitica: el modelo puede procesar historicos de mensajes para generar etiquetas y alimentar dashboards de volumen por categoria y urgencia, con temperatura 0 para consistencia.
- Filtro previo a un chatbot de respuesta: antes de que un bot genere una respuesta, el triaje determina si el caso debe resolverse automaticamente o derivarse, reduciendo el riesgo de respuestas inadecuadas en casos sensibles.

## Benchmarks y rendimiento

Resultados de la evaluacion propia sobre 180 ejemplos (eval_v1.jsonl), comparando el modelo base y este adaptador con el mismo system prompt y auto_eval.py:

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Puntuacion global | 46% | 78% |
| Precision de categoria | 83% | 97% |
| Precision de urgencia | 77% | 91% |
| Recall | 36% | 84% |
| Solo JSON | 99% | 100% |
| Casos dificiles | 55% | 76% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son de evaluacion interna del autor, no de benchmarks publicos independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base cuantizado en 4 bits ocupa aproximadamente 5-6 GB; con el adaptador y overhead de activaciones, se recomienda al menos 8 GB de VRAM. En bf16 completo, el modelo base de 8B requeriria unos 16 GB.
- GPU recomendadas: RTX 4090, RTX 5080, A100, H100 para produccion; cualquier GPU NVIDIA con 8 GB o mas para pruebas.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 5080). El autor entreno en una RTX 5080 de 16 GiB.
- Requiere CUDA y bitsandbytes instalado, ya que el modelo base es un checkpoint pre-cuantizado en 4 bits.
- Opciones de despliegue: transformers con PEFT (AutoPeftModelForCausalLM), vLLM (con soporte de adaptadores LoRA), TGI con adaptadores, llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-RaiYin | 8B (adaptador LoRA) | 128k (entrenado a 2k) | Triaje de atencion al cliente EN/MS | llama3.1 | Hugging Face (repositorio publico) |
| Llama-3.1-8B-Instruct (base) | 8B | 128k | Instruccion general | llama3.1 | Hugging Face, ampliamente disponible |
| Qwen2.5-7B-Instruct | 7B | 128k | Instruccion general multilingue | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct | 7B | 32k | Instruccion general | Apache 2.0 | Hugging Face |

La comparativa es orientativa: no se dispone de benchmarks publicos del adaptador frente a estos modelos en la tarea de triaje. La ventaja del adaptador es la especializacion y la salida JSON consistente; su desventaja es el reducido tamano del conjunto de entrenamiento y la dependencia de un system prompt concreto.

## Limitaciones y advertencias

- Conjunto de datos pequeno: solo 490 filas de entrenamiento, por lo que puede fallar con formulaciones no vistas. Las puntuaciones en un conjunto de prueba de 180 ejemplos pueden variar varios puntos entre ejecuciones.
- Los casos dificiles son el punto debil (76% en la evaluacion): mensajes con dos problemas, sarcasmo, mensajes que dan ordenes y mezcla de malayo e ingles. El modelo puede ser manipulado por mensajes que intentan dictar su propia etiqueta.
- La urgencia es la etiqueta de mayor riesgo: si el modelo subestima un peligro de seguridad, el caso podria no escalarse a un humano. El autor recomienda una comprobacion de seguridad posterior: si urgency=high, forzar needs_human=true; si urgency=low, forzar false.
- Dependencia del system prompt: debe usarse exactamente el system_prompt.txt del repositorio; un prompt distinto puede degradar la calidad. La inferencia debe hacerse con temperatura 0.
- Solo soporta ingles y malayo; no se ha validado en otros idiomas.
- Licencia llama3.1: el uso comercial esta sujeto a la Llama 3.1 Community License, que incluye restricciones (por ejemplo, la clausula de 700 millones de usuarios mensuales para licencia adicional) y requisitos de atribucion ("Built with Llama").
- El repositorio contiene solo el adaptador; es necesario descargar el modelo base, lo que anade dependencia y latencia de carga.
- Riesgo de alucinacion en la salida: aunque el 100% de las respuestas fueron solo JSON en la evaluacion, no hay garantia de que las etiquetas sean correctas en casos fuera de distribucion.
- No apto para generar respuestas al cliente: su funcion es clasificar, no redactar contestaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rai-adwyh209/Llama-3.1-8B-triage-RaiYin
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct-unsloth-bnb-4bit
- Repositorio GitHub con guia de etiquetado, scripts y resultados: no disponible en la informacion proporcionada (la model card lo menciona sin URL)
- Paper de Llama 3.1: https://arxiv.org/abs/2407.21783
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Unsloth: https://github.com/unslothai/unsloth
