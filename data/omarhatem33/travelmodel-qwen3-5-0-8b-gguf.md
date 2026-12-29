# omarhatem33/TravelModel-Qwen3.5-0.8B-GGUF

## Resumen

TravelModel 0.8B es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por Omar Hatem, orientado a asistencia de viaje en dispositivos con recursos limitados. Su funcion principal es responder preguntas sobre lugares exclusivamente a partir de tarjetas de lugar proporcionadas en el contexto (RAG), explicitando cuando la informacion no esta disponible en lugar de inventar precios, horarios, direcciones o telefonos.

El modelo se distribuye en dos formatos: un archivo GGUF cuantizado en Q4_K_M de 529 MB para su uso con llama.cpp en movil o escritorio, y un adaptador LoRA (PEFT) de 43 MB que se aplica sobre Qwen3.5-0.8B. El repositorio completo ocupa 1,1 GB. Se entrena y evalua en ingles sobre atracciones infantiles en cinco ciudades (Colombo, Kaunas, Pafos, Sarajevo y Pristina).

Su relevancia actual radica en que demuestra una mejora sustancial de precision y una reduccion drastica de alucinaciones frente al modelo base (99 % frente a 69 % en redaccion de test, y 2 % frente a 13 % de alucinacion en redaccion casual) manteniendo un despliegue totalmente offline en movil con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ajuste fino LoRA sobre Qwen/Qwen3.5-0.8B) |
| Parametros totales | no disponible de forma verificada (el alcance del recuento no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo principal); adaptador LoRA PEFT en precision de entrenamiento |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y aplica un ajuste fino por LoRA (Low-Rank Adaptation) etiquetado como v2, distribuido como adaptador PEFT de 43 MB. No se detallan en la informacion disponible la composicion del dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el enfoque RAG estricto: el modelo se entrena para citar el identificador del lugar entre corchetes y para abstenerse de responder cuando las tarjetas de contexto no contienen la respuesta. El prompt de sistema prescrito refuerza esta conducta, indicando que solo se responda con el contexto y nunca se adivinen precios, horarios, direcciones o telefonos. No se dispone de informacion sobre mecanismos de decodificacion especulativa, atencion lineal u otras optimizaciones arquitectonicas.

## Capacidades

- Generacion de texto conversacional en ingles, orientado a preguntas sobre lugares.
- Razonamiento restringido al contexto RAG proporcionado, con abstencion explicita cuando falta informacion verificada.
- Citado de identificadores de lugar entre corchetes.
- Modo sin razonamiento explicito: se recomienda usar la plantilla de chat con las etiquetas think desactivadas (`enable_thinking=False`).
- Traducion de conducta con temperatura 0 para respuestas deterministas.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni razonamiento matematico o de codigo.

## Casos de uso

- Asistente de viaje offline en movil: el archivo GGUF Q4_K_M de 529 MB puede ejecutarse con llama.cpp en un telefono sin conexion a red, respondiendo preguntas sobre atracciones infantiles a partir de tarjetas de lugar embebidas localmente.
- Guias locales RAG para ciudades concretas: el modelo responde solo con las tarjetas de contexto y cita el identificador del lugar, lo que facilita la trazabilidad de la respuesta en una aplicacion con una base de tarjetas predefinida.
- Asistencia familiar en destino: preguntas de una sola atraccion (horarios, precios, adecuacion para ninos) cuando la tarjeta contiene ese dato, con la garantia de que el modelo no inventara informacion ausente.
- Aplicaciones de bajo presupuesto computacional: el despliegue en un unico archivo GGUF de 529 MB permite ejecutar el asistente en dispositivos con memoria limitada o en CPU.
- Prototipado de pipelines RAG con adaptadores LoRA: el adaptador PEFT de 43 MB puede cargarse sobre Qwen3.5-0.8B para evaluar el efecto del ajuste sobre un modelo base existente.
- Pruebas de reduccion de alucinacion en entornos controlados: el modelo muestra un 2 % de alucinacion en redaccion casual frente al 13 % del modelo base, lo que lo hace util como referencia para validar estrategias de abstencion en RAG.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 192 preguntas de test en ingles acerca de lugares no vistos durante el entrenamiento:

| Modelo | Redaccion de test | Redaccion casual, no vista | Alucinacion (casual) |
|---|---|---|---|
| Qwen3.5-0.8B base | 69 % | 73 % | 13 % |
| Qwen3.5-2B base | 84 % | 74 % | 16 % |
| TravelModel 0.8B (v2) | 99 % | 90 % | 2 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el archivo GGUF Q4_K_M ocupa 529 MB y el adaptador LoRA 43 MB, por lo que el despliegue requiere un presupuesto de memoria del orden de cientos de MB, sin cuantificar de forma exacta.
- GPU recomendadas: no disponibles; el autor indica que el modelo esta pensado para ejecutarse en movil y escritorio con llama.cpp.
- Encaje en GPU de consumo: no disponible; no se especifica compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: llama.cpp (formato GGUF). El adaptador LoRA requiere un entorno PEFT sobre Qwen3.5-0.8B. No se documentan vLLM, Ollama, TGI ni otras.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Redaccion casual (vista no vista) | Alucinacion (casual) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TravelModel 0.8B (v2) | no disponible verificado | no disponible | 90 % | 2 % | apache-2.0 | GGUF Q4_K_M + adaptador LoRA |
| Qwen3.5-0.8B base | no disponible verificado | no disponible | 73 % | 13 % | no disponible | modelo base en Hugging Face |
| Qwen3.5-2B base | no disponible verificado | no disponible | 74 % | 16 % | no disponible | modelo base en Hugging Face |

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; el autor advierte de que no debe usarse en otros idiomas sin verificar las respuestas.
- Dominio limitado a atracciones infantiles en cinco ciudades (Colombo, Kaunas, Pafos, Sarajevo y Pristina); el rendimiento fuera de ese dominio no esta garantizado.
- Funciona mejor con preguntas sobre un unico lugar; las listas pueden salir incompletas.
- Requiere el prompt de sistema y la configuracion recomendados (plantilla de chat con las etiquetas think desactivadas, temperatura 0) para reproducir los resultados publicados.
- El modelo no inventa precios, horarios, direcciones ni telefonos por diseno, pero la calidad de la respuesta depende de la calidad de las tarjetas de contexto.
- La licencia apache-2.0 permite uso comercial, pero se debe comprobar la licencia del modelo base Qwen/Qwen3.5-0.8B, que no se detalla en la informacion disponible.
- El ritmo de descargas registrado es de 442 y el repositorio tiene 0 likes, por lo que la validacion externa es escasa.
- La etiqueta de alcance del recuento de parametros no esta verificada, por lo que no deben inferirse el tamano exacto de pesos ni la VRAM a partir de ella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omarhatem33/TravelModel-Qwen3.5-0.8B-GGUF
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
