# Ombarvekar/EdgeTool-1.5B-LoRA

## Resumen

EdgeTool-1.5B-LoRA es un adaptador LoRA entrenado mediante QLoRA sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario Ombarvekar. Su objetivo es especializar un modelo pequeno (1.500 millones de parametros) en la generacion de llamadas a funciones en JSON estricto y validado contra esquema, orientado a entornos de edge computing y hardware de consumo.

El adaptador se entrena con el dataset argilla/apigen-function-calling y se distribuye como pesos PEFT en formato safetensors (aproximadamente 0,1 GB de repositorio), lo que implica que no es un modelo autonomo: requiere cargar el modelo base Qwen2.5-1.5B-Instruct y aplicar el adaptador encima. La model card reporta mejoras muy marcadas frente al modelo base en una evaluacion de 100 ejemplos reservados, pasando de un 1,0 % de JSON valido a un 98,0 % y de un 0,0 % de acierto en el nombre de la herramienta a un 92,0 %.

Es relevante porque aborda un problema practico muy concreto: los modelos pequenos suelen fallar al producir JSON estrictamente conforme a un esquema en tareas de tool calling, y este adaptador demuestra que un ajuste QLoRA ligero puede cerrar buena parte de esa brecha sin aumentar el tamano del modelo ni los requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.500 millones en el modelo base; numero exacto de parametros entrenables del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible; el entrenamiento fue QLoRA (cuantizacion de 4 bits durante el ajuste), pero no se documentan formatos de inferencia |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango aplicado sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El ajuste se realizo con QLoRA, es decir, con el modelo base cuantizado a 4 bits durante el entrenamiento y actualizando unicamente las matrices de bajo rango insertadas en las capas. No se especifican el rango, el alpha, la tasa de aprendizaje, el numero de pasos ni la composicion exacta de hiperparametros.

El dataset de entrenamiento es argilla/apigen-function-calling, orientado a generacion de llamadas a funciones. La model card no detalla el numero de tokens vistos, la mezcla de datos ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. La innovacion tecnica principal es el propio enfoque: especializar un modelo de 1,5B para salida JSON estricta mediante un adaptador de ~0,1 GB, de modo que pueda desplegarse en hardware de consumo manteniendo el modelo base congelado.

## Capacidades

- Generacion de llamadas a funciones en JSON estricto y validado contra esquema (function calling / tool use).
- Seleccion del nombre de herramienta correcto dentro de un conjunto de herramientas definido por el usuario.
- Generacion de argumentos estructurados para cada herramienta, con exact match reportado del 59,0 % en la evaluacion del autor.
- Razonamiento y generacion de texto general heredados del modelo base Qwen2.5-1.5B-Instruct, aunque el adaptador esta especializado en tool calling.
- Capacidad multilingue: no documentada de forma especifica para el adaptador; depende del modelo base.
- No se documenta soporte de vision, audio, modo thinking ni capacidades de agente multi-paso mas alla del function calling de un turno.

## Casos de uso

- Integracion en asistentes de voz o chatbots de bajo consumo: el adaptador permite que un modelo de 1,5B genere llamadas JSON validas en dispositivos con poca memoria, reduciendo la tasa de errores de parseo que obliga a reintentos.
- Automatizacion de tareas en el edge: en gateways IoT o mini-PC sin GPU dedicada, el modelo puede traducir instrucciones en lenguaje natural a llamadas de API locales (encender actuadores, consultar sensores) con salida JSON estricta.
- Enrutamiento de herramientas en pipelines de agentes: usar el adaptador como primer eslabon que decide que herramienta invocar y con que argumentos, antes de delegar en modelos mayores para el razonamiento complejo.
- Extraccion estructurada de datos: convertir texto libre en objetos JSON conformes a un esquema (formularios, tickets, registros) aprovechando la tasa reportada del 98,0 % de JSON valido.
- Prototipado rapido de function calling en local: al ser un adaptador PEFT de 0,1 GB, permite experimentar con tool calling en portatiles sin descargar modelos de decenas de gigabytes.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en hardware propio junto al modelo base, las llamadas a herramientas y los datos del usuario no salen del dispositivo.
- Evaluacion comparativa de tecnicas QLoRA: sirve como referencia reproducible para medir cuanto mejora un adaptador pequeno la conformidad JSON frente al modelo base.

## Benchmarks y rendimiento

La model card reporta resultados sobre 100 ejemplos reservados:

| Metrica | Base Qwen2.5-1.5B | EdgeTool-1.5B (QLoRA) |
|---|---|---|
| Strict JSON (%) | 56,0 % | 98,0 % |
| Valid JSON (%) | 1,0 % | 98,0 % |
| Tool Name Accuracy (%) | 0,0 % | 92,0 % |
| Exact Match (%) | 0,0 % | 59,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores provienen unicamente de la evaluacion propia del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 1,5B, en FP16 rondaria los 3 GB de pesos mas overhead de activaciones y KV cache, y en cuantizacion de 4 bits podria bajar a menos de 1,5 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no especificadas; por tamano, el modelo base cabe en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, y tambien en A100/H100 si se busca throughput alto.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en FP16, y en configuraciones menores con cuantizacion, aunque no hay datos oficiales.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen2.5-1.5B-Instruct, puede cargarse con la libreria `peft` de Hugging Face y servirse con frameworks compatibles con transformers (vLLM, TGI); para llama.cpp u Ollama seria necesario fusionar el adaptador con el modelo base y convertir a GGUF, paso no documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeTool-1.5B-LoRA | 1,5B (base) + LoRA | No disponible | Adaptador QLoRA para function calling JSON estricto | No disponible | Hugging Face (PEFT) |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en la informacion | Modelo instructivo generalista | No disponible en la informacion | Hugging Face |
| Adaptadores de function calling de la familia Qwen2.5 | No disponible | No disponible | Ajustes especificos para tool use | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas; la unica comparacion documentada es la del propio autor frente al modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar el modelo base Qwen2.5-1.5B-Instruct, arrastra los sesgos de sus datos de entrenamiento, no descritos en la ficha.
- Riesgo de alucinacion: aunque la conformidad JSON es alta (98,0 %), el exact match es del 59,0 %, lo que indica que en torno al 41 % de las llamadas pueden tener argumentos incorrectos aunque el JSON sea valido; en produccion conviene validar argumentos contra esquema y reglas de negocio.
- Limitaciones de contexto o idioma: no se documentan la ventana de contexto efectiva ni los idiomas soportados; el adaptador se entreno con un dataset en ingles presumiblemente (no confirmado), por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen2.5-1.5B-Instruct y la del repositorio antes de desplegarlo.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en diciembre de 2026, sin evidencia de mantenimiento ni validacion independiente; los benchmarks son de 100 ejemplos y no cubren dominios diversos; el adaptador requiere fusionarse o cargarse junto al modelo base, lo que anade complejidad al despliegue; no se documentan cuantizaciones listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/Ombarvekar/EdgeTool-1.5B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/argilla/apigen-function-calling
