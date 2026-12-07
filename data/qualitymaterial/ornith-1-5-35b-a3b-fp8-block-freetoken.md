# qualitymaterial/Ornith-1.5-35B-A3B-FP8-BLOCK-FreeToken

## Resumen

Ornith-1.5-35B-A3B-FP8-BLOCK-FreeToken es una conversión comunitaria del modelo Ornith 1.5 35B-A3B (desarrollado por ornith-ai) a pesos FP8 E4M3FN con cuantización por bloques de 128 × 128, realizada por el usuario qualitymaterial. El objetivo es permitir la ejecución local del modelo en un escritorio Windows con una GPU de 16 GB de VRAM y 64 GB de RAM, usando el motor FreeToken, que soporta esta arquitectura MoE con offload de expertos a memoria del sistema. No se trata de un modelo nuevo ni de un fine-tuning: es una conversión de cuantización del checkpoint BF16 original, sin entrenamiento adicional.

El modelo base es un transformer MoE (arquitectura `qwen3_5_moe`) con 35.107.181.936 parámetros totales, 256 expertos enrutados por capa de decoder, de los cuales se seleccionan ocho por token, y 40 capas principales de decoder. El checkpoint resultante ocupa 36,61 GB en 16 shards de safetensors, frente a los aproximadamente 71,90 GB del original en BF16. Está pensado para servir chat y herramientas de programación en local, sin API alojada, con un límite de conversación configurado de 98.304 tokens.

La relevancia de esta ficha es doble: por un lado, documenta una conversión práctica que resuelve un problema concreto de compatibilidad de loader (el FP8 oficial usaba cuantización per-channel, incompatible con los kernels nativos de expertos FP8 de la versión instalada de FreeToken); por otro, sirve como referencia de requisitos reales de despliegue de un MoE de 35B en hardware de consumo, incluyendo el detalle del presupuesto de memoria fijada (pinned host memory) necesario para cargar los bancos de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_5_moe`), 40 capas de decoder, 256 expertos enrutados por capa, 8 expertos activos por token |
| Parametros totales | 35.107.181.936 |
| Parametros activos | No disponible (la model card no indica el recuento exacto de parametros activos) |
| Longitud de contexto | Contexto upstream no disponible; en esta conversion se configura un limite de conversacion de 98.304 tokens |
| Tipos de cuantizacion | FP8 E4M3FN con escalado simetrico absmax por bloque de 128 × 128; escalas en F32 (convertidas a BF16 por el loader nativo) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (16 shards, 36.614.026.256 bytes en total) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer de mezcla de expertos (MoE) identificada como `qwen3_5_moe`, con 40 capas principales de decoder y 256 expertos enrutados por capa, de los que se activan ocho por token. Esta conversión conserva los 40 layers y sus bancos de expertos originales; no crea ni reduce expertos. Los tensores BF16 apilados de expertos se dividieron en pesos individuales `gate_proj`, `up_proj` y `down_proj` por experto. Embeddings, cabeza de salida y normalizaciones se mantienen según el checkpoint de origen (la model card corta la descripción en ese punto).

La cuantización es simétrica por bloque: cada matriz cuantizada usa `max(abs(block)) / 448` como escala para bloques de 128 × 128, con `float8_e4m3fn` como tipo de dato y escalas almacenadas en F32. Los 16 shards de origen se verificaron con SHA-256 antes de la conversión, fijados a la revisión `10fbf86fed7ecee4a061f8b499a618f46001cac1` del modelo original. No se realizó fine-tuning ni RLHF/DPO para este checkpoint; la model card lo declara explícitamente. La conversión se hizo desde los pesos BF16 originales directamente, evitando reconstruir precisión desde un checkpoint ya cuantizado.

## Capacidades

- Generación de texto conversacional y asistencia para programación, según el uso previsto en la model card (chat y herramientas de coding locales).
- Soporte de tool calling estructurado: la model card menciona "structured tool calls" y un perfil local que permite a un cliente de programación ejecutar comandos de shell a través de las llamadas del modelo.
- Uso agéntico multi-paso: el perfil preparado contempla hasta tres hilos de agente y cuatro roles (planner, coder, researcher, reviewer) como instrucciones de cliente sobre un único modelo servido.
- Capacidad multimodal de entrada: los tags incluyen `image-text-to-text`, aunque en esta conversión el serving se configura como solo texto para concentrar la memoria disponible en chat y coding.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse con un cliente CLI (probado con Codex CLI 0.160.0) para generar y revisar código sin enviar datos a una API externa, aprovechando el soporte de tool calling estructurado y el límite de 98.304 tokens de conversación.
- Ejecución de comandos de shell mediante agentes: el perfil local permite que el modelo emita llamadas estructuradas que el cliente traduce en comandos de shell, adecuado para tareas de automatización controladas en un entorno de desarrollo.
- Chat multi-turno con contexto largo: con 98.304 tokens configurados, sirve para sesiones de depuración donde se adjuntan ficheros, trazas y documentación extensa sin perder el hilo.
- Flujo de trabajo con roles separados (planner/coder/researcher/reviewer): cuatro instrucciones de cliente sobre un mismo modelo servido permiten separar fases de un pipeline de desarrollo, con hasta tres hilos de agente concurrentes según el perfil preparado.
- Despliegue en estación de trabajo Windows con GPU de consumo: el caso de uso original es servir un MoE de 35B en una RTX 5070 Ti de 16 GB con offload de expertos a RAM, útil para equipos que no quieren depender de servicios alojados por token.
- Evaluación y experimentación con cuantización FP8 por bloques: sirve como referencia para comparar el comportamiento de FP8 E4M3FN frente a formatos de 4 bits en tareas de chat y código, aunque la model card advierte que no se ha establecido que supere a una cuantización de 4 bits concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta observaciones de uso de memoria en la máquina de prueba (aproximadamente 10–11 GiB de VRAM y 50–51 GiB de RAM durante el serving), que no constituyen un benchmark de rendimiento.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10–11 GiB observados en serving en la configuración de prueba (RTX 5070 Ti, 16 GB), incluyendo otros procesos; no es un mínimo garantizado.
- RAM del sistema: aproximadamente 50–51 GiB observados en uso; los bancos de expertos requieren unos 30,0 GiB de pinned host memory, por lo que hay que fijar `FREETOKEN_PIN_BUDGET_GB=30.5` (el presupuesto por defecto en Windows en esa máquina era de unos 24,6 GiB, insuficiente).
- GPU recomendadas: RTX 5070 Ti de 16 GB es la configuración probada; no se documentan pruebas con A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? Sí, con offload de expertos a RAM; el checkpoint completo (36,61 GB) excede los 16 GB de VRAM.
- Opciones de despliegue: motor FreeToken (versión probada `0.1.3+gfa0e9537d`) con FreeToken Desktop `0.2.0-beta.23`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este checkpoint FP8 por bloques.
- Latencia y throughput: no disponibles. La ruta FP8 de expertos probada no tiene fallback de ejecución en CPU; el offload consiste en almacenar expertos en RAM y transferirlos para ejecución en GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-FP8-BLOCK-FreeToken (esta conversión) | 35,1B (MoE, 256 expertos, 8 activos) | 98.304 tokens configurados en serving | MIT | Hugging Face, 50 descargas |
| ornith-ai/Ornith-1.5-35B-A3B (modelo base BF16) | 35,1B (MoE) | No disponible | MIT | Hugging Face |
| Checkpoint FP8 oficial de Ornith 1.5 (per-channel) | 35,1B (MoE) | No disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la model card indica explícitamente que no se ha establecido que esta conversión supere a una cuantización de 4 bits concreta en tareas downstream.

## Limitaciones y advertencias

- Conversión no oficial: no procede de ornith-ai; los autores originales mantienen la atribución y la licencia MIT.
- Sin fine-tuning ni RL: el checkpoint no ha sido ajustado; su comportamiento es el del modelo base cuantizado.
- Compatibilidad limitada: el formato FP8 por bloques está pensado para el loader nativo de FreeToken; no se documenta funcionamiento en vLLM, llama.cpp, Ollama o TGI.
- Requisito de memoria fijada: sin ajustar `FREETOKEN_PIN_BUDGET_GB` por encima de unos 30 GiB, los bancos de expertos no cargan en Windows.
- Sin fallback en CPU para la ruta FP8 de expertos: si la GPU no puede ejecutar, no hay ejecución alternativa en CPU.
- Contexto reducido respecto al upstream: el límite de 98.304 tokens se eligió para bajar el requisito de memoria de serving, no es necesariamente el máximo del modelo base.
- Serving solo texto en la configuración probada, pese a que los tags indican capacidad image-text-to-text.
- Rendimiento concurrente no evaluado: los límites de cuatro peticiones concurrentes y tres hilos de agente estaban configurados pero no se probaron cargas sostenidas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base.
- Idiomas soportados no disponibles; verificar antes de usar en producción multilingüe.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/qualitymaterial/Ornith-1.5-35B-A3B-FP8-BLOCK-FreeToken
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Revisión fijada del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/tree/10fbf86fed7ecee4a061f8b499a618f46001cac1
