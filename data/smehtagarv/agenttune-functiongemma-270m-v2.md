# smehtagarv/agenttune-functiongemma-270m-v2

## Resumen

AgentTune v2 es un ajuste fino mediante LoRA del modelo base `google/functiongemma-270m-it`, desarrollado por el usuario `smehtagarv`. Su propósito es especializar un modelo pequeño de 270 millones de parámetros en el enrutamiento de llamadas a herramientas (tool routing) dentro de un espacio de trabajo de Slack, cubriendo 11 herramientas distintas en inglés y hinglish romanizado. El ajuste se realizó con un adaptador LoRA de rango 16 que entrena 3,80 millones de parámetros sobre el dataset `smehtagarv/agenttune-slack-tool-calling`.

El modelo resuelve un problema concreto: decidir qué herramienta de Slack invocar y con qué argumentos ante una petición de usuario en un único turno. Su relevancia radica en que demuestra que un modelo de 270M parámetros, cuantizado a Q8_0 en formato GGUF (~290 MB), puede alcanzar un 82,7% de precisión en un conjunto de test bloqueado de 110 ejemplos, superando en 44,5 puntos al modelo base en zero-shot (38,2%). Está pensado para despliegues ligeros en local, con soporte directo para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base FunctionGemma-270M); ajuste mediante LoRA |
| Parametros totales | 270M (modelo base); 3,80M entrenables en el adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); pesos 16-bit PyTorch en el adaptador |
| Idiomas soportados | Inglés (en), hinglish romanizado (hi) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de `google/functiongemma-270m-it`, un transformer de 270 millones de parámetros orientado a function calling. Sobre él se aplicó un adaptador LoRA de rango 16 con 3,80 millones de parámetros entrenables, lo que permite conservar los pesos originales y distribuir únicamente el adaptador y los artefactos GGUF. El tamaño del repositorio es de 0,3 GB.

El entrenamiento se realizó sobre el dataset `smehtagarv/agenttune-slack-tool-calling`, con 11 herramientas de Slack definidas en `tools.json`. La tarea es de enrutamiento de primer paso en un único turno: dado un mensaje de usuario, el modelo debe emitir la llamada a función correcta. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor menciona el uso de `adapter_v2/chat_template.jinja` en modo `raw: true` de Ollama con `<end_function_call>` como secuencia de parada, lo que indica que el formato de salida sigue la convención de FunctionGemma.

## Capacidades

- Enrutamiento de llamadas a herramientas de Slack en un único turno sobre 11 herramientas.
- Generación de llamadas a función en formato FunctionGemma con secuencia de parada `<end_function_call>`.
- Soporte bilingüe inglés y hinglish romanizado.
- Capacidad de function calling y tool use (especialidad principal del ajuste).
- No se documentan capacidades de razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Enrutamiento de comandos en un bot de Slack: el modelo recibe el mensaje del usuario y decide qué herramienta de Slack invocar (por ejemplo, crear un canal, enviar un mensaje o consultar un historial) con los argumentos correctos, gracias a su entrenamiento específico sobre 11 herramientas.
- Despliegue local en estaciones de trabajo: con el GGUF Q8_0 (~290 MB) y Ollama, se puede ejecutar en un portátil Apple M2 a 141,4 tok/s, lo que permite prototipar agentes de Slack sin depender de la nube.
- Primer paso de un pipeline agéntico: el modelo actúa como router de primer paso y delega las cadenas multi-paso o listas cron complejas a un modelo mayor en la nube, reduciendo coste y latencia en la mayoría de peticiones.
- Clasificación de intenciones en aplicaciones de mensajería: al estar entrenado para mapear lenguaje natural a llamadas de función, puede reutilizarse para enrutar peticiones en inglés o hinglish hacia APIs internas.
- Filtrado y preprocesado en CI/CD de agentes: sirve como capa ligera de validación que decide si una petición requiere invocar una herramienta antes de pasar a un modelo más grande.
- Experimentación académica con LoRA y cuantización: el repositorio incluye adaptador PEFT y GGUF, lo que facilita reproducir el ajuste y comparar precisión entre 16-bit y Q8_0 (88,0% frente a 90,0% en dev).

## Benchmarks y rendimiento

| Split / formato | Precisión | Notas |
|---|---|---|
| Test bloqueado (`test.jsonl`, n=110) | 82,7% (91/110) | +44,5 puntos sobre el base zero-shot (38,2%); 86,4% (95/110) de coincidencia funcional |
| Dev 16-bit PyTorch (`dev.jsonl`, n=50) | 88,0% (44/50) | Checkpoint con seed=42 |
| Dev Q8_0 GGUF (`dev.jsonl`, n=50) | 90,0% (45/50) | ~290 MB, 141,4 tok/s (50,7 ms por llamada de 8 tokens) en Apple M2 Metal |

## Requisitos de hardware

- VRAM estimada: el GGUF Q8_0 ocupa ~290 MB en disco; la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libre.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en Apple M2 con Metal (141,4 tok/s medidos). Cualquier RTX consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: Ollama (soporte documentado con Modelfile), llama.cpp (formato GGUF), y PyTorch con PEFT para cargar el adaptador LoRA.
- Latencia y throughput: 141,4 tok/s y 50,7 ms por llamada de 8 tokens en Apple M2 Metal con Q8_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentTune v2 (este) | 270M base + 3,80M LoRA | No disponible | 82,7% en test de 110 ejemplos | Gemma Terms of Use | Hugging Face (PEFT + GGUF) |
| google/functiongemma-270m-it (base) | 270M | No disponible | 38,2% zero-shot en el mismo test | Gemma Terms of Use | Hugging Face |
| Alternativas de function calling de mayor tamaño | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Entrenado estrictamente sobre 11 herramientas de Slack; no generaliza a otras APIs sin reentrenamiento.
- Diseñado como router de primer paso en un único turno; las cadenas multi-paso y las listas cron complejas deben delegarse a un modelo mayor.
- Evaluado sobre conjuntos pequeños (50 filas de dev y 110 de test), por lo que la precisión puede no ser representativa en producción.
- Riesgo de alucinación en llamadas a herramientas no presentes en `tools.json`.
- Soporte limitado a inglés y hinglish romanizado; no se documenta cobertura de otros idiomas.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a dichos términos y a la política de usos prohibidos de Google.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Requiere renderizar `adapter_v2/chat_template.jinja` en modo `raw: true` de Ollama con `<end_function_call>` como secuencia de parada para un funcionamiento correcto.

## Enlaces

- Hugging Face: https://huggingface.co/smehtagarv/agenttune-functiongemma-270m-v2
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Dataset: https://huggingface.co/datasets/smehtagarv/agenttune-slack-tool-calling
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
