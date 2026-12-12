# Trelis/gemma-4-31B-it-conversational

## Resumen

Trelis/gemma-4-31B-it-conversational es un ajuste fino conversacional del modelo google/gemma-4-31B-it, publicado por Trelis. Está diseñado específicamente para entrenamiento de habilidades conversacionales mediante juegos de rol: el modelo puede interpretar tanto el papel de "llamante" (un interlocutor ficticio con un caso predefinido) como el de "asistente" (un agente que atiende la llamada y usa herramientas). El modelo base es Gemma 4 31B Instruct de Google, sobre el que se han aplicado modificaciones conversacionales y una conversión de los pesos a FP8.

El checkpoint se distribuye ya cuantizado en FP8, sin adaptadores ni pasos de conversión adicionales, y requiere una GPU CUDA con soporte nativo de FP8 para su carga. El repositorio ocupa 35,3 GB y contiene 31.273.088.876 parámetros. La licencia es Apache 2.0, heredada de los pesos originales de Gemma 4.

Su relevancia actual reside en el nicho concreto al que apunta: simulación de interlocutores realistas para formación de personal en ventas y en entornos clínicos, con soporte de tool calling para escenarios de agente. La model card incluye un esquema de herramientas `end_call` y un archivo `caller.json` para reproducir los prompts localmente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la configuración de vLLM de ejemplo usa `--max-model-len 4096`) |
| Tipos de cuantización | FP8 (checkpoint ya cuantizado, sin adaptador) |
| Idiomas soportados | inglés conversacional (según la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer multimodal de 31B parámetros capaz de procesar imagen y texto (la clase de carga indicada es `AutoModelForImageTextToText`). Sobre esa base, Trelis ha aplicado modificaciones conversacionales orientadas a diálogo multi-turno con roles definidos y a tool calling, y ha convertido los pesos resultantes a FP8. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable es el formato de uso: el mismo chat template sirve para que el modelo actúe como llamante (con una "caller card" de hechos ficticios y un estilo de habla) o como asistente (con instrucciones de trabajo y esquemas de herramientas). El modelo invoca `end_call` con un argumento `farewell` como despedida hablada, y el ejemplo de asistente usa `lookup_repair`. La generación se realiza con `enable_thinking=False` en el ejemplo de la model card, es decir, sin modo de razonamiento extendido.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, orientada a juegos de rol con roles de llamante y asistente.
- Interpretación de personajes con hechos predefinidos: el modelo responde desde una "caller card" y revela información solo cuando el interlocutor la pregunta.
- Tool calling / function calling con esquemas JSON, incluyendo la herramienta de cierre de llamada `end_call`.
- Soporte de agentes en el papel de asistente: consulta de herramientas y respuesta hablada a partir del resultado devuelto.
- Procesamiento de imagen y texto según el modelo base (pipeline image-text-to-text), aunque la model card no detalla casos de uso de visión.
- Capacidades multilingües: no disponibles; el ajuste se describe como inglés conversacional.

## Casos de uso

- Formación de comerciales: un representante de ventas entrevista a un comprador ficticio generado por el modelo para descubrir necesidades. El modelo responde desde la caller card y solo menciona detalles relevantes cuando se le pregunta, lo que obliga al alumno a indagar.
- Práctica clínica de anamnesis: un profesional sanitario toma la historia a un paciente ficticio definido en un caso revisado por un clínico. El modelo mantiene el rol y responde a las preguntas del trainee.
- Simulación de llamadas de atención al cliente: el modelo actúa como cliente que llama a un taller o servicio, con un problema inicial y datos ocultos que el agente debe descubrir mediante preguntas.
- Agente telefónico con herramientas: el modelo hace de asistente que consulta el estado de una reparación con `lookup_repair` y comunica el resultado al llamante, integrable en un backend que ejecute las herramientas.
- Evaluación ciega de modelos conversacionales: el Space privado de Trelis permite comparar dos llamantes de forma ciega, útil para validar la calidad del ajuste frente al modelo base.
- Prototipado de flujos de voz: al devolver mensajes `assistant` en texto y despedidas mediante `end_call`, el modelo se puede conectar a un pipeline de TTS/STT para demos de telefonía.
- Generación de datos sintéticos de diálogo: los guiones de llamante y asistente permiten producir conversaciones etiquetadas para entrenar o evaluar otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en FP8 suman aproximadamente 31,3 GB, por lo que se necesita una GPU con al menos 32 GB de VRAM para cargar el modelo completo; el repo ocupa 35,3 GB.
- GPU recomendadas: se requiere una GPU CUDA con soporte nativo de FP8. Encajan H100, H200, L40S, L4 y GPUs de la serie RTX 40/50 con FP8, siempre que la memoria alcance.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, 3090) en FP8 sin técnicas de offload; se necesita una GPU de consumo con 32 GB o más, o bien recurrir a cuantizaciones adicionales no incluidas en el repo.
- Despliegue: transformers con `AutoModelForImageTextToText` y `dtype="auto"`; vLLM con `vllm serve Trelis/gemma-4-31B-it-conversational --max-model-len 4096 --enable-auto-tool-choice --tool-call-parser gemma4`. No se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card advierte que el Space de demo tarda unos cuatro minutos en cargar desde arranque en frío y que la primera respuesta puede tardar un minuto o más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Enfoque |
|---|---|---|---|---|---|
| Trelis/gemma-4-31B-it-conversational | 31,3B | no disponible | FP8 | Apache 2.0 | Conversacional y tool calling para role-play |
| google/gemma-4-31B-it | 31B (según nombre) | no disponible | no disponible | Apache 2.0 (según este repo) | Modelo base instruct multimodal |
| Alternativas de role-play conversacional | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El ajuste está orientado a inglés conversacional; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos generativos: en el rol de llamante, el modelo debe ceñirse a la caller card, pero puede inventar detalles no definidos si el prompt no lo restringe.
- La demo de llamante no ejecuta herramientas de negocio; el `end_call` solo produce la despedida hablada. La ejecución real de herramientas corre a cargo de la aplicación.
- Requiere GPU con soporte nativo de FP8; no es directamente desplegable en GPUs de 24 GB sin cuantización adicional u offload.
- La licencia Apache 2.0 se declara en este repo, pero conviene verificar las condiciones de uso comercial de los pesos originales de Gemma 4 en el repositorio de Google.
- El contexto de ejemplo en vLLM se limita a 4096 tokens; la longitud máxima real del modelo base no se especifica en la información disponible.
- El modelo está pensado para simulación formativa; no debe usarse como sustituto de asesoramiento clínico real ni de decisiones profesionales sin supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/gemma-4-31B-it-conversational
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Demo privada (Space): https://huggingface.co/spaces/Trelis/gemma-4-31B-it-conversational
- API de Conversational Gemma: https://trelis.com/api/conversational-gemma/
- Consola de Trelis: https://console.trelis.com
- Archivo de prompt de llamante: https://huggingface.co/Trelis/gemma-4-31B-it-conversational/blob/main/caller.json
- Licencia: https://huggingface.co/Trelis/gemma-4-31B-it-conversational/blob/main/LICENSE
