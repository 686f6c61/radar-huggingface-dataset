# sebekblessing/jakoffline-qwen3.5-0.8b-lora

## Resumen

JakOffline Qwen3.5-0.8B LoRA es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-0.8B por el usuario sebekblessing. Su proposito es especializar un modelo pequeno de 0,8B parametros en la extraccion de llamadas a herramientas (tool calling) para consultas de transporte publico de Yakarta y Jabodetabek, concretamente la herramienta `find_route`, en conversaciones casuales en bahasa indonesio e ingles.

El adaptador se distribuye como pesos LoRA compatibles con PEFT (r=16, alpha=32, dropout=0.05) sobre 300 tensores de las capas de atencion y MLP del transformer base, lo que permite cargarlo sobre el modelo Qwen3.5-0.8B original sin duplicar el peso completo. El repositorio incluye tambien el checkpoint original en PyTorch (`lora_best.pt`) y el script de entrenamiento (`train_lora.py`, basado en PyTorch con ROCm).

Es relevante porque demuestra un caso de uso muy concreto y de bajo coste: adaptar un LLM de menos de mil millones de parametros para una tarea estructurada de function calling en un dominio geografico y linguistico especifico (transporte de Yakarta), con licencia Apache 2.0 y pensado para funcionar 100% offline. El proyecto se publica junto con un modelo fusionado en GGUF y un dataset propio, aunque no cuenta con descargas ni likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador LoRA de r=16, alpha=32, dropout=0.05; 300 tensores) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible en el adaptador; el modelo fusionado asociado ofrece GGUF |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), .pt (checkpoint PyTorch) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B, un transformer de 0,8B parametros. Los tensores LoRA afectan a las proyecciones `down_proj`, `gate_proj`, `in_proj_qkv`, `in_proj_z`, `k_proj`, `o_proj`, `out_proj`, `q_proj`, `up_proj` y `v_proj`, es decir, a las capas de atencion y a las capas MLP del modelo base. El rango LoRA es 16, con alpha 32 y dropout 0.05, valores tipicos para adaptacion ligera de tareas estructuradas.

El entrenamiento se realizo con el script `train_lora.py` incluido en el repositorio, basado en PyTorch puro sobre ROCm. La tarea objetivo es la extraccion de llamadas a la herramienta `find_route` para consultas de transporte de Yakarta y Jabodetabek en indonesio casual e ingles. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO. El dataset asociado se publica en `sebekblessing/jakoffline-jakarta-transit-dataset`.

## Capacidades

- Generacion de texto y razonamiento basicos heredados del modelo base Qwen3.5-0.8B.
- Tool calling / function calling especializado en la herramienta `find_route` para rutas de transporte de Yakarta y Jabodetabek.
- Extraccion de parametros de consulta a partir de lenguaje natural casual en bahasa indonesio e ingles.
- Soporte multilingue limitado a indonesio e ingles.
- Capacidad de ejecucion 100% offline (orientado a ese escenario segun el autor).
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de rutas de transporte publico en Yakarta: el adaptador convierte una consulta en lenguaje natural ("de Tebet a Blok M en transjakarta") en una llamada estructurada a `find_route` con origen, destino y modo, que la aplicacion usa para consultar un grafo de transporte local.
- Integracion en aplicaciones moviles sin conectividad: al ser un modelo de 0,8B con adaptador ligero y pensado para uso offline, puede desplegarse en dispositivos o entornos sin acceso a la nube para resolver consultas de rutas de Jabodetabek.
- Chatbot de atencion al ciudadano en indonesio casual: el adaptador esta entrenado para interpretar expresiones coloquiales en bahasa indonesio, lo que permite atender consultas informales de usuarios en un portal o bot de mensajeria.
- Soporte bilingue para turistas y residentes: la misma herramienta `find_route` se invoca tanto desde consultas en indonesio como en ingles, cubriendo ambos perfiles de usuario.
- Base para pipelines de agentes de viaje: al emitir llamadas a herramientas estructuradas, el adaptador puede integrarse en un orquestador que encadene `find_route` con otras herramientas (horarios, tarifas) en un flujo multi-paso.
- Prototipado rapido de asistentes de dominio especifico: sirve como plantilla para adaptar Qwen3.5-0.8B a otras herramientas o ciudades mediante LoRA, reutilizando `train_lora.py` y el dataset publicado.
- Evaluacion de tecnicas de function calling en modelos pequenos: util para investigadores que quieran medir la fiabilidad de tool calling en modelos sub-1B con adaptadores LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al partir de un modelo base de 0,8B parametros, la inferencia en precision completa (fp16/bf16) se situa en el orden de 2 GB de VRAM, y en cuantizacion de 4 bits en torno a 1 GB, aunque estos valores no estan confirmados en la informacion disponible.
- GPU recomendadas: no disponible; el autor menciona entrenamiento con ROCm, lo que sugiere GPUs AMD, pero no se indican modelos concretos.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del modelo base (0,8B), pero no se confirma en la informacion disponible.
- Opciones de despliegue: el adaptador es compatible con PEFT; el modelo fusionado asociado (`sebekblessing/jakoffline-qwen3.5-0.8b`) ofrece GGUF, lo que habilita llama.cpp y Ollama. No se documentan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JakOffline Qwen3.5-0.8B LoRA | Adaptador sobre 0,8B | No disponible | Tool calling de transporte de Yakarta (id/en) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | LLM generalista | No disponible en la informacion | Hugging Face |
| JakOffline Qwen3.5-0.8B (fusionado) | 0,8B | No disponible | Mismo proposito, pesos fusionados + GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion muy estrecha: el adaptador esta entrenado unicamente para la extraccion de `find_route` en transporte de Yakarta/Jabodetabek; fuera de ese dominio su comportamiento puede degradarse respecto al modelo base.
- Riesgo de alucinacion en parametros de ruta: como cualquier modelo de tool calling, puede inventar nombres de paradas, lineas o destinos si la consulta es ambigua.
- Cobertura linguistica limitada a indonesio e ingles; no se garantiza buen rendimiento en otros idiomas.
- El adaptador no es un modelo autonomo: requiere cargar Qwen/Qwen3.5-0.8B como base, y su rendimiento depende de la version exacta del modelo base.
- No se han publicado metricas de evaluacion (precision de extraccion, exactitud de llamadas, benchmarks), por lo que la calidad real no esta verificada publicamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin senales de validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar tambien la licencia del modelo base Qwen/Qwen3.5-0.8B, no confirmada en la informacion disponible.
- El entrenamiento se realizo con ROCm; no se detalla la reproducibilidad en otros entornos de hardware.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/sebekblessing/jakoffline-qwen3.5-0.8b-lora
- Modelo fusionado y GGUF: https://huggingface.co/sebekblessing/jakoffline-qwen3.5-0.8b
- Dataset: https://huggingface.co/datasets/sebekblessing/jakoffline-jakarta-transit-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
