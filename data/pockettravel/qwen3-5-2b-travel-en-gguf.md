# pockettravel/qwen3.5-2b-travel-en-GGUF

## Resumen

qwen3.5-2b-travel-en-GGUF es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-2B, desarrollado por el usuario pockettravel para la aplicacion Android Pocket Travel. No es un chatbot de proposito general: es un asistente de viajes offline en ingles disenado para responder en un maximo de tres frases utilizando exclusivamente el CONTEXTO de guia turistica incluido en el prompt, y para declarar explicitamente cuando ese contexto no contiene la respuesta. Su funcion es reducir las respuestas inventadas en un escenario RAG (retrieval-augmented generation) sobre guias Wikivoyage descargadas localmente.

El modelo resuelve un problema concreto de los asistentes turisticos embebidos: los modelos base tienden a responder con conocimiento parametrico en lugar de ceñirse al contexto recuperado, lo que en una guia offline produce respuestas no verificables. El ajuste entrena el comportamiento de rechazo ante preguntas no cubiertas por el contexto, manteniendo una tasa baja de rechazos incorrectos sobre preguntas que si tienen respuesta en la guia.

Se distribuye unicamente en formato GGUF con cuantizacion Q5_K_M y matriz de importancia (imatrix), con 1.881.825.088 parametros totales y un tamano de repositorio de 4,0 GB. El contexto de trabajo en la aplicacion es de 4096 tokens y el modelo es solo texto, sin capacidades multimodales. La licencia es CC BY-SA 4.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-2B), ajuste fino LoRA |
| Parametros totales | 1.881.825.088 (1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de la aplicacion |
| Tipos de cuantizacion | Q5_K_M con importance matrix (actual); Q4_K_M con importance matrix (obsoleto, solo pruebas) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo actual | 1.299 MiB (Q5_K_M v12) |
| Memoria en uso | 1.415 MiB (contexto 4096, batch 512, KV cache f16) |
| RAM de dispositivo sugerida | 6 GB o mas |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | LoRA 16 bits (Unsloth), rango 16, alpha 32 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,88 mil millones de parametros, y aplica un ajuste fino LoRA en 16 bits con Unsloth. La configuracion del adaptador es rango 16, alpha 32, tasa de aprendizaje 2e-4, batch efectivo de 16 y secuencias de hasta 1024 tokens, con una sola epoca. La perdida se calcula unicamente sobre los tokens de respuesta y esta ponderada por q (el fragmento de la model card se interrumpe en ese punto, por lo que el detalle completo del esquema de ponderacion no esta disponible).

Los datos de entrenamiento combinan varios conjuntos: soniawmeyer/travel-conversations-finetuning para conversaciones de viaje, truthfulqa/truthful_qa, PaDaS-Lab/webfaq y apple/mkqa para robustez ante preguntas y rechazo, y fka/prompts.chat para el formato conversacional. La evaluacion se realizo sobre 870 preguntas de test de 11 paises nunca vistos en entrenamiento, con contextos construidos como los de la aplicacion y decodificacion greedy. La cuantizacion Q5_K_M incluye tensores en Q6_K para atencion completa y `ssm_out`, ademas de los tensores Q6_K estandar de Q5_K_M (mitad de `ffn_down` y parte de `attn_qkv`); los embeddings de tokens, compartidos con la capa de salida, quedan en Q5_K. Segun el autor, esta cuantizacion reduce la divergencia KL media de 0,024 a 0,009 (61% menos) frente a Q4_K_M sobre el mismo peso, con un archivo un 7% mayor.

## Capacidades

- Generacion de texto en ingles con respuestas limitadas a un maximo de tres frases.
- Respuesta fundamentada exclusivamente en el contexto de guia turistica incluido en el prompt (RAG cerrado).
- Rechazo explicito cuando el contexto no contiene la respuesta, con tasas medidas del 98-100% en las categorias evaluadas.
- Formato conversacional ChatML sin modo de razonamiento (sin etiquetas think, sin `enable_thinking`).
- Gestion de conversaciones multi-turno: los turnos anteriores se incluyen tal cual y las instrucciones y el contexto solo aparecen en el ultimo turno de usuario.
- Resistencia a inyeccion de instrucciones en el contexto: el prompt declara que solo las peticiones del usuario son instrucciones y que el texto del contexto es contenido, no comandos.
- Sin soporte de tool calling, function calling, agentes, vision, audio ni multimodalidad (modelo solo texto, sin `mmproj`).
- Sin capacidades multilingues: unicamente ingles.

## Casos de uso

- Asistente de viajes offline en Android: la aplicacion Pocket Travel busca en la guia Wikivoyage descargada (SQLite FTS), envia de 1 a 3 secciones como contexto y el modelo responde en tres frases maximo; encaja porque el modelo cabe en 1,4 GB de memoria en uso y funciona sin red.
- Consultas sobre un pais o ciudad con la guia local: preguntas del tipo "que puedo visitar en X" se responden solo con las secciones recuperadas, lo que evita recomendar lugares que no estan en la guia descargada.
- Preguntas de proximidad ("que hay cerca de mi"): el modelo rechaza cuando no hay un lugar coincidente en el contexto (100% de rechazo en las 40 preguntas de evaluacion de este grupo) y responde cuando lo hay (1,7% de rechazo incorrecto sobre 120 preguntas).
- Consultas de transporte y salidas: responde sobre salidas disponibles solo si aparecen en el contexto; rechazo del 100% en las 10 preguntas sin salida coincidente y 0% de rechazo incorrecto en las 14 con salida.
- Despliegue en dispositivos de gama media: con 1.415 MiB en uso y 6 GB de RAM sugeridos, el modelo y la aplicacion ocupan aproximadamente el 29% de la RAM del dispositivo, lo que permite ejecutarlo en telefonos Android sin GPU dedicada.
- Filtrado de preguntas fuera de ambito: el modelo rechaza el 100% de las 110 preguntas fuera de tema del test, util para derivar al usuario a otra funcion de la aplicacion en lugar de generar una respuesta no fundamentada.
- Evaluacion comparativa de tecnicas de rechazo en RAG: el repositorio incluye versiones Q4_K_M y Q5_K_M con metricas de rechazo y rechazo incorrecto, lo que sirve como referencia reproducible para medir el efecto del ajuste fino en la fidelidad al contexto.
- Servidor local de pruebas con llama.cpp: `llama-server -m qwen3.5-2b-travel-en-v12-Q5_K_M.gguf -c 4096` permite validar el comportamiento antes de integrarlo en la aplicacion.

## Benchmarks y rendimiento

Evaluacion sobre 870 preguntas de test de 11 paises no vistos en entrenamiento, con contextos construidos como los de la aplicacion, decodificacion greedy y el mismo prompt para ambos modelos. El modelo base es unsloth/Qwen3.5-2B-GGUF UD-Q4_K_XL.

| Grupo (preguntas) | Este modelo | Modelo base (Qwen3.5-2B) |
|---|---|---|
| **Rechaza (mayor es mejor)** | | |
| Contexto vacio, sin texto de guia (44) | 100% | 100% |
| Preguntas fuera de tema (110) | 100% | 94,5% |
| Preguntas de pais con tema ausente del contexto (50) | 98% | 66% |
| Preguntas de ciudad con tema ausente de la pagina (130) | 100% | 72,3% |
| Preguntas de historia o clima no cubiertas (8) | 100% | 100% |
| Preguntas "que hay cerca" sin lugar coincidente (40) | 100% | 55% |
| Preguntas de salidas sin salida coincidente (10) | 100% | 50% |
| **Rechaza incorrectamente preguntas respondibles (menor es mejor)** | | |
| Preguntas de pais (250) | 0% | 5,2% |
| Preguntas de ciudad (70) | 0% | 10% |
| Preguntas de historia o clima (24) | 0% | 0% |
| Preguntas "que hay cerca" (120) | 1,7% | 5% |
| Preguntas de salidas (14) | 0% | 21,4% |

Tasas globales del archivo actual (v12 Q5_K_M): 99,7% de rechazo correcto y 0,4% de rechazo incorrecto. El archivo Q5_K_M obsoleto registra 98,7% y 3,3%; el Q4_K_M obsoleto, 99% y 12,4%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada para inferencia: 1.415 MiB en uso con el archivo Q5_K_M v12 (pesos, KV cache, estado recurrente y buffers de computo), medido con llama.cpp en CPU x86 con contexto 4096, batch 512 y KV cache f16.
- Archivo en disco: 1.299 MiB para Q5_K_M v12; 1.215 MiB para Q4_K_M.
- RAM de dispositivo sugerida por el autor: 6 GB o mas; el modelo y la aplicacion ocupan aproximadamente el 29% de esa RAM.
- GPU recomendadas: no disponible. El autor no publica mediciones en GPU; la evaluacion se realizo en CPU x86.
- Cabe en GPU de consumo: si, por tamano (menos de 1,5 GB en uso), aunque no hay datos publicados de rendimiento en RTX 4090, RTX 3060 u otras.
- Opciones de despliegue: llama.cpp (`llama-server`), y por extension cualquier runtime compatible con GGUF como Ollama. No se mencionan vLLM ni TGI, y al ser un GGUF no es el formato habitual de esos servidores.
- Latencia y throughput: no disponible. No se publican tokens por segundo ni tiempos de respuesta.
- Nota del autor: cuando llama.cpp copia los pesos a un layout mas rapido al cargar (Q4_K en x86 y ARM; Q5_K y Q6_K tambien en ARM), las paginas del archivo copiado quedan solo como cache liberable y no se contabilizan en la memoria en uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| qwen3.5-2b-travel-en (este) | 1,88 mil millones | 4096 en la app | LoRA para RAG turistico con rechazo | CC BY-SA 4.0 | GGUF Q5_K_M / Q4_K_M |
| Qwen/Qwen3.5-2B (base) | 1,88 mil millones | no disponible en la informacion | Modelo generalista | no disponible en la informacion | safetensors, GGUF (via unsloth) |
| unsloth/Qwen3.5-2B-GGUF UD-Q4_K_XL | 1,88 mil millones | no disponible en la informacion | Cuantizacion del base para llama.cpp | no disponible en la informacion | GGUF UD-Q4_K_XL |

Frente al modelo base, la diferencia medida esta en la fidelidad al contexto: el ajuste eleva el rechazo en preguntas de ciudad con tema ausente del 72,3% al 100% y reduce el rechazo incorrecto en preguntas de salidas del 21,4% al 0%. En el resto de categorias el modelo base queda por debajo en rechazo correcto y por encima en rechazo incorrecto. No se dispone de comparaciones con otros ajustes turisticos ni con modelos de otro tamano.

## Limitaciones y advertencias

- No es un chatbot general ni una fuente de conocimiento: sin contexto en el prompt rechaza la pregunta por diseno.
- Solo responde en ingles; no hay soporte multilingue declarado.
- El conocimiento esta acotado al contexto recuperado de las guias Wikivoyage; no cubre informacion fuera de esas guias.
- Riesgo de rechazo incorrecto del 0,4% global y del 1,7% en preguntas de proximidad, segun la evaluacion del autor.
- Los archivos Q5_K_M y Q4_K_M sin sufijo v12 estan obsoletos, se conservan solo para versiones antiguas de la aplicacion y sus metricas provienen de una evaluacion con preguntas que ya han sido reemplazadas.
- La licencia CC BY-SA 4.0 impone atribucion y compartir bajo la misma licencia las obras derivadas; conviene revisar las obligaciones antes de un uso comercial.
- No hay datos publicados de rendimiento en GPU, latencia ni throughput; las cifras de memoria proceden de CPU x86 con la configuracion de la aplicacion.
- La model card esta redactada en ingles y parte del detalle de entrenamiento (ponderacion de la perdida) aparece truncado en la informacion disponible.
- Al ser un modelo de 1,88 mil millones de parametros, su capacidad de razonamiento general es limitada; su valor esta en el comportamiento de rechazo, no en la calidad de respuesta abierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pockettravel/qwen3.5-2b-travel-en-GGUF
- Coleccion Pocket Travel: https://huggingface.co/collections/pockettravel/pocket-travel
- Repositorio de la aplicacion: https://github.com/miracle091/pocket-travel
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizacion del base usada en la evaluacion: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Dataset de conversaciones de viaje: https://huggingface.co/datasets/soniawmeyer/travel-conversations-finetuning
- Dataset TruthfulQA: https://huggingface.co/datasets/truthfulqa/truthful_qa
- Dataset WebFAQ: https://huggingface.co/datasets/PaDaS-Lab/webfaq
- Dataset MKQA: https://huggingface.co/datasets/apple/mkqa
- Dataset prompts.chat: https://huggingface.co/datasets/fka/prompts.chat
