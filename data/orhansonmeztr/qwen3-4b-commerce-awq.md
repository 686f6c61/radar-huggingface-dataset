# orhansonmeztr/qwen3-4b-commerce-awq

## Resumen

Qwen3-4B Commerce (AWQ W4A16) es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por el usuario orhansonmeztr, orientado a asistentes de compra en tiendas online. El modelo responde preguntas de clientes sobre un producto a partir de su ficha de listado y sus reseñas, con citas explicitas, y es capaz de rechazar la respuesta cuando las fuentes no la contienen. Ademas, resume reseñas indicando el identificador de cada una tras cada afirmacion.

El entrenamiento combina LoRA SFT seguido de DPO sobre un conjunto de datos sintetico de una tienda ficticia, tras lo cual los adaptadores se fusionan y el modelo se cuantiza a 4 bits con AWQ (W4A16) mediante llm-compressor, calibrado sobre 256 conversaciones de entrenamiento. El resultado es un modelo de 4.022.468.096 parametros (aproximadamente 4 mil millones) con pesos de 2,67 GB en el repositorio, pensado para despliegue con vLLM.

Su relevancia radica en que demuestra un pipeline completo de ajuste y cuantizacion para una tarea vertical concreta (grounded QA en comercio electronico) sobre un modelo base pequeno, con metricas de fidelidad a las fuentes y de rechazo, y con un coste de cuantizacion practicamente nulo en calidad segun el autor. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado AWQ W4A16 con compressed-tensors |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 8192`) |
| Tipos de cuantizacion | AWQ W4A16 (4 bits en pesos, activaciones en 16 bits); el autor menciona tambien pesos bf16 previos a la cuantizacion |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4 mil millones de parametros. Sobre esa base se aplica un ajuste fino supervisado con LoRA (SFT) y posteriormente optimizacion de preferencias con DPO, orientados a tres tareas: responder preguntas a partir de fuentes con citas, rechazar cuando las fuentes no responden y resumir reseñas con el identificador de cada una. Los adaptadores se fusionan en los pesos base y el modelo resultante se cuantiza a 4 bits con AWQ (W4A16) usando llm-compressor, con calibracion sobre 256 conversaciones de entrenamiento.

El entrenamiento se realizo exclusivamente sobre datos sinteticos en ingles de una tienda ficticia (dataset `orhansonmeztr/commerce-llm-lab-synthetic-store`), con un formato de prompt fijo: un system prompt que instruye a usar solo las fuentes y no inventar hechos, y una entrada con las fuentes (listado del producto seguido de sus reseñas con identificador) y la pregunta. La salida se fuerza a JSON con los campos `answerable`, `answer` y `citations`. No se documentan en la informacion disponible innovaciones arquitectonicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional orientada a atencion al cliente en comercio electronico.
- Respuesta a preguntas con fundamento en fuentes (grounded QA): responde usando solo el listado del producto y sus reseñas, con citas a las fuentes empleadas.
- Rechazo calibrado: devuelve `answerable: false` cuando las fuentes no contienen informacion relevante para la pregunta.
- Resumen de reseñas con atribucion: incluye el identificador de la reseña tras cada afirmacion del resumen.
- Clasificacion de relevancia consulta-producto en cuatro categorias: exact, substitute, complement, irrelevant.
- Salida estructurada en JSON con campos definidos (`answerable`, `answer`, `citations`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de compra en tienda online: el modelo recibe la ficha del producto y sus reseñas como fuentes y responde preguntas del cliente con citas, lo que permite mostrar al usuario de donde procede cada dato y reducir afirmaciones no sustentadas.
- Deteccion de preguntas sin respuesta en el catalogo: gracias a la salida `answerable`, el sistema puede derivar a un agente humano o a otra fuente cuando el listado y las reseñas no cubren la consulta, con una recall de rechazo de 0,991 en el split de test.
- Resumen automatico de reseñas de producto: genera resumenes fieles con el identificador de cada reseña citada, util para mostrar un resumen en la pagina de producto con trazabilidad a las opiniones originales.
- Clasificacion de relevancia en busqueda y recomendacion: etiqueta pares consulta-producto como exact, substitute, complement o irrelevant (accuracy 0,930 en test), lo que sirve para ordenar resultados de busqueda o filtrar recomendaciones.
- Moderacion y control de calidad de respuestas generadas: al forzar JSON con citas y decision de respuesta, el modelo encaja en pipelines que validan automaticamente que cada afirmacion tiene soporte en las fuentes.
- Despliegue de bajo coste en produccion: con pesos de 2,67 GB y 72,3 tok/s en una NVIDIA L4, es viable servir la tarea en infraestructura modesta o incluso en GPU de consumo (192,8 tok/s en una RTX 5070 Ti), por ejemplo para un chatbot de soporte precompra.
- Extraccion estructurada de informacion de reseñas: el formato JSON de salida permite integrar las respuestas en bases de datos o sistemas de ticketing sin postprocesado complejo.

## Benchmarks y rendimiento

Split de test de la tienda sintetica: preguntas y resumenes sobre 200 productos de 20 tipos que no aparecen en entrenamiento. Las puntuaciones de juez provienen de gpt-5.6-sol en escala 1-5.

| Metrica | Qwen3-4B base | Este modelo (bf16, antes de cuantizar) |
|---|---|---|
| Decision correcta respondible/no respondible | 0,973 | 0,993 |
| Recall de rechazo | 0,893 | 0,991 |
| Juez: fundamento de la respuesta (Q&A grounding) | 4,29 | 4,78 |
| Juez: soporte de las citas (Q&A citation support) | 4,31 | 4,76 |
| Juez: completitud de la respuesta (Q&A completeness) | 3,75 | 4,22 |
| Juez: fidelidad del resumen (summary faithfulness) | 3,58 | 4,25 |

Coste de la cuantizacion (muestra de 120 items): respondibilidad 0,991 frente a 0,994; grounding del juez 4,80 frente a 4,78. El autor lo describe como sin perdida medible de calidad.

Clasificacion de relevancia consulta-producto en test: accuracy 0,930 y macro-F1 0,746, frente a 0,848 y 0,648 del modelo base.

Rendimiento de servicio con vLLM 0.34, una peticion a la vez:

| GPU | Pesos | Latencia p50 / p95 | Velocidad de salida |
|---|---|---|---|
| NVIDIA L4 | 2,67 GB | 1,05 / 1,92 s | 72,3 tok/s |
| RTX 5070 Ti (16 GB) | 2,67 GB | 0,38 / 0,67 s | 192,8 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan 2,67 GB; con contexto de 8192 tokens y cache KV hay que anadir margen, por lo que 6-8 GB de VRAM son suficientes en la practica.
- GPU recomendadas: NVIDIA L4 (medida por el autor), RTX 5070 Ti (medida por el autor); cualquier GPU con al menos 8 GB de VRAM deberia poder servirlo.
- Cabe en GPU de consumo: si, incluidas RTX 5070 Ti y previsiblemente tarjetas de gama media con 8 GB o mas.
- Opciones de despliegue: vLLM es la libreria declarada (`vllm serve orhansonmeztr/qwen3-4b-commerce-awq --max-model-len 8192`); el formato compressed-tensors AWQ es compatible con el ecosistema vLLM. Otras opciones como llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput: p50 de 1,05 s y p95 de 1,92 s con 72,3 tok/s en L4; p50 de 0,38 s y p95 de 0,67 s con 192,8 tok/s en RTX 5070 Ti, con una peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Commerce AWQ (este modelo) | 4,02 B | 8192 | Grounded QA de comercio con citas y rechazo | Apache 2.0 | Hugging Face, pesos AWQ 4 bits |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4 B | no disponible | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |
| Alternativas de QA con fundamento en fuentes de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos en la informacion disponible es contra el modelo base, que obtiene peores resultados en todas las metricas de la tarea (por ejemplo, grounding 4,29 frente a 4,78 y recall de rechazo 0,893 frente a 0,991). No se dispone de datos de otros modelos especializados comparables.

## Limitaciones y advertencias

- Entrenado y evaluado solo con datos sinteticos en ingles de una tienda ficticia; las reseñas y preguntas reales son mas ruidosas y heterogeneas, por lo que el rendimiento en produccion puede degradarse.
- La evaluacion usa un juez LLM (gpt-5.6-sol) verificado contra un segundo LLM, no contra valoraciones humanas; las puntuaciones deben interpretarse con esa cautela.
- La optimizacion de preferencias (DPO) acorto las respuestas: citan menos fuentes y son algo menos completas que tras el SFT solo (completitud del juez 4,22 frente a 4,33), especialmente en preguntas que requieren combinar listado y reseñas.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El formato de prompt es fijo (system prompt concreto y salida JSON con campos definidos); usarlo fuera de ese formato puede degradar la calidad y romper el parseo de la salida.
- Riesgo de alucinacion: aunque el modelo esta entrenado para citar y rechazar, sigue siendo un modelo generativo y puede producir afirmaciones no sustentadas, especialmente con fuentes ambiguas o muy largas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos sinteticos empleados.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse que las tiene.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orhansonmeztr/qwen3-4b-commerce-awq
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/orhansonmeztr/commerce-llm-lab-synthetic-store
- Codigo, datos y evaluacion: https://github.com/orhansonmeztr/commerce-llm-lab
