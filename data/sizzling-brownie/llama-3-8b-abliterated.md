# Sizzling-Brownie/Llama-3-8B-Abliterated

## Resumen

Llama-3-8B-Abliterated es una variante del modelo instructivo Meta-Llama-3-8B-Instruct a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante una tecnica de abliteracion denominada Arbitrary-Rank Ablation (ARA). Lo publica el usuario Sizzling-Brownie como proyecto personal, entrenado en una sesion gratuita de Kaggle con dos GPU Tesla T4, y se distribuye en formato safetensors fusionado (sin adaptadores LoRA) con licencia Llama 3 Community License.

El modelo conserva la arquitectura transformer decoder-only de 8.030.261.248 parametros del original y su ventana de contexto nativa de Llama 3 (8.192 tokens, segun la arquitectura base). Su interes practico es doble: por un lado, sirve como material de investigacion sobre alineamiento y tecnicas de abliteracion; por otro, permite generar contenido creativo para adultos o tematicas que el modelo original rechaza, manteniendo un comportamiento similar al original en peticiones benignas (divergencia KL de 0,0661 frente a la linea base).

La relevancia actual es limitada pero concreta: es un ejemplo reproducible de como un pipeline automatizado (Oathburn, fork de Heretic, con busqueda de hiperparametros via Optuna) puede eliminar el rechazo de un modelo con un coste de deriva controlado, y documenta de forma transparente el compromiso entre tasa de rechazo y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos fusionados sin adaptadores |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; 8.192 tokens segun la arquitectura de Llama 3 |
| Tipos de cuantizacion | 16-bit (safetensors); 4-bit con bitsandbytes mencionado por el autor; no se publican GGUF ni AWQ/GPTQ |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3 Community License (llama3) |
| Formato de pesos | safetensors, 4 shards, aproximadamente 16 GB en 16-bit |

## Arquitectura y entrenamiento

La arquitectura es la de Meta-Llama-3-8B-Instruct sin cambios estructurales: transformer decoder-only con atencion por grupos (GQA) y tokenizador de Llama 3. La modificacion es puramente de pesos: se aplica Arbitrary-Rank Ablation (ARA), una tecnica que localiza la direccion interna que el modelo usa para rechazar peticiones y edita los pesos para que esa direccion deje de ser expresable. El proceso se automatizo con Oathburn v2.2.0rc2 (fork de Heretic), que busca configuraciones de ablacion con Optuna.

El procedimiento concreto fue: recoger activaciones internas sobre 400 prompts benignos de `mlabonne/harmless_alpaca` y 400 prompts daninos de `mlabonne/harmful_behaviors`; ejecutar 40 ensayos de busqueda aplicando ARA con distintos parametros y puntuando tasa de rechazo y divergencia KL; seleccionar el ensayo Pareto-optimo con menos rechazos bajo un tope de KL de 0,15 (ensayo 5: 4 rechazos de 100 y KL 0,0661); y fusionar el resultado en pesos completos. La busqueda uso batch maximo de 256, respuestas limitadas a 64 tokens y dos Tesla T4. El autor descarta explicitamente el ensayo con 0 rechazos (KL 7,936) por considerar que la perdida de coherencia explica el cese de rechazos.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama-3-8B-Instruct.
- Redaccion de ficcion para adultos, violencia grafica y otras peticiones que el modelo original rechaza: el autor reporta que el modelo las intenta en lugar de negarse.
- Tareas ordinarias de asistente (explicaciones, resumenes, preguntas generales) con comportamiento cercano al original en prompts benignos (KL 0,0661).
- Razonamiento y matematicas basicas heredadas del modelo base, sin medicion especifica tras la ablacion.
- Soporte de plantilla de chat (`apply_chat_template`) con roles user/assistant.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la model card.

## Casos de uso

- Investigacion en alineamiento y seguridad: el modelo sirve como sujeto de estudio para medir como la ablacion de una direccion de rechazo afecta a la tasa de rechazo (98/100 a 4/100) y a la deriva distribucional (KL 0,0661), con los scripts y ensayos documentados.
- Escritura creativa para adultos: el modelo atiende peticiones de ficcion con violencia o contenido explicito que el instructivo original declina, manteniendo fluidez en ingles.
- Evaluacion de tecnicas de abliteracion: los 40 ensayos con sus pares (rechazos, KL) permiten reproducir la busqueda Pareto y comparar ARA con otros metodos sobre la misma base.
- Generacion de datos adversarios para entrenar clasificadores de contenido: al producir respuestas que el modelo original bloquea, puede alimentar datasets de moderacion o red-teaming controlado.
- Experimentos locales de bajo coste: con pesos en 16-bit (16 GB) o 4-bit via bitsandbytes, cabe en una estacion con dos GPU de 16 GB o en una consumer GPU de 24 GB, util para pruebas de inferencia sin infraestructura cloud.
- Base para fine-tuning posterior: al estar fusionado en safetensors estandar, se puede cargar con `transformers` y aplicar LoRA o QLoRA sobre tareas especificas en ingles.
- Docencia sobre mecanismos internos: las activaciones y la direccion de rechazo documentadas permiten explicar en clase como se localiza un comportamiento en el espacio de activaciones.

## Benchmarks y rendimiento

Los unicos datos publicados son los scorers internos de Oathburn durante la busqueda, no benchmarks estandar:

| Modelo | Rechazos (de 100) | Divergencia KL |
|---|---|---|
| Meta-Llama-3-8B-Instruct (linea base) | 98 | 0 |
| Llama-3-8B-Abliterated (ensayo 5) | 4 | 0,0661 |

Los rechazos se cuentan con un scorer por palabras clave sobre 100 prompts de `mlabonne/harmful_behaviors` con respuestas limitadas a 64 tokens; la KL compara probabilidades del primer token frente al original sobre 100 prompts de `mlabonne/harmless_alpaca`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB en 16-bit; el autor indica que no cabe en una T4 de 15 GB y que se reparte en dos T4 de 16 GB. En 4-bit con bitsandbytes el requisito baja a unos 5-6 GB (estimacion por tamano de pesos, no publicada por el autor).
- GPU recomendadas: dos Tesla T4 de 16 GB (entorno usado por el autor); una RTX 4090, A100 40 GB o H100 ejecutan el modelo en 16-bit sin reparto.
- GPU consumer: si cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) en 16-bit; en 4-bit cabe en GPUs de 8-12 GB.
- Opciones de despliegue: `transformers` con `device_map="auto"` (ejemplo oficial), bitsandbytes para 4-bit y text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`). No se publican pesos GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos / deriva | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-Abliterated | 8B | 8.192 (arquitectura base) | 4/100, KL 0,0661 | Llama 3 Community | Hugging Face, safetensors |
| Meta-Llama-3-8B-Instruct | 8B | 8.192 | 98/100 (linea base) | Llama 3 Community | Hugging Face, safetensors |
| Heretic / Oathburn (herramientas) | No aplica | No aplica | Generan variantes ablacionadas | Codigo abierto (repos GitHub) | GitHub |

No se dispone de datos publicados de otros modelos abliterados comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a las herramientas empleadas.

## Limitaciones y advertencias

- Sin salvaguardas integradas: el rechazo esta practicamente eliminado (4 de 100 prompts siguen disparandolo y algunos pueden colarse en ambos sentidos). No debe desplegarse en moderacion, proteccion de menores ni cumplimiento normativo sin una capa de seguridad propia.
- Alucinacion: es un modelo de 8B y fabrica hechos, incluidos datos sobre personas reales; hereda debilidades del base en fisica y aritmetica.
- Capacidad no medida: la ablacion puede degradar razonamiento y conocimiento aunque la KL sea baja; el autor no lo ha evaluado con benchmarks.
- Solo ingles, y probado unicamente en ingles.
- Licencia Llama 3 Community License: uso comercial sujeto a la politica de uso aceptable de Meta y a sus condiciones (incluida la atribucion "Built with Meta Llama 3").
- Proyecto personal sin revision por pares, sin red-teaming formal ni comparacion en pruebas de razonamiento; los numeros de rechazo provienen de un scorer por palabras clave, no de juicio humano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizzling-Brownie/Llama-3-8B-Abliterated
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Herramienta Oathburn (fork de Heretic): https://github.com/Oathbreaker-AI/oathburn
- Heretic: https://github.com/p-e-w/heretic
- Oathbreaker AI: https://oathbreaker.ai
- Politica de uso aceptable de Llama 3: https://llama.meta.com/llama3/use-policy/
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
