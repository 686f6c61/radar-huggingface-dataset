# North-ML1/starlight-pro-1

## Resumen

Starlight Pro 1 es un modelo de generacion de texto desarrollado por North-ML1, un fine-tuning del modelo base Qwen/Qwen3.5-2B (1.881.825.088 parametros totales segun los pesos en safetensors). El modelo anade un mecanismo propietario denominado "registro de memoria de agente causal" (agent-memory register) insertado despues de cada capa de atencion completa. Segun la model card, la proyeccion de salida de dicho registro se inicializa a cero, de modo que el modelo es funcionalmente identico a Qwen en el paso 0 del entrenamiento y diverge a partir de ahi.

El modelo esta orientado a generacion de texto conversacional y a tareas de agente, con un enfasis explicito en la gestion de memoria entre turnos mediante el registro mencionado. Se distribuye con licencia Apache 2.0 y pesos en formato safetensors, con un tamano de repositorio de 3,8 GB. El modelo declara soporte unicamente para ingles.

Su relevancia actual es limitada pero concreta: propone una arquitectura de memoria de agente ligera sobre un backbone de 2B parametros, lo que lo situa en el rango de modelos desplegables en hardware de consumo. No obstante, la informacion publica es escasa (19 descargas, 0 likes en el momento de la consulta) y el modelo requiere un paso de carga manual adicional para activar el registro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-2B con registro de memoria de agente causal tras cada capa de atencion completa |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) y agent_register.pt |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,88 mil millones de parametros. Sobre esta base, North-ML1 incorpora un "registro de memoria de agente causal" despues de cada capa de atencion completa. La model card especifica que la proyeccion de salida del registro se inicializa a cero, lo que garantiza que el modelo reproduce el comportamiento del backbone Qwen en el paso 0 y que las capacidades nuevas se aprenden de forma incremental durante el entrenamiento.

El registro no forma parte de `model.safetensors`: se distribuye como fichero separado `agent_register.pt` y debe cargarse con el script `starlight_arch.py`, enganchandolo a las capas de atencion completa antes de la generacion. Sin este paso, `model.safetensors` equivale al backbone Qwen sin el mecanismo de memoria. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de conocimiento general (evaluado en MMLU 5-shot).
- Razonamiento cientifico de opcion multiple (evaluado en ARC-Challenge 25-shot).
- Razonamiento de sentido comun y continuacion de frases (evaluado en HellaSwag 0-shot).
- Memoria de agente entre turnos mediante el registro causal, siempre que se cargue `agent_register.pt` con `starlight_arch.py`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Asistentes conversacionales multi-turno con memoria de sesion: el registro de memoria de agente permite mantener informacion relevante entre turnos sin depender unicamente de la ventana de contexto, lo que resulta util en chatbots de soporte donde el usuario retoma temas de mensajes anteriores.
- Prototipado rapido de agentes en local: al ser un modelo de ~1,88B parametros con licencia Apache 2.0, puede desplegarse en una estacion de trabajo para experimentar con arquitecturas de memoria de agente antes de escalar a modelos mayores.
- Investigacion sobre mecanismos de memoria en transformers: el diseno del registro (inicializacion a cero, insercion tras cada capa de atencion completa) lo convierte en un caso de estudio reproducible para comparar con el backbone Qwen original.
- Generacion de texto en ingles para tareas de clasificacion y respuesta de opcion multiple: los resultados en MMLU y ARC-Challenge indican un uso viable en evaluacion academica automatizada y generacion de respuestas cortas.
- Fine-tuning posterior sobre dominios especificos: el tamano reducido y la licencia permisiva facilitan adaptaciones con LoRA o QLoRA en una sola GPU de consumo.
- Educacion y tutoria en ingles: el modelo puede generar explicaciones y responder preguntas de conocimiento general, aunque con las limitaciones de precision de un modelo de 2B parametros.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion | Correctas |
|---|---|---|---|
| MMLU | 59,2% | 5-shot, next-token letter, test split | 8311/14042 |
| ARC-Challenge | 80,0% | 25-shot, next-token letter, test split | 938/1172 |
| HellaSwag | 57,2% | 0-shot, length-normalized ending, validation split | 5742/10042 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2 GB para pesos; en 4 bits, alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100 o H100 no son necesarias para este tamano, aunque pueden usarse para lotes grandes.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: al ser un transformer estandar con pesos safetensors, es compatible con vLLM, TGI y transformers; llama.cpp y Ollama requeririan conversion a GGUF, no documentada en la informacion disponible. El registro de memoria requiere el script `starlight_arch.py` y el fichero `agent_register.pt`, lo que puede limitar el uso directo en servidores de inferencia estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Starlight Pro 1 | 1,88B | no disponible | Apache 2.0 | Registro de memoria de agente; solo ingles |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Apache 2.0 | Backbone del que deriva; sin registro de memoria |
| Qwen2.5-1.5B | 1,54B | 32.768 tokens (segun version) | Apache 2.0 | Alternativa de tamano similar con contexto documentado |
| Llama 3.2 1B | 1,24B | 128.000 tokens | Llama 3.2 Community License | Multilingue, contexto largo, licencia con restricciones |

La comparativa se limita a parametros y licencia porque no hay datos publicos de benchmarks de Starlight Pro 1 frente a estos modelos en la informacion disponible. El dato de contexto de Qwen2.5-1.5B y Llama 3.2 1B corresponde a especificaciones publicas de sus respectivos autores.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- No se especifica la longitud de contexto soportada, lo que impide planificar despliegues con requisitos de contexto largo.
- El registro de memoria requiere carga manual y un script adicional (`starlight_arch.py`); sin el, el modelo es solo el backbone Qwen sin la funcionalidad diferenciadora.
- Riesgo de alucinacion inherente a un modelo de ~1,88B parametros; los resultados de MMLU (59,2%) y HellaSwag (57,2%) indican precision moderada en conocimiento general y sentido comun.
- No se documentan sesgos conocidos ni datos de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento limita la evaluacion de riesgos legales y eticos.
- El modelo tiene muy poca traccion publica (19 descargas, 0 likes), por lo que no hay validacion independiente de sus resultados.
- No se han publicado datos de tool calling, agentes multi-paso ni modos de razonamiento especiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/North-ML1/starlight-pro-1
- Perfil del autor: https://huggingface.co/North-ML1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
