# Sentovara/Sentinel-7B-Toolsv2-GGUF

## Resumen

Sentinel-7B-Toolsv2-GGUF es la distribucion en formato GGUF del modelo Sentinel-7B-Toolsv2, un modelo de 7.298.011.136 parametros (~7,3B) desarrollado por Sentovara Ltd. y orientado especificamente al uso de herramientas (tool calling / function calling) en conversaciones multi-turno. El modelo base sobre el que se construye es Olmo-3-7B-Instruct de Ai2 (Apache 2.0), y esta version GGUF esta pensada para su despliegue en Ollama, LM Studio, llama.cpp y otros entornos compatibles con este formato.

Su relevancia radica en que cubre un nicho concreto: la ejecucion de cadenas de llamadas a herramientas de forma fiable en un tamano de 7B, con un contexto de 65.536 tokens (manteniendo los ajustes YaRN de Olmo 3). La version GGUF se distribuye en dos cuantizaciones (Q4_K_M y Q8_0) con hashes SHA-256 publicados y un `Modelfile` para Ollama que activa el renderer y parser nativos de Olmo 3.

El proyecto esta liderado por Jonathan Harriss, que selecciono el modelo y definio el metodo, con desarrollo y documentacion asistidos por Claude (Anthropic). La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Olmo-3 (mapeado como `olmo2` en llama.cpp) con capas de ventana deslizante (sliding-window) |
| Parametros totales | 7.298.011.136 (~7,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (con ajustes YaRN de Olmo 3) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (Sentovara Ltd.; modelo base Olmo-3-7B-Instruct de Ai2, Apache 2.0) |
| Formato de pesos | GGUF (repo de 24,5 GB; archivos individuales de 4,5 GB y 7,8 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Olmo-3-7B-Instruct de Ai2: un transformer denso con capas de atencion de ventana deslizante, convertido por llama.cpp como arquitectura `olmo2`. La conversion se realizo con `convert_hf_to_gguf.py --outtype f16` a partir de los pesos fusionados (los tres archivos `model-0000X-of-00003.safetensors` de la pagina principal), seguida de `llama-quantize` (ambos del commit `e2dd959dea2a65f86019e6e99ad0c593d58eded1` de llama.cpp) para generar Q4_K_M y Q8_0.

La adaptacion especifica del proyecto es el ajuste para tool calling multi-paso: el modelo esta entrenado para usar herramientas de forma escalonada a lo largo de varias llamadas. La plantilla de chat es la propia de Olmo 3 con una correccion para que funcione cuando no se pasan herramientas (llama.cpp comprueba la plantilla de esa forma y fallaba con la original); para peticiones con o sin herramientas, el prompt resultante es identico al de la plantilla original, verificado sobre 16 conversaciones. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el ajuste especifico de Sentinel.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling: devuelve las llamadas en el campo estructurado `tool_calls` de Ollama cuando se usa el `Modelfile` del repo (con `RENDERER olmo3` y `PARSER olmo3`).
- Multiples llamadas a herramientas en una misma respuesta (probado con dos llamadas por respuesta).
- Encadenamiento multi-paso: ciclo completo llamada, resultado de la herramienta y respuesta final.
- Rechazo controlado: declina la llamada cuando ninguna herramienta disponible encaja con la peticion.
- Conversacion multi-turno con ventana de 65.536 tokens.
- Chat plano sin herramientas (verificado).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes de agentes en produccion con Ollama: el modelo puede gestionar ciclos de llamada, resultado y respuesta final en un flujo de agente, devolviendo `tool_calls` estructurados si se carga con el `Modelfile` incluido, lo que simplifica la integracion con orquestadores que consumen ese campo.
- Automatizacion de tareas internas con varias herramientas: al soportar dos o mas llamadas en una misma respuesta, es adecuado para flujos donde hay que consultar varias fuentes (por ejemplo, un buscador y una base de datos) antes de redactar la respuesta.
- Enrutamiento con rechazo explicito: en escenarios donde no todas las peticiones requieren herramienta, el modelo declina cuando ninguna encaja, lo que evita llamadas espurias en pipelines de atencion al cliente o back-office.
- Despliegue en equipos de desarrollo con recursos limitados: la cuantizacion Q4_K_M (4,5 GB) permite ejecutar el modelo en GPUs de consumo y en portatiles, con llama.cpp u Ollama, para prototipar agentes sin infraestructura de servidor.
- Integracion en entornos de escritorio con LM Studio o llama.cpp: al distribuirse en GGUF con contexto de 65.536 tokens, encaja en aplicaciones locales que necesitan mantener conversaciones largas con contexto de herramientas.
- Servidores compatibles con la API de endpoints (tag `endpoints_compatible`): puede desplegarse detras de servidores que expongan la interfaz de chat completions de Ollama/llama.cpp para integrarse en aplicaciones web existentes.
- Evaluacion comparativa de tool calling en 7B: util como referencia ligera para medir fiabilidad de llamadas a herramientas frente a modelos mayores, dado que el autor documenta pruebas concretas de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones de la pagina principal se midieron sobre los pesos originales en formato Hugging Face, no sobre estos archivos GGUF, y que los benchmarks de los GGUF no se han probado.

Pruebas funcionales documentadas por el autor en Ollama 0.40.22 (Windows), cargando el archivo con el `Modelfile` del repo:

| Prueba | Q4_K_M | Q8_0 |
|---|---|---|
| Llamada unica devuelta en `tool_calls` | pasa | pasa |
| Dos llamadas en una misma respuesta | pasa | pasa |
| Declina cuando ninguna herramienta encaja | pasa | pasa |
| Ciclo completo: llamada, resultado, respuesta final | pasa | pasa |
| Chat plano sin herramientas | pasa | pasa |

Sin el `Modelfile` (carga directa de una linea), el modelo carga y conversa, y las comprobaciones de rechazo y chat plano pasan, pero las llamadas a herramientas devuelven argumentos incorrectos. LM Studio no fue probado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (4,5 GB de pesos mas overhead de contexto KV) y 8-9 GB con Q8_0 (7,8 GB de pesos mas overhead).
- GPU recomendadas: tarjetas de consumo de 8 GB o mas para Q4_K_M (por ejemplo, RTX 3060 8 GB, RTX 4060, RTX 4070); 12 GB o mas para Q8_0 (RTX 3060 12 GB, RTX 4070 Ti). En servidor, A100, H100 o L40S sobran para ambas cuantizaciones, aunque el modelo es pequeno para ese hardware.
- Cabe en GPU de consumo: si, en ambas cuantizaciones con VRAM suficiente; Q4_K_M es la opcion descrita por el autor como "la habitual" por tamano y velocidad.
- Opciones de despliegue: Ollama (con el `Modelfile` del repo, probado en 0.40.22), llama.cpp, LM Studio (no probado por el autor). No se mencionan vLLM ni TGI para esta distribucion GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Sentinel-7B-Toolsv2-GGUF | ~7,3B | 65.536 | Tool calling multi-paso | Apache 2.0 | Si (Q4_K_M, Q8_0) |
| Olmo-3-7B-Instruct (Ai2) | ~7B | no disponible en la informacion | Instrucciones generales | Apache 2.0 | Distribucion comunitaria |
| Modelos de 7B orientados a tool calling de otros autores | no disponible | no disponible | Tool calling | variable | variable |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. El punto de referencia mas directo es Olmo-3-7B-Instruct, del que Sentinel hereda arquitectura, plantilla de chat y contexto, con el ajuste adicional para tool calling multi-paso.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados para esta distribucion GGUF.
- El uso de la carga directa de una linea (`ollama run hf.co/...`) produce argumentos incorrectos en las llamadas a herramientas; es obligatorio usar el `Modelfile` del repo para tool calling fiable.
- LM Studio no ha sido probado por el autor; el comportamiento en ese cliente es desconocido.
- Las puntuaciones de la pagina principal corresponden a los pesos originales en formato Hugging Face, no a los GGUF; no deben extrapolarse sin verificacion.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; Q8_0 es la opcion mas cercana a los pesos originales.
- El contexto de 65.536 tokens depende de los ajustes YaRN de Olmo 3; el rendimiento real en contextos muy largos no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero se deben mantener las atribuciones a Sentovara Ltd. y a Ai2 (Olmo-3-7B-Instruct) indicadas en la pagina principal.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Sentovara/Sentinel-7B-Toolsv2-GGUF
- Modelo base (pesos originales): https://huggingface.co/Sentovara/Sentinel-7B-Toolsv2
- Modelo Olmo-3-7B-Instruct de Ai2 (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
- llama.cpp (commit usado para la conversion): `e2dd959dea2a65f86019e6e99ad0c593d58eded1` en github.com
- Ollama: no disponible como enlace directo en la informacion proporcionada
