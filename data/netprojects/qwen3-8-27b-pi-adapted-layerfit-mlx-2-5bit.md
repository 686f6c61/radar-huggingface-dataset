# netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits en formato MLX de `harness-hub/Qwen3.8-27B-pi-adapted`, una adaptacion del modelo Qwen3.8-27B de 27.000 millones de parametros orientada al agente de programacion pi. La publica netprojects (Paris Michalas) y esta pensada exclusivamente para Apple Silicon, con un peso en disco de 11,5 GB que permite cargarla en Macs de 16 GB de memoria unificada.

Su rasgo diferencial es LayerFit, una busqueda por capas que reparte el presupuesto de bits de forma no uniforme (MLP, atencion, bloques de atencion lineal, embeddings y cabeza de salida) en lugar de aplicar la misma precision a todas las capas. Segun el autor, con el mismo tamano que una cuantizacion estandar de 2,5 bits, LayerFit eleva la concordancia top-1 con bf16 del 76,3 % al 83,5 % y reduce el error KL de 0,3825 a 0,1842 (un 52 % menos). Mantiene la torre de vision en bf16, conserva 262K tokens de contexto e incluye la cabeza de prediccion multi-token (MTP) del modelo en 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (familia Qwen3.5), multimodal imagen-texto; cuantizacion por capas LayerFit |
| Parametros totales | 27B (segun el nombre del modelo; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 2,5 bits mixta por capas (LayerFit); torre de vision en bf16; cabeza MTP en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es `harness-hub/Qwen3.8-27B-pi-adapted`, una adaptacion del Qwen3.8-27B (etiquetado como `qwen3_5` en los tags) para el agente de codigo pi. La arquitectura combina bloques de atencion estandar con bloques de atencion lineal, lo que explica que LayerFit mida por separado el impacto de la cuantizacion en MLP, atencion y atencion lineal de cada capa. El pipeline es `image-text-to-text`, con torre de vision que se mantiene en bf16 para no degradar la entrada de imagen.

No se dispone de datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La innovacion tecnica de esta ficha es la propia cuantizacion: LayerFit mide cuanto sufre cada bloque a baja precision y asigna los bits donde mas ayudan, con la receta exacta documentada en `layerfit-recipe.json`. Ademas, se incluye la cabeza de prediccion multi-token (MTP) en 4 bits, que permite decodificacion especulativa usando el propio modelo como draft model.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion de codigo, con pruebas especificas de tool call y coding (3/3 pass segun el autor).
- Llamada a herramientas (tool calling) y funcionamiento como agente de programacion (adaptado para el agente pi).
- Entrada de imagen junto con texto (image-text-to-text) mediante la torre de vision en bf16.
- Modo de razonamiento con etiquetas think, verificado en 2/2 pruebas.
- Prediccion multi-token (MTP) para decodificacion especulativa acelerada.
- Capacidades multilingues: no disponible (los tags no listan idiomas).

## Casos de uso

- Agente de programacion en local: el modelo esta adaptado al agente pi y soporta tool calling, por lo que puede ejecutar ciclos de edicion y verificacion de codigo en un Mac de 16 GB sin conexion a la nube.
- Asistente de codigo en IDE con LM Studio: al cargar en formato MLX estandar, se integra como backend local en LM Studio para autocompletado y refactorizacion con 262K tokens de contexto.
- Analisis de capturas y diagramas tecnicos: la torre de vision en bf16 permite describir imagenes, leer diagramas de arquitectura o extraer texto de capturas dentro de un flujo de documentacion.
- Razonamiento matematico asistido: con modo thinking y 44/50 en GSM8K-50 (thinking off), es util para resolver problemas paso a paso en cuadernos o scripts de analisis.
- Automatizacion de tareas de shell y CI local: el soporte de tool calling permite encadenar comandos y validar resultados en pipelines de desarrollo en Apple Silicon.
- Prototipado de agentes multi-paso: la ventana de 262K tokens y la decodificacion especulativa MTP facilitan mantener historiales largos de herramientas y observaciones con latencia reducida.
- Generacion de codigo con decodificacion especulativa: usar la cabeza MTP como draft model acelera la generacion de funciones (por ejemplo, comprobacion de primos) en mlx-vlm.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (harness propio, solo pesos de lenguaje, contra el merge bf16 de `harness-hub/Qwen3.8-27B-pi-adapted`):

| Prueba | Resultado |
|---|---|
| Concordancia top-1 con bf16 (2,5-bit estandar) | 76,3 % |
| Concordancia top-1 con bf16 (LayerFit 2,5-bit) | 83,5 % |
| Error KL (2,5-bit estandar) | 0,3825 |
| Error KL (LayerFit 2,5-bit) | 0,1842 (52 % menor) |
| GSM8K-50 (thinking off) | 44/50 |
| Tool call y coding | 3/3 pass |
| Thinking | 2/2 pass |
| Entrada de imagen | misma torre de vision que el build de 4 bits (verificado alli) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; el autor remite a la model card del modelo base para sus propios resultados.

## Requisitos de hardware

- VRAM/memoria unificada: 11,5 GB de pesos en disco; el autor recomienda que la descarga no supere aproximadamente el 60 % de la memoria del equipo.
- Equipos objetivo: Macs de 16 GB como configuracion "stretch" (cerrar otras apps, prompts de pocos miles de tokens y `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el limite de memoria cableada de la GPU).
- Alternativas del mismo autor: build de 2 bits (9,1 GB, solo texto) para 16 GB; 3 bits (13,1 GB) para 24 GB; 4 bits (16,5 GB) para 32 GB; 6 y 8 bits para 48 GB o mas.
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX); no es compatible con CUDA ni con GPU NVIDIA (A100, H100, RTX 4090).
- Despliegue: mlx-lm (texto), mlx-vlm (imagen-texto y MTP con `--draft-kind mtp`), LM Studio. No aplica vLLM, TGI, llama.cpp ni Ollama en este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 2,5-bit) | 27B | 262K | MLX / Apple Silicon | Apache-2.0 | 11,5 GB, vision en bf16, MTP 4-bit |
| netprojects LayerFit MLX 2-bit | 27B | 262K | MLX / Apple Silicon | Apache-2.0 | 9,1 GB, solo texto |
| netprojects LayerFit MLX 3-bit | 27B | 262K | MLX / Apple Silicon | Apache-2.0 | 13,1 GB, para 24 GB |
| netprojects MLX 4-bit | 27B | 262K | MLX / Apple Silicon | Apache-2.0 | 16,5 GB, para 32 GB |
| harness-hub/Qwen3.8-27B-pi-adapted | 27B | no disponible | safetensors (bf16) | Apache-2.0 | Modelo base sin cuantizar |

No hay datos de benchmarks comparativos con modelos de otros fabricantes (Llama, Mistral, Gemma) en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits implica perdida de precision: la concordancia top-1 con bf16 es del 83,5 %, lejos del 100 %.
- En un Mac de 16 GB es un build "stretch": exige cerrar aplicaciones, limitar el prompt y ajustar el limite de memoria cableada de la GPU; no es una configuracion comoda para produccion.
- Solo funciona en Apple Silicon con MLX; no se puede desplegar en servidores con GPU NVIDIA ni en entornos Linux/CUDA.
- Los resultados de GSM8K-50 y de tool calling son pruebas reducidas del autor, no benchmarks completos.
- Riesgo de alucinacion inherente a modelos de 27B cuantizados a baja precision, agravado por el error KL residual.
- Idiomas soportados no documentados; el harness de evaluacion menciona pasajes en ingles, otros idiomas, codigo, tool calls y matematicas, pero no se detalla la cobertura.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; LayerFit es marca registrada de NetProjects.
- El recuento de parametros del repositorio no esta verificado; el tamano de 27B procede del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Builds de 6 y 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit y https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
