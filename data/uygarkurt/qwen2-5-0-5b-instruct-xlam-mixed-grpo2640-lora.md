# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo2640-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-grpo2640-lora es un adaptador LoRA publicado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba Qwen. El adaptador se ha entrenado con Group Relative Policy Optimization (GRPO) partiendo directamente del modelo instructivo base, sin una fase previa de supervised fine-tuning, para especializarlo en tool calling estructurado y en la abstención cuando las herramientas ofrecidas no son relevantes.

El problema que aborda es doble: por un lado, mejorar la precisión de las llamadas a funciones en un modelo de apenas 0,5 mil millones de parametros; por otro, ensenar al modelo a no invocar herramientas cuando la peticion del usuario no encaja con ninguna de las disponibles, un comportamiento critico en pipelines de agentes donde una llamada erronea puede propagar errores. El adaptador se entrena sobre el dataset uygarkurt/xlam-tool-calling-mixed y se evalua con los conjuntos xLAM y BFCL-v3.

Es relevante por su enfoque metodologico: demuestra que es posible especializar un modelo pequeno en una tarea concreta con 2.640 actualizaciones de GRPO en 1,9 horas de entrenamiento, lo que lo situa como un caso de estudio de post-entrenamiento de bajo coste en GPU de consumo. El modelo base es un transformer denso de 0,5B parametros con 32.768 tokens de contexto, y el adaptador hereda esas caracteristicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estandar de la familia Qwen2.5) |
| Idiomas soportados | en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, con 0,5 mil millones de parametros y 32.768 tokens de ventana de contexto. El adaptador es de tipo LoRA y se carga mediante PEFT sobre el modelo base original, por lo que no es un modelo autonomo: requiere descargar Qwen/Qwen2.5-0.5B-Instruct y aplicar los pesos del adaptador encima.

El entrenamiento consistio en 2.640 actualizaciones de GRPO partiendo directamente del modelo instructivo base, sin fase previa de SFT. La duracion del bucle de entrenamiento fue de 1,9 horas, excluyendo carga de modelo, preparacion de datos y evaluacion externa. El dataset utilizado es uygarkurt/xlam-tool-calling-mixed, orientado a tool calling mixto. La innovacion principal es el uso de GRPO para reforzar simultaneamente la precision de llamadas estructuradas y la abstención ante herramientas irrelevantes, un comportamiento que los modelos pequenos suelen fallar por defecto. No se detalla en la informacion disponible la composicion exacta del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas a funciones en formato parseable, con mejora medible en exactitud de llamada (xLAM ETC) y en acierto de nombre de funcion (xLAM FNA).
- Abstención ante herramientas irrelevantes: el adaptador incrementa la tasa de irrelevance correcta, evitando invocaciones espurias cuando ninguna herramienta encaja.
- Razonamiento basico y matematicas elementales, limitado por el tamano del modelo base (0,5B).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card, aunque el modelo base Qwen2.5 tiene soporte multilingue mas amplio que el adaptador no ha sido entrenado para preservar explicitamente.

## Casos de uso

- Enrutado de herramientas en agentes ligeros: el adaptador decide que funcion invocar de un catalogo reducido y cuando no invocar ninguna, adecuado para asistentes de bajo coste desplegados en entornos con recursos limitados.
- Clasificacion de intenciones con abstención: en un chatbot de soporte, el modelo puede determinar si la consulta requiere una accion (crear ticket, consultar pedido) o si debe responder en texto, gracias al entrenamiento explicito en irrelevance.
- Prototipado rapido de pipelines de function calling: su tamano (0,5B) permite iterar en local sobre GPU de consumo antes de escalar a modelos mayores.
- Evaluacion de metodos de post-entrenamiento: util como referencia reproducible para comparar GRPO frente a SFT en tareas de tool calling con modelos pequenos.
- Extraccion estructurada de parametros: generar JSON de argumentos para APIs internas en flujos de automatizacion de baja latencia.
- Filtrado previo en cascada: usar el adaptador como primera etapa para descartar peticiones que no requieren herramientas antes de invocar un modelo mayor, reduciendo coste.
- Educacion e investigacion: caso de estudio de especializacion de un SLM en 1,9 horas de entrenamiento en una sola GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes). La primera fila es el modelo base Qwen2.5-0.5B-Instruct; la segunda, el adaptador GRPO tras 2.640 actualizaciones.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct (base) | 42,04 | 15,80 | 26,80 | 63,84 | 90,03 | 50,28 | 77,78 | 66,93 |
| GRPO (este adaptador) | 41,80 | 16,00 | 27,73 | 69,70 | 93,14 | 50,70 | 77,78 | 73,08 |

Notas metodologicas de la model card: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud de nombre de funcion. Las puntuaciones xLAM usan el holdout calls-only con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision completa (fp16) ocupa aproximadamente 1 GB de pesos; en cuantizacion de 4 bits, por debajo de 0,5 GB. El adaptador LoRA anade una cantidad marginal de parametros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores. Tambien cabe en GPUs de portatil con 4-6 GB de VRAM.
- Cabe holgadamente en GPU de consumo: si, incluso en iGPU con suficiente memoria compartida para cuantizaciones agresivas.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM con soporte LoRA, llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y TGI con adaptadores.
- Latencia y throughput: no se publican mediciones en la informacion disponible. Por el tamano del modelo, se espera latencia muy baja en GPU consumer, aunque no hay cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-xlam-mixed-grpo2640-lora (este) | 0,5B + LoRA | 32.768 | Tool calling + abstención via GRPO | no disponible | Hugging Face (adaptador PEFT) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Instructivo general | Apache 2.0 (modelo base Qwen2.5) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Instructivo general | Apache 2.0 | Hugging Face |
| xLAM-1B-fc-r (Salesforce) | 1B | no disponible | Tool calling especializado | no disponible | Hugging Face |

La comparativa se limita a modelos de la misma categoria (SLM para tool calling o instructivos pequenos). No se dispone de resultados de benchmarks homogeneos entre estos modelos en la informacion proporcionada, por lo que la comparacion cuantitativa directa no esta disponible.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen/Qwen2.5-0.5B-Instruct y aplicar los pesos encima; no puede usarse solo.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene verificar antes de desplegar en produccion.
- Idioma: la model card declara solo ingles, por lo que el rendimiento en castellano no esta garantizado ni evaluado.
- Capacidad limitada por el tamano: con 0,5B parametros, el razonamiento complejo, las matematicas y el codigo extenso son debiles (MATH-500 en torno al 16%, MMLU en torno al 42%).
- Riesgo de alucinacion: inherente a modelos pequenos; el adaptador mejora la abstención en tool calling, pero no elimina llamadas erroneas ni argumentos inventados.
- BFCL Single-turn FC apenas mejora respecto al base (50,28 a 50,70), lo que sugiere que la mejora se concentra en los conjuntos xLAM y en la deteccion de irrelevancia, no en todos los benchmarks de function calling.
- Las puntuaciones son agregados especificos del estudio, no directamente comparables con leaderboards publicos.
- Dataset y scripts de evaluacion son propios del autor; la reproducibilidad depende de Post-Training Lab.
- Sin datos de sesgos publicados; se heredan los del modelo base Qwen2.5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo2640-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
