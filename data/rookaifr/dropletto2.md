# rookaifr/dropletto2

## Resumen

Dropletto 2.0 es un asistente conversacional compacto publicado por el usuario rookaifr en Hugging Face. A diferencia de su predecesor, Dropletto 1.0 (un modelo de 5 millones de parametros entrenado desde cero), la version 2.0 no entrena ningun modelo propio: envuelve el checkpoint preentrenado SmolLM2-360M-Instruct de Hugging Face y le aplica una persona ("voz Dropletto") mediante un system prompt cuidadosamente redactado.

El resultado es un asistente de ~362 millones de parametros, arquitectura tipo Llama con 32 capas, dimension de modelo 960 y atencion con GQA, capaz de mantener conversaciones multi-turno normales sin necesidad de GPU ni de datos de entrenamiento. El contexto nativo del modelo base es de 8.192 tokens, aunque la aplicacion limita el presupuesto a 4.096 tokens.

Su relevancia es fundamentalmente practica y educativa: demuestra como un modelo pequeno preentrenado puede convertirse en un asistente funcional solo con ingenieria de prompt, ejecutandose en CPU con unos 2 GB de RAM. No compite con LLM frontera, pero sirve como ejemplo reproducible de despliegue ligero y como base para experimentos de persona y estilos de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas, 960-d, GQA) |
| Parametros totales | ~362M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; 4.096 en la aplicacion |
| Tipos de cuantizacion | float32 en CPU (segun model card); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base); MIT (codigo de la app) |
| Formato de pesos | no disponible (hereda el de SmolLM2-360M-Instruct) |

## Arquitectura y entrenamiento

Dropletto 2.0 no entrena ningun modelo. Se apoya integramente en SmolLM2-360M-Instruct, un transformer decoder-only de estilo Llama con 32 capas, dimension oculta de 960 y atencion con query grouping (GQA). El contexto nativo del checkpoint base es de 8.192 tokens, aunque la aplicacion de Dropletto fija un presupuesto de 4.096 tokens para prompt mas respuesta.

La "innovacion" de esta version no es arquitectonica sino de producto: la persona del asistente se define mediante un system prompt que da la voz Dropletto y permite cambiar entre tres estilos (Friendly, Brief y Storyteller). No hay datos de entrenamiento, ni RLHF, ni DPO, ni fine-tuning: la model card insiste en que el coste de entrenamiento es cero (sin dataset, sin GPU, sin ejecucion de ajuste). La inferencia se realiza en float32 sobre CPU, con unos 1,5 GB de pesos en RAM y aproximadamente 2 GB para el proceso Python completo. La descarga inicial del checkpoint es de unos 0,7 GB.

## Capacidades

- Conversacion multi-turno normal, con memoria limitada a la sesion actual.
- Explicacion de ideas en lenguaje sencillo.
- Resumen, reescritura y redaccion de textos breves.
- Respuesta a preguntas cotidianas simples.
- Narracion de historias cortas bajo peticion.
- Cambio entre tres estilos de respuesta: Friendly, Brief y Storyteller.
- Reconocimiento honesto de sus limites en la mayoria de los casos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles segun la informacion proporcionada.

## Casos de uso

- Asistente conversacional en CPU para entornos sin GPU: el modelo puede gestionar conversaciones multi-turno con un presupuesto de 4.096 tokens y unos 2 GB de RAM, lo que permite desplegarlo en portatiles, mini-PC o Spaces gratuitos de Hugging Face con 2 vCPU.
- Prototipado rapido de personas y estilos: al no requerir entrenamiento, permite iterar sobre el system prompt para probar tonos (Friendly, Brief, Storyteller) en minutos, sin coste de GPU ni datasets.
- Educacion y demos de IA generativa: sirve para ilustrar en talleres o clases como un modelo preentrenado pequeno se convierte en asistente funcional solo con ingenieria de prompt.
- Redaccion y reescritura de textos cortos: adecuado para borradores, resumenes y reformulaciones de parrafos donde no se exige precision factual alta.
- Chatbot de acompanamiento o entretenimiento: la narracion de historias cortas y el estilo Storyteller lo hacen util para aplicaciones ludicas o de bienestar conversacional.
- Evaluacion comparativa de modelos pequenos: como wrapper reproducible sobre SmolLM2-360M-Instruct, permite medir el efecto del prompt en calidad percibida frente a otros asistentes ligeros.
- Despliegue en Hugging Face Spaces: la model card incluye instrucciones para subir la carpeta como Space Gradio en CPU basic, util para demos publicas sin coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medicion reportada es de velocidad de generacion en CPU, sobre un Intel i5-8600K de 6 nucleos sin GPU:

| Configuracion | Velocidad de generacion |
|---|---|
| 3 hilos (por defecto) | 7-10 tokens/s en maquina ociosa |
| 4 hilos | ~7,5 tokens/s |
| 6 hilos (sobresuscrito) | ~2,6 tokens/s |
| Bajo carga | 2-5 tokens/s |

Una respuesta tipica de 160 tokens tarda aproximadamente entre 20 y 60 segundos en CPU. Las respuestas cortas se transmiten en pocos segundos, y el estilo Brief es la opcion mas rapida.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecucion en CPU en float32); pesos en RAM ~1,5 GB y proceso Python ~2 GB.
- GPU recomendadas: no se documentan; el modelo esta pensado para CPU.
- Cabe en GPU consumer: si, aunque la model card no lo valida; el checkpoint base SmolLM2-360M-Instruct es lo suficientemente pequeno para GPUs consumer, pero no hay datos oficiales de rendimiento en GPU.
- Opciones de despliegue: scripts locales (`scripts/chat.py` y `app.py` con Gradio), y Hugging Face Spaces en CPU basic (2 vCPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 7-10 tokens/s en CPU con 3 hilos; 2-5 tokens/s bajo carga; ~20-60 s para una respuesta de 160 tokens.
- Requisitos de entorno: Python 3.10+ y ~2 GB de RAM libre. Variables configurables: `DROPLETTO_MODEL`, `DROPLETTO_CONTEXT` (4096 por defecto), `DROPLETTO_THREADS` (hasta 3) y `PORT` (7860).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dropletto 2.0 | ~362M | 8.192 nativos / 4.096 en app | Wrapper con system prompt sobre SmolLM2-360M-Instruct | Apache-2.0 (modelo) / MIT (app) | Hugging Face |
| SmolLM2-360M-Instruct | ~362M | 8.192 | Modelo base preentrenado y ajustado por Hugging Face | Apache-2.0 | Hugging Face |
| Dropletto 1.0 | 5,05M | no disponible | Entrenado desde cero en CPU (~38 min, 5,3M tokens) | no disponible | no disponible |
| Qwen2.5-0.5B-Instruct | ~500M | 32.768 | Modelo preentrenado y ajustado por Alibaba | Apache-2.0 | Hugging Face |

Dropletto 2.0 es, en esencia, una capa de persona sobre SmolLM2-360M-Instruct; la diferencia frente al base esta en el system prompt y en la aplicacion Gradio, no en los pesos. Frente a Dropletto 1.0, gana capacidad conversacional a costa de perder el experimento de entrenamiento desde cero. Frente a alternativas como Qwen2.5-0.5B-Instruct, ofrece menor contexto (8.192 frente a 32.768 tokens) y no documenta benchmarks comparativos.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte de que no es una fuente fiable de hechos.
- Razonamiento, matematicas y conocimiento especializado: no alcanza el nivel de modelos de 7B o superiores.
- Sin herramientas: no puede navegar por la web, ejecutar codigo ni usar tool calling.
- Sin memoria persistente: no recuerda nada fuera de la conversacion actual.
- Contexto limitado: 8.192 tokens nativos y 4.096 en la aplicacion, insuficiente para documentos largos.
- Idiomas: no se documenta que idiomas soporta; la model card esta en ingles y los ejemplos son en ingles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia: Apache-2.0 para el modelo base y MIT para el codigo de la aplicacion, lo que permite uso comercial, pero conviene verificar las condiciones del checkpoint SmolLM2 subyacente.
- Rendimiento en CPU muy dependiente de la carga de la maquina: puede caer a 2-5 tokens/s.
- No apto para produccion con requisitos de precision factual o latencia baja.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rookaifr/dropletto2
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Referencia arXiv asociada en los tags: https://arxiv.org/abs/2502.02737
