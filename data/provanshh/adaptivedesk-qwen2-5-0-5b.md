# provanshh/AdaptiveDesk-Qwen2.5-0.5B

## Resumen

AdaptiveDesk-Qwen2.5-0.5B es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por el usuario provanshh en el marco del "Adaptive Intelligence Challenge" (un hackathon). El modelo se ha especializado como asistente de atencion al cliente capaz de detectar la intencion del usuario (27 intenciones de soporte), adaptar el tono segun el estado emocional del cliente y ofrecer resoluciones paso a paso.

El ajuste se ha realizado sobre el dataset Bitext de dialogos de atencion al cliente, convertido a formato de chat con etiquetas de intencion. Su principal propuesta de valor es el despliegue en CPU o en infraestructura on-premise: con 0,5B de parametros, los datos del cliente no salen de la organizacion y el coste de servicio es minimo.

Se trata de una publicacion de hackathon con 0 descargas y 0 likes en el momento de la consulta, y el propio autor indica que la version publicada corresponde a un entrenamiento reducido (40 pasos en CPU), no a la receta completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), ajuste fino con LoRA sobre proyecciones de atencion |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el autor menciona exportacion GGUF como trabajo futuro) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA fusionado en los pesos base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B de parametros. Sobre el se aplico un ajuste LoRA con rango r=16 y alpha=32 en las proyecciones de atencion, posteriormente fusionado en los pesos base, por lo que la publicacion contiene un modelo denso estandar sin adaptadores separados.

Los datos de entrenamiento proceden del dataset Bitext de dialogos de atencion al cliente, convertidos a formato de chat e incrementados con etiquetas de intencion. La version publicada corresponde a 40 pasos de entrenamiento ejecutados en CPU, con una perdida que bajo de 3,0 a aproximadamente 1,1 y una precision de token que paso del 49% al 72%. El autor referencia una receta a mayor escala (3.000 ejemplos, todas las proyecciones, GPU T4) en un notebook de Kaggle, pero esa version no es la publicada en el repositorio.

## Capacidades

- Generacion de texto conversacional orientada a atencion al cliente.
- Deteccion y declaracion explicita de la intencion del usuario mediante etiquetas del tipo `[intent: ...]`, con 27 intenciones de soporte definidas.
- Adaptacion del tono segun el estado emocional del cliente: ante un cliente enfadado, prioriza la desescalada antes de la solucion.
- Generacion de resoluciones paso a paso.
- Capacidad multilingue limitada al ingles.
- Soporte de tool calling, function calling o modo de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada de primer nivel: el modelo clasifica la intencion del cliente y responde con una resolucion estructurada paso a paso, lo que permite enrutar consultas complejas a agentes humanos con la intencion ya etiquetada.
- Desescalada de clientes enfadados: al detectar un tono negativo, el modelo antepone un mensaje de reconocimiento y calma antes de proponer la solucion, reduciendo la probabilidad de escalado innecesario.
- Clasificacion previa de tickets: la etiqueta `[intent: ...]` generada por el modelo puede extraerse de la salida para alimentar un sistema de ticketing o un enrutador de colas.
- Despliegue on-premise con datos sensibles: al ejecutarse en CPU con 0,5B de parametros, es adecuado para entornos donde los datos del cliente no pueden salir de la organizacion (banca, salud, administracion publica).
- Asistente interno para agentes de soporte: el modelo puede sugerir respuestas paso a paso a un agente humano durante una conversacion en directo, con coste de inferencia minimo.
- Prototipado rapido de flujos de soporte: por su tamano reducido y licencia permisiva, sirve para validar pipelines de chat, formato de etiquetas de intencion y prompts de sistema antes de invertir en un modelo mayor.
- Base para experimentos de adaptacion continua: el autor plantea en su hoja de ruta memoria por cliente y DPO con retroalimentacion de agentes, lo que lo convierte en un punto de partida para investigacion aplicada en personalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la del entrenamiento: perdida de 3,0 a aproximadamente 1,1 y precision de token del 49% al 72% tras 40 pasos en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 0,5B de parametros en precision completa (fp16) el peso ocupa aproximadamente 1 GB; en cuantizacion de 8 bits o 4 bits seria inferior, pero el repositorio no publica versiones cuantizadas.
- GPU recomendadas: no disponible. El autor disena el modelo para ejecucion en CPU y menciona una GPU T4 para la receta de entrenamiento completa.
- Cabe en GPU consumer: si, por tamano (0,5B), aunque no hay datos publicados de latencia en GPU concreta.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `pipeline("text-generation")`. Exportacion a GGUF (llama.cpp, Ollama) aparece como trabajo futuro, no como formato disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdaptiveDesk-Qwen2.5-0.5B | 0,5B | No disponible | Atencion al cliente (LoRA sobre Qwen2.5-0.5B-Instruct) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion proporcionada | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| Bitext-based chatbots de soporte | No disponible | No disponible | Atencion al cliente | No disponible | No disponible |

La comparativa mas directa es con su modelo base: AdaptiveDesk anade deteccion de intencion con 27 etiquetas y adaptacion de tono, a cambio de restringir el dominio al soporte al cliente y el idioma al ingles. No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Entrenamiento muy reducido: 40 pasos en CPU sobre un subconjunto del dataset; la calidad de la adaptacion es limitada frente a la receta completa que el autor describe pero no publica.
- Solo ingles: el modelo no soporta castellano ni otros idiomas.
- Riesgo de alucinacion: al ser un modelo de 0,5B, la fidelidad factual en respuestas de soporte es baja; no debe usarse para informar sobre politicas, precios o condiciones sin verificacion.
- Sesgos: no hay evaluacion publicada de sesgos; el dataset Bitext procede de plantillas sinteticas, lo que puede producir respuestas rigidas y poco naturales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-0.5B-Instruct.
- Caveat de produccion: el modelo no incluye RAG ni memoria por cliente (ambos en la hoja de ruta), por lo que no conoce documentacion empresarial ni el historial del usuario.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones de 8/4 bits en el repositorio, lo que limita el despliegue en dispositivos edge pese a ser un objetivo declarado.
- Repositorio sin traccion: 0 descargas y 0 likes; no hay evidencia de uso en produccion ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/provanshh/AdaptiveDesk-Qwen2.5-0.5B
- Notebook de Kaggle (receta completa): https://www.kaggle.com/code/provanshh/adaptivedesk-build-customize-release-support-llm
- Dataset Bitext de atencion al cliente: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
